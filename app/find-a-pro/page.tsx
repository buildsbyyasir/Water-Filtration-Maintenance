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

const FAQ = [
  { q: 'Does a violation mean my tap water is unsafe today?', a: 'Not necessarily. Violations cover a past period; the EPA ECHO report shows what happened and whether it was resolved. Your utility can tell you the current status.' },
  { q: 'Why is my private well not listed?', a: 'Private wells are not public water systems, so EPA does not track them. Test your own well water with a state-certified lab.' },
  { q: 'Are the businesses shown recommended by you?', a: 'No. Listings come from Google Places and are not endorsements; check each license yourself.' },
];

const FIND_A_PRO_LD = {
  '@context': 'https://schema.org',
  '@graph': [
    { '@type': 'Organization', '@id': SITE_URL + '/#org', name: 'Water Filtration & Maintenance', url: SITE_URL, logo: SITE_URL + '/brand/logo.png', sameAs: ['https://www.facebook.com/waterfiltrationmaintenance/','https://www.linkedin.com/company/waterfiltrationmaintenance/','https://www.pinterest.com/waterfiltrationmaintenance/','https://medium.com/@waterfiltrationmaintenance','https://waterfiltermaintenance.blogspot.com/','https://waterfiltrationmaintenance.wordpress.com/','https://waterfiltrationmaintenance.substack.com/'] },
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
    {
      '@type': 'FAQPage', '@id': SITE_URL + '/find-a-pro#faq',
      mainEntity: FAQ.map(f => ({ '@type': 'Question', name: f.q, acceptedAnswer: { '@type': 'Answer', text: f.a } })),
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
        <section className="wf-card">
          <h2>How to check a contractor</h2>
          <ul style={{ margin: 0, paddingLeft: 20, lineHeight: 1.75 }}>
            <li>Verify the license with the state board or agency that issues it.</li>
            <li>Ask for proof of insurance.</li>
            <li>Get the scope of work and the price in writing.</li>
            <li>Ask who pulls permits and schedules inspections.</li>
            <li>Get warranty terms in writing, including who services the equipment.</li>
          </ul>
        </section>
        <section className="wf-card">
          <h2>Frequently asked questions</h2>
          {FAQ.map(f => (
            <p key={f.q} style={{ margin: '0 0 12px', lineHeight: 1.65 }}><b>{f.q}</b><br />{f.a}</p>
          ))}
        </section>
      </main>
      <div dangerouslySetInnerHTML={{ __html: part('_footer') }} />
    </>
  );
}
