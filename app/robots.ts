import type { MetadataRoute } from 'next';
import { SITE_URL } from '@/lib/pages';

export const dynamic = 'force-static';

// Public guides/tools are crawlable by search engines and AI search crawlers.
// Private user records and API endpoints are not. /search stays crawlable so
// crawlers can see its noindex directive.
const DISALLOW = ['/api/', '/my-records'];
const AI_CRAWLERS = ['GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'PerplexityBot', 'ClaudeBot', 'Google-Extended', 'CCBot'];

export default function robots(): MetadataRoute.Robots {
  return {
    rules: [
      { userAgent: '*', allow: '/', disallow: DISALLOW },
      ...AI_CRAWLERS.map((userAgent) => ({ userAgent, allow: '/', disallow: DISALLOW })),
    ],
    sitemap: SITE_URL + '/sitemap.xml',
    host: SITE_URL,
  };
}
