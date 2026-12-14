/* Server-side ZIP lookup built only from public, citable sources.
   Nothing is estimated: a source that fails or has no record is reported as missing. */

export type WaterSystem = {
  pwsid: string;
  name: string;
  population: number | null;
  source: string;
  type: string;
  healthViolations5y: number;
  violations5y: number;
  latestViolation: string | null;
  echoUrl: string;
};

export type Pro = {
  name: string;
  address: string;
  phone: string | null;
  website: string | null;
  mapsUrl: string | null;
  rating: number | null;
  ratings: number | null;
  lat: number | null;
  lng: number | null;
};

export type LookupResult = {
  zip: string;
  place: { city: string; state: string; stateName: string; lat: number; lng: number } | null;
  county: { name: string; fips: string } | null;
  systems: WaterSystem[];
  systemsNote: string;
  groundwater: { count: number; medianDepthFt: number | null; deepestFt: number | null; sites: { id: string; name: string; depthFt: number | null }[] } | null;
  pros: { enabled: boolean; need: string; query: string; results: Pro[]; note: string };
  sources: { label: string; url: string }[];
  missing: string[];
  checkedAt: string;
};

const DAY = 60 * 60 * 24;
const UA = { 'User-Agent': 'WaterFiltrationMaintenance.com ZIP lookup (+https://waterfiltrationmaintenance.com/find-a-pro)' };

async function getJson(url: string, init?: RequestInit & { next?: { revalidate: number } }): Promise<unknown> {
  const ctl = new AbortController();
  const t = setTimeout(() => ctl.abort(), 9000);
  try {
    const r = await fetch(url, { ...init, headers: { ...UA, ...(init?.headers || {}) }, signal: ctl.signal, next: init?.next ?? { revalidate: DAY } } as RequestInit);
    if (!r.ok) throw new Error(url.split('?')[0] + ' → HTTP ' + r.status);
    return await r.json();
  } finally {
    clearTimeout(t);
  }
}

async function getText(url: string): Promise<string> {
  const ctl = new AbortController();
  const t = setTimeout(() => ctl.abort(), 9000);
  try {
    const r = await fetch(url, { headers: UA, signal: ctl.signal, next: { revalidate: DAY } } as RequestInit);
    if (!r.ok) throw new Error(url.split('?')[0] + ' → HTTP ' + r.status);
    return await r.text();
  } finally {
    clearTimeout(t);
  }
}

type Row = Record<string, unknown>;
const low = (o: Row): Row => Object.fromEntries(Object.entries(o).map(([k, v]) => [k.toLowerCase(), v]));
const str = (v: unknown): string => (v == null ? '' : String(v));

const SOURCE_CODES: Record<string, string> = {
  GW: 'Groundwater', SW: 'Surface water', GU: 'Groundwater under the influence of surface water',
  GWP: 'Purchased groundwater', SWP: 'Purchased surface water', GUP: 'Purchased groundwater under influence',
};
const TYPE_CODES: Record<string, string> = { CWS: 'Community water system', NTNCWS: 'Non-transient non-community', TNCWS: 'Transient non-community' };

const EF = 'https://data.epa.gov/efservice/';

async function waterSystems(zip: string, countyName: string | null, st: string | null, missing: string[]): Promise<{ list: WaterSystem[]; note: string }> {
  let areas: Row[] = [];
  let note = '';
  try {
    areas = ((await getJson(`${EF}sdwis.geographic_area/zip_code_served/equals/${zip}/1:200/json`)) as Row[]).map(low);
    note = 'Systems that list this ZIP code as an area they serve.';
  } catch {
    areas = [];
  }
  if (!areas.length && countyName && st) {
    try {
      const c = encodeURIComponent(countyName.replace(/ (County|Parish|Borough|Census Area|Municipality)$/i, ''));
      areas = ((await getJson(`${EF}sdwis.geographic_area/county_served/equals/${c}/and/state_served/equals/${st}/and/pws_type_code/equals/CWS/and/pws_activity_code/equals/A/1:400/json`)) as Row[]).map(low);
      if (!areas.length) areas = ((await getJson(`${EF}sdwis.geographic_area/county_served/equals/${c}/and/state_served/equals/${st}/and/pws_activity_code/equals/A/1:400/json`)) as Row[]).map(low);
      note = 'No system lists this ZIP code, so these are the largest active systems that serve ' + countyName + '.';
    } catch (e) {
      missing.push('EPA SDWIS service area lookup failed: ' + (e as Error).message);
    }
  }
  const ids = Array.from(new Set(areas.map((a) => str(a.pwsid)).filter(Boolean)));
  if (!ids.length) return { list: [], note: note || 'EPA SDWIS lists no public water system for this area. Homes here are likely on private wells.' };
  const since = new Date(Date.now() - 5 * 365 * DAY * 1000);
  const out: WaterSystem[] = [];
  await Promise.all(ids.slice(0, 40).map(async (id) => {
    try {
      const ws = ((await getJson(`${EF}sdwis.water_system/pwsid/equals/${id}/json`)) as Row[]).map(low)[0];
      if (!ws || str(ws.pws_activity_code) !== 'A') return;
      const type = str(ws.pws_type_code);
      const sys: WaterSystem = {
        pwsid: id,
        name: str(ws.pws_name),
        population: ws.population_served_count != null ? Number(ws.population_served_count) : null,
        source: SOURCE_CODES[str(ws.primary_source_code)] || str(ws.primary_source_code),
        type: TYPE_CODES[type] || type,
        healthViolations5y: 0, violations5y: 0, latestViolation: null,
        echoUrl: `https://echo.epa.gov/detailed-facility-report?fid=${id}&sys=SDWIS`,
      };
      out.push(sys);
    } catch {
      /* skip one system */
    }
  }));
  out.sort((a, b) => (b.population ?? 0) - (a.population ?? 0));
  const top = out.filter((s) => s.type === TYPE_CODES.CWS).slice(0, 6);
  const list = top.length ? top : out.slice(0, 6);
  await Promise.all(list.map(async (s) => {
    try {
      const v = ((await getJson(`${EF}sdwis.violation/pwsid/equals/${s.pwsid}/1:2000/json`)) as Row[]).map(low);
      const recent = v.filter((x) => {
        const d = new Date(str(x.compl_per_begin_date));
        return !isNaN(+d) && d >= since;
      });
      s.violations5y = recent.length;
      s.healthViolations5y = recent.filter((x) => str(x.is_health_based_ind) === 'Y').length;
      const dates = recent.map((x) => str(x.compl_per_begin_date)).filter(Boolean).sort();
      s.latestViolation = dates.length ? dates[dates.length - 1].slice(0, 10) : null;
    } catch {
      missing.push('Violation history unavailable for ' + s.name + ' (' + s.pwsid + ')');
    }
  }));
  return { list, note };
}

async function groundwater(lat: number, lng: number, missing: string[]): Promise<LookupResult['groundwater']> {
  const d = 0.15;
  const bbox = [lng - d, lat - d, lng + d, lat + d].map((x) => x.toFixed(4)).join(',');
  const summarize = (sites: { id: string; name: string; depthFt: number | null }[]) => {
    const depths = sites.map((s) => s.depthFt).filter((x): x is number => x != null && isFinite(x) && x > 0).sort((a, b) => a - b);
    return { count: sites.length, medianDepthFt: depths.length ? depths[Math.floor(depths.length / 2)] : null, deepestFt: depths.length ? depths[depths.length - 1] : null, sites: sites.slice(0, 8) };
  };
  for (const ver of ['v0', 'v1']) {
    try {
      const j = (await getJson(`https://api.waterdata.usgs.gov/ogcapi/${ver}/collections/monitoring-locations/items?f=json&bbox=${bbox}&site_type_code=GW&limit=500&properties=monitoring_location_name,well_constructed_depth,hole_constructed_depth`)) as { features?: { id?: string; properties?: Record<string, unknown> }[] };
      if (!Array.isArray(j.features)) continue;
      return summarize(j.features.map((f) => {
        const p = f.properties || {};
        const dep = p.well_constructed_depth ?? p.hole_constructed_depth;
        return { id: String(f.id ?? ''), name: str(p.monitoring_location_name), depthFt: dep != null && dep !== '' ? Number(dep) : null };
      }));
    } catch {
      /* try next */
    }
  }
  try {
    const txt = await getText(`https://waterservices.usgs.gov/nwis/site/?format=rdb&bBox=${bbox}&siteType=GW&siteOutput=expanded&siteStatus=all`);
    const lines = txt.split('\n').filter((l) => l && !l.startsWith('#'));
    if (lines.length < 3) return summarize([]);
    const head = lines[0].split('\t');
    const iId = head.indexOf('site_no'), iName = head.indexOf('station_nm'), iDepth = head.indexOf('well_depth_va');
    return summarize(lines.slice(2).map((l) => l.split('\t')).map((r) => ({ id: r[iId], name: r[iName], depthFt: iDepth >= 0 && r[iDepth] ? Number(r[iDepth]) : null })));
  } catch (e) {
    missing.push('USGS groundwater site lookup failed: ' + (e as Error).message);
    return null;
  }
}

const NEED_QUERY: Record<string, string> = {
  water: 'water treatment company',
  well: 'water well drilling and well pump service',
  septic: 'septic tank pumping and inspection',
  treatment: 'water softener and water filtration installer',
  lab: 'certified drinking water testing laboratory',
};

async function places(need: string, place: NonNullable<LookupResult['place']>, missing: string[]): Promise<LookupResult['pros']> {
  const key = process.env.GOOGLE_MAPS_API_KEY;
  const q = (NEED_QUERY[need] || NEED_QUERY.water) + ' near ' + place.city + ', ' + place.state;
  if (!key) return { enabled: false, need, query: q, results: [], note: 'Local business listings appear here once the Google Places API key is configured.' };
  try {
    const r = await fetch('https://places.googleapis.com/v1/places:searchText', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'X-Goog-Api-Key': key,
        'X-Goog-FieldMask': 'places.displayName,places.formattedAddress,places.nationalPhoneNumber,places.websiteUri,places.googleMapsUri,places.rating,places.userRatingCount,places.location,places.businessStatus',
      },
      body: JSON.stringify({ textQuery: q, maxResultCount: 10, locationBias: { circle: { center: { latitude: place.lat, longitude: place.lng }, radius: 40000 } } }),
      next: { revalidate: DAY },
    } as RequestInit);
    if (!r.ok) throw new Error('Google Places → HTTP ' + r.status);
    // eslint-disable-next-line @typescript-eslint/no-explicit-any -- Places API (New) response is loosely typed
    const j = (await r.json()) as { places?: Record<string, any>[] };
    const results: Pro[] = (j.places || [])
      .filter((p) => !p.businessStatus || p.businessStatus === 'OPERATIONAL')
      .map((p) => ({
        name: p.displayName?.text || '',
        address: p.formattedAddress || '',
        phone: p.nationalPhoneNumber || null,
        website: p.websiteUri || null,
        mapsUrl: p.googleMapsUri || null,
        rating: typeof p.rating === 'number' ? p.rating : null,
        ratings: typeof p.userRatingCount === 'number' ? p.userRatingCount : null,
        lat: p.location?.latitude ?? null,
        lng: p.location?.longitude ?? null,
      }));
    return { enabled: true, need, query: q, results, note: 'Listings and ratings come from Google. We have not inspected, licensed or ranked these businesses — check the state license before hiring.' };
  } catch (e) {
    missing.push('Local listings unavailable: ' + (e as Error).message);
    return { enabled: true, need, query: q, results: [], note: '' };
  }
}

export async function lookupZip(zip: string, need: string): Promise<LookupResult> {
  const missing: string[] = [];
  const sources: { label: string; url: string }[] = [];
  let place: LookupResult['place'] = null;
  try {
    const z = (await getJson(`https://api.zippopotam.us/us/${zip}`, { next: { revalidate: DAY * 30 } })) as { places?: Record<string, string>[] };
    const p = z.places?.[0];
    if (p) {
      place = { city: p['place name'], state: p['state abbreviation'], stateName: p.state, lat: Number(p.latitude), lng: Number(p.longitude) };
      sources.push({ label: 'ZIP code location: Zippopotam.us (GeoNames)', url: `https://api.zippopotam.us/us/${zip}` });
    }
  } catch (e) {
    missing.push('ZIP code location lookup failed: ' + (e as Error).message);
  }
  if (!place) {
    return { zip, place: null, county: null, systems: [], systemsNote: '', groundwater: null, pros: { enabled: false, need, query: '', results: [], note: '' }, sources, missing: missing.length ? missing : ['ZIP code not found.'], checkedAt: new Date().toISOString() };
  }
  let county: LookupResult['county'] = null;
  try {
    const f = (await getJson(`https://geo.fcc.gov/api/census/area?lat=${place.lat}&lon=${place.lng}&censusYear=2020&format=json`, { next: { revalidate: DAY * 30 } })) as { results?: Record<string, string>[] };
    const c = f.results?.[0];
    if (c) {
      county = { name: c.county_name, fips: c.county_fips };
      sources.push({ label: 'County: FCC Area API (US Census 2020 geography)', url: 'https://geo.fcc.gov/api/census/' });
    }
  } catch (e) {
    missing.push('County lookup failed: ' + (e as Error).message);
  }
  const [ws, gw, pros] = await Promise.all([
    waterSystems(zip, county ? county.name : null, place.state, missing),
    groundwater(place.lat, place.lng, missing),
    places(need, place, missing),
  ]);
  if (ws.list.length || ws.note) sources.push({ label: 'Public water systems & violations: US EPA SDWIS via Envirofacts', url: 'https://www.epa.gov/enviro/sdwis-overview' });
  if (gw) sources.push({ label: 'Groundwater monitoring wells: USGS National Water Information System', url: 'https://waterdata.usgs.gov/nwis' });
  if (pros.enabled) sources.push({ label: 'Local businesses: Google Places', url: 'https://maps.google.com' });
  return { zip, place, county, systems: ws.list, systemsNote: ws.note, groundwater: gw, pros, sources, missing, checkedAt: new Date().toISOString() };
}
