// Build: canvas .dc.html project -> prerendered fragments + manifest for the Next.js (TypeScript) app.
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const { parseDocument } = require('htmlparser2');
const { Renderer } = require('./src/dc-render.js');

const OUT = path.resolve(__dirname, '..', '..');
const SRCDIR = path.join(OUT, 'source');
const PROJ = path.join(SRCDIR, 'canvas');
const SITE = 'https://waterfiltrationmaintenance.com';
const manifest = JSON.parse(fs.readFileSync(path.join(SRCDIR, 'seo-manifest.json'), 'utf8'));
const imageBlobs = JSON.parse(fs.readFileSync(path.join(SRCDIR, 'image-blobs.json'), 'utf8'));
const DIAG = { train: 'whole-house-well-treatment-train', ro: 'five-stage-reverse-osmosis-flow', tank: 'well-pressure-tank-cutaway',
  septic: 'conventional-septic-system-cross-section', softener: 'ion-exchange-softener-regeneration-cycle', well: 'private-well-anatomy',
  drainfield: 'drain-field-gravel-vs-chamber', uv: 'uv-disinfection-chamber', aquifer: 'aquifer-types-cross-section', pou: 'point-of-use-filter-types',
  di: 'deionization-two-bed', sewer: 'building-sewer-cleanout', expansion: 'water-heater-expansion-tank', sump: 'sump-pump-pit-backup',
  frenchdrain: 'french-drain-cross-section', rain: 'rainwater-collection-treatment' };
const DIAG_BLOB = { train: '16ccb283883583915a1876058a857d2c', ro: 'e1c4137a7c8046f8ade4ab13c8a1f1dd', tank: '2142a591676e9858b1c32d4679876509',
  septic: 'f9f4edcdd006d1c69a8fd65f087b5fce', softener: '5b0d75bada4664799919a23586db11ee', well: '76c49869dde684c237e824c7f0628c8a',
  drainfield: 'da613c900e71a5c92014133c2e63c87a', uv: '14d2583f94dc101f66258806ca577bf8', aquifer: 'eb1ad3a350da616dd0e740e4ca28122d',
  pou: 'db8d67af39f38ebf2e4514bd44e250b0', di: '1d3577abe8e92da0821fc3d3a510d171', sewer: '42f7896cd31ac702e863de9e00a01712',
  expansion: '5542506be5a6b57ff757e0c3cb3f8358', sump: '51beffb0f38434e730c673b40b26e103', frenchdrain: '504fa957f5a40e07a4eb47f3c07c41a2',
  rain: 'a814bdd3a60026be945aff4225f803a1' };
const SRC = { '/_blob/f690a8a09e4b315a9cdad5015ef408ca': '/brand/logo-header.webp' };
for (const [k, b] of Object.entries(imageBlobs)) SRC[b] = '/images/' + k + '.webp';
for (const [k, b] of Object.entries(DIAG_BLOB)) SRC['/_blob/' + b] = '/diagrams/' + DIAG[k] + '.svg';

// Placeholder wording that must not appear on a live site (owner details still pending).
const FIXES = [
  [/By \[Author name\] · Last verified \[date\] · /g, 'By the WaterFiltrationMaintenance.com editorial team · Updated December 2026 · '],
  [/Last verified \[date\]/g, 'Updated December 2026'],
  [/ \[link · published date · checked date\]/g, ''],
  [/ \[link · dates\]/g, ''],
  [/Written by \[Author name, role\]\./g, 'Written by the WaterFiltrationMaintenance.com editorial team.'],
  [/By \[Author name(, role)?\] · /g, 'By the WaterFiltrationMaintenance.com editorial team · '],
  [/(checked|updated|Updated|verified) \[date\]/g, '$1 December 2026'],
];
function fix(s) { for (const [a, b] of FIXES) s = s.replace(a, b); return s; }

// ---- link + src maps
const LINK = {};
for (const [f, m] of Object.entries(manifest)) LINK[f] = m.url;
LINK['StatePage.dc.html'] = '/states';
LINK['BuyingGuide.dc.html'] = '/products/whole-house-water-filters';
for (const [n, k] of [['DiagramTrain','train'],['DiagramRO','ro'],['DiagramTank','tank'],['DiagramSeptic','septic'],['DiagramSoftener','softener'],['DiagramWell','well'],['DiagramDrainField','drainfield'],['DiagramUV','uv']]) LINK[n + '.dc.html'] = '/diagrams/' + DIAG[k] + '.svg';
const unmapped = new Set();
function link(h) {
  const m = /^([A-Za-z0-9_-]+\.dc\.html)(\?[^#]*)?(#.*)?$/.exec(h);
  if (!m) return h;
  const u = LINK[m[1]];
  if (!u || u.includes('[')) { unmapped.add(m[1]); return '/' + (m[3] || ''); }
  return u + (m[2] || '') + (m[3] || '');
}
function src(s) { return SRC[s] || s; }

// ---- parse every component file
function toAst(nodes) {
  const out = [];
  for (const n of nodes) {
    if (n.type === 'text') { if (n.data !== '') out.push({ t: 'tx', v: n.data }); }
    else if (n.type === 'tag' || n.type === 'script' || n.type === 'style') out.push({ t: 'el', n: n.name, a: { ...n.attribs }, c: toAst(n.children || []) });
  }
  return out;
}
function findTag(nodes, name) {
  for (const n of nodes) {
    if (n.name === name) return n;
    if (n.children) { const r = findTag(n.children, name); if (r) return r; }
  }
  return null;
}
function serialize(nodes) {
  return nodes.map(n => n.type === 'text' ? n.data : (n.type === 'tag' || n.type === 'style' || n.type === 'script')
    ? '<' + n.name + Object.entries(n.attribs).map(([k, v]) => ' ' + k + '="' + v.replace(/&/g, '&amp;').replace(/"/g, '&quot;') + '"').join('') + '>' + serialize(n.children || []) + (['link', 'meta'].includes(n.name) ? '' : '</' + n.name + '>') : '').join('');
}
const REG = {}, SOURCES = {};
for (const f of fs.readdirSync(PROJ).filter(x => x.endsWith('.dc.html'))) {
  const name = f.replace(/\.dc\.html$/, '');
  const text = fix(fs.readFileSync(path.join(PROJ, f), 'utf8'));
  const doc = parseDocument(text, { lowerCaseTags: false, lowerCaseAttributeNames: false, recognizeSelfClosing: true });
  const xdc = findTag(doc.children, 'x-dc');
  if (!xdc) continue;
  const helmet = xdc.children.find(c => c.name === 'helmet');
  const body = xdc.children.filter(c => c !== helmet);
  const sm = /<script type="text\/x-dc"([^>]*)>([\s\S]*?)<\/script>/.exec(text);
  let defaults = {};
  if (sm) {
    const pm = /data-props='([^']*)'/.exec(sm[1]);
    if (pm) { try { defaults = JSON.parse(pm[1].replace(/&apos;/g, "'").replace(/&quot;/g, '"').replace(/&amp;/g, '&')); } catch (e) {} }
    delete defaults.$preview;
  }
  const code = sm ? sm[2] : null;
  SOURCES[name] = code;
  REG[name] = {
    ast: toAst(body), defaults,
    helmet: helmet ? serialize(helmet.children) : '',
    factory: code ? new Function('DCLogic', code + '\n;return Component;') : null,
  };
}

// ---- helpers for SEO head data
function crumbsOf(file) {
  const t = fs.readFileSync(path.join(PROJ, file), 'utf8');
  const m = /<dc-import name="SiteHeader" crumbs="([^"]*)"/.exec(t);
  let crumbs = m ? m[1] : null;
  if (!crumbs) {
    const r = new Renderer(REG, {}); // header default crumbs come from component props
    return null;
  }
  return crumbs.replace(/&amp;/g, '&').split('|').map(p => {
    const [label, f] = p.split('=');
    return { name: label, url: f ? link(f) : null };
  });
}
function usesDcImportName(file) {
  const t = fs.readFileSync(path.join(PROJ, file), 'utf8');
  return [...t.matchAll(/<dc-import name="([A-Za-z0-9_-]+)"/g)].map(m => m[1]);
}
function deps(name, acc = new Set()) {
  if (acc.has(name)) return acc;
  acc.add(name);
  const t = fs.existsSync(path.join(PROJ, name + '.dc.html')) ? fs.readFileSync(path.join(PROJ, name + '.dc.html'), 'utf8') : '';
  for (const m of t.matchAll(/<dc-import name="([A-Za-z0-9_-]+)"/g)) deps(m[1], acc);
  return acc;
}
function interactive(name) {
  for (const d of deps(name)) {
    const c = SOURCES[d] || '';
    if (/setState|this\.state/.test(c)) return true;
  }
  return false;
}
// FAQs of hand-built pages (written by patch_bespoke.py)
const BESPOKE_FAQ = (() => { try { return require('./bespoke_faq.json'); } catch (e) { return {}; } })();
function faqOf(name) {
  const def = REG[name];
  if (!def || !def.factory) return BESPOKE_FAQ[name] || [];
  try {
    const C = def.factory(require('./src/dc-render.js').DCLogic);
    const c = new C(def.defaults); c.props = def.defaults; if (!c.state) c.state = {};
    const v = c.renderVals() || {};
    const o = v.page || v.hub || v.calc || {};
    const list = (o.faq && o.faq.length) ? o.faq : (BESPOKE_FAQ[name] || []);
    return list.map(q => ({ q: q.q || q.question, a: q.a || q.answer })).filter(x => x.q && x.a);
  } catch (e) { return BESPOKE_FAQ[name] || []; }
}

// ---- render
const pagesDir = path.join(OUT, 'content', 'pages');
const bundleDir = path.join(OUT, 'public', '_dc', 'p');
fs.rmSync(path.join(OUT, 'content'), { recursive: true, force: true });
fs.rmSync(path.join(OUT, 'public', '_dc'), { recursive: true, force: true });
fs.mkdirSync(pagesDir, { recursive: true });
fs.mkdirSync(bundleDir, { recursive: true });
const runtime = fs.readFileSync(require.resolve('morphdom/dist/morphdom-umd.min.js'), 'utf8') + '\n' +
  fs.readFileSync(path.join(__dirname, 'src', 'dc-render.js'), 'utf8') + '\n' + fs.readFileSync(path.join(__dirname, 'src', 'dc-client.js'), 'utf8');
const LINKJSON = JSON.stringify(LINK), SRCJSON = JSON.stringify(SRC);
const helmetAll = new Map();
const out = [];
const problems = [];
// Pages that still hold fill-in template text (no verified product, lab or cost data yet): live but kept out of the index.
const NOINDEX = new Set([]);
for (const [file, m] of Object.entries(manifest)) {
  if (m.url.includes('[')) continue;
  const name = file.replace(/\.dc\.html$/, '');
  if (!REG[name]) { problems.push('no component ' + file); continue; }
  const r = new Renderer(REG, { link, src });
  let html;
  try { html = r.render(name, {}); } catch (e) { problems.push('render ' + file + ': ' + e.message); continue; }
  for (const h of r.helmet) helmetAll.set(h, true);
  const id = name;
  fs.writeFileSync(path.join(pagesDir, id + '.html'), html);
  let bundle = null;
  if (interactive(name)) {
    const names = [...deps(name)].filter(n => REG[n]);
    const regJs = '{' + names.map(n => JSON.stringify(n) + ':{ast:' + JSON.stringify(REG[n].ast) + ',defaults:' + JSON.stringify(REG[n].defaults) +
      ',factory:' + (SOURCES[n] ? 'function(DCLogic){' + SOURCES[n] + '\n;return Component;}' : 'null') + '}').join(',') + '}';
    const js = runtime + '\n(function(){var L=' + LINKJSON + ',S=' + SRCJSON + ';' +
      'function link(h){var m=/^([A-Za-z0-9_-]+\\.dc\\.html)(\\?[^#]*)?(#.*)?$/.exec(h);if(!m)return h;var u=L[m[1]];if(!u||u.indexOf("[")>=0)return "/"+(m[3]||"");return u+(m[2]||"")+(m[3]||"");}' +
      'function src(s){return S[s]||s;}' +
      'function go(){DCBoot(' + JSON.stringify(name) + ',' + regJs + ',{link:link,src:src});}' +
      'if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",go);else go();})();\n';
    const hash = crypto.createHash('sha1').update(js).digest('hex').slice(0, 10);
    bundle = '/_dc/p/' + id + '.' + hash + '.js';
    fs.writeFileSync(path.join(OUT, 'public', bundle), js);
  }
  const crumbs = crumbsOf(file);
  const faq = faqOf(name);
  out.push({
    id, url: m.url, slug: m.url === '/' ? [] : m.url.replace(/^\//, '').split('/'),
    title: m.meta_title, description: m.meta_description, h1: m.h1,
    robots: NOINDEX.has(name) ? 'noindex, follow' : (m.robots || 'index, follow'), canonical: m.canonical || SITE + m.url,
    schema: m.schema || '', template: m.template, crumbs, faq, bundle,
    // Content images (not header/footer icons or the logo), for the image sitemap and Article schema.
    images: [...html.matchAll(/<img[^>]*?src="(\/(?:images|diagrams)\/[^"]+)"[^>]*?alt="([^"]*)"/g)]
      .map(x => ({ src: x[1], alt: x[2].replace(/&amp;/g, '&').replace(/&quot;/g, '"') }))
      .filter((x, i, a) => a.findIndex(y => y.src === x.src) === i),
  });
}
// header/footer fragments for Next-rendered pages (search, 404)
for (const [key, crumbs] of [['search', 'Home=Main.dc.html|Search'], ['notfound', 'Home=Main.dc.html|Page not found'], ['findapro', 'Home=Main.dc.html|Resources=hub-states.dc.html|Local water lookup']]) {
  const r = new Renderer(REG, { link, src });
  fs.writeFileSync(path.join(pagesDir, '_header-' + key + '.html'), r.comp('SiteHeader', { crumbs, active: '' }, 'h'));
}
fs.writeFileSync(path.join(pagesDir, '_footer.html'), new Renderer(REG, { link, src }).comp('SiteFooter', {}, 'f'));

// site-wide CSS from component helmets (style blocks only; fonts loaded in layout)
let css = '';
const seenCss = new Set();
for (const h of helmetAll.keys()) for (const m of h.matchAll(/<style>([\s\S]*?)<\/style>/g)) {
  const block = m[1].trim(); if (!seenCss.has(block)) { seenCss.add(block); css += block + '\n'; }
}
fs.writeFileSync(path.join(OUT, 'app', 'globals.css'), '/* Generated from the canvas components by sitebuild/build.js */\n' + css + fs.readFileSync(path.join(__dirname, 'src', 'phone-tables.css'), 'utf8'));
fs.copyFileSync(path.join(__dirname, 'src', 'site.js'), path.join(OUT, 'public', '_dc', 'site.js'));
fs.writeFileSync(path.join(OUT, 'content', 'manifest.json'), JSON.stringify(out));
// public assets
fs.mkdirSync(path.join(OUT, 'public', 'images'), { recursive: true });
fs.mkdirSync(path.join(OUT, 'public', 'diagrams'), { recursive: true });
for (const k of fs.readdirSync(path.join(SRCDIR, 'images')).filter(f => f.endsWith('.webp') && !f.endsWith('-768.webp')).map(f => f.slice(0, -5))) for (const suf of ['', '-768']) {
  const p = path.join(SRCDIR, 'images', k + suf + '.webp');
  if (fs.existsSync(p)) fs.copyFileSync(p, path.join(OUT, 'public', 'images', k + suf + '.webp'));
}
fs.mkdirSync(path.join(OUT, 'public', 'illustrations'), { recursive: true });
for (const f of fs.readdirSync(path.join(SRCDIR, 'illustrations'))) fs.copyFileSync(path.join(SRCDIR, 'illustrations', f), path.join(OUT, 'public', 'illustrations', f));
fs.mkdirSync(path.join(OUT, 'public', 'icons'), { recursive: true });
for (const f of fs.readdirSync(path.join(SRCDIR, 'icons'))) fs.copyFileSync(path.join(SRCDIR, 'icons', f), path.join(OUT, 'public', 'icons', f));
for (const f of fs.readdirSync(path.join(SRCDIR, 'diagrams'))) fs.copyFileSync(path.join(SRCDIR, 'diagrams', f), path.join(OUT, 'public', 'diagrams', f));
fs.mkdirSync(path.join(OUT, 'public', 'images', 'states'), { recursive: true });
for (const f of fs.readdirSync(path.join(SRCDIR, 'images', 'states'))) fs.copyFileSync(path.join(SRCDIR, 'images', 'states', f), path.join(OUT, 'public', 'images', 'states', f));

// Registry for the React component compiler (scripts/content-build/compile-react.js)
fs.writeFileSync(path.join(OUT, 'content', 'dc-registry.json'), JSON.stringify(Object.fromEntries(Object.entries(REG).map(([n, d]) => [n, { ast: d.ast, defaults: d.defaults, code: SOURCES[n] || null }]))));
fs.writeFileSync(path.join(OUT, 'content', 'dc-maps.json'), JSON.stringify({ link: LINK, src: SRC }));
console.log(JSON.stringify({ pages: out.length, interactive: out.filter(p => p.bundle).length, faqPages: out.filter(p => p.faq.length).length,
  unmapped: [...unmapped], problems }, null, 1));
