/* Site-wide behaviour on every page:
   - header and home-page search boxes go to /search?q=…
   - forms that have no backend yet say so plainly instead of pretending to send. */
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
    if (f.getAttribute('onsubmit') === 'return false') {
      var note = f.querySelector('[data-form-note]');
      if (!note) {
        note = document.createElement('p');
        note.setAttribute('data-form-note', '');
        note.setAttribute('role', 'status');
        note.style.cssText = 'margin:0;padding:12px 14px;border-radius:10px;background:#FFFBEB;border:1px solid #FDE68A;color:#92400E;font-size:14.5px;line-height:1.55';
        f.appendChild(note);
      }
      note.textContent = 'This form is not connected yet, so your message was not sent. Please check back soon.';
    }
  }, true);
})();
