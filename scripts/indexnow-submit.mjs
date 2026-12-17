// Submit canonical, indexable URLs to IndexNow (Bing/Yandex/etc.).
// Usage: node scripts/indexnow-submit.mjs [url ...]
// With no arguments, submits every indexable URL from content/manifest.json.
// IndexNow submission is a discovery signal only; it does not guarantee indexing.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const HOST = 'waterfiltrationmaintenance.com';
const KEY = '23c651ca6ddf4c74905cba873ffe6271';

let urls = process.argv.slice(2);
if (!urls.length) {
  const manifest = JSON.parse(fs.readFileSync(path.join(root, 'content', 'manifest.json'), 'utf8'));
  urls = manifest.filter((p) => !/noindex/i.test(p.robots)).map((p) => p.canonical);
}
urls = [...new Set(urls)].filter((u) => u.startsWith(`https://${HOST}`));

for (let i = 0; i < urls.length; i += 10000) {
  const batch = urls.slice(i, i + 10000);
  const res = await fetch('https://api.indexnow.org/indexnow', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json; charset=utf-8' },
    body: JSON.stringify({ host: HOST, key: KEY, keyLocation: `https://${HOST}/${KEY}.txt`, urlList: batch }),
  });
  console.log(`IndexNow: submitted ${batch.length} URLs, HTTP ${res.status}`);
  if (![200, 202].includes(res.status)) console.log(await res.text());
}
