import type { Metadata } from 'next';
import fs from 'node:fs';
import path from 'node:path';
import SearchBox, { type SearchItem } from '@/components/SearchBox';
import { allPages, isIndexable, SITE_URL } from '@/lib/pages';

export const metadata: Metadata = {
  title: { absolute: 'Search | WaterFiltrationMaintenance.com' },
  description: 'Search home water filtration, private well and septic guides, tools and brand pages.',
  alternates: { canonical: SITE_URL + '/search' },
  robots: { index: false, follow: true },
};

function part(name: string): string {
  return fs.readFileSync(path.join(process.cwd(), 'content', 'pages', name + '.html'), 'utf8');
}

export default function SearchPage() {
  const items: SearchItem[] = allPages()
    .filter((p) => isIndexable(p) || p.url === '/my-records')
    .map((p) => ({ t: p.h1 || p.title, u: p.url, d: p.description }));
  return (
    <>
      <div dangerouslySetInnerHTML={{ __html: part('_header-search') }} />
      <main id="main" style={{ fontFamily: 'Inter, system-ui, sans-serif', color: '#1E293B', maxWidth: 880, margin: '0 auto', padding: '40px 20px 72px' }}>
        <h1 style={{ margin: '0 0 20px', fontSize: 36, fontWeight: 800, color: '#0F172A' }}>Search</h1>
        <SearchBox items={items} />
      </main>
      <div dangerouslySetInnerHTML={{ __html: part('_footer') }} />
    </>
  );
}
