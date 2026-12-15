#!/usr/bin/env python3
"""Insert guide/FAQ sections into hand-built pages (idempotent).

Sections reuse each page's own card and heading styles. Each inserted <section> carries
data-wfm-guide="1" so a re-run removes and re-inserts them. Also writes bespoke_faq.json,
which build.js reads to emit FAQPage JSON-LD for these pages.
"""
import html, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'source', 'new-pages'))
from bespoke_guide import BESPOKE as PAGES, FAQ  # noqa: E402

CARD = 'padding: {pad}px; background: #FFFFFF; border: 1px solid #E2E8F0; border-radius: 14px; display: flex; flex-direction: column; gap: 12px'
H2 = 'margin: 0; font-size: {fs}px; font-weight: {fw}; color: #0F172A'
P = 'margin: 0; font-size: 15px; line-height: 1.65; color: #334155'
UL = 'margin: 0; padding-left: 20px; font-size: 14.5px; line-height: 1.7; color: #334155'

STYLE = {  # page: (section style, h2 style, p style, ul style)
  'SoftenerCalc.dc.html': (CARD.format(pad=26), H2.format(fs=20, fw=700), P, UL),
  'ReportAnalyzer.dc.html': (CARD.format(pad=22), H2.format(fs=18, fw=700), P, UL),
  'SystemBuilder.dc.html': (CARD.format(pad=28), 'margin: 0; font-size: 22px; font-weight: 700', P, UL),
  'TankDrawdown.dc.html': (CARD.format(pad=24), H2.format(fs=20, fw=700), P, UL),
  'ROAnalyzer.dc.html': (CARD.format(pad=24), H2.format(fs=20, fw=700), P, UL),
  'TroubleAssistant.dc.html': (CARD.format(pad=24), 'margin: 0; font-size: 20px; font-weight: 700', P, UL),
  'CostGuide.dc.html': (CARD.format(pad=24), 'margin: 0; font-size: 22px; font-weight: 800', P, UL),
  'HubWell.dc.html': (CARD.format(pad=24), 'margin: 0; font-size: 22px; font-weight: 800', P, UL),
  'LocalLookup.dc.html': (CARD.format(pad=24), 'margin: 0; font-size: 20px; font-weight: 800', P, UL),
  'Guide.dc.html': ('display: flex; flex-direction: column; gap: 10px', 'margin: 0; font-size: 24px; font-weight: 800; color: #0F172A',
                    'margin: 0; font-size: 16.5px; line-height: 1.65', 'margin: 0; padding-left: 20px'),
}


def esc(t):
    t = html.escape(t, quote=False)
    for tag in ('b', '/b', 'br'):
        t = t.replace('&lt;%s&gt;' % tag, '<%s>' % tag)
    return t


def render(page, sections):
    sec, h2, p, ul = STYLE[page]
    out = []
    for i, s in enumerate(sections, 1):
        hid = 'wg%d-h' % i
        body = ''.join('<p style="%s">%s</p>' % (p, esc(x)) for x in s['ps'])
        if s['items']:
            body += '<ul style="%s">%s</ul>' % (ul, ''.join('<li>%s</li>' % esc(x) for x in s['items']))
        out.append('<section data-wfm-guide="1" aria-labelledby="%s" style="%s"><h2 id="%s" style="%s">%s</h2>%s</section>\n'
                   % (hid, sec, hid, h2, esc(s['h']), body))
    return ''.join(out)


def faq_pairs(sections):
    res = []
    for s in sections:
        if s['h'] != FAQ:
            continue
        for x in s['ps']:
            m = re.match(r'<b>(.*?)</b><br>(.*)', x, re.S)
            if m:
                res.append({'q': m.group(1), 'a': m.group(2)})
    return res


def main():
    faq = {}
    for page, cfg in PAGES.items():
        fp = os.path.join(ROOT, 'source', 'canvas', page)
        s = open(fp, encoding='utf-8').read()
        s = re.sub(r'<section data-wfm-guide="1"[\s\S]*?</section>\n?', '', s)
        anchor = cfg['before']
        n = s.count(anchor)
        if n < 1:
            sys.exit('anchor not found in %s' % page)
        idx = s.index(anchor)
        s = s[:idx] + render(page, cfg['sections']) + s[idx:]
        open(fp, 'w', encoding='utf-8').write(s)
        pairs = faq_pairs(cfg['sections'])
        if pairs:
            faq[page.replace('.dc.html', '')] = pairs
        print('patched', page, len(cfg['sections']), 'sections,', len(pairs), 'faq')
    with open(os.path.join(ROOT, 'scripts', 'content-build', 'bespoke_faq.json'), 'w', encoding='utf-8') as f:
        json.dump(faq, f, ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
