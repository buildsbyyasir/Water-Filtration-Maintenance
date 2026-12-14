import type { Metadata } from 'next';
import SitePage, { metadataFor } from '@/components/SitePage';

export const dynamic = 'force-static';

export function generateMetadata(): Metadata {
  return metadataFor('/');
}

export default function Home() {
  return <SitePage url="/" />;
}
