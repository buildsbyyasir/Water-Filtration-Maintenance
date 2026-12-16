"""Small SVG diagram kit for WaterFiltrationMaintenance.com.

Every diagram is 800 px wide (it shows at ~720 px on desktop and ~350 px on phones), with large type,
the site's colors, a <title>/<desc> for screen readers, and no external fonts, images or scripts.
A diagram is a Doc: blocks are stacked top to bottom and the height is worked out at the end.
"""
import html, math

W = 800
PAD = 32
INNER = W - 2 * PAD
DEFS = ''  # set by art.py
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
    """Approximate rendered width of text in px (Inter/Arial)."""
    w = 0
    for ch in str(text):
        if ch in 'il.,:;|!\'’ ':
            w += 0.30
        elif ch in 'mwMW@':
            w += 0.86
        elif ch.isupper() or ch.isdigit():
            w += 0.64
        else:
            w += 0.53
    return w * size * (1.06 if bold else 1.0)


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


def rect(x, y, w, h, fill='#fff', stroke=None, sw=2, r=12, extra=''):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{fill}"{s}{extra}/>'


def circle(cx, cy, r, fill, stroke=None, sw=2):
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


def leader(x1, y1, x2, y2):
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{C["muted"]}" stroke-width="1.6"/>'
            + circle(x1, y1, 4.5, C['teal']))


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
        head, h = tblock(PAD, PAD - 6, self.title, INNER, 28, 700, C['teal'])
        y0 = PAD - 6 + h + 6
        if self.subtitle:
            s, sh = tblock(PAD, y0 - 4, self.subtitle, INNER, 18, 400, C['muted'])
            head += s
            y0 += sh + 2
        head += f'<line x1="{PAD}" y1="{y0+8:.1f}" x2="{W-PAD}" y2="{y0+8:.1f}" stroke="{C["line"]}" stroke-width="2"/>'
        shift = y0 + 30 - PAD
        H = math.ceil(self.y - 22 + shift + PAD)
        body = f'<g transform="translate(0 {shift:.1f})">' + ''.join(self.parts) + '</g>'
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
                f'aria-labelledby="t d"><title id="t">{esc(self.title)}</title><desc id="d">{esc(self.desc)}</desc>'
                f'<style>text{{font-family:Inter,Arial,Helvetica,sans-serif}}</style>{DEFS}'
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
            out += rect(x, y, w, h, fill, ink, 2) + lb + sb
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
            out += rect(x, y, bw, h, fill, ink, 2, 10) + lb + sb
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
        for i, hd in enumerate(headers):
            b, h = cell(hd, i, y, True, '#fff')
            hb.append(b)
            hh = max(hh, h)
        out += rect(PAD, y, INNER, hh, C['teal'], None, 0, 10) + ''.join(hb)
        y += hh
        for ri, row in enumerate(rows):
            cb, rh = [], 0
            for i, v in enumerate(row):
                b, h = cell(v, i, y, first_bold and i == 0, C['navy'] if i == 0 else C['ink'])
                cb.append(b)
                rh = max(rh, h)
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
            out += rect(PAD, y, qw, h, C['light'], C['teal'], 2) + qb
            out += rect(rx, y, rw, h, fill, ink, 2) + rb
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
        out, y, x, rowh = '', self.y, PAD, 0
        items = []
        for p in parts:
            if isinstance(p, str):
                items.append(('op', p, 40, 0))
            else:
                lab, sub = p
                w = min(INNER, max(tw(lab, size, True) + 36, 150))
                sb_lines = wrap(sub, w - 20, 16)
                items.append(('box', p, w, len(sb_lines)))
        for kind, p, w, nl in items:
            if x + w > W - PAD + 1:
                x, y = PAD, y + rowh + 16
                rowh = 0
            if kind == 'op':
                out += text(x + w / 2, y + 44, p, 30, 700, C['teal'], 'middle')
            else:
                h = 70 + nl * 20
                out += rect(x, y, w, h, C['skyl'], '#0369A1', 2, 10)
                out += text(x + w / 2, y + 36, p[0], size, 700, C['navy'], 'middle')
                b, _ = tblock(x + w / 2, y + 42, p[1], w - 20, 16, 400, C['muted'], 'middle')
                out += b
                rowh = max(rowh, h)
            x += w + 8
        self.add(out, y + rowh - self.y)

    def scale(self, bands, unit_note=None):
        """bands: (label, range_text, color). Vertical list of colored bars (reads well on phones)."""
        out, y = '', self.y
        for lab, rng, col in bands:
            out += rect(PAD, y, 160, 52, col, None, 0, 10)
            out += text(PAD + 80, y + 33, rng, 19, 700, C['navy'], 'middle')
            b, h = tblock(PAD + 180, y + 2, lab, INNER - 180, 20, 600, C['navy'])
            out += b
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
        self.add(draw(PAD, self.y), h)


def save(doc, path):
    open(path, 'w', encoding='utf-8').write(doc.svg())
