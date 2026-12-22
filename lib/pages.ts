import fs from 'node:fs';
import path from 'node:path';
import lastmod from '@/source/lastmod.json';

export const SITE_URL = 'https://waterfiltrationmaintenance.com';
export const SITE_NAME = 'WaterFiltrationMaintenance.com';
const LASTMOD = lastmod as Record<string, { d: string; h: string }>;

/** Day the page's own content last changed (source/lastmod.json, written by scripts/content-build/lastmod.py). */
export function updatedOn(url: string): string {
  return LASTMOD[url]?.d ?? '2026-12-17';
}

export type Crumb = { name: string; url: string | null };
export type Faq = { q: string; a: string };
export type PageEntry = {
  id: string;
  url: string;
  slug: string[];
  title: string;
  description: string;
  h1: string;
  robots: string;
  canonical: string;
  schema: string;
  template: string;
  crumbs: Crumb[] | null;
  faq: Faq[];
  bundle: string | null;
  images?: { src: string; alt: string }[];
};

const CONTENT = path.join(process.cwd(), 'content');
let cache: PageEntry[] | null = null;

export function allPages(): PageEntry[] {
  if (!cache) cache = JSON.parse(fs.readFileSync(path.join(CONTENT, 'manifest.json'), 'utf8')) as PageEntry[];
  return cache;
}

export function pageByUrl(url: string): PageEntry | undefined {
  return allPages().find((p) => p.url === url);
}

export function fragment(id: string): string {
  return fs.readFileSync(path.join(CONTENT, 'pages', id + '.html'), 'utf8');
}

export function isIndexable(p: PageEntry): boolean {
  return !/noindex/i.test(p.robots);
}

export function robotsOf(p: PageEntry): { index: boolean; follow: boolean } {
  return { index: !/noindex/i.test(p.robots), follow: !/nofollow/i.test(p.robots) };
}

function abs(url: string): string {
  return url.startsWith('http') ? url : SITE_URL + (url === '/' ? '' : url);
}

/** JSON-LD graph built only from facts in the page manifest (no invented authors, ratings or reviews). */
const OG_SECTIONS: Record<string, string> = {
  'water-filtration': 'water-filtration', treatment: 'water-filtration', 'well-water': 'well-water', septic: 'septic',
  'water-quality': 'water-quality', problems: 'problems', maintenance: 'maintenance', costs: 'maintenance',
  products: 'products', reviews: 'products', tools: 'tools', states: 'states',
};

/** Share image for Open Graph / Twitter, one per site section (public/og/*.png, 1200x630). */
export function ogImageFor(url: string): string {
  const first = url.split('/')[1] || '';
  return '/og/' + (OG_SECTIONS[first] || 'default') + '.png';
}

export function jsonLd(p: PageEntry): object {
  const org = { '@type': 'Organization', '@id': SITE_URL + '/#org', name: 'Water Filtration & Maintenance', url: SITE_URL, logo: SITE_URL + '/brand/logo.png', sameAs: ['https://www.facebook.com/waterfiltrationmaintenance/','https://www.linkedin.com/company/waterfiltrationmaintenance/','https://www.pinterest.com/waterfiltrationmaintenance/','https://medium.com/@waterfiltrationmaintenance','https://waterfiltermaintenance.blogspot.com/','https://waterfiltrationmaintenance.wordpress.com/','https://waterfiltrationmaintenance.substack.com/'] };
  const site = { '@type': 'WebSite', '@id': SITE_URL + '/#website', name: SITE_NAME, url: SITE_URL, publisher: { '@id': SITE_URL + '/#org' }, inLanguage: 'en-US' };
  const graph: object[] = [org];
  const types = p.schema.split(/[,(]/).map((s) => s.trim()).filter(Boolean);
  const main = types.find((t) => !['BreadcrumbList', 'Organization', 'noindex)'].includes(t)) || 'WebPage';
  if (main === 'WebSite') {
    graph.push({
      '@type': 'WebSite', '@id': SITE_URL + '/#website', name: SITE_NAME, url: SITE_URL, publisher: { '@id': SITE_URL + '/#org' },
      potentialAction: { '@type': 'SearchAction', target: SITE_URL + '/search?q={search_term_string}', 'query-input': 'required name=search_term_string' },
    });
  } else {
    const node: Record<string, unknown> = {
      '@type': main, '@id': p.canonical + '#page', url: p.canonical, name: p.title, description: p.description,
      isPartOf: { '@id': SITE_URL + '/#website' }, publisher: { '@id': SITE_URL + '/#org' }, dateModified: updatedOn(p.url), inLanguage: 'en-US',
      primaryImageOfPage: { '@type': 'ImageObject', url: SITE_URL + ogImageFor(p.url), width: 1200, height: 630 },
    };
    if (main === 'Article') {
      node.headline = p.h1 || p.title; node.author = { '@id': SITE_URL + '/#org' };
      if (p.images && p.images.length) node.image = p.images.slice(0, 3).map((i) => SITE_URL + i.src);
    }
    if (main === 'WebApplication') { node.applicationCategory = 'UtilitiesApplication'; node.operatingSystem = 'Any (web browser)'; }
    graph.push(site, node);
  }
  if (p.crumbs && p.crumbs.length > 1) {
    graph.push({
      '@type': 'BreadcrumbList',
      itemListElement: p.crumbs.map((c, i) => ({ '@type': 'ListItem', position: i + 1, name: c.name, item: abs(c.url || p.url) })),
    });
  }
  const faq = p.faq.filter((f, i, a) => a.findIndex((x) => x.q.trim().toLowerCase() === f.q.trim().toLowerCase()) === i);
  if (faq.length) {
    graph.push({
      '@type': 'FAQPage', '@id': p.canonical + '#faq',
      mainEntity: faq.map((f) => ({ '@type': 'Question', name: f.q, acceptedAnswer: { '@type': 'Answer', text: f.a } })),
    });
  }
  return { '@context': 'https://schema.org', '@graph': graph };
}
