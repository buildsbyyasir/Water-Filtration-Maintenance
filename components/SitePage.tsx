import type { Metadata } from 'next';
import Script from 'next/script';
import { notFound } from 'next/navigation';
import { SITE_NAME, fragment, jsonLd, ogImageFor, pageByUrl, robotsOf } from '@/lib/pages';
import { PAGE_COMPONENTS } from '@/components/dc/pages';

export function urlFromSlug(slug?: string[]): string {
  return '/' + (slug ?? []).join('/');
}

export function metadataFor(url: string): Metadata {
  const p = pageByUrl(url);
  if (!p) return {};
  const r = robotsOf(p);
  return {
    title: { absolute: p.title },
    description: p.description,
    alternates: { canonical: p.canonical },
    robots: { index: r.index, follow: r.follow },
    openGraph: {
      type: p.schema.startsWith('Article') ? 'article' : 'website', url: p.canonical, title: p.title, description: p.description, siteName: SITE_NAME, locale: 'en_US',
      images: [{ url: ogImageFor(p.url), width: 1200, height: 630, alt: p.title }],
    },
    twitter: { card: 'summary_large_image', title: p.title, description: p.description, images: [ogImageFor(p.url)] },
  };
}

export default async function SitePage({ url }: { url: string }) {
  const p = pageByUrl(url);
  if (!p) notFound();
  // Static pages: React Server Components generated from the design templates.
  // Interactive tool pages: the same markup as HTML, owned by their client bundle after load.
  const load = p.bundle ? null : PAGE_COMPONENTS[p.id];
  const Body = load ? (await load()).default : null;
  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd(p)).replace(/</g, '\\u003c') }} />
      {Body ? <div id="dc-root"><Body /></div> : <div id="dc-root" dangerouslySetInnerHTML={{ __html: fragment(p.id) }} />}
      {p.bundle ? <Script src={p.bundle} strategy="afterInteractive" /> : null}
    </>
  );
}
