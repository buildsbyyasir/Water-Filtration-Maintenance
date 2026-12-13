import type { MetadataRoute } from "next";
import { SITE, HUBS, TOOLS, BRANDS } from "@/lib/data";

export default function sitemap(): MetadataRoute.Sitemap {
  const now = new Date();
  const urls: MetadataRoute.Sitemap = [
    { url: `${SITE.url}/`, lastModified: now, changeFrequency: "weekly", priority: 1 },
    { url: `${SITE.url}/tools`, lastModified: now, changeFrequency: "weekly", priority: 0.9 },
    { url: `${SITE.url}/states`, lastModified: now, priority: 0.7 },
    { url: `${SITE.url}/professionals`, lastModified: now, priority: 0.6 },
    { url: `${SITE.url}/zip-lookup`, lastModified: now, priority: 0.6 },
    { url: `${SITE.url}/research`, lastModified: now, priority: 0.6 },
  ];
  for (const t of TOOLS) urls.push({ url: `${SITE.url}/tools/${t.slug}`, lastModified: now, priority: 0.85 });
  for (const h of HUBS) {
    urls.push({ url: `${SITE.url}/${h.slug}`, lastModified: now, priority: 0.8 });
    for (const topic of h.topics) urls.push({ url: `${SITE.url}/${h.slug}/${topic.slug}`, lastModified: now, priority: 0.7 });
  }
  for (const b of BRANDS) urls.push({ url: `${SITE.url}/brands/${b.slug}`, lastModified: now, priority: 0.5 });
  for (const p of ["about","contact","editorial-policy","methodology","corrections-policy","privacy-policy","terms","affiliate-disclosure","safety-disclaimer","accessibility"])
    urls.push({ url: `${SITE.url}/${p}`, lastModified: now, priority: 0.4 });
  // State pages are intentionally excluded until verified local data passes the quality gate.
  return urls;
}
