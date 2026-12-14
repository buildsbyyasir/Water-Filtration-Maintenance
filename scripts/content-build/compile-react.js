/* Compiles every design template (source/canvas/*.dc.html, via content/dc-registry.json) into a
   React Server Component in components/dc/. Run after `npm run content`:  node scripts/content-build/compile-react.js
   The generated code reproduces the template exactly; edit the design source, not the generated files. */
const fs = require('fs');
const path = require('path');

const ROOT = path.resolve(__dirname, '..', '..');
const REG = JSON.parse(fs.readFileSync(path.join(ROOT, 'content', 'dc-registry.json'), 'utf8'));
const OUT = path.join(ROOT, 'components', 'dc');
fs.rmSync(OUT, { recursive: true, force: true });
fs.mkdirSync(path.join(OUT, 'logic'), { recursive: true });

const KEEP = new Set(['true', 'false', 'null', 'undefined', 'typeof', 'instanceof', 'new', 'in', 'of', 'this', 'void', 'delete',
  'NaN', 'Infinity', 'Math', 'JSON', 'String', 'Number', 'Boolean', 'Array', 'Object', 'Date', 'parseInt', 'parseFloat',
  'isNaN', 'isFinite', 'encodeURIComponent', 'decodeURIComponent', 'window', 'document', 'console', 'RegExp']);

/** Rewrite free identifiers of a template expression to scope lookups: `p.h1 ? a : b` -> `s.p.h1 ? s.a : s.b`. */
function expr(src) {
  let out = '', i = 0;
  const prevSig = () => { const m = /(\S)\s*$/.exec(out); return m ? m[1] : ''; };
  while (i < src.length) {
    const ch = src[i];
    if (ch === '"' || ch === "'" || ch === '`') {
      let j = i + 1;
      while (j < src.length && src[j] !== ch) { if (src[j] === '\\') j++; j++; }
      out += src.slice(i, j + 1); i = j + 1; continue;
    }
    if (/[A-Za-z_$]/.test(ch)) {
      let j = i;
      while (j < src.length && /[\w$]/.test(src[j])) j++;
      const id = src.slice(i, j);
      const p = prevSig();
      const next = (/^\s*(\S)/.exec(src.slice(j)) || [])[1];
      const isMember = p === '.' && !/\.\.\.$/.test(out.trimEnd());
      const isKey = (p === '{' || p === ',') && next === ':';
      out += (isMember || isKey || KEEP.has(id)) ? id : 's.' + id;
      i = j; continue;
    }
    out += ch; i++;
  }
  return '((s: S) => (' + out + '))';
}

const ONE = /^\s*\{\{\s*([\s\S]+?)\s*\}\}\s*$/;
const ANY = /\{\{\s*([\s\S]+?)\s*\}\}/g;
function value(raw, isText) {
  const m = isText ? null : ONE.exec(raw);
  // The original renderer evaluates a broken whole-attribute binding (one containing '}}') to undefined.
  if (m) return m[1].includes('}}') ? `{ k: 'e', f: (() => undefined) }` : `{ k: 'e', f: ${expr(m[1])} }`;
  if (raw.indexOf('{{') < 0) return `{ k: 's', v: ${JSON.stringify(raw)} }`;
  const parts = [];
  let last = 0;
  raw.replace(ANY, (all, e, off) => { if (off > last) parts.push(JSON.stringify(raw.slice(last, off))); parts.push(expr(e)); last = off + all.length; return all; });
  if (last < raw.length) parts.push(JSON.stringify(raw.slice(last)));
  return `{ k: 'i', p: [${parts.join(', ')}] }`;
}
const ident = (n) => 'C_' + n.replace(/[^A-Za-z0-9_]/g, '_');

function compile(name, def) {
  const imports = new Set();
  const hoist = [];
  let n = 0;
  function attrList(a) {
    const entries = Object.entries(a || {}).filter(([k]) => !k.startsWith('hint-'));
    if (!entries.length) return 'NOA';
    const id = 'A' + (n++);
    hoist.push(`const ${id}: Attr[] = [${entries.map(([k, v]) => `[${JSON.stringify(k)}, ${value(v)}]`).join(', ')}];`);
    return id;
  }
  function nodes(list, sv, cv) {
    return '[' + list.map((x) => node(x, sv, cv)).filter(Boolean).join(', ') + ']';
  }
  function node(x, sv, cv) {
    if (x.t === 'tx') return `txt(${value(x.v, true)}, ${sv})`;
    const a = x.a || {};
    if (x.n === 'sc-for') {
      const m = ONE.exec(a.list || '');
      if (!m) return '';
      return `each(${sv}, ${expr(m[1])}, ${JSON.stringify(a.as || 'item')}, (s${n}) => ${nodes(x.c || [], 's' + (n++), cv)})`;
    }
    if (x.n === 'sc-if') {
      const m = ONE.exec(a.value || '');
      const test = m ? `g(${expr(m[1])}, ${sv})` : JSON.stringify(a.value || '');
      return `(${test} ? ${nodes(x.c || [], sv, cv)} : null)`;
    }
    if (x.n === 'dc-import') {
      if (!REG[a.name]) return JSON.stringify('');
      imports.add(a.name);
      const props = Object.fromEntries(Object.entries(a).filter(([k]) => k !== 'name' && !k.startsWith('hint-')));
      return `${ident(a.name)}(importProps(${attrList(props)}, ${sv}), ${cv})`;
    }
    const al = attrList(a);
    if (x.n === 'style' || x.n === 'script') {
      const raw = (x.c || []).map((c) => (c.t === 'tx' ? c.v : '')).join('');
      return `el(${JSON.stringify(x.n)}, ${al}, ${sv}, ${cv}, () => [], ${JSON.stringify(raw)})`;
    }
    return `el(${JSON.stringify(x.n)}, ${al}, ${sv}, ${cv}, (c${n}) => ${nodes(x.c || [], sv, 'c' + (n++))})`;
  }
  const body = nodes(def.ast, 's', 'ctx');
  if (def.code) {
    fs.writeFileSync(path.join(OUT, 'logic', name + '.js'),
      `// @generated from source/canvas/${name}.dc.html — the template's logic class, unchanged.\n` +
      `import { DCLogic } from '@/lib/dc-runtime';\n${def.code}\nexport default Component;\n`);
  }
  const head = [
    `// @generated by scripts/content-build/compile-react.js from source/canvas/${name}.dc.html — edit the design source, not this file.`,
    `/* eslint-disable */`,
    `import type { ReactNode } from 'react';`,
    `import { el, each, txt, g, root, scopeOf, importProps, newCtx, type Attr, type Ctx, type Scope } from '@/lib/dc-runtime';`,
    `type S = any;`,
    def.code ? `import Logic from './logic/${name}.js';` : '',
    ...[...imports].map((i) => `import { render as ${ident(i)} } from './${i}';`),
    `const NOA: Attr[] = [];`,
    `const DEFAULTS: Scope = ${JSON.stringify(def.defaults || {})};`,
    ...hoist,
    `/** Renders ${name} with the given props, continuing the page's render context. */`,
    `export function render(props: Scope, ctx: Ctx): ReactNode {`,
    `  const s = scopeOf(DEFAULTS, props, ${def.code ? 'Logic' : 'null'});`,
    `  return root(${body});`,
    `}`,
    `export default function ${ident(name)}Page(props: Scope = {}): ReactNode {`,
    `  return render(props, newCtx());`,
    `}`,
    '',
  ].filter((l) => l !== '');
  fs.writeFileSync(path.join(OUT, name + '.tsx'), head.join('\n') + '\n');
}

for (const [name, def] of Object.entries(REG)) compile(name, def);

// Page registry: static pages render through these components; the 37 interactive tool pages keep
// their server HTML + client bundle (their markup is the same, but the browser bundle owns it).
const manifest = JSON.parse(fs.readFileSync(path.join(ROOT, 'content', 'manifest.json'), 'utf8'));
const staticPages = manifest.filter((p) => !p.bundle && REG[p.id]);
fs.writeFileSync(path.join(OUT, 'pages.ts'), [
  '// @generated by scripts/content-build/compile-react.js',
  "import type { ReactNode } from 'react';",
  'type PageModule = { default: (props?: Record<string, unknown>) => ReactNode };',
  '/** Page id (content/manifest.json) -> its React Server Component. */',
  'export const PAGE_COMPONENTS: Record<string, () => Promise<PageModule>> = {',
  ...staticPages.map((p) => `  ${JSON.stringify(p.id)}: () => import('./${p.id}'),`),
  '};',
  '',
].join('\n'));
console.log('page components', staticPages.length);
console.log('compiled', Object.keys(REG).length, 'components into components/dc');
