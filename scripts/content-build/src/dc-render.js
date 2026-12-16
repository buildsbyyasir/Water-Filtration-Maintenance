/* Minimal renderer for the canvas template format (.dc.html): sc-for, sc-if, dc-import,
   {{ expr }} bindings, component classes with renderVals/setState. Works in Node and the browser. */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory();
  else root.DCRender = factory();
})(typeof self !== 'undefined' ? self : this, function () {
  'use strict';
  var VOID = { area: 1, base: 1, br: 1, col: 1, embed: 1, hr: 1, img: 1, input: 1, link: 1, meta: 1, source: 1, track: 1, wbr: 1 };
  var RAW = { style: 1, script: 1 };
  var BOOL = { checked: 1, disabled: 1, selected: 1, readonly: 1, required: 1, multiple: 1, hidden: 1, open: 1, autofocus: 1 };
  var exprCache = {};
  function compile(expr) {
    var f = exprCache[expr];
    if (!f) {
      try { f = new Function('s', 'with(s){return (' + expr + ');}'); }
      catch (e) { f = function () { return undefined; }; }
      exprCache[expr] = f;
    }
    return f;
  }
  function ev(expr, scope) { try { return compile(expr)(scope); } catch (e) { return undefined; } }
  function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }
  function escA(s) { return String(s).replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;'); }
  var ONE = /^\s*\{\{\s*([\s\S]+?)\s*\}\}\s*$/;
  var ANY = /\{\{\s*([\s\S]+?)\s*\}\}/g;
  function interp(str, scope) {
    return str.replace(ANY, function (_, e) { var v = ev(e, scope); return v == null || v === false ? '' : String(v); });
  }

  function DCLogic(props) { this.props = props || {}; this.state = {}; }
  DCLogic.prototype.setState = function (o) {
    var upd = typeof o === 'function' ? o(this.state, this.props) : o;
    this.state = Object.assign({}, this.state, upd);
    if (this.__r && this.__r.onChange) this.__r.onChange();
  };

  function Renderer(registry, opts) {
    this.reg = registry;            // name -> {ast, factory, defaults}
    this.opts = opts || {};
    this.instances = {};
    this.classes = {};
    this.handlers = [];
    this.helmet = [];
    this.seen = {};
    this.onChange = null;
  }
  Renderer.prototype.cls = function (name) {
    if (!(name in this.classes)) {
      var c = this.reg[name];
      this.classes[name] = c && c.factory ? c.factory(DCLogic) : null;
    }
    return this.classes[name];
  };
  Renderer.prototype.render = function (name, props) {
    this.handlers = []; this.helmet = []; this.seen = {};
    return this.comp(name, props || {}, 'r');
  };
  Renderer.prototype.comp = function (name, props, key) {
    var def = this.reg[name];
    if (!def) return '<!-- missing component ' + esc(name) + ' -->';
    var p = Object.assign({}, def.defaults || {}, props);
    var C = this.cls(name), vals = {};
    if (C) {
      var inst = this.instances[key];
      if (!inst || inst.__name !== name) {
        inst = new C(p); inst.props = p; inst.__name = name; inst.__r = this;
        if (!inst.state) inst.state = {};
        if (typeof inst.init === 'function') inst.init();
        this.instances[key] = inst;
      }
      inst.props = p;
      vals = inst.renderVals ? inst.renderVals() || {} : {};
    }
    if (def.helmet && !this.seen[name]) { this.seen[name] = 1; this.helmet.push(def.helmet); }
    var scope = Object.assign(Object.create(null), p, vals);
    return this.nodes(def.ast, scope, key, {});
  };
  Renderer.prototype.nodes = function (list, scope, key, ctx) {
    var out = '';
    for (var i = 0; i < list.length; i++) out += this.node(list[i], scope, key + '.' + i, ctx);
    return out;
  };
  Renderer.prototype.node = function (n, scope, key, ctx) {
    if (n.t === 'tx') return ctx.raw ? n.v : (n.v.indexOf('{{') < 0 ? esc(n.v) : esc(interp(n.v, scope)));
    var a = n.a || {}, tag = n.n, self = this;
    if (tag === 'sc-for') {
      var m = ONE.exec(a.list || ''), list = m ? ev(m[1], scope) : null, as = a.as || 'item', out = '';
      if (list && list.length) for (var i = 0; i < list.length; i++) {
        var sc = Object.create(scope); sc[as] = list[i]; sc[as + 'Index'] = i;
        out += this.nodes(n.c, sc, key + '[' + i + ']', ctx);
      }
      return out;
    }
    if (tag === 'sc-if') {
      var mv = ONE.exec(a.value || ''), v = mv ? ev(mv[1], scope) : a.value;
      return v ? this.nodes(n.c, scope, key, ctx) : '';
    }
    if (tag === 'dc-import') {
      var props = {};
      for (var k in a) {
        if (k === 'name' || k.indexOf('hint-') === 0) continue;
        var mm = ONE.exec(a[k]);
        props[k] = mm ? ev(mm[1], scope) : interp(a[k], scope);
      }
      return this.comp(a.name, props, key);
    }
    var attrs = '', selVal;
    for (var k2 in a) {
      if (k2.indexOf('hint-') === 0 || k2 === 'data-picture-slot' && false) continue;
      var raw = a[k2], val, m2 = ONE.exec(raw), lk = k2.toLowerCase();
      if (m2) {
        val = ev(m2[1], scope);
        if (lk.indexOf('on') === 0 && lk.length > 2) {
          if (typeof val === 'function') { attrs += ' data-dc-' + lk.slice(2) + '="' + (this.handlers.push(val) - 1) + '"'; }
          continue;
        }
        if (val === false || val == null) { if (lk.indexOf('aria-') === 0 && val === false) attrs += ' ' + k2 + '="false"'; continue; }
        if (val === true) { attrs += BOOL[lk] ? ' ' + k2 : ' ' + k2 + '="true"'; continue; }
      } else {
        val = raw.indexOf('{{') < 0 ? raw : interp(raw, scope);
      }
      if (lk === 'value' && tag === 'select') { selVal = String(val); continue; }
      if (lk === 'value' && tag === 'textarea') { ctx = Object.assign({}, ctx, { taVal: String(val) }); continue; }
      if ((lk === 'href' || (lk === 'value' && /\.dc\.html/.test(String(val)))) && this.opts.link) val = this.opts.link(String(val));
      if ((lk === 'src' || lk === 'srcset') && this.opts.src) val = this.opts.src(String(val));
      if (lk === 'href' && this.opts.src && String(val).indexOf('/_blob/') === 0) val = this.opts.src(String(val));
      if (BOOL[lk] && (val === '' || val === 'true')) { attrs += ' ' + k2; continue; }
      if (BOOL[lk] && val === 'false') continue;
      attrs += ' ' + k2 + '="' + escA(val) + '"';
    }
    if (tag === 'option' && ctx.sel != null) {
      var ov = a.value != null ? (ONE.exec(a.value) ? ev(ONE.exec(a.value)[1], scope) : interp(a.value, scope)) : null;
      if (ov != null && String(ov) === ctx.sel) attrs += ' selected';
    }
    if (VOID[tag]) return '<' + tag + attrs + '>';
    var cctx = ctx;
    if (tag === 'select') cctx = Object.assign({}, ctx, { sel: selVal != null ? selVal : null });
    if (RAW[tag]) cctx = Object.assign({}, cctx, { raw: true });
    var inner = tag === 'textarea' && ctx.taVal != null ? esc(ctx.taVal) : this.nodes(n.c || [], scope, key, cctx);
    return '<' + tag + attrs + '>' + inner + '</' + tag + '>';
  };
  return { Renderer: Renderer, DCLogic: DCLogic };
});
