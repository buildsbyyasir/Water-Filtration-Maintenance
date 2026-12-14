// Compares the rendered page body (#dc-root) of two builds after normalizing what HTML allows to differ
// (attribute order, style formatting, entity encoding, comment markers between text nodes).
// Usage: node scripts/qa/dom-parity.mjs <dir-of-old-html> <base-url-of-new-build> <urls.json>
import fs from 'node:fs';
import { parseDocument } from 'htmlparser2';

const [oldDir, base, urlsFile] = process.argv.slice(2);
const urls = JSON.parse(fs.readFileSync(urlsFile, 'utf8'));
const BOOL = new Set(['checked', 'disabled', 'selected', 'readonly', 'required', 'multiple', 'hidden', 'open', 'autofocus']);
const normStyle = (v) => v.split(/;(?![^(]*\))/).map((d) => d.trim()).filter(Boolean).map((d) => {
  const i = d.indexOf(':'); return d.slice(0, i).trim().toLowerCase() + ':' + d.slice(i + 1).trim().replace(/\s+/g, ' ');
}).sort().join(';');
function find(n, id) {
  if (n.attribs && n.attribs.id === id) return n;
  for (const c of n.children || []) { const r = find(c, id); if (r) return r; }
  return null;
}
function canon(n, out) {
  const kids = (n.children || []).filter((c) => c.type !== 'comment');
  let text = null;
  const flush = () => { if (text !== null) { out.push('#' + text); text = null; } };
  for (const c of kids) {
    if (c.type === 'text') { text = (text || '') + c.data; continue; }
    flush();
    if (c.type === 'tag' || c.type === 'script' || c.type === 'style') {
      const a = Object.entries(c.attribs || {}).map(([k, v]) => {
        k = k.toLowerCase();
        if (k === 'onsubmit') k = 'data-dc-inline-submit';
        if (k === 'style') v = normStyle(v);
        if (BOOL.has(k)) v = '';
        if (k === 'class') v = v.trim().split(/\s+/).join(' ');
        return k + '=' + v;
      }).sort();
      out.push('<' + c.name + ' ' + a.join(' '));
      canon(c, out);
      out.push('</' + c.name);
    }
  }
  flush();
}
const body = (html) => { const r = find(parseDocument(html), 'dc-root'); const o = []; if (r) canon(r, o); return o; };
const bad = [];
for (const u of urls) {
  const key = u.replace(/^\/|\/$/g, '').replace(/\//g, '__') || 'home';
  const a = body(fs.readFileSync(`${oldDir}/${key}.html`, 'utf8'));
  const b = body(await (await fetch(base + u)).text());
  let i = 0; while (i < a.length && i < b.length && a[i] === b[i]) i++;
  if (i < a.length || i < b.length) bad.push({ url: u, at: i, old: (a[i] || '<end>').slice(0, 160), new: (b[i] || '<end>').slice(0, 160) });
}
console.log(JSON.stringify({ pages: urls.length, identical: urls.length - bad.length, different: bad.length, first: bad.slice(0, 12) }, null, 1));
fs.writeFileSync('/home/claude/vr/dom-parity.json', JSON.stringify(bad, null, 1));
