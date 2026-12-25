/**
 * Runtime for the React components generated from the design templates (components/dc/*).
 * It reproduces the template semantics of the original renderer (scripts/content-build/src/dc-render.js):
 * {{ }} bindings, sc-for, sc-if, dc-import, boolean attributes, select/textarea values, link and image
 * mapping and event-handler markers, so the React output has the same DOM as the original HTML.
 */
import { createElement, Fragment, type CSSProperties, type ReactNode } from 'react';
import maps from '@/content/dc-maps.json';

export type Scope = Record<string, unknown>;
// eslint-disable-next-line @typescript-eslint/no-explicit-any -- template expressions read arbitrary data
export type Expr = (s: any) => unknown;
/** A text or attribute value: a static string, a single expression, or parts to join. */
export type Val = { k: 's'; v: string } | { k: 'e'; f: Expr } | { k: 'i'; p: (string | Expr)[] };
export type Attr = [name: string, val: Val];
export type Ctx = { handlers: number; sel: string | null; raw: boolean };
export type RenderFn = (props: Scope, ctx: Ctx) => ReactNode;
type Logic = { props: Scope; state: Scope; init?: () => void; renderVals?: () => Scope | undefined };
type LogicClass = new (props: Scope) => Logic;

const LINK = (maps as { link: Record<string, string> }).link;
const SRC = (maps as { src: Record<string, string> }).src;
const BOOL = new Set(['checked', 'disabled', 'selected', 'readonly', 'required', 'multiple', 'hidden', 'open', 'autofocus']);
const RENAME: Record<string, string> = {
  class: 'className', for: 'htmlFor', tabindex: 'tabIndex', readonly: 'readOnly', maxlength: 'maxLength', minlength: 'minLength',
  colspan: 'colSpan', rowspan: 'rowSpan', autocomplete: 'autoComplete', autofocus: 'autoFocus', crossorigin: 'crossOrigin',
  srcset: 'srcSet', novalidate: 'noValidate', enctype: 'encType', inputmode: 'inputMode', spellcheck: 'spellCheck',
  'accept-charset': 'acceptCharset', datetime: 'dateTime', referrerpolicy: 'referrerPolicy', allowfullscreen: 'allowFullScreen',
  frameborder: 'frameBorder', 'xlink:href': 'xlinkHref', 'xmlns:xlink': 'xmlnsXlink', 'xml:space': 'xmlSpace',
  viewbox: 'viewBox', preserveaspectratio: 'preserveAspectRatio', 'http-equiv': 'httpEquiv',
};

/** The original renderer swallowed errors in expressions and rendered nothing; so does this. */
export function g(f: Expr, s: Scope): unknown {
  try { return f(s); } catch { return undefined; }
}
const str = (v: unknown) => (v == null || v === false ? '' : String(v));
function val(v: Val, s: Scope): unknown {
  if (v.k === 's') return v.v;
  if (v.k === 'e') return g(v.f, s);
  return v.p.map((x) => (typeof x === 'string' ? x : str(g(x, s)))).join('');
}
/** Text node: same output as the original renderer (null/false render nothing). */
export function txt(v: Val, s: Scope): string {
  return v.k === 's' ? v.v : str(val(v, s));
}

export function link(h: string): string {
  const m = /^([A-Za-z0-9_-]+\.dc\.html)(\?[^#]*)?(#.*)?$/.exec(h);
  if (!m) return h;
  const u = LINK[m[1]];
  if (!u || u.includes('[')) return '/' + (m[3] || '');
  return u + (m[2] || '') + (m[3] || '');
}
const src = (s: string) => SRC[s] || s;

function camel(n: string) {
  return n.replace(/-([a-z])/g, (_, c: string) => c.toUpperCase());
}
/** Inline style string to a React style object (custom properties kept as-is). */
export function css(text: string): CSSProperties {
  const o: Record<string, string> = {};
  for (const decl of text.split(/;(?![^(]*\))/)) {
    const i = decl.indexOf(':');
    if (i < 0) continue;
    const k = decl.slice(0, i).trim();
    const v = decl.slice(i + 1).trim();
    if (!k || !v) continue;
    o[k.startsWith('--') ? k : camel(k)] = v;
  }
  return o as CSSProperties;
}
function propName(n: string): string {
  const lk = n.toLowerCase();
  if (RENAME[lk]) return RENAME[lk];
  if (lk.startsWith('aria-') || lk.startsWith('data-')) return lk;
  if (n.includes('-') && !n.startsWith('--')) return camel(n);
  return n;
}

/** Attributes, with the original renderer's rules. Mutates ctx for select values and handler numbering. */
export function attrs(tag: string, list: Attr[], s: Scope, ctx: Ctx): { props: Record<string, unknown>; ctx: Ctx } {
  const props: Record<string, unknown> = {};
  let c = ctx;
  for (const [name, raw] of list) {
    const lk = name.toLowerCase();
    let v: unknown;
    if (raw.k === 'e') {
      v = g(raw.f, s);
      if (lk.startsWith('on') && lk.length > 2) {
        if (typeof v === 'function') props['data-dc-' + lk.slice(2)] = String(c.handlers++);
        continue;
      }
      if (v === false || v == null) {
        if (lk.startsWith('aria-') && v === false) props[lk] = 'false';
        continue;
      }
      if (v === true) {
        if (BOOL.has(lk)) props[boolProp(tag, lk)] = true;
        else props[propName(name)] = 'true';
        continue;
      }
    } else {
      v = val(raw, s);
      // Inline string handlers cannot be React props; site.js reads this marker instead.
      if (lk.startsWith('on') && lk.length > 2) { props['data-dc-inline-' + lk.slice(2)] = String(v); continue; }
    }
    if (lk === 'value' && tag === 'select') { c = { ...c, sel: String(v) }; props.defaultValue = String(v); continue; }
    if (lk === 'value' && tag === 'textarea') { props.defaultValue = String(v); continue; }
    let sv = String(v);
    if ((lk === 'href' || (lk === 'value' && /\.dc\.html/.test(sv)))) sv = link(sv);
    if (lk === 'src' || lk === 'srcset' || (lk === 'href' && sv.startsWith('/_blob/'))) sv = src(sv);
    if (BOOL.has(lk) && (sv === '' || sv === 'true')) { props[boolProp(tag, lk)] = true; continue; }
    if (BOOL.has(lk) && sv === 'false') continue;
    if (lk === 'style') { props.style = css(sv); continue; }
    if (lk === 'value' && (tag === 'input' || tag === 'option')) { props[tag === 'input' ? 'defaultValue' : 'value'] = sv; continue; }
    props[propName(name)] = sv;
  }
  if (tag === 'option' && ctx.sel != null) {
    // React marks the selected option from the select's defaultValue.
  }
  return { props, ctx: tag === 'select' ? c : ctx };
}
function boolProp(tag: string, lk: string): string {
  if (lk === 'checked' && tag === 'input') return 'defaultChecked';
  if (lk === 'selected' && tag === 'option') return 'selected';
  if (lk === 'readonly') return 'readOnly';
  if (lk === 'autofocus') return 'autoFocus';
  return lk;
}

const VOID = new Set(['area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr']);
/** One element. `kids` renders the children with the element's context. */
export function el(tag: string, list: Attr[], s: Scope, ctx: Ctx, kids: (ctx: Ctx) => ReactNode[], rawText?: string): ReactNode {
  const { props, ctx: c } = attrs(tag, list, s, ctx);
  if (rawText != null) return createElement(tag, { ...props, dangerouslySetInnerHTML: { __html: rawText } });
  if (VOID.has(tag)) return createElement(tag, props);
  return createElement(tag, props, ...flat(kids(c)));
}

/** Children may nest arrays (sc-if, sc-for); React gets them flat, so no keys are needed except sc-for's. */
export function flat(list: ReactNode[]): ReactNode[] {
  return (list as unknown[]).flat(Infinity) as ReactNode[];
}
/** A component's output: its top-level nodes as one fragment. */
export function root(list: ReactNode[]): ReactNode {
  return createElement(Fragment, null, ...flat(list));
}

/** sc-for: one keyed fragment per item, with `as` and `asIndex` in scope. */
export function each(s: Scope, list: Expr, as: string, body: (s: Scope) => ReactNode[]): ReactNode[] {
  const l = g(list, s);
  if (!Array.isArray(l) || !l.length) return [];
  return l.map((item, i) => {
    const sc: Scope = Object.create(s);
    sc[as] = item;
    sc[as + 'Index'] = i;
    return createElement(Fragment, { key: i }, ...body(sc));
  });
}

/** Builds the scope of a component: defaults, props and the values its logic class returns. */
export function scopeOf(defaults: Scope, props: Scope, Cls: LogicClass | null): Scope {
  const p = { ...defaults, ...props };
  let vals: Scope = {};
  if (Cls) {
    const inst = new Cls(p);
    inst.props = p;
    if (!inst.state) inst.state = {};
    if (typeof inst.init === 'function') inst.init();
    vals = (inst.renderVals ? inst.renderVals() : {}) || {};
  }
  return Object.assign(Object.create(null), p, vals);
}

/** dc-import props: whole-expression attributes pass values, others interpolate to strings. */
export function importProps(list: Attr[], s: Scope): Scope {
  const o: Scope = {};
  for (const [k, v] of list) o[k] = v.k === 'e' ? g(v.f, s) : val(v, s);
  return o;
}

/** The base class the template logic extends, with the same API as the original renderer. */
export class DCLogic {
  props: Scope;
  state: Scope;
  constructor(props?: Scope) { this.props = props || {}; this.state = {}; }
  setState(o: Scope | ((st: Scope, p: Scope) => Scope)) {
    const upd = typeof o === 'function' ? o(this.state, this.props) : o;
    this.state = { ...this.state, ...upd };
  }
}

export const newCtx = (): Ctx => ({ handlers: 0, sel: null, raw: false });
export { Fragment };
