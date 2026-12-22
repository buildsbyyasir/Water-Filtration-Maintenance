"""Simple illustration pieces (cutaways and cross-sections) built on lib.py."""
from lib import C, rect, circle, text, tblock, arrow, polyarrow, leader, badge, esc, wrap, tw

from materials import ITEMS


def defs_for(body):
    """Only the textures this drawing uses, to keep files small."""
    used = [i for i in ITEMS if f'url(#{i.split(chr(34))[1]})' in body]
    return '<defs>' + ''.join(used) + '</defs>' if used else ''


import lib as _lib
_lib.defs_for = defs_for


def ground(x, y, w, layers, grass=True):
    """layers: (name, height, fill). Returns svg, total height. Labels sit at the right edge."""
    out, yy, names = '', y, []
    for name, h, fill in layers:
        out += f'<rect x="{x}" y="{yy}" width="{w}" height="{h}" fill="{fill}"/>'
        if name:
            names.append((yy + h / 2 + 6, name))
        yy += h
    out += f'<rect x="{x}" y="{y}" width="{w}" height="{yy-y}" fill="url(#deep)"/>'
    for ny, name in names:  # small plate behind the layer name so it reads over the texture
        lw = tw(name, 17, True) + 16
        out += rect(x + w - 6 - lw, ny - 19, lw, 27, '#FFFFFF', None, 0, 6, ' opacity=".88"') + text(x + w - 14, ny, name, 17, 600, C['navy'], 'end')
    if grass:
        out += f'<rect x="{x}" y="{y-7}" width="{w}" height="11" fill="url(#grs)"/>'
        out += f'<path d="{"".join(f"M{gx} {y-6}l{(gx*7)%5-2} -{4+(gx*3)%5}" for gx in range(int(x) + 3, int(x + w) - 2, 6))}" stroke="#5E9C2E" stroke-width="1.6" stroke-linecap="round"/>'
    return out, yy - y


def tank_v(x, y, w, h, layers, top_fill='#E2E8F0', label=None):
    """Vertical pressure vessel cutaway. layers from bottom: (fraction, fill)."""
    P = f'M{x} {y+w*0.35} Q{x} {y} {x+w/2} {y} Q{x+w} {y} {x+w} {y+w*0.35} V{y+h-14} Q{x+w} {y+h} {x+w-14} {y+h} H{x+14} Q{x} {y+h} {x} {y+h-14} Z'
    out = f'<ellipse cx="{x+w/2}" cy="{y+h+2}" rx="{w*0.56:.1f}" ry="6" fill="#0F172A" opacity=".14"/>'
    out += f'<path d="{P}" fill="{top_fill if top_fill != "#E2E8F0" else "#EDF2F6"}"/>'
    yy = y + h - 4
    for frac, fill in layers:
        lh = (h - w * 0.35) * frac
        f2 = 'url(#wat)' if fill == C['water'] else 'url(#salt)' if fill in ('#F1F5F9', '#F8FAFC', '#FFFFFF', '#fff') else fill
        r = min(12, lh / 2) if yy == y + h - 4 else 0
        out += f'<rect x="{x+4}" y="{yy-lh:.1f}" width="{w-8}" height="{lh:.1f}" fill="{f2}" rx="{r:.0f}"/>'
        if r and lh > 26:
            out += f'<rect x="{x+4}" y="{yy-lh:.1f}" width="{w-8}" height="{lh-14:.1f}" fill="{f2}"/>'
        if fill == C['water']:
            out += f'<path d="M{x+4} {yy-lh:.1f}H{x+w-4}" stroke="#E8F7FF" stroke-width="2.5"/>'
        yy -= lh
    out += f'<path d="{P}" fill="url(#cyl)"/><path d="{P}" fill="none" stroke="#334155" stroke-width="2.4"/>'
    if label:
        out += text(x + w / 2, y + h + 26, label, 18, 700, C['navy'], 'middle')
    return out


def septic(x, y, w, h, scum=0.18, sludge=0.25, outlet_drop=0.18, compartments=1, tee=True, filt=False):
    """Buried septic tank cutaway (concrete). Returns svg and a dict of useful y levels."""
    wall = 10
    out = rect(x, y, w, h, '#A8A29E', C['ink'], 2.5, 6)
    ix, iy, iw, ih = x + wall, y + wall, w - 2 * wall, h - 2 * wall
    liquid_top = iy + ih * outlet_drop
    out += f'<rect x="{ix}" y="{iy}" width="{iw}" height="{ih}" fill="#F8FAFC"/>'
    out += f'<rect x="{ix}" y="{liquid_top:.1f}" width="{iw}" height="{iy+ih-liquid_top:.1f}" fill="url(#effg)"/>'
    sc_b = liquid_top + ih * scum
    out += f'<rect x="{ix}" y="{liquid_top:.1f}" width="{iw}" height="{ih*scum:.1f}" fill="url(#scum)"/>'
    sl_t = iy + ih - ih * sludge
    out += f'<rect x="{ix}" y="{sl_t:.1f}" width="{iw}" height="{ih*sludge:.1f}" fill="url(#sludge)"/>'
    if compartments == 2:
        px = ix + iw * 0.66
        out += f'<rect x="{px:.1f}" y="{iy}" width="8" height="{ih-ih*0.35:.1f}" fill="url(#concV)"/>'
    # inlet and outlet pipes + tees/baffles
    py = liquid_top - 14
    out += rect(x - 70, py - 9, 80, 18, '#E2E8F0', C['ink'], 2, 3) + rect(x + w - 10, py + 6 - 9, 80, 18, '#E2E8F0', C['ink'], 2, 3)
    if tee:
        out += f'<rect x="{ix+18}" y="{py-14:.1f}" width="14" height="{ih*0.42:.1f}" fill="#E2E8F0" stroke="{C["ink"]}" stroke-width="2"/>'
        out += f'<rect x="{ix+iw-34}" y="{py-8:.1f}" width="14" height="{ih*0.45:.1f}" fill="#E2E8F0" stroke="{C["ink"]}" stroke-width="2"/>'
    if filt:
        out += f'<rect x="{ix+iw-40}" y="{py-8:.1f}" width="26" height="{ih*0.45:.1f}" fill="url(#hatch)" stroke="{C["ink"]}" stroke-width="2"/>'
    # lids / risers
    for rx in (x + w * 0.18, x + w * 0.70):
        out += rect(rx + 4, y - 38, 52, 38, '#16A34A', C['ink'], 2, 2)
        out += f'<path d="M{rx+4:.1f} {y-26}h52M{rx+4:.1f} {y-14}h52" stroke="#0A5526" stroke-opacity=".6" stroke-width="1.6"/>'
        out += f'<path d="M{rx-2:.1f} {y-37}q32 -14 64 0z" fill="url(#greenH)" stroke="#334155" stroke-width="1.6"/>'
    return out, dict(liquid=liquid_top, scum_bottom=sc_b, sludge_top=sl_t, bottom=iy + ih, inlet_y=py, outlet_y=py + 6, ix=ix, iw=iw)


def house(x, y, w, h, fill='#FFFFFF', door=True, plain=None):
    """Small home; the wall stays plain (white) when a drawing needs to show pipes inside it."""
    roof = h * 0.35
    big = w > 230 if plain is None else plain
    wall = '#FCFBF7' if big else 'url(#siding)'
    out = rect(x, y + roof, w, h - roof, wall, '#334155', 1.8, 0)
    R = f'M{x-12} {y+roof+3} L{x+w/2} {y} L{x+w+12} {y+roof+3} Z'
    out += f'<path d="{R}" fill="url(#roofg)" stroke="#334155" stroke-width="1.8" stroke-linejoin="round"/><path d="{R}" fill="url(#shingle)"/>'
    if door:
        dw, dh = w * 0.16, h * 0.32
        out += rect(x + w * 0.42, y + h - dh, dw, dh, C['teal'], C['ink'], 1.6, 2) + circle(x + w * 0.42 + dw * 0.8, y + h - dh * 0.48, max(1.6, dw * 0.07), '#F5C462')
        if not big:
            for wx in (x + w * 0.12, x + w * 0.68):
                ww, wh, wy = w * 0.2, h * 0.17, y + h - dh * 0.98
                out += f'<rect x="{wx:.1f}" y="{wy:.1f}" width="{ww:.1f}" height="{wh:.1f}" fill="url(#clearH)" stroke="#fff" stroke-width="3"/><rect x="{wx-1.5:.1f}" y="{wy-1.5:.1f}" width="{ww+3:.1f}" height="{wh+3:.1f}" fill="none" stroke="#8A8371" stroke-width="1"/><path d="M{wx+ww/2:.1f} {wy:.1f}v{wh:.1f}M{wx:.1f} {wy+wh/2:.1f}h{ww:.1f}" stroke="#fff" stroke-width="2"/>'
    return out


def toilet(x, y, s=1.0):
    """Side view of a toilet standing on the floor line y, about 130*s wide; the outlet is near x + 62*s."""
    p = lambda dx, dy: f'{x+dx*s:.1f} {y+dy*s:.1f}'
    bowl = (f'M{p(26,-74)} H{x+128*s:.1f} C{p(128,-46)} {p(104,-30)} {p(88,-24)} C{p(84,-14)} {p(88,-6)} {p(92,0)} H{x+34*s:.1f} C{p(38,-14)} {p(34,-30)} {p(26,-44)} Z')
    return (f'<rect x="{x}" y="{y-150*s:.1f}" width="{34*s:.1f}" height="{84*s:.1f}" rx="{5*s:.1f}" fill="url(#pvcV)" stroke="#334155" stroke-width="1.8"/>'
            f'<rect x="{x-3*s:.1f}" y="{y-157*s:.1f}" width="{40*s:.1f}" height="{10*s:.1f}" rx="{4*s:.1f}" fill="url(#pvcH)" stroke="#334155" stroke-width="1.6"/>'
            f'<path d="{bowl}" fill="url(#pvcV)" stroke="#334155" stroke-width="1.8" stroke-linejoin="round"/>'
            f'<rect x="{x+24*s:.1f}" y="{y-82*s:.1f}" width="{107*s:.1f}" height="{9*s:.1f}" rx="{4.5*s:.1f}" fill="url(#pvcH)" stroke="#334155" stroke-width="1.6"/>')


def faucet(x, y, reach=120, h=90):
    """Chrome gooseneck: base at (x, y), spout tip at (x + reach, y - h + 34)."""
    r = reach / 2
    d = f'M{x} {y} V{y-h+r*0.55:.1f} C{x} {y-h-r*0.35:.1f} {x+reach} {y-h-r*0.35:.1f} {x+reach} {y-h+r*0.55:.1f} V{y-h+34}'
    return (f'<path d="{d}" fill="none" stroke="#334155" stroke-width="17"/><path d="{d}" fill="none" stroke="#B9C4D0" stroke-width="13.4"/>'
            f'<path d="{d}" fill="none" stroke="#F6F9FC" stroke-width="4.5" transform="translate(-2.4 0)"/>'
            + rect(x - 18, y - 8, 36, 12, '#CBD5E1', C['ink'], 1.6, 4))


def pipe_h(x, y, length, d=22, fill='#E2E8F0'):
    return rect(x, y - d / 2, length, d, fill, C['ink'], 2, 4)


def pipe_v(x, y, length, d=22, fill='#E2E8F0'):
    return rect(x - d / 2, y, d, length, fill, C['ink'], 2, 4)


def callouts(points, x_text, width, size=18, start_y=None, gap=10, numbered=False):
    """points: (target_x, target_y, label). Labels stacked on the right in order; leader lines to targets."""
    out, y = '', start_y
    for i, (tx, ty, lab) in enumerate(points):
        ly = y if y is not None else ty - 10
        b, h = tblock(x_text + (34 if numbered else 0), ly - size, lab, width - (34 if numbered else 0), size, 600, C['navy'])
        mid = ly - size + h / 2 + 4
        out += leader(tx, ty, x_text - 8, mid) + b
        if numbered:
            out += badge(x_text + 14, mid, i + 1, r=14)
        if y is not None:
            y += h + gap
    return out


def water(x, y, w, h):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#wat)"/><path d="M{x} {y}h{w}" stroke="#E8F7FF" stroke-width="2.5"/>'


def drops(cx, cy, n=3, color=None):
    color = color or C['sky']
    out = ''
    for i in range(n):
        x = cx + (i - (n - 1) / 2) * 18
        out += f'<path d="M{x} {cy-9} q7 10 0 15 q-7 -5 0 -15z" fill="{color}"/>'
    return out


def gauge(cx, cy, r, ticks, needle, lo, hi, marks=()):
    """Round pressure gauge. ticks: values to label; needle value; marks: (value, color, label)."""
    import math
    def ang(v):
        return math.radians(225 - (v - lo) / (hi - lo) * 270)
    out = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#steelR)" stroke="#334155" stroke-width="1.6"/><circle cx="{cx}" cy="{cy}" r="{r-6}" fill="url(#glass)" stroke="#7E8A98" stroke-width="1.2"/>'
    for v in ticks:
        a = ang(v)
        out += f'<line x1="{cx+math.cos(a)*(r-6):.1f}" y1="{cy-math.sin(a)*(r-6):.1f}" x2="{cx+math.cos(a)*(r-18):.1f}" y2="{cy-math.sin(a)*(r-18):.1f}" stroke="{C["ink"]}" stroke-width="3"/>'
        fs, inn = (16, 36) if r >= 70 else (12, 27)
        out += text(cx + math.cos(a) * (r - inn), cy - math.sin(a) * (r - inn) + fs * .36, v, fs, 600, C['ink'], 'middle')
    for v, col, lab in marks:
        a = ang(v)
        out += f'<line x1="{cx+math.cos(a)*(r-4):.1f}" y1="{cy-math.sin(a)*(r-4):.1f}" x2="{cx+math.cos(a)*(r-22):.1f}" y2="{cy-math.sin(a)*(r-22):.1f}" stroke="{col}" stroke-width="6"/>'
    a = ang(needle)
    out += f'<line x1="{cx}" y1="{cy}" x2="{cx+math.cos(a)*(r-26):.1f}" y2="{cy-math.sin(a)*(r-26):.1f}" stroke="{C["red"]}" stroke-width="4" stroke-linecap="round"/>' + circle(cx, cy, 7, C['ink'])
    out += text(cx, cy + r * 0.62, 'psi', 16 if r >= 70 else 12, 600, C['muted'], 'middle')
    return out
