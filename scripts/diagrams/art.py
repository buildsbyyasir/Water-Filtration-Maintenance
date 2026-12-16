"""Simple illustration pieces (cutaways and cross-sections) built on lib.py."""
from lib import C, rect, circle, text, tblock, arrow, polyarrow, leader, badge, esc, wrap, tw

DEFS = ('<defs>'
        '<pattern id="soil" width="18" height="18" patternUnits="userSpaceOnUse"><rect width="18" height="18" fill="#E7D9C4"/><circle cx="5" cy="6" r="1.4" fill="#B8A07E"/><circle cx="13" cy="13" r="1.1" fill="#B8A07E"/></pattern>'
        '<pattern id="gravel" width="16" height="16" patternUnits="userSpaceOnUse"><rect width="16" height="16" fill="#CBD5E1"/><circle cx="4" cy="5" r="3.2" fill="#94A3B8"/><circle cx="12" cy="11" r="2.6" fill="#94A3B8"/></pattern>'
        '<pattern id="sand" width="10" height="10" patternUnits="userSpaceOnUse"><rect width="10" height="10" fill="#F3E3B5"/><circle cx="3" cy="3" r="1" fill="#D6BC7A"/><circle cx="8" cy="7" r="1" fill="#D6BC7A"/></pattern>'
        '<pattern id="clay" width="20" height="10" patternUnits="userSpaceOnUse"><rect width="20" height="10" fill="#C9A98A"/><path d="M0 5 H20" stroke="#B08E6E" stroke-width="1.4"/></pattern>'
        '<pattern id="rock" width="28" height="18" patternUnits="userSpaceOnUse"><rect width="28" height="18" fill="#CBD5E1"/><path d="M0 9 H28 M14 0 V9 M0 18 V9 M28 18 V9" stroke="#94A3B8" stroke-width="1.4"/></pattern>'
        '<pattern id="aquifer" width="14" height="14" patternUnits="userSpaceOnUse"><rect width="14" height="14" fill="#BAE6FD"/><circle cx="4" cy="5" r="2.4" fill="#7DD3FC"/><circle cx="11" cy="11" r="2" fill="#7DD3FC"/></pattern>'
        '<pattern id="resin" width="12" height="12" patternUnits="userSpaceOnUse"><rect width="12" height="12" fill="#FDE68A"/><circle cx="6" cy="6" r="4" fill="#F59E0B" opacity=".55"/></pattern>'
        '<pattern id="carbon" width="10" height="10" patternUnits="userSpaceOnUse"><rect width="10" height="10" fill="#334155"/><circle cx="3" cy="3" r="1.6" fill="#64748B"/><circle cx="8" cy="7" r="1.3" fill="#64748B"/></pattern>'
        '<pattern id="sludge" width="14" height="14" patternUnits="userSpaceOnUse"><rect width="14" height="14" fill="#8B6F47"/><circle cx="4" cy="4" r="1.6" fill="#6B5233"/><circle cx="10" cy="10" r="1.4" fill="#6B5233"/></pattern>'
        '<pattern id="scum" width="14" height="10" patternUnits="userSpaceOnUse"><rect width="14" height="10" fill="#D6C9A8"/><circle cx="4" cy="5" r="1.8" fill="#C2B08A"/></pattern>'
        '<pattern id="hatch" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="10" height="10" fill="#F1F5F9"/><path d="M0 0 V10" stroke="#CBD5E1" stroke-width="3"/></pattern>'
        '</defs>')
import lib as _lib
_lib.DEFS = DEFS


def ground(x, y, w, layers, grass=True):
    """layers: (name, height, fill). Returns svg, total height. Labels sit at the right edge."""
    out, yy = '', y
    for name, h, fill in layers:
        out += f'<rect x="{x}" y="{yy}" width="{w}" height="{h}" fill="{fill}"/>'
        if name:
            out += text(x + w - 12, yy + h / 2 + 6, name, 17, 600, C['navy'], 'end')
        yy += h
    if grass:
        out += f'<path d="M{x} {y} H{x+w}" stroke="{C["grass"]}" stroke-width="6"/>'
    return out, yy - y


def tank_v(x, y, w, h, layers, top_fill='#E2E8F0', label=None):
    """Vertical pressure vessel cutaway. layers from bottom: (fraction, fill)."""
    out = f'<path d="M{x} {y+w*0.35} Q{x} {y} {x+w/2} {y} Q{x+w} {y} {x+w} {y+w*0.35} V{y+h-14} Q{x+w} {y+h} {x+w-14} {y+h} H{x+14} Q{x} {y+h} {x} {y+h-14} Z" fill="{top_fill}" stroke="{C["ink"]}" stroke-width="3"/>'
    yy = y + h - 4
    for frac, fill in layers:
        lh = (h - w * 0.35) * frac
        out += f'<rect x="{x+4}" y="{yy-lh:.1f}" width="{w-8}" height="{lh:.1f}" fill="{fill}"/>'
        yy -= lh
    out += f'<path d="M{x} {y+w*0.35} Q{x} {y} {x+w/2} {y} Q{x+w} {y} {x+w} {y+w*0.35} V{y+h-14} Q{x+w} {y+h} {x+w-14} {y+h} H{x+14} Q{x} {y+h} {x} {y+h-14} Z" fill="none" stroke="{C["ink"]}" stroke-width="3"/>'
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
    out += f'<rect x="{ix}" y="{liquid_top:.1f}" width="{iw}" height="{iy+ih-liquid_top:.1f}" fill="{C["effl"]}"/>'
    sc_b = liquid_top + ih * scum
    out += f'<rect x="{ix}" y="{liquid_top:.1f}" width="{iw}" height="{ih*scum:.1f}" fill="url(#scum)"/>'
    sl_t = iy + ih - ih * sludge
    out += f'<rect x="{ix}" y="{sl_t:.1f}" width="{iw}" height="{ih*sludge:.1f}" fill="url(#sludge)"/>'
    if compartments == 2:
        px = ix + iw * 0.66
        out += f'<rect x="{px:.1f}" y="{iy}" width="8" height="{ih-ih*0.35:.1f}" fill="#A8A29E"/>'
    # inlet and outlet pipes + tees/baffles
    py = liquid_top - 14
    out += rect(x - 70, py - 9, 80, 18, '#E2E8F0', C['ink'], 2, 3) + rect(x + w - 10, py + 6 - 9, 80, 18, '#E2E8F0', C['ink'], 2, 3)
    if tee:
        out += f'<rect x="{ix+18}" y="{py-14:.1f}" width="14" height="{ih*0.42:.1f}" fill="#E2E8F0" stroke="{C["ink"]}" stroke-width="2"/>'
        out += f'<rect x="{ix+iw-34}" y="{py-8:.1f}" width="14" height="{ih*0.45:.1f}" fill="#E2E8F0" stroke="{C["ink"]}" stroke-width="2"/>'
    if filt:
        out += f'<rect x="{ix+iw-40}" y="{py-8:.1f}" width="26" height="{ih*0.45:.1f}" fill="url(#hatch)" stroke="{C["ink"]}" stroke-width="2"/>'
    # lids / risers
    out += rect(x + w * 0.18, y - 44, 60, 44, '#D6D3D1', C['ink'], 2, 3) + rect(x + w * 0.70, y - 44, 60, 44, '#D6D3D1', C['ink'], 2, 3)
    return out, dict(liquid=liquid_top, scum_bottom=sc_b, sludge_top=sl_t, bottom=iy + ih, inlet_y=py, outlet_y=py + 6, ix=ix, iw=iw)


def house(x, y, w, h, fill='#FFFFFF', door=True):
    roof = h * 0.35
    return (f'<path d="M{x-10} {y+roof} L{x+w/2} {y} L{x+w+10} {y+roof} Z" fill="#CBD5E1" stroke="{C["ink"]}" stroke-width="2.5"/>'
            + rect(x, y + roof, w, h - roof, fill, C['ink'], 2.5, 0)
            + (rect(x + w * 0.42, y + h - h * 0.32, w * 0.16, h * 0.32, C['teal'], None, 0, 2) if door else ''))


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
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{C["water"]}"/>'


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
    out = circle(cx, cy, r, '#fff', C['ink'], 4)
    for v in ticks:
        a = ang(v)
        out += f'<line x1="{cx+math.cos(a)*(r-6):.1f}" y1="{cy-math.sin(a)*(r-6):.1f}" x2="{cx+math.cos(a)*(r-18):.1f}" y2="{cy-math.sin(a)*(r-18):.1f}" stroke="{C["ink"]}" stroke-width="3"/>'
        out += text(cx + math.cos(a) * (r - 36), cy - math.sin(a) * (r - 36) + 6, v, 16, 600, C['ink'], 'middle')
    for v, col, lab in marks:
        a = ang(v)
        out += f'<line x1="{cx+math.cos(a)*(r-4):.1f}" y1="{cy-math.sin(a)*(r-4):.1f}" x2="{cx+math.cos(a)*(r-22):.1f}" y2="{cy-math.sin(a)*(r-22):.1f}" stroke="{col}" stroke-width="6"/>'
    a = ang(needle)
    out += f'<line x1="{cx}" y1="{cy}" x2="{cx+math.cos(a)*(r-26):.1f}" y2="{cy-math.sin(a)*(r-26):.1f}" stroke="{C["red"]}" stroke-width="4" stroke-linecap="round"/>' + circle(cx, cy, 7, C['ink'])
    out += text(cx, cy + r * 0.55, 'psi', 16, 600, C['muted'], 'middle')
    return out
