import type { MetadataRoute } from 'next';
import { allPages, isIndexable, SITE_URL, UPDATED } from '@/lib/pages';

export const dynamic = 'force-static';

export default function sitemap(): MetadataRoute.Sitemap {
  return allPages()
    .filter(isIndexable)
    .map((p) => ({
      url: p.canonical,
      lastModified: UPDATED,
      ...(p.images && p.images.length ? { images: p.images.map((i) => SITE_URL + i.src) } : {}),
    }));
}
