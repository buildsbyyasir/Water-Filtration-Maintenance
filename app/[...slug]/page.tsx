import type { Metadata } from 'next';
import SitePage, { metadataFor, urlFromSlug } from '@/components/SitePage';
import { allPages } from '@/lib/pages';

export const dynamicParams = false;

type Props = { params: Promise<{ slug: string[] }> };

export function generateStaticParams(): { slug: string[] }[] {
  return allPages()
    .filter((p) => p.url !== '/' && p.url !== '/search' && p.url !== '/find-a-pro')
    .map((p) => ({ slug: p.slug }));
}

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { slug } = await params;
  return metadataFor(urlFromSlug(slug));
}

export default async function Page({ params }: Props) {
  const { slug } = await params;
  return <SitePage url={urlFromSlug(slug)} />;
}
