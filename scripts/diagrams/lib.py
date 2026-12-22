"""Small SVG diagram kit for WaterFiltrationMaintenance.com.

Every diagram is 800 px wide (it shows at ~720 px on desktop and ~350 px on phones), with large type,
the site's colors, a <title>/<desc> for screen readers, and no external fonts, images or scripts.
A diagram is a Doc: blocks are stacked top to bottom and the height is worked out at the end.
"""
import html, math, re

import widths

W = 800
PAD = 32
INNER = W - 2 * PAD
defs_for = lambda body: ''  # set by art.py
C = dict(navy='#0F172A', ink='#1E293B', muted='#475569', teal='#1F4E5F', sky='#0EA5E9', skyl='#E0F2FE',
         water='#BAE6FD', waterd='#7DD3FC', light='#F1F5F9', line='#E2E8F0', mid='#94A3B8', accent='#E8A33D',
         accl='#FEF3C7', green='#16A34A', greenl='#DCFCE7', red='#DC2626', redl='#FEE2E2', white='#FFFFFF',
         soil='#E7D9C4', soild='#B8A07E', gravel='#CBD5E1', grass='#65A30D', steel='#94A3B8', sludge='#8B6F47',
         scum='#D6C9A8', effl='#C7D9C2', purple='#7C3AED', purplel='#EDE9FE')
TONES = {  # name: (fill, stroke/text)
    'teal': ('#E6F0F2', C['teal']), 'sky': (C['skyl'], '#0369A1'), 'green': (C['greenl'], '#15803D'),
    'red': (C['redl'], '#B91C1C'), 'amber': (C['accl'], '#B45309'), 'gray': (C['light'], C['muted']),
    'purple': (C['purplel'], '#6D28D9'),
}


def esc(t):
    return html.escape(str(t), quote=True)


def tw(text, size, bold=False):
    """Rendered width of text in px, from Inter's own character widths (plus a small margin)."""
    t = widths.B if bold else widths.R
    return sum(t.get(ch, 0.62) for ch in str(text)) * size * 1.015


def wrap(text, width, size, bold=False):
    lines, cur = [], ''
    for para in str(text).split('\n'):
        cur = ''
        for word in para.split(' '):
            t = (cur + ' ' + word).strip()
            if cur and tw(t, size, bold) > width:
                lines.append(cur)
                cur = word
            else:
                cur = t
        lines.append(cur)
    return lines


def text(x, y, s, size=20, weight=400, fill=None, anchor='start', italic=False):
    st = ' font-style="italic"' if italic else ''
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{weight}" fill="{fill or C["ink"]}" '
            f'text-anchor="{anchor}"{st}>{esc(s)}</text>')


def tblock(x, y, s, width, size=20, weight=400, fill=None, anchor='start', lh=1.3):
    """Wrapped text whose first baseline is y + size. Returns (svg, height)."""
    ls = wrap(s, width, size, weight >= 600)
    out = ''.join(text(x, y + size + i * size * lh, l, size, weight, fill, anchor) for i, l in enumerate(ls))
    return out, len(ls) * size * lh


def arrow(x1, y1, x2, y2, color=None, width=3, dash=False):
    color = color or C['sky']
    ang = math.atan2(y2 - y1, x2 - x1)
    hx, hy = x2 - 13 * math.cos(ang), y2 - 13 * math.sin(ang)
    p1 = (hx + 7 * math.sin(ang), hy - 7 * math.cos(ang))
    p2 = (hx - 7 * math.sin(ang), hy + 7 * math.cos(ang))
    d = ' stroke-dasharray="8 6"' if dash else ''
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{hx:.1f}" y2="{hy:.1f}" stroke="{color}" stroke-width="{width}"{d}/>'
            f'<path d="M{x2:.1f} {y2:.1f} L{p1[0]:.1f} {p1[1]:.1f} L{p2[0]:.1f} {p2[1]:.1f} Z" fill="{color}"/>')


def polyarrow(pts, color=None, width=3, dash=False):
    color = color or C['sky']
    d = ' stroke-dasharray="8 6"' if dash else ''
    path = 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts[:-1])
    (x1, y1), (x2, y2) = pts[-2], pts[-1]
    return (f'<path d="{path}" fill="none" stroke="{color}" stroke-width="{width}"{d} stroke-linejoin="round"/>'
            + arrow(x1, y1, x2, y2, color, width, dash))


# Equipment (anything outlined in ink) is shaded like a real part: round pipes and tanks catch light along their length.
SHADE = {'#E2E8F0': 'pvc', '#F1F5F9': 'pvc', '#F8FAFC': 'pvc', '#CBD5E1': 'steel', '#94A3B8': 'steel', '#D6D3D1': 'conc', '#A8A29E': 'conc',
         '#334155': 'dark', '#475569': 'dark', '#1E293B': 'dark', '#E8A33D': 'brass', '#F59E0B': 'brass', '#1F4E5F': 'teal', '#E0F2FE': 'clear',
         '#BAE6FD': 'clear', '#16A34A': 'green', '#DC2626': 'redm', '#0EA5E9': 'blue', '#64748B': 'steel', '#7C3AED': 'violet', '#78716C': 'conc', '#E7E5E4': 'conc', '#1F2937': 'dark', '#15803D': 'green', '#4ADE80': 'green',
         '#8B6F47': 'wood', '#D6BC7A': 'brass', '#FCA5A5': 'heater', '#FDE68A': 'amber', '#C2410C': 'rust', '#84CC16': 'slime', '#F5F5F4': 'heater', '#D9F99D': 'lawnb'}
LIQUID = {'#C7D9C2': 'effg', '#BFDBFE': 'wat', '#DBEAFE': 'watl', '#BAE6FD': 'wat'}
EDGE = '#334155'


def shade(fill, w, h):
    if str(fill).upper() in LIQUID:
        return f'url(#{LIQUID[str(fill).upper()]})'
    k = SHADE.get(str(fill).upper())
    return f'url(#{k}{"V" if h > w * 1.15 else "H"})' if k else fill


def rect(x, y, w, h, fill='#fff', stroke=None, sw=2, r=12, extra=''):
    if stroke == C['ink']:
        if str(fill).upper() == '#F8FAFC' and w > 200 and h > 100:  # inside of a cabinet or room, not a metal part
            fill = '#FBF6EC'
        fill, stroke, sw = shade(fill, w, h), EDGE, min(sw, 1.8)
    elif stroke == '#0369A1' and fill == C['skyl'] and h > w * 1.25 and h > 60:  # filter housings and cartridges
        fill, stroke, sw = 'url(#clearV)', '#2E6E8E', 1.8
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{fill}"{s}{extra}/>'


def circle(cx, cy, r, fill, stroke=None, sw=2):
    if stroke == C['ink'] and str(fill).upper() in SHADE and r > 5:
        fill, stroke, sw = f'url(#{SHADE[str(fill).upper()]}R)', EDGE, min(sw, 1.8)
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{fill}"{s}/>'


def badge(cx, cy, n, fill=None, r=17):
    return circle(cx, cy, r, fill or C['teal']) + text(cx, cy + 7, n, 19, 700, '#fff', 'middle')


def mark(cx, cy, kind, r=14):
    """kind: yes / no / some / '' """
    if kind in (True, 'yes', 'y'):
        return circle(cx, cy, r, C['green']) + f'<path d="M{cx-6} {cy} l4.5 5 l8 -10" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>'
    if kind in (False, 'no', 'n'):
        return circle(cx, cy, r, C['red']) + f'<path d="M{cx-5.5} {cy-5.5} l11 11 M{cx+5.5} {cy-5.5} l-11 11" stroke="#fff" stroke-width="3.2" stroke-linecap="round"/>'
    if kind in ('some', 'partly', 'p', '~'):
        return circle(cx, cy, r, C['accent']) + f'<path d="M{cx-6} {cy} h12" stroke="#fff" stroke-width="3.2" stroke-linecap="round"/>'
    return ''


def _light(col):
    if not re.fullmatch(r'#[0-9A-Fa-f]{6}', col):
        return True
    a, b, c = (int(col[k:k + 2], 16) for k in (1, 3, 5))
    return 0.3 * a + 0.59 * b + 0.11 * c > 165


def _grass(m):
    x, y, x2 = float(m[1]), float(m[2]), float(m[3])
    tufts = ''.join(f'M{g} {y-4:.0f}l{(g*7)%5-2} -{4+(g*3)%5}' for g in range(int(x) + 3, int(x2) - 2, 6))
    return (f'<rect x="{x}" y="{y-6}" width="{x2-x}" height="11" fill="url(#grs)"/>'
            f'<path d="{tufts}" stroke="#5E9C2E" stroke-width="1.6" stroke-linecap="round"/>')


def halo(svg):
    """Finish a drawing: real grass and water, and a white outline on dark lettering so it reads over soil and metal."""
    svg = re.sub(r'<path d="M([\d.]+) ([\d.]+) H([\d.]+)" stroke="#65A30D" stroke-width="[56]"/>', _grass, svg)
    svg = svg.replace('fill="#BAE6FD"', 'fill="url(#wat)"').replace('fill="#D9F99D"', 'fill="url(#lawn)"').replace('fill="#A8A29E"', 'fill="url(#concV)"')
    svg = svg.replace('fill="#EAFBD0"', 'fill="url(#lawn)"')

    def fix(m):
        t, col = m[0], m[1]
        if _light(col):
            return t
        t = t.replace(f'fill="{C["muted"]}"', f'fill="{C["ink"]}"')
        return t.replace('<text ', '<text paint-order="stroke" stroke="#fff" stroke-width="4.5" stroke-linejoin="round" ', 1)
    return re.sub(r'<text [^>]*?fill="([^"]+)"[^>]*>', fix, svg)


def leader(x1, y1, x2, y2):
    ln = f'x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}"'
    return (f'<line {ln} stroke="#fff" stroke-width="4" opacity=".75"/><line {ln} stroke="{C["ink"]}" stroke-width="1.6"/>'
            + f'<circle cx="{x1:.1f}" cy="{y1:.1f}" r="5" fill="{C["accent"]}" stroke="#fff" stroke-width="2"/>')


class Doc:
    def __init__(self, title, desc, subtitle=None):
        self.title, self.desc, self.subtitle = title, desc, subtitle
        self.parts, self.y = [], PAD

    def add(self, svg, h, gap=22):
        self.parts.append(svg)
        self.y += h + gap

    def raw(self, svg):
        self.parts.append(svg)

    def svg(self):
        # The title and subtitle are shown as page text above the image, not inside it.
        head, shift = '', 0
        H = math.ceil(self.y - 22 + shift + PAD)
        body = f'<g transform="translate(0 {shift:.1f})">' + ''.join(self.parts) + '</g>'
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
                f'aria-labelledby="t d"><title id="t">{esc(self.title)}</title><desc id="d">{esc(self.desc)}</desc>'
                f'<style>text{{font-family:Inter,Arial,Helvetica,sans-serif}}</style>{defs_for(body)}'
                f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>{head}{body}</svg>')

    # ---------- blocks ----------
    def steps(self, items, tone='teal', numbered=True, x=PAD, w=INNER, arrows=True):
        """items: (label, sub) or label. Vertical cards joined by arrows."""
        fill, ink = TONES[tone]
        out, y = '', self.y
        for i, it in enumerate(items):
            lab, sub = (it if isinstance(it, (tuple, list)) else (it, ''))[:2]
            tx = x + (64 if numbered else 22)
            lb, lh = tblock(tx, y + 12, lab, w - (tx - x) - 20, 22, 700, C['navy'])
            sb, sh = tblock(tx, y + 14 + lh, sub, w - (tx - x) - 20, 18, 400, C['muted']) if sub else ('', 0)
            h = max(62, lh + sh + 30)
            dy = (h - (lh + sh + (2 if sub else 0))) / 2 - 12 + 1.5
            out += rect(x, y, w, h, fill, ink, 2) + f'<g transform="translate(0 {dy:.1f})">{lb}{sb}</g>'
            if numbered:
                out += badge(x + 32, y + h / 2, i + 1, ink)
            y += h
            if i < len(items) - 1:
                out += arrow(x + w / 2, y + 2, x + w / 2, y + 30, ink) if arrows else ''
                y += 32 if arrows else 12
        self.add(out, y - self.y)

    def chain(self, items, tone='sky', side=None):
        """Treatment-train style: compact boxes top to bottom with arrows; side=(index, label) adds a branch arrow."""
        fill, ink = TONES[tone]
        out, y, bw = '', self.y, 470
        x = PAD + 40
        mids = []
        for i, it in enumerate(items):
            lab, sub = (it if isinstance(it, (tuple, list)) else (it, ''))[:2]
            lb, lh = tblock(x + bw / 2, y + 8, lab, bw - 30, 21, 700, C['navy'], 'middle')
            sb, sh = tblock(x + bw / 2, y + 10 + lh, sub, bw - 30, 17, 400, C['muted'], 'middle') if sub else ('', 0)
            h = max(54, lh + sh + 22)
            dy = (h - (lh + sh + (2 if sub else 0))) / 2 - 8 + 1.5
            out += rect(x, y, bw, h, fill, ink, 2, 10) + f'<g transform="translate(0 {dy:.1f})">{lb}{sb}</g>'
            mids.append(y + h / 2)
            y += h
            if i < len(items) - 1:
                out += arrow(x + bw / 2, y + 2, x + bw / 2, y + 28, ink)
                y += 30
        for idx, lab in (side or []):
            my = mids[idx]
            out += arrow(x + bw + 4, my, x + bw + 70, my, C['muted'], 2.5, True)
            sb, _ = tblock(x + bw + 76, my - 30, lab, W - PAD - (x + bw + 76), 17, 600, C['muted'])
            out += sb
        self.add(out, y - self.y)

    def cards(self, cards, cols=2, tone='teal'):
        """cards: dicts(title, items=[], text='', tone=None, mark=None). Grid; 1 column if cols=1."""
        gap = 18
        cw = (INNER - gap * (cols - 1)) / cols
        out, y = '', self.y
        for r in range(0, len(cards), cols):
            row = cards[r:r + cols]
            blocks, hs = [], []
            for c in row:
                fill, ink = TONES[c.get('tone') or tone]
                inner = cw - 36
                t, th = tblock(0, 14, c['title'], inner - (34 if c.get('mark') is not None else 0), 21, 700, ink)
                body, by = '', 14 + th + 6
                if c.get('text'):
                    b, bh = tblock(0, by, c['text'], inner, 18, 400, C['ink'])
                    body += b
                    by += bh + 4
                for it in c.get('items', []):
                    b, bh = tblock(20, by, it, inner - 20, 18, 400, C['ink'])
                    body += circle(6, by + 12, 4, ink) + b
                    by += bh + 4
                hs.append(by + 14)
                blocks.append((c, fill, ink, t, body))
            h = max(hs)
            for i, (c, fill, ink, t, body) in enumerate(blocks):
                cx = PAD + i * (cw + gap)
                out += rect(cx, y, cw, h, fill, ink, 2) + f'<g transform="translate({cx+18:.1f} {y:.1f})">{t}{body}</g>'
                if c.get('mark') is not None:
                    out += mark(cx + cw - 28, y + 28, c['mark'])
            y += h + gap
        self.add(out, y - gap - self.y)

    def table(self, headers, rows, widths=None, first_bold=True, size=18):
        """Cells may be text or one of yes/no/some (drawn as marks)."""
        n = len(headers)
        widths = widths or [INNER / n] * n
        tot = sum(widths)
        widths = [w * INNER / tot for w in widths]
        out, y = '', self.y
        xs = [PAD + sum(widths[:i]) for i in range(n)]

        def cell(val, i, yy, bold, color):
            if val in ('yes', 'no', 'some'):
                return mark(xs[i] + widths[i] / 2, yy + 26, val), 52
            b, h = tblock(xs[i] + 12, yy + 10, val, widths[i] - 24, size, 700 if bold else 400, color)
            return b, h + 22
        hb, hh = [], 0
        marks = [any(len(rw) > i and rw[i] in ('yes', 'no', 'some') for rw in rows) for i in range(n)]
        for i, hd in enumerate(headers):
            if marks[i]:
                b, h = tblock(xs[i] + widths[i] / 2, y + 10, hd, widths[i] - 16, size, 700, '#fff', 'middle')
                h += 22
            else:
                b, h = cell(hd, i, y, True, '#fff')
            hb.append(b)
            hh = max(hh, h)
        out += rect(PAD, y, INNER, hh, C['teal'], None, 0, 10) + ''.join(hb)
        y += hh
        for ri, row in enumerate(rows):
            cb, rh = [], 0
            for i, v in enumerate(row):
                if marks[i] and v and v not in ('yes', 'no', 'some'):
                    b, h = tblock(xs[i] + widths[i] / 2, y + 10, v, widths[i] - 16, size, 400, C['ink'], 'middle')
                    h += 22
                else:
                    b, h = cell(v, i, y, first_bold and i == 0, C['navy'] if i == 0 else C['ink'])
                cb.append((b, h))
                rh = max(rh, h)
            cb = [f'<g transform="translate(0 {(rh-h)/2+1:.1f})">{b}</g>' if b else '' for b, h in cb]
            out += rect(PAD, y, INNER, rh, C['light'] if ri % 2 else '#fff', None, 0, 0)
            out += f'<line x1="{PAD}" y1="{y+rh:.1f}" x2="{W-PAD}" y2="{y+rh:.1f}" stroke="{C["line"]}" stroke-width="1.5"/>'
            out += ''.join(cb)
            y += rh
        out += rect(PAD, self.y, INNER, y - self.y, 'none', C['line'], 2, 10)
        self.add(out, y - self.y)

    def decision(self, nodes, final=None):
        """nodes: (question, yes_result, yes_tone). Answer No moves down to the next question; final = last result."""
        out, y = '', self.y
        qw, rx = 400, PAD + 400 + 70
        rw = W - PAD - rx
        for i, (q, res, *tn) in enumerate(nodes):
            tone = tn[0] if tn else 'green'
            qb, qh = tblock(PAD + 20, y + 10, q, qw - 40, 20, 700, C['navy'])
            fill, ink = TONES[tone]
            rb, rh = tblock(rx + 16, y + 10, res, rw - 32, 18, 600, ink)
            h = max(qh, rh) + 26
            out += rect(PAD, y, qw, h, C['light'], C['teal'], 2) + f'<g transform="translate(0 {(h-qh)/2-8:.1f})">{qb}</g>'
            out += rect(rx, y, rw, h, fill, ink, 2) + f'<g transform="translate(0 {(h-rh)/2-8:.1f})">{rb}</g>'
            out += arrow(PAD + qw + 4, y + h / 2, rx - 4, y + h / 2, C['green'], 3)
            out += text(PAD + qw + 35, y + h / 2 - 9, 'Yes', 16, 700, C['green'], 'middle')
            y += h
            if i < len(nodes) - 1 or final:
                out += arrow(PAD + qw / 2, y + 2, PAD + qw / 2, y + 40, C['red'], 3)
                out += text(PAD + qw / 2 + 14, y + 27, 'No', 16, 700, C['red'])
                y += 42
        if final:
            fb, fh = tblock(PAD + 20, y + 10, final[0], qw - 40, 18, 600, TONES[final[1] if len(final) > 1 else 'gray'][1])
            out += rect(PAD, y, qw, fh + 26, TONES[final[1] if len(final) > 1 else 'gray'][0], TONES[final[1] if len(final) > 1 else 'gray'][1], 2) + fb
            y += fh + 26
        self.add(out, y - self.y)

    def formula(self, parts, size=22):
        """parts: list of (value_label, explanation) boxes and operator strings between them; wraps rows."""
        ops = sum(isinstance(p, str) for p in parts)
        need = [tw(p[0], size, True) + 28 for p in parts if not isinstance(p, str)]
        want = [max(150, w) for w in need]
        room = INNER - ops * 40 - 6 * (len(parts) - 1)
        if sum(want) > room >= sum(max(118, w) for w in need) * 0.9:
            size = size if sum(max(118, w) for w in need) <= room else size - 3
            base = [max(112, tw(p[0], size, True) + 24) for p in parts if not isinstance(p, str)]
            if sum(base) <= room:
                want = [b + (room - sum(base)) / len(base) for b in base]
        elif sum(want) < room:
            want = [w + min(40, (room - sum(want)) / len(want)) for w in want]
        rows, row, x, k = [], [], 0, 0
        for p in parts:
            if isinstance(p, str):
                row.append(('op', p, 40))
                x += 46
            else:
                w = min(INNER, want[k])
                k += 1
                if row and x + w > INNER + 1:
                    tail = [row.pop()] if row[-1][0] == 'op' else []
                    rows.append(row)
                    row, x = tail, 46 * len(tail)
                row.append(('box', p, w))
                x += w + 6
        rows.append(row)
        out, y = '', self.y
        for row in rows:
            h = 58 + 20 * max([len(wrap(p[1], w - 20, 16)) if p[1] else 0 for k_, p, w in row if k_ == 'box'] or [0])
            x = PAD + max(0, (INNER - sum(it[2] for it in row) - 6 * (len(row) - 1)) / 2)
            for kind, p, w in row:
                if kind == 'op':
                    out += text(x + w / 2, y + h / 2 + 10, p, 30, 700, C['teal'], 'middle')
                else:
                    ls = len(wrap(p[1], w - 20, 16)) if p[1] else 0
                    ty = y + (h - (size + ls * 20.8 + (4 if ls else 0))) / 2
                    out += rect(x, y, w, h, C['skyl'], '#0369A1', 2, 10) + text(x + w / 2, ty + size - 3, p[0], size, 700, C['navy'], 'middle')
                    if ls:
                        out += tblock(x + w / 2, ty + size + 2, p[1], w - 20, 16, 400, C['muted'], 'middle')[0]
                x += w + 6
            y += h + 14
        self.add(out, y - 14 - self.y)

    def scale(self, bands, unit_note=None):
        """bands: (label, range_text, color). Vertical list of colored bars (reads well on phones)."""
        out, y = '', self.y
        for lab, rng, col in bands:
            out += rect(PAD, y, 160, 52, col, None, 0, 10)
            out += text(PAD + 80, y + 33, rng, 19, 700, C['navy'], 'middle')
            b, h = tblock(PAD + 180, y, lab, INNER - 180, 20, 600, C['navy'])
            out += f'<g transform="translate(0 {max(0, (52-h)/2)+2:.1f})">{b}</g>'
            y += max(52, h + 12) + 10
        if unit_note:
            b, h = tblock(PAD, y, unit_note, INNER, 17, 400, C['muted'])
            out += b
            y += h
        self.add(out, y - self.y - (0 if unit_note else 10))

    def note(self, s, tone='amber', icon='!'):
        fill, ink = TONES[tone]
        b, h = tblock(PAD + 62, self.y + 12, s, INNER - 80, 18, 500, C['ink'])
        h += 26
        out = rect(PAD, self.y, INNER, h, fill, ink, 2) + circle(PAD + 32, self.y + h / 2, 16, ink) + text(PAD + 32, self.y + h / 2 + 7, icon, 20, 700, '#fff', 'middle') + b
        self.add(out, h)

    def heading(self, s, tone='teal'):
        b, h = tblock(PAD, self.y, s, INNER, 22, 700, TONES[tone][1])
        self.add(b, h, 10)

    def legend(self, items):
        out, x = '', PAD
        for lab, col in items:
            out += rect(x, self.y + 4, 22, 22, col, None, 0, 5) + text(x + 30, self.y + 22, lab, 17, 500, C['muted'])
            x += 46 + tw(lab, 17)
        self.add(out, 28)

    def figure(self, h, draw):
        """Free drawing area: draw(x0, y0) returns svg for a region INNER wide and h tall."""
        self.add(halo(draw(PAD, self.y)), h)


def save(doc, path):
    open(path, 'w', encoding='utf-8').write(doc.svg())
