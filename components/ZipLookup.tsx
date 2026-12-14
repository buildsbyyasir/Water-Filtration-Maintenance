'use client';
import Link from 'next/link';

import { useCallback, useEffect, useRef, useState } from 'react';
import type { LookupResult, Pro } from '@/lib/lookup';

const NEEDS: [string, string][] = [
  ['water', 'Water system & test data'],
  ['well', 'Well drilling & pump service'],
  ['septic', 'Septic pumping & inspection'],
  ['treatment', 'Water treatment installer'],
  ['lab', 'Certified testing lab'],
];

const GKEY = process.env.NEXT_PUBLIC_GOOGLE_MAPS_KEY || '';
const EMBED_KEY = process.env.NEXT_PUBLIC_GOOGLE_MAPS_EMBED_KEY || '';

function gmapsSearchUrl(q: string) {
  return 'https://www.google.com/maps/search/?api=1&query=' + encodeURIComponent(q);
}

function EmbedMap({ query, center }: { query: string; center: { lat: number; lng: number } }) {
  const src = 'https://www.google.com/maps/embed/v1/search?key=' + encodeURIComponent(EMBED_KEY) + '&q=' + encodeURIComponent(query) + '&center=' + center.lat + ',' + center.lng + '&zoom=10';
  return (
    <iframe
      title={'Google Maps: ' + query}
      src={src}
      width="100%"
      height="420"
      style={{ border: 0, borderRadius: 10, display: 'block' }}
      loading="lazy"
      referrerPolicy="no-referrer-when-downgrade"
      allowFullScreen
    />
  );
}

function loadScript(src: string): Promise<void> {
  return new Promise((res, rej) => {
    if (document.querySelector(`script[src="${src}"]`)) return res();
    const s = document.createElement('script');
    s.src = src;
    s.async = true;
    s.onload = () => res();
    s.onerror = () => rej(new Error('script'));
    document.head.appendChild(s);
  });
}

function MapView({ center, pros }: { center: { lat: number; lng: number }; pros: Pro[] }) {
  const ref = useRef<HTMLDivElement>(null);
  const [err, setErr] = useState('');
  useEffect(() => {
    let cancelled = false;
    const pts = pros.filter((p) => p.lat != null && p.lng != null);
    (async () => {
      try {
        if (GKEY) {
          await loadScript(`https://maps.googleapis.com/maps/api/js?key=${encodeURIComponent(GKEY)}&v=weekly`);
          if (cancelled || !ref.current) return;
          // eslint-disable-next-line @typescript-eslint/no-explicit-any -- Google Maps JS has no bundled types here
          const g = (window as any).google;
          const map = new g.maps.Map(ref.current, { center, zoom: 10, mapTypeControl: false, streetViewControl: false });
          new g.maps.Marker({ position: center, map, title: 'ZIP code center', icon: { path: g.maps.SymbolPath.CIRCLE, scale: 8, fillColor: '#1F4E5F', fillOpacity: 1, strokeColor: '#FFFFFF', strokeWeight: 2 } });
          const bounds = new g.maps.LatLngBounds(center);
          pts.forEach((p, i) => {
            const pos = { lat: p.lat as number, lng: p.lng as number };
            new g.maps.Marker({ position: pos, map, label: String(i + 1), title: p.name });
            bounds.extend(pos);
          });
          if (pts.length) map.fitBounds(bounds, 40);
        } else {
          if (!document.querySelector('link[data-leaflet]')) {
            const l = document.createElement('link');
            l.rel = 'stylesheet';
            l.href = 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css';
            l.setAttribute('data-leaflet', '');
            document.head.appendChild(l);
          }
          await loadScript('https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js');
          if (cancelled || !ref.current) return;
          // eslint-disable-next-line @typescript-eslint/no-explicit-any -- Leaflet is loaded from a CDN at runtime
          const L = (window as any).L;
          ref.current.innerHTML = '';
          const map = L.map(ref.current, { scrollWheelZoom: false }).setView([center.lat, center.lng], 11);
          L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', { maxZoom: 18, attribution: '&copy; OpenStreetMap contributors' }).addTo(map);
          L.circleMarker([center.lat, center.lng], { radius: 9, color: '#FFFFFF', weight: 2, fillColor: '#1F4E5F', fillOpacity: 1 }).addTo(map).bindPopup('ZIP code center');
          pts.forEach((p, i) => L.marker([p.lat, p.lng]).addTo(map).bindPopup(`${i + 1}. ${p.name}`));
        }
      } catch {
        if (!cancelled) setErr('The map could not load. The listings below still work.');
      }
    })();
    return () => {
      cancelled = true;
    };
  }, [center, pros]);
  return (
    <div>
      <div ref={ref} style={{ width: '100%', height: 360, borderRadius: 10, border: '1px solid #E2E8F0', background: '#EEF3F6' }} role="region" aria-label="Map of the area" />
      {err ? <p className="wf-cap">{err}</p> : null}
    </div>
  );
}

function fmt(n: number | null) {
  return n == null ? '—' : n.toLocaleString('en-US');
}

export default function ZipLookup() {
  const [zip, setZip] = useState('');
  const [need, setNeed] = useState('water');
  const [data, setData] = useState<LookupResult | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const run = useCallback(async (z: string, n: string) => {
    if (!/^\d{5}$/.test(z)) {
      setError('Enter a 5-digit US ZIP code.');
      return;
    }
    setError('');
    setLoading(true);
    setData(null);
    try {
      const r = await fetch(`/api/zip/${z}?need=${encodeURIComponent(n)}`);
      const j = await r.json();
      if (!r.ok) throw new Error(j.error || 'Lookup failed');
      setData(j as LookupResult);
      const u = new URL(window.location.href);
      u.searchParams.set('zip', z);
      u.searchParams.set('need', n);
      window.history.replaceState(null, '', u.toString());
    } catch (e) {
      setError((e as Error).message || 'Lookup failed. Please try again.');
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    const p = new URLSearchParams(window.location.search);
    const z = (p.get('zip') || '').trim();
    const n = p.get('need') || 'water';
    if (NEEDS.some(([v]) => v === n)) setNeed(n);
    if (z) {
      setZip(z);
      run(z, n);
    }
  }, [run]);

  return (
    <>
      <form
        className="wf-card"
        onSubmit={(e) => {
          e.preventDefault();
          run(zip.trim(), need);
        }}
        aria-label="ZIP code lookup"
      >
        <h2>1. Enter your ZIP code</h2>
        <div className="wf-fields" style={{ gridTemplateColumns: '1fr 1.3fr auto', alignItems: 'end' }}>
          <label className="wf-lbl">
            ZIP code
            <span className="wf-in">
              <input value={zip} onChange={(e) => setZip(e.target.value.replace(/\D/g, '').slice(0, 5))} inputMode="numeric" placeholder="e.g. 12211" aria-describedby="zip-help" />
            </span>
          </label>
          <label className="wf-lbl">
            I need
            <span className="wf-in">
              <select value={need} onChange={(e) => setNeed(e.target.value)}>
                {NEEDS.map(([v, l]) => (
                  <option key={v} value={v}>{l}</option>
                ))}
              </select>
            </span>
          </label>
          <button className="wf-btn" type="submit" style={{ minHeight: 48 }} disabled={loading}>
            {loading ? 'Looking up…' : 'Look Up →'}
          </button>
        </div>
        <p id="zip-help" className="wf-help" style={{ marginTop: 10 }}>
          Public EPA and USGS records plus local listings. Your ZIP code is not stored with any personal details.
        </p>
        {error ? <p role="alert" className="wf-alert" style={{ marginTop: 14 }}>{error}</p> : null}
      </form>

      {loading ? (
        <section className="wf-card" aria-live="polite"><p style={{ margin: 0 }}>Checking EPA, USGS and local listings for {zip}…</p></section>
      ) : null}

      {data && data.place ? (
        <>
          <section className="wf-card" aria-live="polite">
            <h2>2. Water data near {data.zip}</h2>
            <div className="wf-result">
              <span className="wf-result-l">Location</span>
              <span className="wf-result-v" style={{ fontSize: 'clamp(26px,3vw,36px)' }}>
                {data.place.city}, {data.place.state}
              </span>
              <span className="wf-result-s">{data.county ? data.county.name + ' · ' : ''}{data.place.stateName}</span>
            </div>
            <div className="wf-rows">
              <div className="wf-row"><span>Public water systems found</span><span>{data.systems.length}</span></div>
              <div className="wf-row"><span>USGS groundwater wells within ~15 km</span><span>{data.groundwater ? (data.groundwater.count >= 500 ? '500+' : data.groundwater.count) : 'unavailable'}</span></div>
              <div className="wf-row"><span>Median recorded well depth (USGS sites)</span><span>{data.groundwater && data.groundwater.medianDepthFt != null ? data.groundwater.medianDepthFt + ' ft' : 'no depth on record'}</span></div>
            </div>
            <p className="wf-limit">
              Regional records describe an area, not your tap. Only a test of your own water shows what is in it.{' '}
              <a href={`/states/${data.place.stateName.toLowerCase().replace(/ /g, '-')}`}>{data.place.stateName} rules, agencies and certified labs →</a>
            </p>
          </section>

          <section className="wf-card">
            <h2>Public water systems serving this area</h2>
            <p className="wf-cap" style={{ margin: '-8px 0 16px' }}>{data.systemsNote} Violation counts cover the last 5 years from US EPA SDWIS.</p>
            {data.systems.length ? (
              <div className="wf-tbl-wrap">
                <table className="wf-tbl">
                  <thead>
                    <tr><th scope="col">Water system</th><th scope="col">Source</th><th scope="col">Population served</th><th scope="col">Health-based violations (5 yr)</th><th scope="col">All violations (5 yr)</th><th scope="col">EPA record</th></tr>
                  </thead>
                  <tbody>
                    {data.systems.map((s) => (
                      <tr key={s.pwsid}>
                        <td>{s.name}<br /><span className="wf-help">{s.pwsid} · {s.type}</span></td>
                        <td>{s.source}</td>
                        <td>{fmt(s.population)}</td>
                        <td style={{ color: s.healthViolations5y ? '#B91C1C' : '#15803D', fontWeight: 700 }}>{s.healthViolations5y}</td>
                        <td>{s.violations5y}{s.latestViolation ? <><br /><span className="wf-help">latest {s.latestViolation}</span></> : null}</td>
                        <td><a href={s.echoUrl} target="_blank" rel="noopener noreferrer">EPA ECHO report ↗</a></td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            ) : (
              <p style={{ margin: 0 }}>No active public water system is listed for this area in EPA SDWIS. If you are on a private well, test it yourself: <Link href="/well-water">private well guide</Link>.</p>
            )}
          </section>

          <section className="wf-card">
            <h2>{NEEDS.find(([v]) => v === data.pros.need)?.[1] || 'Local professionals'} near {data.place.city}</h2>
            {EMBED_KEY && !data.pros.results.length ? (
              <EmbedMap query={data.pros.query} center={{ lat: data.place.lat, lng: data.place.lng }} />
            ) : (
              <MapView center={{ lat: data.place.lat, lng: data.place.lng }} pros={data.pros.results} />
            )}
            <p style={{ margin: '14px 0 0' }}>
              <a className="wf-btn wf-btn-o" href={gmapsSearchUrl(data.pros.query)} target="_blank" rel="noopener noreferrer">Open these results in Google Maps ↗</a>
            </p>
            {data.pros.results.length ? (
              <ol style={{ listStyle: 'none', margin: '18px 0 0', padding: 0, display: 'grid', gap: 12 }}>
                {data.pros.results.map((p, i) => (
                  <li key={p.name + i} style={{ display: 'grid', gridTemplateColumns: 'auto 1fr auto', gap: 14, alignItems: 'center', padding: 16, border: '1px solid #E2E8F0', borderRadius: 10 }}>
                    <span style={{ width: 30, height: 30, borderRadius: 999, background: '#1F4E5F', color: '#FFFFFF', display: 'inline-flex', alignItems: 'center', justifyContent: 'center', fontWeight: 700 }}>{i + 1}</span>
                    <span>
                      <b style={{ color: '#0F2233', fontSize: 16 }}>{p.name}</b>
                      <br />
                      <span className="wf-help">{p.address}</span>
                      {p.rating != null ? <><br /><span className="wf-help">Google rating {p.rating.toFixed(1)} ({fmt(p.ratings)} reviews)</span></> : null}
                    </span>
                    <span style={{ display: 'flex', flexDirection: 'column', gap: 6, alignItems: 'flex-end' }}>
                      {p.phone ? <a href={`tel:${p.phone.replace(/[^\d+]/g, '')}`}>{p.phone}</a> : null}
                      {p.website ? <a href={p.website} target="_blank" rel="noopener noreferrer nofollow">Website ↗</a> : null}
                      {p.mapsUrl ? <a href={p.mapsUrl} target="_blank" rel="noopener noreferrer">Google Maps ↗</a> : null}
                    </span>
                  </li>
                ))}
              </ol>
            ) : (
              <p className="wf-cap">{EMBED_KEY ? 'Businesses shown on the map come from Google Maps.' : 'Tap the button above to see local businesses on Google Maps.'} We have not inspected, licensed or ranked these businesses — check the license on the <a href={`/states/${data.place.stateName.toLowerCase().replace(/ /g, '-')}`}>{data.place.stateName} page</a> before hiring.</p>
            )}
            {data.pros.results.length ? <p className="wf-disc">{data.pros.note} Data © Google.</p> : null}
          </section>

          <section className="wf-card">
            <h2>Sources for this lookup</h2>
            <ul style={{ margin: 0, paddingLeft: 20, lineHeight: 1.8 }}>
              {data.sources.map((s) => (
                <li key={s.label}><a href={s.url} target="_blank" rel="noopener noreferrer">{s.label}</a></li>
              ))}
            </ul>
            {data.missing.length ? (
              <p className="wf-status"><b>Not available right now:</b> {data.missing.join(' · ')}</p>
            ) : null}
            <p className="wf-cap">Checked {new Date(data.checkedAt).toLocaleString('en-US')}.</p>
          </section>
        </>
      ) : data && !data.place ? (
        <section className="wf-card"><p role="alert" style={{ margin: 0 }}>{data.missing.join(' ') || 'ZIP code not found.'}</p></section>
      ) : null}
    </>
  );
}
