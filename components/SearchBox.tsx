'use client';

import { useEffect, useMemo, useState } from 'react';

export type SearchItem = { t: string; u: string; d: string };

function score(item: SearchItem, words: string[]): number {
  const t = item.t.toLowerCase();
  const d = item.d.toLowerCase();
  const u = item.u.toLowerCase();
  let s = 0;
  for (const w of words) {
    if (t.includes(w)) s += 3;
    else if (u.includes(w)) s += 2;
    else if (d.includes(w)) s += 1;
    else return 0;
  }
  return s;
}

export default function SearchBox({ items }: { items: SearchItem[] }) {
  const [q, setQ] = useState('');
  useEffect(() => {
    const v = new URLSearchParams(window.location.search).get('q');
    if (v) setQ(v);
  }, []);
  const results = useMemo(() => {
    const words = q.toLowerCase().split(/\s+/).filter((w) => w.length > 1);
    if (!words.length) return [];
    return items
      .map((i) => ({ i, s: score(i, words) }))
      .filter((x) => x.s > 0)
      .sort((a, b) => b.s - a.s)
      .slice(0, 40)
      .map((x) => x.i);
  }, [q, items]);

  return (
    <section style={{ display: 'flex', flexDirection: 'column', gap: 18 }}>
      <label style={{ display: 'flex', flexDirection: 'column', gap: 8, fontWeight: 600, fontSize: 15 }}>
        Search guides, tools and brands
        <input
          type="search"
          value={q}
          onChange={(e) => setQ(e.target.value)}
          placeholder="e.g. pressure tank, septic pumping, iron filter"
          style={{ minHeight: 48, padding: '0 14px', border: '1px solid #CBD5E1', borderRadius: 10, fontSize: 16, fontWeight: 400 }}
          autoFocus
        />
      </label>
      {q.trim().length > 1 ? (
        <p style={{ margin: 0, color: '#475569', fontSize: 14 }} aria-live="polite">
          {results.length ? `${results.length} result${results.length === 1 ? '' : 's'}` : 'No pages matched. Try a shorter or different word.'}
        </p>
      ) : null}
      <ul style={{ listStyle: 'none', margin: 0, padding: 0, display: 'flex', flexDirection: 'column', gap: 12 }}>
        {results.map((r) => (
          <li key={r.u} style={{ padding: 16, background: '#FFFFFF', border: '1px solid #E2E8F0', borderRadius: 12 }}>
            <a href={r.u} style={{ fontSize: 17, fontWeight: 700, color: '#1F4E5F' }}>{r.t}</a>
            <p style={{ margin: '6px 0 0', fontSize: 14.5, lineHeight: 1.55, color: '#475569' }}>{r.d}</p>
          </li>
        ))}
      </ul>
    </section>
  );
}
