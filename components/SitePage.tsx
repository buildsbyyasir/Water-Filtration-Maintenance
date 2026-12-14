import type { Metadata } from 'next';
import Script from 'next/script';
import { notFound } from 'next/navigation';
import { SITE_NAME, fragment, jsonLd, pageByUrl, robotsOf } from '@/lib/pages';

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
    openGraph: { type: p.schema.startsWith('Article') ? 'article' : 'website', url: p.canonical, title: p.title, description: p.description, siteName: SITE_NAME, locale: 'en_US' },
    twitter: { card: 'summary', title: p.title, description: p.description },
  };
}

export default function SitePage({ url }: { url: string }) {
  const p = pageByUrl(url);
  if (!p) notFound();
  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd(p)).replace(/</g, '\\u003c') }} />
      <div id="dc-root" dangerouslySetInnerHTML={{ __html: fragment(p.id) }} />
      {p.bundle ? <Script src={p.bundle} strategy="afterInteractive" /> : null}
    </>
  );
}
