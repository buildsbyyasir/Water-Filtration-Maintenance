import type { Metadata } from 'next';
import fs from 'node:fs';
import path from 'node:path';
import ZipLookup from '@/components/ZipLookup';
import { SITE_URL } from '@/lib/pages';

export const metadata: Metadata = {
  title: { absolute: 'ZIP Code Water Lookup: Local Water Systems & Violations' },
  description: 'Enter a ZIP code to see the public water systems that serve it, their EPA violation history, nearby USGS groundwater data and local water pros.',
  alternates: { canonical: SITE_URL + '/find-a-pro' },
  robots: { index: true, follow: true },
  openGraph: {
    type: 'website', url: SITE_URL + '/find-a-pro', siteName: 'WaterFiltrationMaintenance.com', locale: 'en_US',
    title: 'ZIP Code Water Lookup: Local Water Systems & Violations',
    description: 'Enter a ZIP code to see the public water systems that serve it, their EPA violation history, nearby USGS groundwater data and local water pros.',
    images: [{ url: '/og/default.png', width: 1200, height: 630 }],
  },
  twitter: { card: 'summary_large_image', images: ['/og/default.png'] },
};

const FIND_A_PRO_LD = {
  '@context': 'https://schema.org',
  '@graph': [
    { '@type': 'Organization', '@id': SITE_URL + '/#org', name: 'Water Filtration & Maintenance', url: SITE_URL, logo: SITE_URL + '/brand/logo.png' },
    { '@type': 'WebSite', '@id': SITE_URL + '/#website', name: 'WaterFiltrationMaintenance.com', url: SITE_URL, publisher: { '@id': SITE_URL + '/#org' } },
    {
      '@type': 'WebApplication', '@id': SITE_URL + '/find-a-pro#page', url: SITE_URL + '/find-a-pro', name: 'ZIP Code Water Lookup',
      applicationCategory: 'UtilitiesApplication', operatingSystem: 'Any (web browser)', isPartOf: { '@id': SITE_URL + '/#website' }, publisher: { '@id': SITE_URL + '/#org' },
    },
    {
      '@type': 'BreadcrumbList',
      itemListElement: [
        { '@type': 'ListItem', position: 1, name: 'Home', item: SITE_URL + '/' },
        { '@type': 'ListItem', position: 2, name: 'Local water lookup', item: SITE_URL + '/find-a-pro' },
      ],
    },
  ],
};

function part(name: string): string {
  return fs.readFileSync(path.join(process.cwd(), 'content', 'pages', name + '.html'), 'utf8');
}

export default function FindAPro() {
  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(FIND_A_PRO_LD) }} />
      <div dangerouslySetInnerHTML={{ __html: part('_header-findapro') }} />
      <main id="main" className="wf-page">
        <header className="wf-hero">
          <h1 className="wf-h1">Local Water Lookup &amp; Professional Directory</h1>
          <p className="wf-lead">
            Enter a ZIP code to see which public water systems serve it and their EPA violation record, nearby USGS groundwater wells, and local well, septic and water-treatment businesses on a map.
          </p>
          <p className="wf-pill wf-pill-g">Sources: US EPA SDWIS · USGS NWIS · US Census (FCC) · Google Places</p>
        </header>
        <ZipLookup />
        <section className="wf-card">
          <h2>How to use these results</h2>
          <ul style={{ margin: 0, paddingLeft: 20, lineHeight: 1.75 }}>
            <li>On city water, read your utility’s annual Consumer Confidence Report for hardness, lead and other results: <a href="https://www.epa.gov/ccr" target="_blank" rel="noopener noreferrer">EPA CCR information ↗</a>.</li>
            <li>A health-based violation means the system broke a federal health rule during that period; the EPA ECHO report shows what it was and whether it was resolved.</li>
            <li>On a private well, no agency tests your water. Test at least yearly for bacteria and nitrate with a state-certified lab.</li>
            <li>Before hiring a contractor, confirm the license on your state’s official lookup — listings here are not endorsements.</li>
          </ul>
        </section>
      </main>
      <div dangerouslySetInnerHTML={{ __html: part('_footer') }} />
    </>
  );
}
