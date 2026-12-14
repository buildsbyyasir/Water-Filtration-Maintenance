import type { MetadataRoute } from 'next';
import { allPages, isIndexable, UPDATED } from '@/lib/pages';

export const dynamic = 'force-static';

export default function sitemap(): MetadataRoute.Sitemap {
  return allPages()
    .filter(isIndexable)
    .map((p) => ({ url: p.canonical, lastModified: UPDATED }));
}
