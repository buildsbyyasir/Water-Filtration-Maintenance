/* Site-wide behaviour on every page:
   - header and home-page search boxes go to /search?q=…
   - contact and correction forms post to /api/contact, which emails the site inbox. */
(function () {
  document.addEventListener('submit', function (e) {
    var f = e.target;
    if (!f || !f.getAttribute) return;
    if (f.getAttribute('role') === 'search') {
      e.preventDefault();
      e.stopImmediatePropagation();
      var i = f.querySelector('input[type="search"], input');
      var q = i ? i.value.trim() : '';
      window.location.href = '/search' + (q ? '?q=' + encodeURIComponent(q) : '');
      return;
    }
    if (f.hasAttribute('data-go')) {
      e.preventDefault();
      e.stopImmediatePropagation();
      var z = f.querySelector('input[name="zip"]');
      if (z && /^\d{5}$/.test(z.value.trim())) { window.location.href = '/find-a-pro?zip=' + z.value.trim(); return; }
      var sel = f.querySelector('select');
      if (sel && sel.value) window.location.href = sel.value;
      return;
    }
    if (f.getAttribute('onsubmit') === 'return false' || f.getAttribute('data-dc-inline-submit') === 'return false') {
      e.preventDefault();
      var note = f.querySelector('[data-form-note]');
      if (!note) {
        note = document.createElement('p');
        note.setAttribute('data-form-note', '');
        note.setAttribute('role', 'status');
        f.appendChild(note);
      }
      var show = function (ok, text) {
        note.style.cssText = 'margin:0;padding:12px 14px;border-radius:10px;font-size:14.5px;line-height:1.55;' +
          (ok ? 'background:#ECFDF5;border:1px solid #A7F3D0;color:#065F46' : 'background:#FEF2F2;border:1px solid #FECACA;color:#991B1B');
        note.textContent = text;
      };
      // If the server cannot send, the visitor still gets a way to reach us, with the message already filled in.
      var byEmail = function () {
        show(false, 'The form could not send your message just now. Please email us instead: ');
        var a = document.createElement('a'), to = 'contact@waterfiltrationmaintenance.com';
        a.href = 'mailto:' + to + '?subject=' + encodeURIComponent('[Website] ' + (data.topic || data._form || 'Message')) + '&body=' + encodeURIComponent(data.message + '\n\nPage: ' + (data.page || data._url));
        a.textContent = to; a.style.cssText = 'color:inherit;font-weight:700;overflow-wrap:anywhere';
        note.appendChild(a);
      };
      var data = {};
      Array.prototype.forEach.call(f.elements, function (el) { if (el.name && el.type !== 'submit') data[el.name] = el.value; });
      if (!data.email || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(data.email)) { show(false, 'Please enter a valid email address so we can reply.'); return; }
      if (!data.message) { var ta = f.querySelector('textarea'); if (ta) data.message = ta.value; }
      if (!data.message) { show(false, 'Please write a short message.'); return; }
      var h = f.querySelector('h2,h3,legend'); data._form = h ? h.textContent.trim() : document.title; data._url = location.href;
      var btn = f.querySelector('button[type="submit"],button:not([type])'); if (btn) btn.disabled = true;
      show(true, 'Sending…');
      fetch('/api/contact', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) })
        .then(function (r) { return r.json().catch(function () { return { ok: false }; }); })
        .then(function (j) {
          if (j && j.ok) { show(true, 'Thank you — your message was sent. We reply by email, usually within 5 business days.'); f.reset(); }
          else if (j && j.error === 'rate_limited') show(false, 'Too many messages in a short time. Please try again in a few minutes.');
          else byEmail();
        })
        .catch(byEmail)
        .then(function () { if (btn) btn.disabled = false; });
    }
  }, true);
})();
