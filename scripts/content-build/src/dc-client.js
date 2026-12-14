/* Client side: re-renders interactive pages in place and dispatches events. */
(function () {
  'use strict';
  var TEXTY = { text: 1, number: 1, search: 1, email: 1, tel: 1, url: 1, password: 1, date: 1, '': 1 };
  function isTexty(el) {
    if (el.tagName === 'TEXTAREA') return true;
    return el.tagName === 'INPUT' && TEXTY[(el.getAttribute('type') || '').toLowerCase()] === 1;
  }
  window.DCBoot = function (rootName, registry, maps) {
    var host = document.getElementById('dc-root');
    if (!host) return;
    var r = new DCRender.Renderer(registry, {
      link: function (h) { return maps.link(h); },
      src: function (s) { return maps.src(s); }
    });
    var queued = false;
    function paint() {
      queued = false;
      var html = r.render(rootName, {});
      var next = host.cloneNode(false);
      next.innerHTML = html;
      morphdom(host, next, { childrenOnly: true });
    }
    r.onChange = function () { if (!queued) { queued = true; Promise.resolve().then(paint); } };
    function find(el, type) {
      while (el && el !== host.parentNode) {
        if (el.getAttribute && el.hasAttribute('data-dc-' + type)) return el;
        el = el.parentNode;
      }
      return null;
    }
    function fire(e, type, el) {
      var fn = r.handlers[+el.getAttribute('data-dc-' + type)];
      if (typeof fn === 'function') fn(e);
    }
    ['click', 'submit', 'keydown', 'focusout', 'blur'].forEach(function (t) {
      host.addEventListener(t, function (e) { var el = find(e.target, t); if (el) fire(e, t, el); }, t === 'blur');
    });
    host.addEventListener('input', function (e) {
      var el = find(e.target, 'input'); if (el) fire(e, 'input', el);
      var c = e.target; if (c && isTexty(c) && c.hasAttribute('data-dc-change')) fire(e, 'change', c);
    });
    host.addEventListener('change', function (e) {
      var c = e.target; if (c && !isTexty(c) && c.hasAttribute && c.hasAttribute('data-dc-change')) fire(e, 'change', c);
    });
    paint();
  };
})();
