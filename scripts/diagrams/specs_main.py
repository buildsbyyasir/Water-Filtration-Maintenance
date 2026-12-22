"""The diagrams used across the whole site (hubs, tools and many guides)."""
import math
from reg import main_diagram
from lib import C, PAD, INNER, W, rect, circle, text, tblock, arrow, polyarrow, badge, leader, tw
from art import ground, tank_v, septic, house, pipe_h, pipe_v, callouts, water, drops, gauge, toilet, faucet

X = PAD


def keys(d, items, cols=2, tone=None):
    """Numbered legend under a drawing: (label, explanation). Two columns, large type."""
    gap = 26
    cw = (INNER - gap * (cols - 1)) / cols
    y0, out, y = d.y, '', d.y
    rows = -(-len(items) // cols)
    for r in range(rows):
        hs = []
        for c in range(cols):
            k = c * rows + r
            if k >= len(items):
                continue
            lab, sub = items[k]
            bx = X + c * (cw + gap)
            b1, h1 = tblock(bx + 42, y, lab, cw - 42, 18, 700, C['navy'])
            b2, h2 = tblock(bx + 42, y + h1, sub, cw - 42, 16, 400, C['muted']) if sub else ('', 0)
            out += badge(bx + 16, y + 14, k + 1, tone or C['accent'], 15) + b1 + b2
            hs.append(h1 + h2)
        y += max(hs + [30]) + 12
    d.add(out, y - 12 - y0)


def tube(pts, col, w=9):
    p = 'M' + ' L'.join(f'{a} {b}' for a, b in pts)
    return (f'<path d="{p}" fill="none" stroke="#334155" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'
            f'<path d="{p}" fill="none" stroke="{col}" stroke-width="{w-3}" stroke-linejoin="round" stroke-linecap="round"/>')


BLUE, RED, GREENT, GRAY = '#38A9E4', '#E0574B', '#5DBB73', '#8B98A7'


def valve_head(cx, y, w=70, display=True):
    o = rect(cx - w / 2, y, w, 34, '#334155', C['ink'], 1.8, 8)
    if display:
        o += f'<rect x="{cx-w*0.24:.1f}" y="{y+8}" width="{w*0.48:.1f}" height="13" rx="2" fill="#BFE3F2"/>'
    return o + rect(cx - w * 0.2, y + 32, w * 0.4, 12, '#475569', C['ink'], 1.4, 2)


def housing(x, y, w, h, media='#F1F5F9'):
    """Filter housing with a dark cap and a clear sump showing the cartridge."""
    return (rect(x + 4, y + 20, w - 8, h - 20, '#E0F2FE', C['ink'], 2, 12)
            + f'<rect x="{x+w*0.28:.1f}" y="{y+30}" width="{w*0.44:.1f}" height="{h-44}" rx="4" fill="{media}" stroke="#7E8A98" stroke-width="1"/>'
            + rect(x, y, w, 24, '#334155', C['ink'], 1.8, 5))


def pump(cx, y, w, h):
    return rect(cx - w / 2, y, w, h, '#94A3B8', C['ink'], 1.8, 5) + f'<rect x="{cx-w/2+2:.1f}" y="{y+h*0.42:.1f}" width="{w-4}" height="{h*0.14:.1f}" fill="url(#hatch)"/>'


def marks(pts, tone=None):
    return ''.join(badge(px, py, n + 1, tone or C['accent'], 15) for n, (px, py) in enumerate(pts))


@main_diagram('aquifer-types-cross-section')
def _(d):
    def draw(x, y):
        o, h = ground(x, y + 70, INNER, [('Unsaturated zone', 90, 'url(#soil)'), ('Unconfined aquifer', 120, 'url(#aquifer)'), ('Confining layer', 62, 'url(#clay)'),
                                         ('Confined aquifer', 120, 'url(#aquifer)'), ('Bedrock', 46, 'url(#rock)')])
        o += f'<path d="M{x} {y+160} H{x+INNER}" stroke="#0B5C86" stroke-width="3.5" stroke-dasharray="10 7"/>' + text(x + 14, y + 184, 'Water table', 17, 700, '#0B5C86')
        for k in (40, 90, 140):
            o += arrow(x + k, y + 8, x + k, y + 58, C['sky'], 4)
        o += text(x + 160, y + 22, 'Rain and snowmelt', 17, 700, '#0369A1')
        for wx, dep, lab in ((x + 250, 190, 'Shallow well'), (x + 430, 350, 'Deeper well')):
            o += pipe_v(wx, y + 46, dep, 22) + rect(wx - 16, y + 38, 32, 12, '#475569', C['ink'], 1.6, 3)
            o += rect(wx - 11, y + 46 + dep - 54, 22, 54, 'url(#hatch)', C['ink'], 1.4, 2)
        o += text(x + 250, y + 28 + 124, 'Shallow well', 16, 700, C['navy'], 'middle') + text(x + 430, y + 28 + 124, 'Deeper well', 16, 700, C['navy'], 'middle')
        return o
    d.figure(510, draw)
    d.cards([dict(title='Unconfined aquifer', text='Open to recharge from above. Fast to refill, and easier to pollute from the surface.', tone='sky'),
             dict(title='Confined aquifer', text='Under pressure below clay or dense rock. Recharged far away; the well is cased through the confining layer.', tone='teal')])


@main_diagram('building-sewer-cleanout')
def _(d):
    def draw(x, y):
        o = f'<rect x="{x}" y="{y+210}" width="{INNER}" height="190" fill="url(#soil)"/><rect x="{x}" y="{y+210}" width="{INNER}" height="190" fill="url(#deep)"/><path d="M{x} {y+210} H{x+INNER}" stroke="{C["grass"]}" stroke-width="6"/>'
        o += house(x + 16, y + 24, 250, 188, door=False)
        o += rect(x + 16, y + 212, 250, 70, '#D6D3D1', C['ink'], 1.8, 0) + f'<rect x="{x+26}" y="{y+214}" width="230" height="58" fill="#F3EEE4"/>'
        o += toilet(x + 60, y + 210, 0.5) + rect(x + 178, y + 158, 60, 20, '#F1F5F9', C['ink'], 1.8, 5) + rect(x + 200, y + 178, 16, 32, '#F1F5F9', C['ink'], 1.6, 2)
        pvc = '#F1F5F9'
        o += pipe_v(x + 150, y + 4, 250, 14, pvc)
        o += pipe_v(x + 93, y + 208, 42, 14, pvc) + pipe_v(x + 208, y + 208, 48, 14, pvc)
        o += f'<g transform="rotate(4 {x+80} {y+254})">' + pipe_h(x + 80, y + 254, 570, 22, pvc) + '</g>'
        o += pipe_v(x + 330, y + 190, 82, 18, pvc) + rect(x + 316, y + 178, 28, 16, pvc, C['ink'], 1.8, 4)
        o += rect(x + 620, y + 270, 100, 84, '#A8A29E', C['ink'], 2, 42) + circle(x + 670, y + 312, 30, '#475569', C['ink'])
        o += f'<path d="M{x+430} {y+214} q14 30 4 52 M{x+434} {y+214} q-4 34 14 56 M{x+440} {y+214} q22 24 14 60" stroke="#7A5427" stroke-width="4" fill="none" stroke-linecap="round"/>'
        o += marks([(x + 150, y + 40), (x + 120, y + 274), (x + 330, y + 160), (x + 446, y + 300), (x + 550, y + 262), (x + 670, y + 250)])
        return o
    d.figure(400, draw)
    keys(d, [('Vent stack', 'Lets air in so drains flow freely'), ('Building drain', 'Collects every fixture in the house'), ('Exterior cleanout', 'Access for snaking and a camera'),
             ('Common failure points', 'Roots, sags, cracks, offset joints'), ('Building sewer (lateral)', 'Often the owner’s job; check your utility'), ('City main or septic tank', 'On septic, the pipe ends at the tank inlet')])


@main_diagram('conventional-septic-system-cross-section')
def _(d):
    def draw(x, y):
        o, _h = ground(x, y + 120, INNER, [('', 300, 'url(#soil)')])
        o += house(x + 6, y + 14, 118, 106)
        s, L = septic(x + 176, y + 190, 270, 180, 0.13, 0.22, 0.2)
        o += pipe_v(x + 78, y + 118, 100, 16, '#F1F5F9')
        o += f'<g transform="rotate(3 {x+78} {y+210})">' + pipe_h(x + 70, y + 208, 80, 18, '#F1F5F9') + '</g>'
        o += s
        o += rect(x + 398, L['outlet_y'] - 6, 26, 74, 'url(#hatch)', C['ink'], 1.8, 3)
        for rx in (x + 176 + 270 * 0.18, x + 176 + 270 * 0.70):   # risers up to grade
            o += rect(rx + 4, y + 116, 52, 40, '#16A34A', C['ink'], 1.8, 2) + f'<path d="M{rx-2:.1f} {y+117}q32 -14 64 0z" fill="url(#greenH)" stroke="#334155" stroke-width="1.6"/>'
        oy = L['outlet_y']
        o += rect(x + 502, oy - 24, 54, 50, '#D6D3D1', C['ink'], 2, 5)
        for k in range(3):
            bx = x + 586 + k * 50
            o += f'<rect x="{bx}" y="{oy-6:.0f}" width="40" height="70" fill="url(#gravel)" stroke="#5B626B" stroke-width="1.2"/>' + circle(bx + 20, oy + 14, 9, '#F1F5F9', C['ink'], 1.8)
            o += arrow(bx + 20, oy + 70, bx + 20, oy + 120, C['green'], 3.5)
        o += f'<path d="M{x+556} {oy:.0f} H{x+706}" stroke="#334155" stroke-width="9"/><path d="M{x+556} {oy:.0f} H{x+706}" stroke="#E8EDF2" stroke-width="5.5"/>'
        o += text(x + 306, L['scum_bottom'] - 6, 'Scum', 16, 700, C['navy'], 'middle') + text(x + 306, (L['scum_bottom'] + L['sludge_top']) / 2 + 6, 'Clear effluent', 17, 700, C['navy'], 'middle') + text(x + 306, L['sludge_top'] + 26, 'Sludge', 16, 700, C['navy'], 'middle')
        o += marks([(x + 112, y + 188), (x + 222, y + 292), (x + 338, y + 128), (x + 438, y + 290), (x + 529, oy - 44), (x + 655, oy - 34)])
        return o
    d.figure(420, draw)
    keys(d, [('House sewer', 'All household wastewater, by gravity'), ('Inlet baffle', 'Slows the flow and directs it down'), ('Risers and secured lids', 'Access at grade; never enter a tank'),
             ('Outlet baffle and filter', 'Hold solids back; the filter needs cleaning'), ('Distribution box', 'Splits effluent evenly to the trenches'), ('Drain field trenches', 'Pipe in gravel; the soil does the treatment')])


@main_diagram('deionization-two-bed')
def _(d):
    def draw(x, y):
        o = tube([(x, y + 34), (x + 110, y + 34)], BLUE, 12) + tube([(x + 190, y + 34), (x + 386, y + 34)], BLUE, 12) + tube([(x + 466, y + 34), (x + 560, y + 34)], GREENT, 12)
        for cx, med, a, b in ((x + 150, 'url(#resin)', 'Cation resin', 'Swaps Ca²⁺, Mg²⁺, Na⁺ for H⁺'), (x + 426, 'url(#anion)', 'Anion resin', 'Swaps Cl⁻, SO₄²⁻, NO₃⁻ for OH⁻')):
            o += tank_v(cx - 56, y + 48, 112, 250, [(0.76, med)]) + valve_head(cx, y + 16, 84, False)
            o += text(cx, y + 330, a, 19, 700, C['navy'], 'middle') + text(cx, y + 354, b, 16, 500, C['ink'], 'middle')
        o += text(x, y + 14, 'Feed water', 17, 700, '#0369A1') + arrow(x + 14, y + 58, x + 74, y + 58, C['sky'], 4)
        o += rect(x + 560, y + 6, 176, 96, '#DCFCE7', '#15803D', 2, 12) + text(x + 648, y + 38, 'Deionized water', 18, 700, '#15803D', 'middle') + text(x + 648, y + 62, 'H⁺ + OH⁻ → H₂O', 16, 600, C['ink'], 'middle') + text(x + 648, y + 86, 'Very low ions', 16, 500, C['ink'], 'middle')
        return o
    d.figure(364, draw)
    d.note('DI removes dissolved ions only: not bacteria, most organics or particles. Mixed-bed units combine both resins in one tank.', 'sky', 'i')


@main_diagram('drain-field-gravel-vs-chamber')
def _(d):
    half = (INNER - 24) / 2

    def draw(x, y):
        o = ''
        for i, t in enumerate(('A · Gravel trench', 'B · Gravelless chamber')):
            bx = x + i * (half + 24)
            cx = bx + half / 2
            g, _h = ground(bx, y + 44, half, [('', 300, 'url(#soil)'), ('', 44, 'url(#aquifer)')])
            o += text(cx, y + 20, t, 19, 700, C['navy'], 'middle') + g
            o += f'<rect x="{cx-86}" y="{y+50}" width="172" height="66" fill="#A98B61" opacity=".55"/>'
            if i == 0:
                o += f'<rect x="{cx-86}" y="{y+116}" width="172" height="100" fill="url(#gravel)"/><path d="M{cx-88} {y+115} h176" stroke="{C["purple"]}" stroke-width="5"/>' + circle(cx, y + 152, 20, '#F1F5F9', C['ink'], 2)
                o += circle(cx - 8, y + 163, 2.6, C['ink']) + circle(cx + 8, y + 163, 2.6, C['ink'])
            else:
                o += f'<path d="M{cx-86} {y+216} V{y+170} Q{cx-80} {y+116} {cx} {y+116} Q{cx+80} {y+116} {cx+86} {y+170} V{y+216} Z" fill="#EFE6D6" stroke="#1F2937" stroke-width="7"/>'
                o += ''.join(f'<path d="M{cx+s*88} {y+176+k*12} h{s*-8}" stroke="#F8FAFC" stroke-width="3"/>' for s in (-1, 1) for k in range(3)) + circle(cx, y + 150, 18, '#F1F5F9', C['ink'], 2)
            for k in (-50, 0, 50):
                o += arrow(cx + k, y + 224, cx + k, y + 292, C['green'], 4)
            o += f'<path d="M{bx+18} {y+220} V{y+340}" stroke="{C["red"]}" stroke-width="3"/><path d="M{bx+10} {y+220}h16M{bx+10} {y+342}h16" stroke="{C["red"]}" stroke-width="3"/>'
            o += text(bx + 10, y + 372, 'Seasonal high water table', 16, 700, '#0B5C86')
            o += ''.join(badge(px, py, n, C['accent'], 15) for n, px, py in (((1, cx - 60, y + 84), (2, cx + 106, y + 116), (3, cx + 40, y + 152), (5, cx + 82, y + 262), (6, bx + 40, y + 300)) if i == 0 else
                                                                         ((1, cx - 60, y + 84), (4, cx + 106, y + 150), (5, cx + 82, y + 262), (6, bx + 40, y + 300))))
        return o
    d.figure(390, draw)
    keys(d, [('Backfill, topsoil and grass', 'Shallow roots only'), ('Barrier fabric', 'Keeps soil out of the gravel'), ('Perforated pipe', 'Bedded in washed gravel'),
             ('Open-bottom chamber', 'Plastic arch; no gravel needed'), ('Unsaturated soil', 'Filters and treats the effluent'), ('Separation distance', 'Set by local code')])


@main_diagram('five-stage-reverse-osmosis-flow')
def _(d):
    def draw(x, y):
        o = tube([(x + 6, y + 176), (x + 6, y + 122), (x + 50, y + 122)], BLUE) + rect(x - 8, y + 172, 30, 34, '#E8A33D', C['ink'], 1.8, 5)
        for k, med in enumerate(('#FFFFFF', 'url(#carbon)', '#2B3440')):
            hx = x + 50 + k * 96
            o += housing(hx, y + 108, 74, 190, med)
            if k:
                o += tube([(hx - 22, y + 122), (hx, y + 122)], BLUE)
        o += tube([(x + 316, y + 122), (x + 344, y + 122), (x + 344, y + 52), (x + 366, y + 52)], BLUE)
        o += rect(x + 376, y + 26, 214, 52, '#F1F5F9', C['ink'], 2, 16) + rect(x + 364, y + 20, 28, 64, '#CBD5E1', C['ink'], 2, 7) + rect(x + 576, y + 20, 28, 64, '#CBD5E1', C['ink'], 2, 7)
        o += ''.join(f'<path d="M{x+404+k*20} {y+30} q9 22 0 44" stroke="#9FB0C0" stroke-width="2" fill="none"/>' for k in range(9))
        o += tube([(x + 420, y + 78), (x + 420, y + 330), (x + 356, y + 330)], '#D5803B') + rect(x + 406, y + 190, 28, 40, '#334155', C['ink'], 1.6, 4)
        o += f'<path d="M{x+356} {y+312} v36" stroke="#334155" stroke-width="26"/><path d="M{x+356} {y+300} v62" stroke="#E8EDF2" stroke-width="18"/>'
        o += tube([(x + 604, y + 52), (x + 640, y + 52), (x + 640, y + 128), (x + 560, y + 128), (x + 560, y + 176)], GREENT)
        o += tank_v(x + 506, y + 188, 108, 150, [(0.52, C['water'])]) + rect(x + 548, y + 172, 24, 20, '#94A3B8', C['ink'], 1.8, 3)
        o += tube([(x + 640, y + 128), (x + 672, y + 128)], GREENT) + rect(x + 670, y + 98, 40, 112, '#F1F5F9', C['ink'], 2, 14) + f'<rect x="{x+680}" y="{y+116}" width="20" height="76" rx="4" fill="url(#carbon)"/>'
        o += tube([(x + 690, y + 98), (x + 690, y + 74)], GREENT) + f'<rect x="{x+646}" y="{y+64}" width="98" height="12" rx="3" fill="url(#concH)" stroke="#334155" stroke-width="1.2"/>'
        o += f'<path d="M{x+690} {y+64} V{y+20} q0 -20 20 -20 h4 q18 0 18 18 v8" fill="none" stroke="#334155" stroke-width="10"/><path d="M{x+690} {y+64} V{y+20} q0 -20 20 -20 h4 q18 0 18 18 v8" fill="none" stroke="#C6D0DB" stroke-width="6.5"/>'
        for px, py, n in ((x + 87, y + 86, 1), (x + 183, y + 86, 2), (x + 279, y + 86, 3), (x + 484, y + 8, 4), (x + 728, y + 154, 5)):
            o += badge(px, py, n, C['accent'], 16)
        o += text(x - 6, y + 236, 'Cold', 16, 700, C['navy']) + text(x - 6, y + 254, 'feed', 16, 700, C['navy']) + text(x + 330, y + 334, 'Drain', 16, 700, C['navy'], 'end') + text(x + 560, y + 362, 'Storage tank', 16, 700, C['navy'], 'middle')
        o += text(x + 398, y + 206, 'Flow', 15, 700, C['ink'], 'end') + text(x + 398, y + 223, 'restrictor', 15, 700, C['ink'], 'end')
        return o
    d.figure(368, draw)
    d.legend([('Feed water', BLUE), ('Treated water (permeate)', GREENT), ('Concentrate to drain', '#D5803B')])
    keys(d, [('Sediment pre-filter', 'Sand, rust and grit'), ('Granular carbon (GAC)', 'Chlorine, taste and odor'), ('Carbon block', 'Finer polish; protects the membrane'),
             ('RO membrane', 'Splits water into permeate and concentrate'), ('Post-carbon filter', 'Final taste polish before the faucet'), ])
    d.note('Stage count, order and media vary by model. Follow the maker’s installation manual.', 'sky', 'i')


@main_diagram('french-drain-cross-section')
def _(d):
    def draw(x, y):
        o = f'<path d="M{x} {y+40} L{x+INNER} {y+84} V{y+400} H{x} Z" fill="url(#soil)"/><path d="M{x} {y+40} L{x+INNER} {y+84} V{y+400} H{x} Z" fill="url(#deep)"/>'
        T = f'M{x+230} {y+54} L{x+246} {y+350} H{x+450} L{x+466} {y+68} Z'
        o += f'<path d="{T}" fill="#A98B61"/><path d="M{x+234} {y+128} L{x+246} {y+350} H{x+450} L{x+462} {y+128} Z" fill="url(#gravel)" stroke="#1F2937" stroke-width="6" stroke-linejoin="round"/>'
        o += circle(x + 348, y + 292, 42, '#334155', C['ink'], 2) + circle(x + 348, y + 292, 32, '#F1F5F9', C['ink'], 1.6)
        o += ''.join(circle(x + 348 + 37 * math.cos(math.radians(a)), y + 292 + 37 * math.sin(math.radians(a)), 3.4, '#F8FAFC') for a in (30, 60, 90, 120, 150))
        o += f'<path d="M{x+318} {y+304} q30 12 60 0 q-6 20 -30 20 q-24 0 -30 -20z" fill="url(#wat)"/>'
        o += f'<path d="M{x} {y+38} L{x+INNER} {y+82}" stroke="url(#grs)" stroke-width="12"/><path d="M{x} {y+38} L{x+INNER} {y+82}" stroke="#5E9C2E" stroke-width="12"/>'
        for a, b in (((x + 60, y + 130), (x + 226, y + 230)), ((x + 90, y + 230), (x + 232, y + 300)), ((x + 620, y + 160), (x + 470, y + 240)), ((x + 610, y + 260), (x + 464, y + 310))):
            o += arrow(*a, *b, C['sky'], 5)
        o += marks([(x + 348, y + 100), (x + 250, y + 170), (x + 410, y + 200), (x + 348, y + 292), (x + 120, y + 130)])
        return o
    d.figure(400, draw)
    keys(d, [('Topsoil or sod', 'Caps the trench'), ('Filter fabric', 'Keeps soil out of the gravel'), ('Washed gravel', 'Water moves through it faster than through soil'),
             ('Perforated pipe', 'Sloped all the way to a safe outlet'), ('Groundwater and runoff', 'Seeps toward the trench')])
    d.note('Never route drainage onto or across a septic drain field. Check local permits and call 811 before digging.', 'amber', '!')


@main_diagram('ion-exchange-softener-regeneration-cycle')
def _(d):
    names = ('Service', 'Backwash', 'Brine draw', 'Rinse', 'Brine refill')

    def draw(x, y):
        o, w = '', INNER / 5
        for i, n in enumerate(names):
            bx = x + i * w
            o += rect(bx + 3, y, w - 6, 344, '#F8FAFC', C['line'], 2, 10) + badge(bx + 24, y + 26, i + 1, C['teal'], 14) + text(bx + 44, y + 32, n, 16, 700, C['navy'])
            tx = bx + 16
            o += tank_v(tx, y + 104, 62, 222, [(0.72 if i != 1 else 0.88, 'url(#resin)')]) + rect(tx + 27, y + 108, 8, 206, '#F1F5F9', C['ink'], 1.2, 2) + valve_head(tx + 31, y + 72, 56)
            o += rect(bx + 90, y + 214, 46, 112, '#334155', C['ink'], 1.8, 5)
            lvl = {4: 66}.get(i, 46)
            o += f'<rect x="{bx+95}" y="{y+226}" width="36" height="60" fill="url(#salt)"/><rect x="{bx+95}" y="{y+320-lvl}" width="36" height="{lvl}" fill="#4AA6D6" opacity=".72"/>'
            o += f'<path d="M{tx+59} {y+88} H{bx+113} V{y+216}" fill="none" stroke="{ {2: "#D5803B", 4: BLUE}.get(i, "#B7C1CC")}" stroke-width="5"/>'
            a = tx + 14
            if i in (0, 3):
                o += arrow(a, y + 170, a, y + 280, '#0B6FA4', 5) + arrow(tx + 31, y + 280, tx + 31, y + 176, '#0D7A3B' if i == 0 else '#5B6673', 4)
            elif i == 1:
                o += arrow(a, y + 280, a, y + 160, '#0B6FA4', 5) + arrow(tx + 48, y + 280, tx + 48, y + 160, '#0B6FA4', 5)
            elif i == 2:
                o += arrow(a, y + 170, a, y + 280, '#9A3412', 5) + arrow(tx + 48, y + 170, tx + 48, y + 280, '#9A3412', 5)
            o += text(bx + w / 2, y + 60, ('Soft water out', 'To drain', 'To drain', 'To drain', 'Water to tank')[i], 14, 700, ('#15803D', '#475569', '#475569', '#475569', '#0369A1')[i], 'middle')
        return o
    d.figure(344, draw)
    d.steps([('Service', 'Hard water flows down through the resin. Beads swap sodium for calcium and magnesium; soft water rises up the riser to the house.'),
             ('Backwash', 'Flow reverses up through the bed, loosens it and flushes sediment to the drain.'),
             ('Brine draw', 'Salt brine passes slowly down. Its sodium pushes hardness off the beads and out to the drain.'),
             ('Rinse', 'Fresh water rinses out brine and hardness and settles the resin.'),
             ('Brine refill', 'A measured amount of water returns to the brine tank for next time.')], arrows=False)
    d.note('Typical downflow-brine sequence. Order, times and names vary by valve; the valve manual is the reference.', 'sky', 'i')


@main_diagram('point-of-use-filter-types')
def _(d):
    gap, cw, ch = 16, (INNER - 32) / 3, 268

    def pitcher(cx, y):
        o = f'<path d="M{cx+38} {y+38} q46 4 40 58 q-4 34 -46 36" fill="none" stroke="#334155" stroke-width="13"/><path d="M{cx+38} {y+38} q46 4 40 58 q-4 34 -46 36" fill="none" stroke="#E8EDF2" stroke-width="9"/>'
        o += f'<path d="M{cx-58} {y+14} L{cx-46} {y+6} H{cx+44} L{cx+34} {y+158} q-1 8 -10 8 H{cx-36} q-9 0 -10 -8 Z" fill="url(#clearV)" stroke="#334155" stroke-width="2"/>'
        o += f'<path d="M{cx-45} {y+96} H{cx+37} L{cx+33} {y+156} q-1 6 -8 6 H{cx-35} q-8 0 -8 -6 Z" fill="url(#wat)"/>'
        return o + rect(cx - 24, y + 24, 44, 66, '#F1F5F9', C['ink'], 1.8, 6) + f'<rect x="{cx-17}" y="{y+40}" width="30" height="40" fill="url(#carbon)"/>' + rect(cx - 52, y - 2, 100, 14, '#0EA5E9', C['ink'], 1.8, 6)

    def fmount(cx, y):
        o = faucet(cx - 56, y + 158, 84, 148)
        o += rect(cx + 14, y + 44, 30, 24, '#CBD5E1', C['ink'], 1.8, 4) + rect(cx + 40, y + 18, 48, 78, '#F1F5F9', C['ink'], 1.8, 12) + f'<rect x="{cx+49}" y="{y+30}" width="30" height="52" rx="4" fill="url(#carbon)"/>'
        return o + arrow(cx + 64, y + 100, cx + 64, y + 146, C['sky'], 5) + rect(cx - 96, y + 158, 190, 10, '#D6D3D1', C['ink'], 1.4, 3)

    def counter(cx, y):
        o = rect(cx - 96, y + 158, 190, 10, '#D6D3D1', C['ink'], 1.4, 3) + rect(cx - 36, y + 26, 74, 132, '#F1F5F9', C['ink'], 2, 16) + f'<rect x="{cx-22}" y="{y+52}" width="46" height="80" rx="6" fill="url(#carbon)"/>'
        o += f'<path d="M{cx+36} {y+44} h22 q12 0 12 12 v18" fill="none" stroke="#334155" stroke-width="10"/><path d="M{cx+36} {y+44} h22 q12 0 12 12 v18" fill="none" stroke="#C6D0DB" stroke-width="6.5"/>'
        o += f'<path d="M{cx+56} {y+112} h28 l-4 46 h-20 z" fill="url(#clearV)" stroke="#334155" stroke-width="1.6"/><path d="M{cx-36} {y+140} C{cx-70} {y+150} {cx-60} {y+60} {cx-92} {y+40}" fill="none" stroke="#38A9E4" stroke-width="6"/>'
        return o

    def under(cx, y):
        o = rect(cx - 96, y + 40, 192, 128, '#FBF6EC', C['ink'], 1.8, 3) + rect(cx - 102, y + 30, 204, 12, '#D6D3D1', C['ink'], 1.4, 3)
        o += faucet(cx + 40, y + 30, 40, 44)
        for k in range(2):
            o += housing(cx - 66 + k * 54, y + 62, 44, 92, ('#FFFFFF', 'url(#carbon)')[k])
        return o + tube([(cx - 82, y + 160), (cx - 82, y + 74), (cx - 66, y + 74)], BLUE, 6) + tube([(cx + 32, y + 74), (cx + 40, y + 74), (cx + 40, y + 42)], GREENT, 6)

    def fridge(cx, y):
        o = rect(cx - 52, y - 4, 104, 172, '#CBD5E1', C['ink'], 2, 8) + f'<path d="M{cx} {y-2} V{y+166}" stroke="#334155" stroke-width="2"/>'
        o += rect(cx - 40, y + 44, 28, 44, '#334155', C['ink'], 1.6, 4) + f'<path d="M{cx-31} {y+58} h10 l-2 18 h-6z" fill="url(#clearV)"/><path d="M{cx-7} {y+30} v70 M{cx+7} {y+30} v70" stroke="#5D6878" stroke-width="4" stroke-linecap="round"/>'
        return o + rect(cx + 18, y + 8, 24, 46, '#F1F5F9', C['ink'], 1.6, 6) + f'<rect x="{cx+18}" y="{y+18}" width="24" height="8" fill="#0EA5E9"/>'

    def shower(cx, y):
        o = rect(cx - 92, y + 6, 14, 50, '#94A3B8', C['ink'], 1.6, 3) + f'<path d="M{cx-78} {y+30} h54 q18 0 18 16 v6" fill="none" stroke="#334155" stroke-width="13"/><path d="M{cx-78} {y+30} h54 q18 0 18 16 v6" fill="none" stroke="#C6D0DB" stroke-width="9"/>'
        o += rect(cx - 32, y + 48, 52, 44, '#F1F5F9', C['ink'], 1.8, 9) + f'<rect x="{cx-24}" y="{y+56}" width="36" height="13" fill="url(#sand)"/><rect x="{cx-24}" y="{y+70}" width="36" height="13" fill="url(#carbon)"/>'
        o += f'<path d="M{cx-14} {y+92} h16 l42 26 h-100 z" fill="url(#steelV)" stroke="#334155" stroke-width="1.8"/>' + rect(cx - 56, y + 116, 100, 9, '#94A3B8', C['ink'], 1.6, 4)
        return o + ''.join(f'<path d="M{cx-46+k*16} {y+130} l{(k-2.5)*2.4:.0f} 38" stroke="{C["sky"]}" stroke-width="3" stroke-dasharray="9 6" stroke-linecap="round"/>' for k in range(6))

    items = [('Pitcher', 'Gravity through a cartridge', pitcher), ('Faucet-mount', 'Diverter at the tap', fmount), ('Countertop', 'Hose to the faucet, or its own tank', counter),
             ('Under-sink', 'Plumbed, with its own faucet', under), ('Refrigerator', 'Cartridge inside the fridge', fridge), ('Shower', 'Chlorine reduction for bathing', shower)]

    def draw(x, y):
        o = ''
        for i, (a, b, fn) in enumerate(items):
            bx, by = x + (i % 3) * (cw + gap), y + (i // 3) * (ch + gap)
            o += rect(bx, by, cw, ch, '#F8FAFC', C['line'], 2, 12) + fn(bx + cw / 2, by + 22)
            o += text(bx + 16, by + 222, a, 18, 700, C['navy']) + tblock(bx + 16, by + 228, b, cw - 26, 14.5, 500, C['ink'])[0]
        return o
    d.figure(ch * 2 + gap, draw)
    d.note('Check the certifier’s listing for your exact model: NSF/ANSI 42, 53, 58 or 401 for drinking water, 177 for showers.', 'sky', 'i')


@main_diagram('private-well-anatomy')
def _(d):
    def draw(x, y):
        o, h = ground(x, y + 110, INNER, [('Soil', 130, 'url(#soil)'), ('Bedrock or clay', 110, 'url(#rock)'), ('Aquifer', 210, 'url(#aquifer)')])
        o += house(x + 10, y + 6, 150, 106)
        wx = x + 300
        o += f'<rect x="{wx-34}" y="{y+112}" width="68" height="180" fill="url(#concV)"/>'
        o += rect(wx - 20, y + 70, 40, 370, '#CBD5E1', C['ink'], 2, 2) + f'<rect x="{wx-13}" y="{y+82}" width="26" height="356" fill="#EEF3F7"/><rect x="{wx-13}" y="{y+270}" width="26" height="170" fill="url(#wat)"/>'
        o += rect(wx - 20, y + 440, 40, 104, 'url(#hatch)', C['ink'], 1.8, 2)
        o += rect(wx - 28, y + 56, 56, 20, '#475569', C['ink'], 1.8, 6)
        o += pipe_v(wx, y + 176, 280, 10, '#38A9E4') + pump(wx, y + 450, 24, 66)
        o += pipe_h(x + 100, y + 176, 200, 16, '#38A9E4') + pipe_v(x + 100, y + 108, 74, 16, '#38A9E4') + rect(wx - 24, y + 164, 26, 24, '#E8A33D', C['ink'], 1.8, 3)
        o += arrow(x + 240, y + 200, x + 150, y + 200, C['sky'], 4)
        o += f'<path d="M{x} {y+150} H{x+INNER}" stroke="#1D4ED8" stroke-width="2.5" stroke-dasharray="9 7"/>' + text(x + 12, y + 143, 'Frost line', 15, 700, '#1D4ED8')
        o += f'<path d="M{x} {y+270} H{x+wx-x-22}" stroke="#0B5C86" stroke-width="2.5" stroke-dasharray="5 5"/>' + text(x + 12, y + 263, 'Static water level', 15, 700, '#0B5C86')
        o += callouts([(wx + 26, y + 66, 'Sanitary cap, vented, above grade'), (wx + 20, y + 98, 'Well casing lines the borehole'), (wx + 32, y + 136, 'Grout seal blocks surface water'), (wx - 6, y + 176, 'Pitless adapter, below the frost line'),
                       (wx + 5, y + 330, 'Drop pipe and pump wire'), (wx + 12, y + 482, 'Submersible pump, below the water level'), (wx + 20, y + 530, 'Screen or open borehole')], x + 400, 226, 16, y + 66, 26)
        return o
    d.figure(560, draw)


@main_diagram('rainwater-collection-treatment')
def _(d):
    def draw(x, y):
        o = f'<rect x="{x}" y="{y+330}" width="{INNER}" height="40" fill="url(#soil)"/><path d="M{x} {y+330} H{x+INNER}" stroke="{C["grass"]}" stroke-width="6"/>'
        o += house(x + 14, y + 70, 220, 262) + ''.join(f'<path d="M{x+20+k*34} {y+4+(k%2)*14} l-8 26" stroke="{C["sky"]}" stroke-width="4" stroke-linecap="round"/>' for k in range(7))
        o += rect(x + 226, y + 158, 26, 14, '#CBD5E1', C['ink'], 1.6, 3) + tube([(x + 250, y + 168), (x + 284, y + 168), (x + 284, y + 190)], '#E8EDF2', 14)
        o += rect(x + 268, y + 188, 32, 136, '#E8A33D', C['ink'], 2, 6) + tube([(x + 284, y + 176), (x + 346, y + 176), (x + 346, y + 196)], '#E8EDF2', 14)
        o += f'<rect x="{x+322}" y="{y+196}" width="150" height="132" rx="10" fill="url(#greenV)" stroke="#334155" stroke-width="2"/>' + ''.join(f'<path d="M{x+323} {y+222+k*26} h148" stroke="#0A5526" stroke-opacity=".5" stroke-width="3"/>' for k in range(4))
        o += rect(x + 372, y + 184, 50, 16, '#334155', C['ink'], 1.6, 5)
        o += tube([(x + 472, y + 300), (x + 500, y + 300), (x + 500, y + 214), (x + 520, y + 214)], BLUE) + tube([(x + 590, y + 214), (x + 604, y + 214)], BLUE) + tube([(x + 670, y + 214), (x + 700, y + 214), (x + 700, y + 130), (x + 640, y + 130)], BLUE)
        o += housing(x + 520, y + 202, 66, 118, '#FFFFFF') + housing(x + 604, y + 202, 66, 118, 'url(#carbon)')
        o += rect(x + 510, y + 110, 134, 40, '#CBD5E1', C['ink'], 2, 18) + f'<rect x="{x+526}" y="{y+124}" width="102" height="12" rx="6" fill="#A78BFA"/>' + tube([(x + 510, y + 130), (x + 480, y + 130), (x + 480, y + 90)], GREENT)
        o += marks([(x + 124, y + 58), (x + 284, y + 256), (x + 397, y + 268), (x + 553, y + 182), (x + 637, y + 182), (x + 577, y + 90)])
        return o
    d.figure(370, draw)
    keys(d, [('Roof and gutters', 'Pick up dust, droppings and debris'), ('First-flush diverter', 'Throws away the dirtiest first water'), ('Covered, screened tank', 'Made for drinking water'), ('Sediment filter', 'Takes out particles first'),
             ('Carbon filter', 'Taste, odor and some chemicals'), ('UV disinfection', 'Last step, on clear water')])
    d.note('CDC: rainwater is not always safe to drink without treatment. Test it regularly; some states regulate collection.', 'amber', '!')


@main_diagram('sump-pump-pit-backup')
def _(d):
    def draw(x, y):
        o = f'<rect x="{x}" y="{y+120}" width="{INNER}" height="330" fill="url(#soil)"/><rect x="{x}" y="{y+120}" width="{INNER}" height="330" fill="url(#deep)"/><rect x="{x}" y="{y+112}" width="{INNER}" height="28" fill="url(#concH)"/>'
        px, pw = x + 220, 296
        o += f'<rect x="{px-8}" y="{y+112}" width="{pw+16}" height="318" rx="10" fill="#1F2937"/><rect x="{px}" y="{y+112}" width="{pw}" height="308" rx="6" fill="#DDE5EC"/>' + water(px, y + 290, pw, 130)
        for sx, ln in ((x, 212), (px + pw + 8, x + INNER - px - pw - 8)):
            o += f'<rect x="{sx}" y="{y+330}" width="{ln}" height="26" fill="url(#pvcH)" stroke="#334155" stroke-width="1.8"/>' + ''.join(circle(sx + 14 + k * 24, y + 343, 3.4, C['ink']) for k in range(int(ln // 24)))
        o += tube([(px + 80, y + 340), (px + 80, y + 40), (x + INNER, y + 40)], '#F1F5F9', 18) + tube([(px + 210, y + 310), (px + 210, y + 78), (x + INNER, y + 78)], '#F1F5F9', 14)
        o += rect(px + 64, y + 180, 32, 44, '#E8A33D', C['ink'], 2, 5) + rect(px + 198, y + 180, 26, 36, '#E8A33D', C['ink'], 2, 5)
        o += rect(px + 38, y + 336, 84, 78, '#1F4E5F', C['ink'], 2, 12) + rect(px + 174, y + 300, 74, 62, '#0EA5E9', C['ink'], 2, 12) + rect(px + 168, y + 362, 86, 56, '#D6D3D1', C['ink'], 1.6, 3)
        o += f'<path d="M{px+112} {y+350} L{px+140} {y+300}" stroke="#1F2937" stroke-width="3"/><path d="M{px+236} {y+300} L{px+266} {y+248}" stroke="#1F2937" stroke-width="3"/>' + circle(px + 144, y + 294, 13, '#E8A33D', C['ink']) + circle(px + 270, y + 242, 13, '#E8A33D', C['ink'])
        o += rect(x + 590, y + 150, 124, 74, '#334155', C['ink'], 2, 8) + circle(x + 616, y + 156, 5, C['red']) + circle(x + 688, y + 156, 5, '#111827') + text(x + 652, y + 194, 'Battery', 17, 700, '#fff', 'middle')
        o += f'<path d="M{x+590} {y+190} C{x+540} {y+190} {px+250} {y+160} {px+236} {y+300}" stroke="#1F2937" stroke-width="4" fill="none"/>'
        o += marks([(px + 80, y + 376), (px + 144, y + 268), (px + 44, y + 202), (px + 211, y + 332), (px + 270, y + 216), (x + 100, y + 312), (x + 620, y + 20)])
        return o
    d.figure(450, draw)
    keys(d, [('Primary electric pump', 'On its own outlet'), ('Float switch', 'Starts the pump as water rises'), ('Check valve', 'Stops discharge water falling back'), ('Backup pump', 'Battery or water-powered'),
             ('Higher backup float', 'Starts only if water keeps rising'), ('Drain tile from the footing', 'Collects groundwater'), ('Discharge to daylight', 'Away from the house and septic field')])
    d.note('Water-powered backups need city water pressure. They do not work on a private well during a power outage.', 'amber', '!')


@main_diagram('uv-disinfection-chamber')
def _(d):
    def draw(x, y):
        o = tube([(x, y + 176), (x + 54, y + 176)], BLUE, 16) + tube([(x + 124, y + 176), (x + 170, y + 176), (x + 170, y + 120), (x + 216, y + 120), (x + 216, y + 146)], BLUE, 16)
        o += tube([(x + 610, y + 146), (x + 610, y + 120), (x + 660, y + 120), (x + 660, y + 176), (x + INNER, y + 176)], GREENT, 16)
        o += housing(x + 52, y + 158, 76, 176, '#FFFFFF')
        o += rect(x + 186, y + 142, 456, 104, '#CBD5E1', C['ink'], 2.4, 40) + f'<rect x="{x+204}" y="{y+158}" width="420" height="72" rx="30" fill="#D7ECF8"/>'
        o += f'<rect x="{x+214}" y="{y+176}" width="400" height="36" rx="18" fill="#F6FBFF" stroke="#7CA6C4" stroke-width="2.5"/><rect x="{x+226}" y="{y+184}" width="376" height="20" rx="10" fill="#8B5CF6"/><rect x="{x+232}" y="{y+188}" width="364" height="5" rx="2" fill="#E9DDFF"/>'
        o += rect(x + 174, y + 154, 18, 80, '#94A3B8', C['ink'], 2, 5) + rect(x + 636, y + 154, 18, 80, '#94A3B8', C['ink'], 2, 5)
        o += rect(x + 392, y + 112, 44, 36, '#334155', C['ink'], 2, 5) + rect(x + 330, y + 6, 168, 72, '#1F4E5F', C['ink'], 2, 10) + f'<rect x="{x+350}" y="{y+22}" width="76" height="30" rx="4" fill="#BFE9F5"/>' + circle(x + 454, y + 30, 6, '#4ADE80') + circle(x + 476, y + 30, 6, '#F87171')
        o += f'<path d="M{x+414} {y+78} V{y+112}" stroke="#1F2937" stroke-width="4"/><path d="M{x+498} {y+44} C{x+700} {y+40} {x+712} {y+194} {x+654} {y+194}" stroke="#1F2937" stroke-width="4" fill="none"/>'
        for k in (270, 380, 490):
            o += arrow(x + k, y + 168, x + k + 60, y + 168, '#0369A1', 3)
        o += text(x, y + 150, 'From well', 17, 700, '#0369A1') + text(x + INNER, y + 206, 'To house', 17, 700, '#15803D', 'end')
        o += marks([(x + 90, y + 306), (x + 250, y + 232), (x + 560, y + 194), (x + 320, y + 246), (x + 372, y + 130), (x + 330, y + 42)])
        return o
    d.figure(338, draw)
    keys(d, [('Sediment prefilter', 'Size it as the UV manual says'), ('Quartz sleeve', 'Keep it clean so UV reaches the water'), ('UV lamp', 'Replace on the maker’s schedule'), ('Stainless reactor chamber', 'Water flows around the sleeve'),
             ('UV intensity sensor', 'On monitored models'), ('Controller', 'Lamp-life and UV alarms')])
    d.note('Pretreatment limits (iron, manganese, hardness, turbidity, UVT) come from the UV maker.', 'sky', 'i')


@main_diagram('water-heater-expansion-tank')
def _(d):
    def draw(x, y):
        cu = '#C77B45'
        o = tube([(x, y + 40), (x + 430, y + 40), (x + 430, y + 86)], BLUE, 14) + tube([(x + 510, y + 86), (x + 510, y + 40), (x + INNER, y + 40)], RED, 14)
        o += rect(x + 56, y + 18, 52, 46, '#E8A33D', C['ink'], 2, 6) + rect(x + 72, y + 0, 20, 20, '#94A3B8', C['ink'], 1.6, 3) + rect(x + 160, y + 22, 52, 36, '#E8A33D', C['ink'], 2, 6) + f'<path d="M{x+174} {y+30} l22 10 l-22 10z" fill="#334155"/>'
        o += tube([(x + 292, y + 40), (x + 292, y + 96)], BLUE, 12)
        o += tank_v(x + 236, y + 96, 112, 190, [(1.0, '#EEF3F7')]) + f'<path d="M{x+239} {y+134} Q{x+240} {y+98} {x+292} {y+98} Q{x+344} {y+98} {x+345} {y+134} V{y+184} q-53 26 -106 0 z" fill="url(#wat)"/><path d="M{x+239} {y+184} q53 26 106 0" fill="none" stroke="#7C2D12" stroke-width="6"/>'
        o += text(x + 292, y + 158, 'Water', 17, 700, C['navy'], 'middle') + text(x + 292, y + 246, 'Air', 17, 700, C['navy'], 'middle') + rect(x + 284, y + 286, 16, 16, '#E8A33D', C['ink'], 1.6, 3)
        o += tank_v(x + 396, y + 86, 150, 300, [(0.92, C['water'])], top_fill='#F4F1EC')
        o += rect(x + 430, y + 330, 82, 20, '#334155', C['ink'], 1.6, 4)
        o += rect(x + 544, y + 128, 40, 26, '#E8A33D', C['ink'], 2, 5) + rect(x + 552, y + 112, 26, 14, '#DC2626', C['ink'], 1.6, 3) + tube([(x + 580, y + 141), (x + 612, y + 141), (x + 612, y + 372)], cu, 13)
        o += f'<rect x="{x}" y="{y+390}" width="{INNER}" height="12" fill="url(#concH)"/>'
        o += text(x, y + 18, 'Cold in', 17, 700, '#0369A1') + text(x + INNER, y + 18, 'Hot water to fixtures', 17, 700, '#B91C1C', 'end')
        o += marks([(x + 82, y + 88), (x + 186, y + 84), (x + 368, y + 170), (x + 316, y + 294), (x + 471, y + 250), (x + 600, y + 108)])
        return o
    d.figure(404, draw)
    keys(d, [('Meter, PRV or backflow preventer', 'One-way devices close the system'), ('Check valve', 'Also closes the system'), ('Thermal expansion tank', 'Its air cushion absorbs expanding hot water'),
             ('Air valve and pre-charge', 'Set to match house pressure, per the tank label'), ('Storage water heater', ''), ('Temperature and pressure relief valve', 'Last-resort safety; drain line to a safe spot')])
    d.note('Install, size and pre-charge follow local code and the maker’s instructions. This is work for a licensed plumber.', 'amber', '!')


@main_diagram('well-pressure-tank-cutaway')
def _(d):
    def draw(x, y):
        tx, tw_ = x + 230, 200
        o = tube([(x, y + 420), (x + INNER, y + 420)], BLUE, 18)
        o += tank_v(tx, y + 24, tw_, 330, [(0.55, C['water'])])
        yy = y + 24 + 330 - 4 - (330 - tw_ * 0.35) * 0.55
        o += f'<path d="M{tx+4} {yy:.0f} q{tw_/2-4} 34 {tw_-8} 0" fill="#EDF2F6"/><path d="M{tx+3} {yy:.0f} q{tw_/2-3} 34 {tw_-6} 0" fill="none" stroke="#7C2D12" stroke-width="7"/>'
        o += f'<rect x="{tx+5}" y="{yy+24:.0f}" width="{tw_-10}" height="50" fill="#0B6FA4" opacity=".28"/><path d="M{tx+tw_+12} {yy+6:.0f} h10 v68 h-10" stroke="{C["red"]}" stroke-width="3.5" fill="none"/>'
        o += text(tx + tw_ / 2, y + 116, 'Air chamber', 19, 700, C['navy'], 'middle') + text(tx + tw_ / 2, y + 138, 'pre-charged', 16, 500, C['ink'], 'middle') + text(tx + tw_ / 2, y + 318, 'Water chamber', 19, 700, C['navy'], 'middle')
        o += rect(tx + 90, y + 8, 20, 20, '#E8A33D', C['ink'], 1.8, 3) + rect(tx + 84, y + 354, 32, 58, '#E8A33D', C['ink'], 2, 4)
        o += rect(tx + 14, y + 352, 22, 26, '#334155', C['ink'], 1.4, 2) + rect(tx + tw_ - 36, y + 352, 22, 26, '#334155', C['ink'], 1.4, 2)
        o += rect(x + 70, y + 398, 64, 44, '#E8A33D', C['ink'], 2, 8) + f'<path d="M{x+88} {y+408} l28 12 l-28 12z" fill="#334155"/>'
        o += rect(tx + 60, y + 402, 80, 36, '#E8A33D', C['ink'], 2, 7)
        o += rect(x + 512, y + 392, 12, 24, '#E8A33D', C['ink'], 1.4, 2) + rect(x + 484, y + 326, 68, 68, '#94A3B8', C['ink'], 2, 8) + rect(x + 636, y + 392, 12, 24, '#E8A33D', C['ink'], 1.4, 2) + gauge(x + 642, y + 350, 44, [20, 80], 52, 0, 100)
        o += arrow(x + 6, y + 458, x + 66, y + 458, C['sky'], 4) + text(x, y + 392, 'From well', 16, 700, '#0369A1') + arrow(x + 660, y + 458, x + 726, y + 458, C['sky'], 4) + text(x + INNER, y + 484, 'To treatment and house', 16, 700, '#0369A1', 'end')
        o += marks([(tx + 128, y + 16), (tx + 40, yy + 8), (tx + tw_ + 42, yy + 40), (x + 518, y + 306), (x + 700, y + 330), (tx + 100, y + 456), (x + 102, y + 460)])
        return o
    d.figure(490, draw)
    keys(d, [('Schrader (air) valve', 'Check pre-charge only with the tank drained'), ('Diaphragm or bladder', 'Flexible wall between air and water'), ('Drawdown volume', 'Water delivered between cut-out and cut-in'), ('Pressure switch', 'Starts and stops the pump, e.g. 40/60 psi'),
             ('Pressure gauge', 'Confirms the real cut-in and cut-out'), ('Tank tee', 'Joins tank, switch, gauge and house line'), ('Check valve', 'Stops water running back to the well')])
    d.table(['Switch', 'Cut-in', 'Cut-out', 'Common pre-charge'], [['30/50', '30 psi', '50 psi', '28 psi'], ['40/60', '40 psi', '60 psi', '38 psi'], ['50/70', '50 psi', '70 psi', '48 psi']])
    d.note('Pre-charge is commonly 2 psi below cut-in, set with the power off and the tank empty. The tank maker’s value comes first.', 'sky', 'i')


@main_diagram('whole-house-well-treatment-train')
def _(d):
    def draw(x, y):
        o = f'<rect x="{x}" y="{y+90}" width="150" height="340" fill="url(#soil)"/><rect x="{x}" y="{y+300}" width="150" height="130" fill="url(#aquifer)"/><path d="M{x} {y+90} H{x+150}" stroke="{C["grass"]}" stroke-width="6"/>'
        o += f'<rect x="{x+150}" y="{y+20}" width="{INNER-150}" height="410" fill="#FBF9F4" stroke="#334155" stroke-width="2"/><rect x="{x+150}" y="{y+400}" width="{INNER-150}" height="30" fill="url(#concH)"/>'
        wx = x + 60
        o += rect(wx - 18, y + 62, 36, 350, '#CBD5E1', C['ink'], 2, 2) + f'<rect x="{wx-11}" y="{y+74}" width="22" height="336" fill="#EEF3F7"/><rect x="{wx-11}" y="{y+290}" width="22" height="120" fill="url(#wat)"/>' + rect(wx - 24, y + 50, 48, 18, '#475569', C['ink'], 1.8, 5)
        o += pipe_v(wx, y + 150, 200, 8, '#38A9E4') + pump(wx, y + 346, 20, 54) + rect(wx - 2, y + 140, 26, 22, '#E8A33D', C['ink'], 1.8, 3)
        o += tube([(wx + 22, y + 151), (x + 200, y + 151)], BLUE, 12)
        o += tube([(x + 200, y + 151), (x + 660, y + 151)], BLUE, 12) + tube([(x + 660, y + 151), (x + INNER - 4, y + 151)], GREENT, 12)
        o += tube([(x + 206, y + 151), (x + 206, y + 250)], BLUE, 10) + tank_v(x + 168, y + 246, 78, 146, [(0.5, C['water'])]) + rect(x + 192, y + 108, 28, 34, '#94A3B8', C['ink'], 1.8, 4)
        o += housing(x + 266, y + 140, 58, 130, 'url(#hatch)')
        o += tank_v(x + 346, y + 176, 74, 216, [(0.66, 'url(#rustm)')]) + valve_head(x + 383, y + 138, 66)
        o += tank_v(x + 444, y + 176, 74, 216, [(0.7, 'url(#resin)')]) + valve_head(x + 481, y + 138, 66) + rect(x + 524, y + 278, 50, 114, '#334155', C['ink'], 1.8, 5) + f'<rect x="{x+530}" y="{y+292}" width="38" height="60" fill="url(#salt)"/>' + f'<path d="M{x+514} {y+156} H{x+549} V{y+280}" fill="none" stroke="#8B98A7" stroke-width="4"/>'
        o += rect(x + 560, y + 130, 104, 42, '#CBD5E1', C['ink'], 2, 18) + f'<rect x="{x+574}" y="{y+145}" width="76" height="12" rx="6" fill="#8B5CF6"/>'
        o += f'<rect x="{x+604}" y="{y+236}" width="{INNER-604}" height="10" fill="url(#concH)" stroke="#334155" stroke-width="1"/>' + rect(x + 610, y + 246, INNER - 616, 154, '#F1E7D3', C['ink'], 1.6, 2)
        o += ''.join(rect(x + 618 + k * 20, y + 290, 16, 62, '#F1F5F9', C['ink'], 1.4, 5) for k in range(3)) + rect(x + 618, y + 266, 56, 16, '#F1F5F9', C['ink'], 1.4, 7) + tank_v(x + 686, y + 296, 40, 74, [(0.5, C['water'])])
        o += f'<path d="M{x+704} {y+236} v-20 q0 -14 -14 -14 h-4 q-12 0 -12 12 v6" fill="none" stroke="#334155" stroke-width="8"/><path d="M{x+704} {y+236} v-20 q0 -14 -14 -14 h-4 q-12 0 -12 12 v6" fill="none" stroke="#C6D0DB" stroke-width="5"/>'
        o += text(x + 166, y + 46, 'Inside the home', 17, 700, C['navy']) + text(x + INNER - 8, y + 118, 'To house', 16, 700, '#15803D', 'end')
        for n, (px, py) in enumerate(((wx + 34, y + 372), (wx + 44, y + 122), (x + 207, y + 330), (x + 206, y + 88), (x + 295, y + 118), (x + 383, y + 116), (x + 481, y + 116), (x + 612, y + 108), (x + 650, y + 384))):
            o += badge(px, py, n + 1, C['accent'], 15)
        return o
    d.figure(432, draw)
    keys(d, [('Submersible pump', 'In the well casing'), ('Pitless adapter', 'Below the frost line'), ('Pressure tank', ''), ('Pressure switch and gauge', 'On the tank tee'), ('Spin-down sediment filter', 'Catches sand first'),
             ('Iron and sulfur filter', 'Oxidizes and traps'), ('Softener and brine tank', 'Removes hardness'), ('UV disinfection', 'Last, on clear water'), ('Under-sink RO', 'Drinking water only')])
    d.note('One example. The right order and equipment depend on your certified lab results. Backwash drains need an air gap.', 'sky', 'i')


@main_diagram('boiler-expansion-tank-vs-water-heater-expansion-tank')
def _(d):
    half = (INNER - 20) / 2

    def exp(cx, y):
        o = tank_v(cx - 38, y, 76, 120, [(1.0, '#EEF3F7')]) + f'<path d="M{cx-35} {y+27} Q{cx-34} {y+2} {cx} {y+2} Q{cx+34} {y+2} {cx+35} {y+27} V{y+62} q-35 18 -70 0z" fill="url(#wat)"/><path d="M{cx-35} {y+62} q35 18 70 0" stroke="#7C2D12" stroke-width="5" fill="none"/>'
        return o + text(cx, y + 48, 'Water', 15, 700, C['navy'], 'middle') + text(cx, y + 102, 'Air', 15, 700, C['navy'], 'middle')

    def draw(x, y):
        o = ''
        for i, t in enumerate(('Boiler: closed heating loop', 'Water heater: drinking water')):
            o += rect(x + i * (half + 20), y, half, 440, '#F8FAFC', C['line'], 2, 12) + text(x + i * (half + 20) + half / 2, y + 32, t, 19, 700, C['navy'], 'middle')
        o += tube([(x + 66, y + 220), (x + 66, y + 80), (x + 300, y + 80), (x + 300, y + 180)], RED, 13) + tube([(x + 300, y + 260), (x + 300, y + 330), (x + 108, y + 330)], BLUE, 13) + tube([(x + 184, y + 80), (x + 184, y + 118)], RED, 10)
        o += rect(x + 22, y + 214, 88, 136, '#CBD5E1', C['ink'], 2, 8) + rect(x + 38, y + 312, 56, 22, '#334155', C['ink'], 1.6, 3) + f'<path d="M{x+48} {y+330} q6 -20 10 -4 q6 -18 10 0 q6 -16 10 4z" fill="#F59E0B"/>' + text(x + 66, y + 262, 'Boiler', 17, 700, C['navy'], 'middle')
        o += ''.join(rect(x + 256 + k * 15, y + 178, 13, 84, '#F1F5F9', C['ink'], 1.6, 5) for k in range(6)) + text(x + 300, y + 286, 'Radiators', 16, 700, C['navy'], 'middle') + exp(x + 184, y + 118)
        o += text(x + 184, y + 266, 'Heating tank', 16, 700, C['navy'], 'middle') + text(x + 184, y + 286, 'about 12 psi', 15, 500, C['ink'], 'middle')
        o += arrow(x + 190, y + 62, x + 250, y + 62, C['red'], 4) + arrow(x + 230, y + 352, x + 170, y + 352, C['sky'], 4)
        bx = x + half + 20
        o += tube([(bx + 10, y + 96), (bx + 236, y + 96), (bx + 236, y + 150)], BLUE, 13) + tube([(bx + 296, y + 150), (bx + 296, y + 80), (bx + 348, y + 80)], RED, 13) + tube([(bx + 104, y + 96), (bx + 104, y + 128)], BLUE, 10)
        o += exp(bx + 104, y + 128) + tank_v(bx + 212, y + 148, 110, 206, [(0.92, C['water'])], top_fill='#F4F1EC') + text(bx + 267, y + 262, 'Heater', 17, 700, C['navy'], 'middle')
        o += text(bx + 14, y + 78, 'Cold supply in', 16, 700, '#0369A1') + text(bx + 346, y + 62, 'Hot out', 16, 700, '#B91C1C', 'end')
        o += text(bx + 104, y + 276, 'Potable-water tank', 16, 700, C['navy'], 'middle') + text(bx + 104, y + 296, 'about 40 psi, then set', 15, 500, C['ink'], 'middle') + text(bx + 104, y + 314, 'to house pressure', 15, 500, C['ink'], 'middle')
        o += tblock(x + 18, y + 376, 'The same water goes round and round. The tank is not lined for fresh water.', half - 36, 16, 500, C['ink'])[0]
        o += tblock(bx + 18, y + 376, 'Fresh water arrives all the time. The tank must be made for potable water.', half - 36, 16, 500, C['ink'])[0]
        return o
    d.figure(440, draw)
    d.note('Factory charges vary. Follow the label and have a technician set the charge.', 'amber', '!')


@main_diagram('twin-alternating-commercial-water-softener')
def _(d):
    def draw(x, y):
        o = tube([(x, y + 34), (x + 236, y + 34)], BLUE, 14) + tube([(x + 164, y + 58), (x + 100, y + 58), (x + 100, y + 330), (x, y + 330)], GREENT, 14)
        for cx, t, s, col in ((x + 210, 'Tank A', 'In service', '#15803D'), (x + 420, 'Tank B', 'Regenerating', '#B45309')):
            o += tank_v(cx - 62, y + 70, 124, 280, [(0.7, 'url(#resin)')]) + valve_head(cx, y + 26, 96)
            o += rect(cx - 56, y + 182, 112, 56, '#FFFFFF', None, 0, 8, ' opacity=".9"') + text(cx, y + 206, t, 18, 700, C['navy'], 'middle') + text(cx, y + 228, s, 16, 700, col, 'middle')
        o += tube([(x + 258, y + 44), (x + 372, y + 44)], '#CBD5E1', 10)
        o += rect(x + 580, y + 170, 132, 184, '#334155', C['ink'], 2, 8) + f'<rect x="{x+590}" y="{y+186}" width="112" height="158" fill="url(#salt)"/><rect x="{x+590}" y="{y+270}" width="112" height="74" fill="#4AA6D6" opacity=".6"/>'
        o += tube([(x + 646, y + 172), (x + 646, y + 50), (x + 468, y + 50)], '#D5803B', 10) + arrow(x + 600, y + 32, x + 520, y + 32, '#D5803B', 4) + text(x + 560, y + 20, 'Brine', 17, 700, '#9A3412', 'middle')
        o += tube([(x + 468, y + 64), (x + 520, y + 64), (x + 520, y + 376)], '#8B98A7', 10) + f'<path d="M{x+496} {y+394} h48 l-12 34 h-24z" fill="url(#steelV)" stroke="#334155" stroke-width="1.8"/>'
        o += text(x + 556, y + 408, 'Drain with', 16, 700, C['navy']) + text(x + 556, y + 427, 'an air gap', 16, 700, C['navy']) + text(x + 646, y + 160, 'Brine tank', 16, 700, C['navy'], 'middle')
        o += text(x, y + 14, 'Hard water in', 17, 700, '#0369A1') + text(x, y + 362, 'Soft water', 17, 700, '#15803D') + text(x, y + 382, 'to building', 17, 700, '#15803D')
        return o
    d.figure(432, draw)
    d.note('When tank A is used up, the valve swaps their roles, so soft water does not stop.', 'sky', 'i')


@main_diagram('hand-pump-shallow-suction-vs-deep-well-cylinder')
def _(d):
    half = (INNER - 20) / 2

    def hpump(cx, y):
        o = rect(cx - 16, y - 82, 32, 82, '#15803D', C['ink'], 2, 5) + rect(cx - 26, y - 8, 52, 12, '#15803D', C['ink'], 1.8, 3) + rect(cx - 12, y - 98, 24, 18, '#15803D', C['ink'], 1.8, 5)
        o += f'<path d="M{cx+14} {y-64} h30 q12 0 12 14 v10" fill="none" stroke="#334155" stroke-width="16"/><path d="M{cx+14} {y-64} h30 q12 0 12 14 v10" fill="none" stroke="#1FA150" stroke-width="12"/>'
        return o + f'<path d="M{cx+10} {y-104} L{cx-20} {y-102} Q{cx-66} {y-96} {cx-74} {y-34}" fill="none" stroke="#334155" stroke-width="10" stroke-linecap="round"/><path d="M{cx+10} {y-104} L{cx-20} {y-102} Q{cx-66} {y-96} {cx-74} {y-34}" fill="none" stroke="#1FA150" stroke-width="6.5" stroke-linecap="round"/>' + drops(cx + 56, y - 22, 1)

    def draw(x, y):
        o = ''
        for i, t in enumerate(('Shallow: suction pump', 'Deep: cylinder below water')):
            bx = x + i * (half + 20)
            cx = bx + 150
            o += text(bx + half / 2, y + 18, t, 19, 700, C['navy'], 'middle')
            wt = 130 if i == 0 else 210
            g, _h = ground(bx, y + 150, half, [('', wt, 'url(#soil)'), ('', 330 - wt, 'url(#aquifer)')])
            o += g
            dep = 210 if i == 0 else 312
            o += rect(cx - 22, y + 146, 44, dep, '#CBD5E1', C['ink'], 2, 2) + f'<rect x="{cx-15}" y="{y+150}" width="30" height="{dep-8}" fill="#EEF3F7"/><rect x="{cx-15}" y="{y+150+wt}" width="30" height="{dep-8-wt}" fill="url(#wat)"/>'
            if i == 0:
                o += pipe_v(cx, y + 146, 184, 12, '#94A3B8')
            else:
                o += pipe_v(cx, y + 146, 250, 13, '#94A3B8') + rect(cx - 13, y + 388, 26, 54, '#E8A33D', C['ink'], 2, 5)
            o += hpump(cx, y + 148)
            lx = bx + 60
            o += f'<path d="M{lx} {y+158} V{y+148+wt}" stroke="{C["red"]}" stroke-width="3"/><path d="M{lx-8} {y+158}h16M{lx-8} {y+148+wt}h16" stroke="{C["red"]}" stroke-width="3"/>'
            for k, s in enumerate(('Within about', '20–25 ft') if i == 0 else ('More than', '25 ft')):
                o += text(bx + 8, y + 196 + k * 20 + (30 if i else 0), s, 15.5, 700, '#B91C1C')
            if i == 0:
                o += text(cx + 34, y + 306, 'Water level', 17, 700, '#0B5C86') + text(cx + 34, y + 330, 'Pump pulls from above', 15.5, 600, C['ink'])
            else:
                o += text(cx + 34, y + 250, 'Rod and pipe', 17, 700, C['navy']) + text(cx + 34, y + 386, 'Water level above', 15.5, 600, '#0B5C86') + text(cx + 34, y + 418, 'Cylinder and piston', 17, 700, C['navy']) + text(cx + 34, y + 440, 'push water up', 15.5, 600, C['ink'])
        return o
    d.figure(480, draw)
    d.note('What counts is the depth to water, not the depth of the well.', 'sky', 'i')
