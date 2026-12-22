"""Batch 2 diagrams."""
import math
from reg import diagram
from lib import C, PAD, INNER, W, TONES, rect, circle, text, tblock, arrow, polyarrow, badge, mark, leader, tw
from art import ground, tank_v, septic, house, pipe_h, pipe_v, callouts, water, drops, gauge, toilet, faucet


def two_panel(d, h, panels):
    """panels: (title, draw(x, y, w)) side by side. The panels grow when a caption needs more room."""
    import re
    half = (INNER - 20) / 2
    x, y = PAD, d.y
    inside = [fn(x + i * (half + 20), y + 44, half) for i, (t, fn) in enumerate(panels)]
    low = max([float(m) for m in re.findall(r'<text x="[^"]+" y="([\d.]+)"', ''.join(inside))] or [0])
    h = max(h, low + 18 - y)

    def draw(x, y):
        o = ''
        for i, (t, fn) in enumerate(panels):
            bx = x + i * (half + 20)
            o += rect(bx, y, half, h, '#F8FAFC', C['line'], 2)
            o += text(bx + half / 2, y + 30, t, 19, 700, C['navy'], 'middle')
            o += inside[i]
        return o
    d.figure(h, draw)


@diagram('well-pressure-switch-inside-labeled', 'Inside a well pressure switch')
def _(d):
    def draw(x, y):
        bx, by, bw, bh = x + 30, y + 10, 300, 330
        o = rect(bx, by, bw, bh, '#E2E8F0', C['ink'], 3, 10)
        for k, cx in enumerate((bx + 70, bx + 120, bx + 180, bx + 230)):
            o += rect(cx - 16, by + 40, 32, 26, '#CBD5E1', C['ink'], 2, 4) + circle(cx, by + 53, 7, '#F59E0B', C['ink'], 1.5)
        o += rect(bx + 80, by + 100, 140, 30, '#94A3B8', C['ink'], 2, 4)
        o += f'<path d="M{bx+110} {by+150} v80" stroke="{C["ink"]}" stroke-width="5"/><path d="M{bx+190} {by+150} v80" stroke="{C["ink"]}" stroke-width="5"/>'
        for k in range(7):
            o += f'<path d="M{bx+96} {by+158+k*10} h28" stroke="{C["muted"]}" stroke-width="3"/><path d="M{bx+176} {by+158+k*10} h28" stroke="{C["muted"]}" stroke-width="3"/>'
        o += rect(bx + 120, by + bh - 40, 60, 40, '#94A3B8', C['ink'], 2, 4)
        o += f'<path d="M{bx+bw-20} {by+bh-60} l-24 42 h48 z" fill="{C["accent"]}" stroke="{C["ink"]}" stroke-width="2"/>' + text(bx + bw - 20, by + bh - 26, '!', 22, 800, C['ink'], 'middle')
        o += callouts([(bx + 70, by + 53, 'Line terminals (power in)'), (bx + 230, by + 53, 'Load terminals (to pump)'),
                       (bx + 150, by + 115, 'Contact points'), (bx + 110, by + 200, 'Large spring nut: shifts both settings'),
                       (bx + 190, by + 200, 'Small spring nut: cut-out only'), (bx + 150, by + bh - 20, 'Pressure tube to the tank tee')],
                      x + 400, INNER - 400, 17, y + 30, 22)
        return o
    d.figure(350, draw)
    d.note('Live voltage: the terminals stay energized while the breaker is on. Adjustments are a job for a licensed pump contractor.', 'red', '!')


@diagram('tds-meter-reading-guide-ro-check', 'Checking an RO system with a TDS meter')
def _(d):
    def meter(x, y, label, tone):
        fill, ink = TONES[tone]
        o = rect(x, y, 120, 200, '#334155', C['ink'], 2, 16) + rect(x + 14, y + 20, 92, 50, '#DCFCE7', None, 0, 6)
        o += text(x + 60, y + 54, 'ppm', 18, 700, C['ink'], 'middle')
        o += rect(x + 40, y + 200, 40, 60, '#94A3B8', C['ink'], 2, 4)
        o += text(x + 60, y + 290, label, 19, 700, ink, 'middle')
        return o
    d.figure(300, lambda x, y: meter(x + 140, y, 'Tap TDS', 'gray') + meter(x + 470, y, 'RO TDS', 'sky') + arrow(x + 290, y + 100, x + 450, y + 100, C['sky']))
    d.formula([('Rejection %', ''), '=', ('(Tap − RO) ÷ Tap', 'difference as a share of the feed water'), '×', ('100', '')])
    d.note('Compare with your system\'s data sheet and with your own earlier readings; a drop over time is the useful warning.', 'sky', 'i')


@diagram('confined-vs-unconfined-aquifer-cross-section', 'Confined vs unconfined aquifers')
def _(d):
    def draw(x, y):
        o, h = ground(x, y + 40, INNER, [('Soil', 50, 'url(#soil)'), ('Unconfined aquifer', 110, 'url(#aquifer)'),
                                         ('Confining clay layer', 60, 'url(#clay)'), ('Confined aquifer', 110, 'url(#aquifer)'), ('Bedrock', 50, 'url(#rock)')])
        o += f'<path d="M{x} {y+100} C{x+200} {y+95} {x+400} {y+105} {x+INNER} {y+110}" fill="none" stroke="#0369A1" stroke-width="3" stroke-dasharray="9 6"/>'
        o += text(x + 20, y + 125, 'Water table', 16, 700, '#0369A1')
        for wx, depth, lab in ((x + 220, 140, 'Shallow well'), (x + 420, 290, 'Deep well')):
            o += pipe_v(wx, y + 10, depth, 14) + text(wx, y + 4, lab, 15, 700, C['navy'], 'middle')
        o += f'<path d="M{x+420} {y+300} V{y+60}" stroke="{C["sky"]}" stroke-width="4" stroke-dasharray="4 4"/>'
        o += text(x + 452, y + 24, 'Artesian pressure lifts the water', 15, 700, '#0369A1')
        o += arrow(x + 40, y + 10, x + 40, y + 80, C['sky'], 3) + text(x + 60, y + 30, 'Recharge from rain', 15, 700, '#0369A1')
        return o
    d.figure(420, draw)
    d.cards([dict(title='Unconfined', text='Open to the surface above it: recharges quickly, but contamination from the surface can reach it sooner.', tone='sky'),
             dict(title='Confined', text='Sealed by a clay or rock layer: better protected, recharged where the layer ends.', tone='teal')])


@diagram('water-heater-first-hour-rating-sizing', 'Size a water heater by first-hour rating')
def _(d):
    def draw(x, y):
        o, by = '', y
        uses = [('Shower', C['sky']), ('Shower', C['sky']), ('Dishwasher', C['accent']), ('Laundry', C['purple'])]
        for lab, col in uses:
            o += rect(x + 30, by, 300, 56, col, C['ink'], 2, 6) + text(x + 180, by + 35, lab + ': gallons', 18, 700, '#fff', 'middle')
            by += 62
        o += f'<path d="M{x+345} {y} q20 0 20 20 V{by-30} q0 20 -20 20" fill="none" stroke="{C["ink"]}" stroke-width="3"/>'
        o += text(x + 380, (y + by) / 2 - 8, 'Peak-hour', 18, 700, C['navy']) + text(x + 380, (y + by) / 2 + 16, 'demand', 18, 700, C['navy'])
        o += arrow(x + 480, (y + by) / 2, x + 540, (y + by) / 2, C['teal'])
        o += rect(x + 550, y + 40, 170, 160, '#FEF9C3', C['ink'], 2, 8) + text(x + 635, y + 72, 'EnergyGuide', 17, 700, C['ink'], 'middle')
        o += rect(x + 570, y + 100, 130, 70, '#fff', C['teal'], 3, 6) + text(x + 635, y + 128, 'First-hour', 15, 700, C['teal'], 'middle') + text(x + 635, y + 150, 'rating (FHR)', 15, 700, C['teal'], 'middle')
        return o
    d.figure(250, draw)
    d.note('Choose a tank heater whose FHR is at or above your peak-hour total (U.S. Department of Energy).', 'sky', 'i')


@diagram('cured-in-place-pipe-lining-steps', 'How pipe lining (CIPP) works')
def _(d):
    def stage(n, title, kind):
        def draw(x, y):
            o = badge(x + 18, y + 22, n) + text(x + 46, y + 29, title, 19, 700, C['navy'])
            py = y + 50
            o += rect(x, py, INNER, 60, '#E2E8F0', C['ink'], 3, 12)
            if kind >= 1:
                o += f'<rect x="{x+6}" y="{py+6}" width="{INNER-12}" height="48" fill="#F8FAFC"/>'
            if kind == 0:
                o += f'<rect x="{x+300}" y="{py+8}" width="120" height="44" fill="{C["sludge"]}"/><path d="M{x+180} {py+6} l30 48" stroke="{C["red"]}" stroke-width="3"/>'
            if kind == 2:
                o += rect(x + 6, py + 14, 420, 32, C['purple'], None, 0, 6) + arrow(x + 440, py + 30, x + 520, py + 30, C['purple'])
            if kind == 3:
                o += rect(x + 6, py + 9, INNER - 12, 42, C['purple'], None, 0, 8) + rect(x + 30, py + 20, INNER - 60, 20, '#F8FAFC', None, 0, 8)
            if kind == 4:
                o += rect(x + 6, py + 9, INNER - 12, 42, C['purple'], None, 0, 8) + rect(x + 30, py + 20, INNER - 60, 20, '#FCA5A5', None, 0, 8)
            if kind == 5:
                o += rect(x + 6, py + 9, INNER - 12, 42, C['purple'], None, 0, 8) + f'<rect x="{x+14}" y="{py+17}" width="{INNER-28}" height="26" fill="#F8FAFC" rx="6"/>'
            return o
        d.figure(115, draw, )
    stage(1, 'Camera inspection finds the damage', 0)
    stage(2, 'Pipe is cleaned (jetting, root cutting)', 1)
    stage(3, 'Resin-soaked liner is pulled or inverted in', 2)
    stage(4, 'A bladder inflates the liner against the wall', 3)
    stage(5, 'Liner cures with hot water, steam or UV light', 4)
    stage(6, 'Bladder removed; branch connections reopened', 5)


@diagram('pitcher-vs-under-sink-vs-ro-filter-comparison', 'Pitcher, under-sink or RO?')
def _(d):
    d.table(['', 'Pitcher', 'Under-sink filter', 'Under-sink RO'], [
        ['Install', 'None', 'Under the sink', 'Under the sink, drain connection'],
        ['Water on hand', 'A few cups at a time', 'Steady flow at a faucet', 'From a tank or on demand'],
        ['Contaminant range', 'Depends on certified claims', 'Wider with carbon block', 'Widest, incl. dissolved solids'],
        ['Upkeep', 'Frequent cartridge changes', 'Cartridge every few months', 'Several filters plus membrane'],
    ], [1, 1.1, 1.2, 1.3], size=17)
    d.note('Whatever the type, buy a model certified for the contaminants in your test.', 'sky', 'i')


@diagram('pitcher-filter-replacement-schedule', 'When to replace a pitcher filter')
def _(d):
    def draw(x, y):
        o = ''
        for i, (lab, frac, col) in enumerate((('Gallons filtered', 0.95, C['sky']), ('Months in use', 0.6, C['accent']))):
            by = y + i * 90
            o += text(x, by + 22, lab, 19, 700, C['navy'])
            o += rect(x, by + 34, INNER - 60, 34, C['light'], C['line'], 2, 8) + rect(x, by + 34, (INNER - 60) * frac, 34, col, None, 0, 8)
            o += f'<line x1="{x+INNER-60}" y1="{by+28}" x2="{x+INNER-60}" y2="{by+74}" stroke="{C["red"]}" stroke-width="4"/>'
            o += text(x + INNER - 50, by + 58, 'Limit', 15, 700, C['red'])
        o += text(x, y + 205, 'Rated gallons reached first → change now', 18, 700, C['red'])
        return o
    d.figure(215, draw)
    d.note('Change the cartridge at whichever rated limit comes first — gallons or months.', 'amber', '!')


@diagram('fluoride-levels-in-water-chart', 'Fluoride levels in drinking water')
def _(d):
    d.scale([('Recommended for community fluoridation (CDC)', '0.7 mg/L', '#DCFCE7'),
             ('Secondary standard — cosmetic dental effects (EPA)', '2.0 mg/L', '#FEF9C3'),
             ('Maximum contaminant level (EPA)', '4.0 mg/L', '#FECACA')],
            'Natural fluoride in some private wells can be higher than these levels — only a test shows yours.')


@diagram('shower-filter-inside-media-layers', 'Inside a shower filter')
def _(d):
    def draw(x, y):
        cx, cy, cw, ch = x + 60, y + 20, 160, 360
        o = rect(cx, cy, cw, ch, '#F1F5F9', C['ink'], 3, 30)
        layers = [('#E2E8F0', 'Sediment screen'), ('url(#carbon)', 'Activated carbon'), ('#FDE68A', 'KDF media'), ('#BAE6FD', 'Vitamin C (some models)'), ('#E2E8F0', 'Outlet screen')]
        lh = (ch - 40) / len(layers)
        pts = []
        for i, (f, lab) in enumerate(layers):
            ly = cy + 20 + i * lh
            o += f'<rect x="{cx+10}" y="{ly:.1f}" width="{cw-20}" height="{lh-4:.1f}" fill="{f}"/>'
            pts.append((cx + cw - 10, ly + lh / 2, lab))
        o += arrow(cx + cw / 2, cy - 40, cx + cw / 2, cy + 10, C['sky'], 4) + arrow(cx + cw / 2, cy + ch - 10, cx + cw / 2, cy + ch + 40, C['sky'], 4)
        o += callouts(pts, x + 320, INNER - 320, 18, y + 50, 40)
        return o
    d.figure(430, draw)
    d.note('Hot water shortens carbon\'s contact time; check certified claims for the exact model rather than the media list.', 'sky', 'i')


@diagram('portable-water-filter-types-what-they-remove', 'Portable water treatment: what each type handles')
def _(d):
    d.table(['Type', 'Protozoa', 'Bacteria', 'Viruses', 'Chemicals'], [
        ['Straw / squeeze filter', 'yes', 'yes', 'no', 'no'],
        ['Pump filter', 'yes', 'yes', 'no', 'no'],
        ['Gravity bag', 'yes', 'yes', 'no', 'no'],
        ['Filter bottle', 'yes', 'yes', 'no', 'some'],
        ['UV pen (clear water)', 'yes', 'yes', 'yes', 'no'],
        ['Chemical tablets', 'some', 'yes', 'yes', 'no'],
        ['Boiling', 'yes', 'yes', 'yes', 'no'],
    ], [2, 1, 1, 1, 1])
    d.legend([('Removes or inactivates', C['green']), ('Partly or slowly', C['accent']), ('Not effective', C['red'])])
    d.note('Typical for hollow-fiber filters around 0.1–0.2 micron; a few purifiers also remove viruses. Bottles with carbon reduce some chemicals. Check each product\'s tested claims.', 'sky', 'i')


@diagram('well-water-storage-tank-system-layout', 'Well water storage tank layout')
def _(d):
    d.chain([('Well', 'Well pump fills the tank slowly'), ('Fill line', ''), ('Storage tank', 'Float control, screened vent, overflow with a flap'),
             ('Booster pump', 'Low-water cutoff'), ('Pressure tank', ''), ('Treatment', 'Often disinfection after storage'), ('House', '')],
            side=[(2, 'Screened vent and overflow keep insects and runoff out')])


@diagram('whole-house-water-treatment-train-order', 'Treatment train: the right order')
def _(d):
    d.steps([('Sediment filter', 'Goes first: particles clog media and shade UV lamps.'),
             ('Iron, manganese, sulfur removal', 'Before the softener and UV: iron fouls resin and stains UV sleeves.'),
             ('Softener', 'Before carbon and UV: hardness scales UV sleeves and heaters.'),
             ('Carbon', 'Before UV: clear water lets UV work.'),
             ('UV disinfection', 'Last whole-house stage, on clear water.'),
             ('RO at the kitchen tap', 'Drinking water only — targets dissolved contaminants.')], tone='sky')


@diagram('rv-water-hookup-regulator-filter-hose', 'RV water hookup order')
def _(d):
    d.chain([('Campground spigot', ''), ('Pressure regulator', 'Protects RV plumbing from high pressure'), ('Filter', 'Sediment and/or carbon cartridge'),
             ('Drinking-water-safe hose', 'Use a hose made for potable water'), ('RV city-water inlet', '')])


@diagram('retention-vs-detention-pond-cross-section', 'Retention vs detention ponds')
def _(d):
    def pond(title, wet):
        def draw(x, y):
            o = text(x, y + 22, title, 20, 700, C['navy'])
            gy = y + 40
            o += f'<path d="M{x} {gy+30} L{x+140} {gy+30} L{x+260} {gy+180} L{x+480} {gy+180} L{x+600} {gy+30} L{x+INNER} {gy+30} V{gy+220} H{x} Z" fill="url(#soil)"/>'
            o += f'<path d="M{x} {gy+30} L{x+140} {gy+30} L{x+260} {gy+180} L{x+480} {gy+180} L{x+600} {gy+30} L{x+INNER} {gy+30}" fill="none" stroke="{C["grass"]}" stroke-width="5"/>'
            storm = gy + 70
            o += f'<path d="M{x+172} {storm} L{x+568} {storm}" stroke="#0369A1" stroke-width="3" stroke-dasharray="9 6"/>'
            o += text(x + 370, storm - 10, 'Storm level', 15, 700, '#0369A1', 'middle')
            if wet:
                o += f'<path d="M{x+228} {gy+140} L{x+512} {gy+140} L{x+480} {gy+180} L{x+260} {gy+180} Z" fill="{C["water"]}"/>'
                o += text(x + 370, gy + 166, 'Permanent pool', 15, 700, '#0369A1', 'middle')
            else:
                o += text(x + 370, gy + 166, 'Dry between storms', 15, 700, C['muted'], 'middle')
            o += rect(x + 530, gy + 90, 16, 90, '#94A3B8', C['ink'], 2, 2) + text(x + 560, gy + 110, 'Outlet riser', 14, 700, C['ink'])
            o += f'<path d="M{x+600} {gy+30} h60" stroke="{C["accent"]}" stroke-width="6"/>' + text(x + 640, gy + 20, 'Spillway', 14, 700, '#B45309', 'middle')
            return o
        d.figure(265, draw)
    pond('Retention (wet) pond', True)
    pond('Detention (dry) pond', False)


@diagram('activated-carbon-adsorption-how-it-works', 'How activated carbon works')
def _(d):
    def draw(x, y):
        o = f'<path d="M{x+40} {y+60} Q{x+60} {y} {x+180} {y+20} Q{x+320} {y+10} {x+330} {y+120} Q{x+350} {y+250} {x+200} {y+260} Q{x+40} {y+270} {x+30} {y+170} Z" fill="#334155"/>'
        for k, (a, b, c2, d2) in enumerate(((80, 80, 200, 120), (120, 200, 260, 150), (90, 150, 170, 180), (200, 60, 290, 90))):
            o += f'<path d="M{x+a} {y+b} Q{x+(a+c2)/2} {y+(b+d2)/2-20} {x+c2} {y+d2}" stroke="#94A3B8" stroke-width="10" fill="none" stroke-linecap="round"/>'
        for px, py in ((150, 112), (230, 140), (125, 190), (245, 75), (170, 175)):
            o += circle(x + px, y + py, 8, C['accent'])
        o += text(x + 185, y + 300, 'Carbon granule (magnified)', 17, 700, C['navy'], 'middle')
        o += callouts([(x + 250, y + 140, 'Pores give a huge surface area'), (x + 150, y + 112, 'Chlorine and organic chemicals stick to the pore walls (adsorption)')], x + 400, INNER - 400, 17, y + 60, 40)
        return o
    d.figure(310, draw)
    d.steps([('Water flows through the bed', ''), ('Contact time lets molecules reach the pores', 'Slower flow and more carbon mean more removal.'),
             ('Pores fill up over time', 'At "breakthrough" contaminants pass through — change the filter on schedule.')], tone='gray')


@diagram('submersible-vs-pedestal-sump-pump', 'Submersible vs pedestal sump pump')
def _(d):
    def pit(kind):
        def draw(x, y, w):
            o = f'<rect x="{x+20}" y="{y+40}" width="{w-40}" height="230" fill="url(#gravel)"/>'
            o += rect(x + w / 2 - 80, y + 70, 160, 200, '#F1F5F9', C['ink'], 3, 6) + water(x + w / 2 - 77, y + 190, 154, 77)
            if kind == 'sub':
                o += rect(x + w / 2 - 40, y + 190, 80, 75, C['accent'], C['ink'], 2, 8)
                o += circle(x + w / 2 + 55, y + 200, 10, '#fff', C['ink'])
            else:
                o += rect(x + w / 2 - 6, y + 60, 12, 200, '#94A3B8', C['ink'], 2, 2) + rect(x + w / 2 - 35, y + 10, 70, 50, C['accent'], C['ink'], 2, 8)
                o += circle(x + w / 2 + 40, y + 205, 10, '#fff', C['ink']) + f'<path d="M{x+w/2+40} {y+195} V{y+40}" stroke="{C["ink"]}" stroke-width="2"/>'
            o += pipe_v(x + w / 2 - 50, y + 10, 180, 14) + rect(x + w / 2 - 62, y + 40, 24, 30, C['green'], C['ink'], 2, 4)
            o += text(x + 20, y + 300, 'Green: check valve', 15, 600, C['green'])
            o += text(x + 20, y + 322, 'White circle: float switch', 15, 600, C['muted'])
            return o
        return draw
    two_panel(d, 380, [('Submersible', pit('sub')), ('Pedestal', pit('ped'))])
    d.cards([dict(title='Submersible', items=['Sits in the water, quieter', 'Handles more debris', 'Usually the pick for finished basements'], tone='sky'),
             dict(title='Pedestal', items=['Motor above the pit, easy to service', 'Louder', 'Fits narrow pits'], tone='teal')])


@diagram('sewer-pipe-materials-and-failure-modes', 'Sewer pipe materials and how they fail')
def _(d):
    def pipe_x(kind):
        def draw(x, y, w):
            cx, cy, r = x + w / 2, y + 110, 70
            if kind == 'pvc':
                o = circle(cx, cy, r, '#F8FAFC', '#E5E7EB', 14) + f'<path d="M{cx-20} {cy-r-8} l10 30 l-8 18" stroke="{C["red"]}" stroke-width="4" fill="none"/>'
            elif kind == 'iron':
                o = circle(cx, cy, r, '#F8FAFC', '#57534E', 14) + ''.join(circle(cx + (r - 18) * math.cos(a), cy + (r - 18) * math.sin(a), 10, '#B45309') for a in [k * 0.6 for k in range(11)])
            elif kind == 'clay':
                o = circle(cx, cy, r, '#F8FAFC', '#C2410C', 14) + ''.join(f'<path d="M{cx-r+10} {cy-20+k*12} q30 {8-k*4} 60 {k*3}" stroke="#78350F" stroke-width="3" fill="none"/>' for k in range(4))
            else:
                o = f'<ellipse cx="{cx}" cy="{cy+20}" rx="{r+14}" ry="{r-30}" fill="#F8FAFC" stroke="#1F2937" stroke-width="14"/>'
            return o
        return draw
    labels = [('PVC / ABS: cracks from settling, roots at bad joints', 'pvc'), ('Cast iron: corrodes and scales inside', 'iron'),
              ('Clay: roots at joints, cracking', 'clay'), ('Orangeburg: deforms and collapses', 'or')]
    for i in (0, 2):
        two_panel(d, 240, [(labels[i][0].split(':')[0], pipe_x(labels[i][1])), (labels[i + 1][0].split(':')[0], pipe_x(labels[i + 1][1]))])
    d.table(['Material', 'How it fails'], [[a.split(':')[0], a.split(': ')[1]] for a, _ in labels], [1, 2])


@diagram('zerowater-filter-stages-ion-exchange', 'How an ion-exchange pitcher filter differs')
def _(d):
    def draw(x, y):
        cx, cw, ch = x + 60, 150, 380
        o = rect(cx, y, cw, ch, '#F1F5F9', C['ink'], 3, 24)
        layers = [('#E2E8F0', 'Screen and fine mesh'), ('url(#carbon)', 'Activated carbon'), ('#FDE68A', 'Ion-exchange resin (cation and anion)'), ('#E2E8F0', 'Membrane and screen')]
        lh = (ch - 40) / 4
        pts = []
        for i, (f, lab) in enumerate(layers):
            ly = y + 20 + i * lh
            o += f'<rect x="{cx+12}" y="{ly:.1f}" width="{cw-24}" height="{lh-6:.1f}" fill="{f}"/>'
            pts.append((cx + cw - 12, ly + lh / 2, lab))
        o += callouts(pts, x + 300, INNER - 300, 18, y + 40, 46)
        o += rect(x + 330, y + 300, 120, 70, '#334155', C['ink'], 2, 12) + rect(x + 342, y + 312, 96, 34, '#DCFCE7', None, 0, 6) + text(x + 390, y + 337, 'TDS', 16, 700, C['ink'], 'middle')
        b, _ = tblock(x + 470, y + 304, 'Meter reading starts near zero; replace when it climbs to the maker\'s replacement point', INNER - 470, 16, 600, C['muted'])
        return o + b
    d.figure(390, draw)
    d.note('Carbon-only pitchers mainly improve taste; ion exchange also lowers dissolved solids, so cartridges run out faster with high-TDS water.', 'sky', 'i')


@diagram('water-filter-pitcher-cost-per-gallon', 'Cost per gallon of a pitcher filter')
def _(d):
    d.formula([('Cartridge price', '$ per filter'), '÷', ('Rated gallons', 'from the box or data sheet'), '=', ('Cost per gallon', 'compare this, not the pitcher price')])
    d.steps([('Find the cartridge price', 'Use the replacement price, not the starter pack.'),
             ('Find its rated capacity', 'Gallons on the certified listing or data sheet.'),
             ('Divide, then compare pitchers', 'A cheap pitcher with short-lived cartridges can cost more over a year.')], tone='gray')


@diagram('hard-water-vs-soft-water-effects', 'Hard water vs soft water')
def _(d):
    def side(hard):
        def draw(x, y, w):
            cx = x + w / 2
            o = circle(cx, y + 80, 62, '#F8FAFC', '#94A3B8', 12)
            if hard:
                o += circle(cx, y + 80, 50, 'none', '#E7E5E4', 18)
            o += text(cx, y + 172, 'Pipe inside', 15, 600, C['muted'], 'middle')
            o += f'<path d="M{cx-40} {y+200} h80 l-10 90 h-60 z" fill="#E0F2FE" stroke="{C["ink"]}" stroke-width="2"/>'
            if hard:
                for k in range(6):
                    o += circle(cx - 25 + (k % 3) * 22, y + 225 + (k // 3) * 28, 5, '#CBD5E1')
            o += text(cx, y + 312, 'Glass', 15, 600, C['muted'], 'middle')
            items = ['Scale narrows pipes and coats heaters', 'Spots on glasses and fixtures', 'Soap lathers poorly'] if hard else ['Little or no scale', 'Fewer spots', 'Soap lathers easily']
            yy = y + 334
            for it in items:
                b, h = tblock(x + 30, yy, it, w - 40, 16, 500, C['ink'])
                o += circle(x + 18, yy + 10, 4, C['teal']) + b
                yy += h + 6
            return o
        return draw
    two_panel(d, 460, [('Hard water', side(True)), ('Soft water', side(False))])


@diagram('septic-tank-riser-lid-cross-section', 'Septic tank riser and lid')
def _(d):
    def draw(x, y):
        o, h = ground(x, y + 60, INNER, [('', 180, 'url(#soil)')])
        o += rect(x + 120, y + 200, 500, 60, '#A8A29E', C['ink'], 3, 4) + rect(x + 300, y + 186, 140, 16, '#78716C', C['ink'], 2, 2)
        o += rect(x + 310, y + 70, 120, 120, '#4ADE80', C['ink'], 2, 0)
        for k in range(3):
            o += f'<line x1="{x+310}" y1="{y+110+k*30}" x2="{x+430}" y2="{y+110+k*30}" stroke="{C["ink"]}" stroke-width="2"/>'
        o += rect(x + 300, y + 50, 140, 22, '#15803D', C['ink'], 2, 4)
        o += circle(x + 320, y + 61, 5, '#E5E7EB', C['ink'], 1.5) + circle(x + 420, y + 61, 5, '#E5E7EB', C['ink'], 1.5)
        o += callouts([(x + 420, y + 61, 'Lid at lawn level, fastened with screws or a lock'), (x + 430, y + 140, 'Sealed riser rings'),
                       (x + 440, y + 194, 'Adapter ring sealed to the tank top'), (x + 600, y + 230, 'Tank top')], x + 480, INNER - 480, 16, y + 20, 26)
        return o
    d.figure(270, draw)
    d.note('Keep lids fastened and undamaged — an open or cracked lid is a fall hazard, especially for children.', 'red', '!')


@diagram('well-water-test-results-to-treatment-map', 'Match well test results to treatment')
def _(d):
    d.table(['Test result', 'Typical treatment'], [
        ['Bacteria (coliform, E. coli)', 'Fix the source, shock chlorinate, then UV (NSF/ANSI 55 Class A)'],
        ['Iron, manganese', 'Oxidizing iron filter; softener for low levels'],
        ['Rotten-egg odor (hydrogen sulfide)', 'Aeration, oxidation or catalytic carbon'],
        ['Hardness', 'Water softener'],
        ['Low pH (acidic)', 'Acid neutralizer'],
        ['Nitrate, arsenic, uranium', 'Reverse osmosis at the drinking tap'],
        ['Radon in water', 'Aeration or carbon (whole-house)'],
        ['Sediment', 'Sediment or spin-down filter'],
    ], [1, 1.4])


@diagram('residential-dry-well-cross-section-downspout', 'Dry well cross-section')
def _(d):
    def draw(x, y):
        o = house(x, y, 150, 170)
        o += pipe_v(x + 160, y + 60, 110, 12)
        o += f'<rect x="{x}" y="{y+170}" width="{INNER}" height="230" fill="url(#soil)"/><path d="M{x} {y+170} H{x+INNER}" stroke="{C["grass"]}" stroke-width="6"/>'
        o += pipe_h(x + 160, y + 205, 330, 14)
        o += f'<rect x="{x+480}" y="{y+180}" width="200" height="200" fill="url(#gravel)" stroke="{C["purple"]}" stroke-width="4" stroke-dasharray="9 6"/>'
        o += rect(x + 525, y + 195, 110, 150, '#F1F5F9', C['ink'], 3, 6)
        for k in range(4):
            o += circle(x + 545 + k * 24, y + 280, 5, C['ink'])
        for ax, ay, bx, by in ((x + 500, y + 380, x + 480, y + 420), (x + 580, y + 380, x + 580, y + 425), (x + 660, y + 380, x + 690, y + 420)):
            o += arrow(ax, ay, bx, by, C['sky'], 3)
        o += f'<path d="M{x+150} {y+395} H{x+480}" stroke="{C["red"]}" stroke-width="3"/><path d="M{x+150} {y+385} v20 M{x+480} {y+385} v20" stroke="{C["red"]}" stroke-width="3"/>'
        o += text(x + 315, y + 388, 'Setback from the foundation: per local code', 15, 700, C['red'], 'middle')
        o += text(x + 300, y + 195, 'Solid pipe', 15, 700, C['navy'], 'middle')
        o += text(x + 580, y + 158, 'Gravel wrapped in fabric', 14, 700, C['purple'], 'middle')
        return o
    d.figure(430, draw)
    d.note('Call 811 first, check permits and setbacks, and test how fast your soil drains — clay soils may not work.', 'amber', '!')


@diagram('thermal-expansion-tank-how-it-works', 'How a thermal expansion tank works')
def _(d):
    def tank(heating):
        def draw(x, y, w):
            cx = x + w / 2 - 60
            frac = 0.55 if heating else 0.2
            o = tank_v(cx, y + 10, 120, 240, [(frac, C['water']), (1 - frac - 0.05, '#E2E8F0')])
            dy = y + 10 + 240 - 4 - (240 - 42) * frac
            o += f'<path d="M{cx+4} {dy:.1f} Q{cx+60} {dy-(20 if heating else -6):.1f} {cx+116} {dy:.1f}" stroke="{C["purple"]}" stroke-width="5" fill="none"/>'
            o += text(cx + 60, y + 80, 'Air', 16, 700, C['muted'], 'middle')
            o += text(cx + 60, y + 230, 'Water', 16, 700, '#0369A1', 'middle')
            o += text(x + w / 2, y + 290, 'Water heater heating' if heating else 'Cold water, heater idle', 16, 700, C['navy'], 'middle')
            if heating:
                o += arrow(x + w / 2 + 100, y + 250, x + w / 2 + 100, y + 200, C['red'], 3) + text(x + w / 2 + 100, y + 190, 'Expands', 14, 700, C['red'], 'middle')
            return o
        return draw
    two_panel(d, 360, [('Cold', tank(False)), ('Heating', tank(True))])
    d.note('A check valve or pressure-reducing valve at the supply makes a "closed" system: heated water has nowhere to expand except into the tank.', 'sky', 'i')


@diagram('perc-test-hole-measuring-water-drop', 'How a perc test is done')
def _(d):
    def draw(x, y):
        o, h = ground(x, y, INNER, [('', 300, 'url(#soil)')])
        o += f'<path d="M{x+240} {y} V{y+260} H{x+400} V{y}" fill="#F8FAFC" stroke="{C["ink"]}" stroke-width="3"/>'
        o += f'<rect x="{x+243}" y="{y+235}" width="154" height="24" fill="url(#gravel)"/>'
        o += water(x + 243, y + 150, 154, 85) + f'<line x1="{x+243}" y1="{y+120}" x2="{x+397}" y2="{y+120}" stroke="#0369A1" stroke-width="3" stroke-dasharray="7 5"/>'
        o += text(x + 410, y + 125, 'Level at start', 16, 700, '#0369A1') + text(x + 410, y + 156, 'Level after the timed interval', 16, 700, '#0369A1')
        o += rect(x + 300, y - 20, 14, 260, '#FDE68A', C['ink'], 2, 2)
        for k in range(10):
            o += f'<line x1="{x+300}" y1="{y+k*26}" x2="{x+310}" y2="{y+k*26}" stroke="{C["ink"]}" stroke-width="2"/>'
        return o
    d.figure(300, draw)
    d.steps([('Dig holes to the planned drain-field depth', ''), ('Pre-soak so the soil is saturated', 'As the local code specifies.'),
             ('Time the water drop at set intervals', ''), ('Record the rate in minutes per inch', 'Reported with the soil evaluation.')], tone='gray')


@diagram('twin-tank-softener-alternating-regeneration', 'How a twin-tank softener alternates')
def _(d):
    def state(a_service):
        def draw(x, y, w):
            o = ''
            for i, lab in enumerate(('Tank A', 'Tank B')):
                tx = x + 30 + i * 120
                serving = (i == 0) == a_service
                o += tank_v(tx, y + 20, 90, 220, [(0.9, 'url(#resin)')])
                o += text(tx + 45, y + 268, lab, 16, 700, C['navy'], 'middle')
                o += text(tx + 45, y + 290, 'In service' if serving else 'Regenerating', 15, 700, C['green'] if serving else C['accent'], 'middle')
            o += tank_v(x + w - 70, y + 120, 50, 120, [(0.6, '#F1F5F9')])
            o += text(x + w - 45, y + 268, 'Brine', 14, 700, C['muted'], 'middle')
            return o
        return draw
    two_panel(d, 340, [('Cycle 1', state(True)), ('Cycle 2', state(False))])
    d.note('One tank always serves soft water while the other regenerates, so there is no hard-water window during regeneration.', 'sky', 'i')


@diagram('water-softener-salt-types-comparison', 'Water softener salt types')
def _(d):
    d.cards([dict(title='Evaporated salt pellets', text='Highest purity, least residue. Often recommended for most softeners.', tone='green'),
             dict(title='Solar salt crystals', text='High purity. Some crystals can bridge in some brine tanks.', tone='sky'),
             dict(title='Rock salt', text='More insoluble material. Cheaper, but the brine tank needs cleaning more often.', tone='amber'),
             dict(title='Potassium chloride', text='Sodium-free. Costs more; may need a higher salt setting — check the manual.', tone='purple')])


@diagram('under-sink-reverse-osmosis-system-stages', 'Under-sink RO: how the parts connect')
def _(d):
    d.chain([('Cold water line', 'Feed valve on the cold angle stop'), ('Sediment pre-filter', ''), ('Carbon pre-filter', 'Protects the membrane from chlorine'),
             ('RO membrane', 'Removes dissolved solids'), ('Storage tank', 'Or none on tankless units'), ('Carbon post-filter', 'Polishes taste'), ('RO faucet', '')],
            side=[(3, 'Reject water to the drain saddle')])


@diagram('ion-exchange-resin-bead-water-softening', 'Ion exchange step by step')
def _(d):
    def bead(regen):
        def draw(x, y, w):
            cx, cy = x + w / 2, y + 140
            o = circle(cx, cy, 80, '#FDE68A', '#B45309', 3)
            ions_on = ['Ca', 'Mg', 'Ca', 'Mg'] if not regen else ['Na', 'Na', 'Na', 'Na']
            for k, ion in enumerate(ions_on):
                a = k * math.pi / 2 + 0.6
                o += circle(cx + 80 * math.cos(a), cy + 80 * math.sin(a), 17, C['purple'] if ion != 'Na' else C['sky']) + text(cx + 80 * math.cos(a), cy + 80 * math.sin(a) + 6, ion, 14, 700, '#fff', 'middle')
            out = 'Na' if not regen else 'Ca'
            for k in range(3):
                o += circle(x + w - 50, y + 60 + k * 50, 15, C['sky'] if not regen else C['purple']) + text(x + w - 50, y + 66 + k * 50, out, 13, 700, '#fff', 'middle')
            o += arrow(cx + 95, cy, x + w - 70, cy, C['muted'], 2.5)
            lab = 'Beads grab hardness, release sodium into the water' if not regen else 'Strong brine pushes hardness off the beads to the drain'
            b, _ = tblock(x + 16, y + 240, lab, w - 32, 16, 600, C['navy'])
            return o + b
        return draw
    two_panel(d, 330, [('1  Service', bead(False)), ('2  Regeneration', bead(True))])


@diagram('portable-water-pump-types-uses', 'Small water pumps: types and uses')
def _(d):
    d.cards([dict(title='Submersible utility pump', text='Flooded basements, window wells, pool covers.', items=['Use a GFCI outlet', 'Never run it dry'], tone='sky'),
             dict(title='Electric transfer pump', text='Moving clean water between containers, draining heaters.', items=['Clean water only', 'Check the duty rating'], tone='teal'),
             dict(title='Gas-engine water or trash pump', text='Large volumes outdoors, construction.', items=['Carbon monoxide: run outdoors only'], tone='red'),
             dict(title='Hand or drill pump', text='Small jobs with no power.', items=['Low flow'], tone='gray')])


@diagram('portable-rv-water-softener-hookup', 'Portable softener hookup for an RV')
def _(d):
    d.chain([('Campground spigot', ''), ('Pressure regulator', ''), ('Sediment filter', 'Keeps grit out of the resin'),
             ('Portable softener tank', 'Regenerate with table salt per the maker'), ('Drinking-water-safe hose', ''), ('RV city-water inlet', '')])


@diagram('timer-vs-metered-softener-regeneration', 'Timer vs metered regeneration')
def _(d):
    def track(title, days_regen, usage, metered):
        def draw(x, y):
            o = text(x, y + 22, title, 20, 700, C['navy'])
            bw = (INNER) / 14
            for k in range(14):
                hgt = usage[k] * 70
                o += rect(x + k * bw + 4, y + 120 - hgt, bw - 8, hgt, C['sky'], None, 0, 3)
                if k in days_regen:
                    o += circle(x + k * bw + bw / 2, y + 140, 11, C['accent'])
            o += f'<line x1="{x}" y1="{y+120}" x2="{x+INNER}" y2="{y+120}" stroke="{C["line"]}" stroke-width="2"/>'
            return o
        d.figure(160, draw)
    use = [1, .4, .3, .9, .2, .2, .3, 1, .9, .9, .3, .2, .8, .9]
    track('Timer: regenerates on fixed days, whatever you used', [6, 13], use, False)
    track('Metered: regenerates when the used capacity runs out', [3, 8, 12], use, True)
    d.legend([('Water used each day', C['sky']), ('Regeneration', C['accent'])])
    d.note('Metered (demand-initiated) control matches salt and water use to what you actually used.', 'sky', 'i')


@diagram('rainwater-harvesting-system-components', 'Rainwater harvesting system parts')
def _(d):
    d.chain([('Roof and gutters', 'Gutter screens keep leaves out'), ('Downspout', ''), ('First-flush diverter', 'Sends the dirtiest first runoff away'),
             ('Tank with screened inlet', 'Covered and screened against mosquitoes'), ('Pump', 'To irrigation or treatment'), ('Use', 'Irrigation; household use needs treatment')],
            side=[(3, 'Overflow to a rain garden')])


@diagram('well-pressure-tank-drawdown-cycle', 'Pressure tank through a pump cycle')
def _(d):
    def draw(x, y):
        o = ''
        stages = [('At cut-in', 0.15, 40, 'Pump starts'), ('Filling', 0.35, 50, 'Pump running'), ('At cut-out', 0.55, 60, 'Pump stops')]
        cw = INNER / 3
        for i, (lab, frac, psi, sub) in enumerate(stages):
            tx = x + i * cw + cw / 2 - 55
            o += tank_v(tx, y + 120, 110, 240, [(frac, C['water'])], '#F1F5F9')
            o += rect(tx - 5, y + 40, 120, 56, C['skyl'], '#0369A1', 2, 10) + text(tx + 55, y + 78, f'{psi} psi', 24, 800, C['navy'], 'middle')
            o += text(tx + 55, y + 388, lab, 17, 700, C['navy'], 'middle') + text(tx + 55, y + 410, f'{psi} psi · {sub}', 15, 600, C['muted'], 'middle')
        return o
    d.figure(420, draw)
    d.note('Shown for a 40/60 switch. The water delivered between cut-out and cut-in is the drawdown.', 'sky', 'i')


@diagram('sump-pump-total-head-and-pump-curve', 'Total head and the pump curve')
def _(d):
    def draw(x, y):
        o = rect(x, y, 320, 300, '#F8FAFC', C['ink'], 2, 0)
        o += rect(x + 40, y + 200, 80, 90, '#F1F5F9', C['ink'], 2, 4) + rect(x + 60, y + 240, 40, 45, C['accent'], C['ink'], 2, 4)
        o += f'<path d="M{x+80} {y+240} V{y+40} H{x+320}" stroke="{C["ink"]}" stroke-width="6" fill="none"/>'
        o += f'<path d="M{x+20} {y+240} V{y+40}" stroke="{C["red"]}" stroke-width="3"/>' + text(x + 26, y + 150, 'Vertical lift', 15, 700, C['red'])
        o += f'<path d="M{x+80} {y+20} H{x+320}" stroke="{C["purple"]}" stroke-width="3"/>' + text(x + 200, y + 15, 'Horizontal run', 15, 700, C['purple'], 'middle')
        gx, gy, gw, gh = x + 400, y + 10, 320, 260
        o += f'<path d="M{gx} {gy} V{gy+gh} H{gx+gw}" stroke="{C["ink"]}" stroke-width="2" fill="none"/>'
        o += f'<path d="M{gx} {gy+20} Q{gx+180} {gy+40} {gx+300} {gy+gh-10}" stroke="{C["sky"]}" stroke-width="4" fill="none"/>'
        o += circle(gx + 180, gy + 105, 9, C['accent']) + text(gx + 195, gy + 98, 'Operating point', 15, 700, '#B45309')
        o += text(gx + gw / 2, gy + gh + 26, 'Flow (gallons per hour)', 15, 700, C['muted'], 'middle')
        o += f'<text x="{gx-14}" y="{gy+gh/2}" font-size="15" font-weight="700" fill="{C["muted"]}" text-anchor="middle" transform="rotate(-90 {gx-14} {gy+gh/2})">Total head (feet)</text>'
        return o
    d.figure(310, draw)
    d.formula([('Vertical lift', 'feet'), '+', ('Friction loss', 'from pipe length, size, fittings'), '=', ('Total head', 'feet')])
    d.note('Read the pump\'s curve at your total head: the flow there must beat your measured inflow.', 'sky', 'i')


@diagram('septic-system-common-failure-points', 'Where septic systems usually fail')
def _(d):
    def draw(x, y):
        o = f'<rect x="{x}" y="{y+120}" width="{INNER}" height="200" fill="url(#soil)"/><path d="M{x} {y+120} H{x+INNER}" stroke="{C["grass"]}" stroke-width="6"/>'
        o += house(x, y, 130, 120) + pipe_h(x + 110, y + 160, 80, 16)
        t, lv = septic(x + 190, y + 150, 230, 130, filt=True, tee=False)
        o += t + pipe_h(x + 450, y + 170, 60, 16) + rect(x + 505, y + 150, 50, 50, '#D6D3D1', C['ink'], 2, 4)
        for k in range(3):
            o += f'<rect x="{x+570}" y="{y+150+k*45}" width="160" height="22" fill="url(#gravel)"/>' + pipe_h(x + 570, y + 161 + k * 45, 160, 10)
        for n, (px, py) in enumerate([(x + 225, y + 190), (x + 375, y + 215), (x + 140, y + 140), (x + 268, y + 95), (x + 650, y + 285), (x + 530, y + 130)]):
            o += badge(px, py, n + 1, C['red'])
        return o
    d.figure(320, draw)
    d.steps([('Broken or missing baffle', 'Replace the baffle or install a tee.'), ('Clogged effluent filter', 'Clean or replace the filter.'),
             ('Crushed or root-filled pipes', 'Clear or replace the line.'), ('Cracked or unsafe lid', 'Replace the lid, add a riser.'),
             ('Saturated drain field', 'Rest, repair or replace the field.'), ('Failed pump or tilted distribution box', 'Replace the pump and check floats and alarm; level the box.')], arrows=False, tone='red')


@diagram('septic-company-hiring-checklist', 'Questions to ask a septic company')
def _(d):
    d.steps([('Are you licensed or registered in this county?', ''), ('Do you pump through the main manhole and measure sludge and scum?', ''),
             ('Will I get a written report on tank condition and baffles?', ''), ('Is digging, filter cleaning or disposal extra?', ''),
             ('Do you carry liability insurance?', '')], arrows=False, tone='green')


@diagram('refrigerator-water-filter-locations', 'Where refrigerator filters are')
def _(d):
    d.cards([dict(title='1  Inside, upper right', text='Push-in or twist cartridge behind a small cover.', tone='sky'),
             dict(title='2  Inside, back corner', text='Twist-in cartridge, often near the crisper drawers.', tone='sky'),
             dict(title='3  Base grille', text='Push-button release at the bottom front.', tone='sky'),
             dict(title='4  Door or dispenser', text='In a door bin or behind the dispenser panel.', tone='sky')])
    d.note('The filter number is printed on the cartridge itself and in the owner\'s manual.', 'gray', 'i')


@diagram('water-softener-installation-plumbing-layout', 'Water softener plumbing layout')
def _(d):
    d.chain([('Well tank or water meter', ''), ('Main shutoff', ''), ('Branch to outdoor hose bibs', 'Left hard — no need to soften irrigation'),
             ('Sediment filter', ''), ('Bypass valve', 'Lets you isolate the softener'), ('Softener', ''), ('House', '')],
            side=[(5, 'Drain line to an air gap; brine overflow to drain')])


@diagram('septic-inspection-home-buyer-checklist', 'Visual vs full septic inspection')
def _(d):
    d.table(['', 'Visual (walk-through)', 'Full inspection'], [
        ['Tank opened?', 'Usually not', 'Yes, often pumped'],
        ['Baffles and filter checked?', 'no', 'yes'],
        ['Drain field evaluated?', 'Surface signs only', 'Probing, hydraulic load test or camera where used'],
        ['Useful for a sale?', 'Limited', 'Recommended'],
    ], [1.2, 1, 1.3])


@diagram('countertop-water-filter-types', 'Countertop filter types')
def _(d):
    d.cards([dict(title='Gravity dispenser', text='Water drips through cartridges.', items=['No plumbing', 'Slow', 'Check certified claims'], tone='sky'),
             dict(title='Faucet-diverter', text='A hose runs from the faucet to the unit.', items=['Faster flow', 'Needs a standard faucet'], tone='teal'),
             dict(title='Countertop RO', text='Fill a reservoir; plug-in RO.', items=['No install', 'Uses power and reject water'], tone='purple')], cols=1)


@diagram('is-my-tap-water-safe-decision-flow', 'Is my tap water safe? Four checks')
def _(d):
    d.decision([('On a private well?', 'Test it yourself — no utility does it for you', 'amber'),
                ('Is there a boil-water or do-not-drink notice?', 'Follow the notice until it is lifted', 'red'),
                ('Does the Consumer Confidence Report show violations or high levels?', 'Use a filter certified for that contaminant', 'sky'),
                ('Lead service line or older lead solder?', 'Test for lead; use a filter certified for lead', 'sky')],
               final=('No issues found — no action needed beyond normal checks', 'green'))


@diagram('rainwater-treatment-train-for-household-use', 'Rainwater treatment train')
def _(d):
    d.steps([('Gutter screens and first flush', 'Keep debris and the dirtiest runoff out.'), ('Settling in a covered tank', 'Let particles drop out.'),
             ('Floating intake', 'Draw cleaner water from below the surface.'), ('Sediment filters', 'Remove particles before disinfection.'),
             ('Carbon', 'Taste, odor, some chemicals.'), ('UV disinfection', 'Inactivate germs in clear water.')], tone='sky')


@diagram('tankless-vs-tank-reverse-osmosis', 'Tankless vs tank RO: what the specs mean')
def _(d):
    d.cards([dict(title='Tank RO', items=['Membrane fills a pressurized tank slowly', 'Flow at the faucet drops as the tank empties', 'No electricity needed', 'Larger footprint'], tone='sky'),
             dict(title='Tankless RO', items=['Built-in pump pushes water through on demand', 'Rated in gallons per day (GPD) and faucet flow', 'Needs an outlet', 'Compact'], tone='teal')])
    d.note('Compare the certified listing (NSF/ANSI 58), the drain ratio and filter costs, not only the GPD figure.', 'sky', 'i')


@diagram('kitchen-sink-drain-p-trap-clog-points', 'Where kitchen drains clog')
def _(d):
    def draw(x, y):
        o = rect(x + 60, y, 520, 90, '#F1F5F9', C['ink'], 3, 6) + f'<line x1="{x+320}" y1="{y}" x2="{x+320}" y2="{y+90}" stroke="{C["ink"]}" stroke-width="3"/>'
        o += rect(x + 150, y + 90, 80, 90, '#94A3B8', C['ink'], 2, 8) + text(x + 190, y + 140, 'Disposal', 14, 700, '#fff', 'middle')
        o += pipe_v(x + 450, y + 90, 80, 18) + pipe_h(x + 190, y + 190, 270, 18)
        o += f'<path d="M{x+450} {y+190} v60 q0 40 40 40 q40 0 40 -40 v-20 h120" fill="none" stroke="{C["ink"]}" stroke-width="20"/>'
        o += f'<path d="M{x+450} {y+190} v60 q0 40 40 40 q40 0 40 -40 v-20 h120" fill="none" stroke="#E2E8F0" stroke-width="14"/>'
        o += rect(x + 650, y + 200, 30, 60, '#94A3B8', C['ink'], 2, 2)
        o += badge(x + 320, y + 190, 1, C['red']) + badge(x + 490, y + 300, 2, C['red']) + badge(x + 610, y + 230, 3, C['red'])
        return o
    d.figure(330, draw)
    d.steps([('Continuous waste', 'The pipe joining both bowls and the disposal.'), ('P-trap', 'Grease and food collect in the bend.'),
             ('Trap arm to the wall stub', 'Clogs here often need a hand auger.')], arrows=False, tone='red')
    d.note('Avoid chemical drain openers on a septic system; a plunger, a trap cleanout or a hand auger come first.', 'amber', '!')
