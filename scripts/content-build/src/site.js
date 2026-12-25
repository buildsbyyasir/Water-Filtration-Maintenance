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

/* Calculator result actions: Copy results, Print and Download PDF on every calculator page.
   Works from the page as shown, so the copy, print and PDF always match the numbers on screen. Nothing is sent anywhere. */
(function () {
  function clean(s) { return String(s || '').replace(/\s+/g, ' ').trim(); }
  function report(btn) {
    var res = btn.closest('#results') || document.getElementById('results');
    var lines = [];
    var h1 = document.querySelector('h1'); if (h1) lines.push(clean(h1.textContent));
    lines.push(location.origin + location.pathname);
    lines.push('Printed ' + new Date().toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric' }));
    lines.push('');
    var form = document.querySelector('form[aria-label="Inputs"]');
    if (form) {
      lines.push('Inputs');
      form.querySelectorAll('.wf-field').forEach(function (fd) {
        var lab = fd.querySelector('label'); var el = fd.querySelector('input,select'); if (!lab || !el) return;
        var name = clean(Array.prototype.filter.call(lab.childNodes, function (n) { return n.nodeType === 3; }).map(function (n) { return n.textContent; }).join(' '));
        var v = el.type === 'checkbox' ? (el.checked ? 'yes' : 'no') : el.tagName === 'SELECT' ? clean(el.options[el.selectedIndex] ? el.options[el.selectedIndex].text : el.value) : el.value;
        var unit = fd.querySelector('.wf-unit');
        if (v !== '') lines.push('- ' + name + ': ' + v + (unit && el.type !== 'checkbox' ? ' ' + clean(unit.textContent) : ''));
      });
      lines.push('');
    }
    if (res) {
      lines.push('Result');
      res.querySelectorAll('.wf-result-l, .wf-result-v, .wf-result-s').forEach(function (e) { var t = clean(e.textContent); if (t) lines.push(t); });
      res.querySelectorAll('.wf-row').forEach(function (r) { var s = r.querySelectorAll('span'); if (s.length > 1) lines.push('- ' + clean(s[0].textContent) + ': ' + clean(s[1].textContent)); });
      res.querySelectorAll('.wf-note').forEach(function (n) { lines.push('Note: ' + clean(n.textContent)); });
      var how = res.querySelectorAll('.wf-how li');
      if (how.length) { lines.push(''); lines.push('How this was calculated'); how.forEach(function (li, i) { lines.push((i + 1) + '. ' + clean(li.textContent)); }); }
      var lim = res.querySelector('.wf-limit'); if (lim) { lines.push(''); lines.push(clean(lim.textContent)); }
    }
    lines.push(''); lines.push('Planning estimate from WaterFiltrationMaintenance.com. Confirm with your test results, local code and the manufacturer.');
    return lines;
  }
  // Minimal one-font PDF (Helvetica, WinAnsi). Text only, wrapped at about 95 characters, A4/Letter-safe margins.
  var MAP = { '\u2019': 0x92, '\u2018': 0x91, '\u201c': 0x93, '\u201d': 0x94, '\u2013': 0x96, '\u2014': 0x97, '\u2022': 0x95, '\u20ac': 0x80, '\u2026': 0x85 };
  var SUB = { '\u2192': '->', '\u2248': '~', '\u2264': '<=', '\u2265': '>=', '\u221a': 'sqrt', '\u03a3': 'Sum', '\u03c0': 'pi', '\u2212': '-', '\u00a0': ' ', '\u2009': ' ', '\u202f': ' ' };
  function enc(s) {
    var out = '';
    for (var i = 0; i < s.length; i++) {
      var ch = s[i], c = s.charCodeAt(i);
      if (SUB[ch]) { out += SUB[ch]; continue; }
      if (MAP[ch]) c = MAP[ch]; else if (c > 255) { out += '?'; continue; }
      if (ch === '(' || ch === ')' || ch === '\\') { out += '\\' + ch; continue; }
      out += c < 32 || c > 126 ? '\\' + ('00' + c.toString(8)).slice(-3) : ch;
    }
    return out;
  }
  function wrap(line, n) {
    var out = []; var w = line.split(' '), cur = '';
    w.forEach(function (x) { if ((cur + ' ' + x).trim().length > n) { if (cur) out.push(cur); cur = x; } else cur = (cur + ' ' + x).trim(); });
    out.push(cur); return out;
  }
  function pdf(lines) {
    var rows = []; lines.forEach(function (l) { if (!l) rows.push(''); else wrap(l, 95).forEach(function (x) { rows.push(x); }); });
    var perPage = 56, pages = [];
    for (var i = 0; i < rows.length; i += perPage) pages.push(rows.slice(i, i + perPage));
    var objs = [], kids = [];
    objs[1] = '<< /Type /Catalog /Pages 2 0 R >>';
    objs[3] = '<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>';
    pages.forEach(function (pg, k) {
      var n = 4 + k * 2, body = 'BT /F1 10 Tf 13 TL 50 800 Td\n';
      pg.forEach(function (r, j) { body += (j === 0 && k === 0 ? '/F1 13 Tf ' : (j === 1 && k === 0 ? '/F1 10 Tf ' : '')) + '(' + enc(r) + ') Tj T*\n'; });
      body += 'ET';
      objs[n] = '<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] /Resources << /Font << /F1 3 0 R >> >> /Contents ' + (n + 1) + ' 0 R >>';
      objs[n + 1] = '<< /Length ' + body.length + ' >>\nstream\n' + body + '\nendstream';
      kids.push(n + ' 0 R');
    });
    objs[2] = '<< /Type /Pages /Kids [' + kids.join(' ') + '] /Count ' + kids.length + ' >>';
    var s = '%PDF-1.4\n', off = [];
    for (var o = 1; o < objs.length; o++) { off[o] = s.length; s += o + ' 0 obj\n' + objs[o] + '\nendobj\n'; }
    var x = s.length; s += 'xref\n0 ' + objs.length + '\n0000000000 65535 f \n';
    for (o = 1; o < objs.length; o++) s += ('0000000000' + off[o]).slice(-10) + ' 00000 n \n';
    s += 'trailer\n<< /Size ' + objs.length + ' /Root 1 0 R >>\nstartxref\n' + x + '\n%%EOF';
    var bytes = new Uint8Array(s.length); for (var b = 0; b < s.length; b++) bytes[b] = s.charCodeAt(b) & 255;
    return new Blob([bytes], { type: 'application/pdf' });
  }
  function say(btn, text) { var m = document.querySelector('[data-wf-act-msg]'); if (m) m.textContent = text; }
  document.addEventListener('click', function (e) {
    var btn = e.target && e.target.closest ? e.target.closest('[data-wf-act]') : null;
    if (!btn) return;
    var act = btn.getAttribute('data-wf-act');
    var lines = report(btn);
    if (act === 'copy') {
      var text = lines.join('\n');
      var done = function () { say(btn, 'Results copied. Paste them into a note or an email.'); };
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(done, function () { say(btn, 'Copy was blocked by the browser. Select the result and copy it by hand.'); });
      else { var ta = document.createElement('textarea'); ta.value = text; document.body.appendChild(ta); ta.select(); try { document.execCommand('copy'); done(); } catch (x) { say(btn, 'Copy was blocked by the browser.'); } ta.remove(); }
    } else if (act === 'print') {
      if (!document.getElementById('wf-print-css')) {
        var st = document.createElement('style'); st.id = 'wf-print-css'; st.media = 'print';
        st.textContent = 'header,footer,nav,.wf-ctas,.wf-disc,[data-wf-actions],[data-wf-act-msg]{display:none!important}body{background:#fff!important}';
        document.head.appendChild(st);
      }
      window.print();
    } else if (act === 'pdf') {
      var name = (location.pathname.split('/').filter(Boolean).pop() || 'result') + '-result.pdf';
      var url = URL.createObjectURL(pdf(lines));
      var a = document.createElement('a'); a.href = url; a.download = name; document.body.appendChild(a); a.click(); a.remove();
      setTimeout(function () { URL.revokeObjectURL(url); }, 4000);
      say(btn, 'PDF saved as ' + name + '.');
    }
  });
})();
