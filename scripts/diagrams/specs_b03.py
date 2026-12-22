"""Batch 3 diagrams."""
import math
from reg import diagram
from lib import C, PAD, INNER, W, TONES, rect, circle, text, tblock, arrow, polyarrow, badge, mark, leader, tw
from art import ground, tank_v, septic, house, pipe_h, pipe_v, callouts, water, drops, gauge, toilet, faucet
from specs_b02 import two_panel


def sep_system(x, y, nums=None, field=3, tank_kw=None):
    """House → tank → d-box → laterals. Returns svg; nums: list of (x, y) offsets for numbered badges."""
    o = f'<rect x="{x}" y="{y+120}" width="{INNER}" height="220" fill="url(#soil)"/><path d="M{x} {y+120} H{x+INNER}" stroke="{C["grass"]}" stroke-width="6"/>'
    o += f'<rect x="{x}" y="{y+300}" width="{INNER}" height="40" fill="url(#aquifer)"/>'
    o += house(x, y, 130, 120) + pipe_h(x + 110, y + 160, 80, 16)
    t, lv = septic(x + 190, y + 150, 230, 130, **(tank_kw or dict(filt=True, tee=False)))
    o += t + pipe_h(x + 450, y + 170, 60, 16) + rect(x + 505, y + 150, 50, 50, '#D6D3D1', C['ink'], 2, 4)
    for k in range(field):
        o += f'<rect x="{x+570}" y="{y+150+k*45}" width="160" height="22" fill="url(#gravel)"/>' + pipe_h(x + 570, y + 161 + k * 45, 160, 10)
        o += f'<path d="M{x+555} {y+175} L{x+570} {y+161+k*45}" stroke="{C["ink"]}" stroke-width="3"/>'
    for k in range(4):
        o += arrow(x + 590 + k * 38, y + 262, x + 590 + k * 38, y + 296, C['green'], 2.5)
    for n, (px, py) in enumerate(nums or []):
        o += badge(x + px, y + py, n + 1, C['accent'])
    return o


@diagram('toilet-flange-height-and-wax-seal', 'Toilet flange and wax seal')
def _(d):
    def draw(x, y):
        o = f'<rect x="{x}" y="{y+200}" width="{INNER}" height="30" fill="url(#concH)"/><rect x="{x}" y="{y+230}" width="{INNER}" height="40" fill="url(#woodH)" opacity=".75"/>'
        o += text(x + 10, y + 220, 'Finished floor', 15, 700, C['ink']) + text(x + 10, y + 256, 'Subfloor', 15, 700, C['ink'])
        o += pipe_v(x + 360, y + 230, 120, 70)
        o += rect(x + 300, y + 190, 120, 14, '#94A3B8', C['ink'], 2, 3)
        o += f'<ellipse cx="{x+360}" cy="{y+178}" rx="54" ry="14" fill="#FBBF24" stroke="{C["ink"]}" stroke-width="2"/>'
        o += f'<path d="M{x+236} {y+20} H{x+484} C{x+484} {y+90} {x+440} {y+112} {x+432} {y+130} C{x+430} {y+150} {x+440} {y+160} {x+448} {y+168} H{x+272} C{x+280} {y+160} {x+290} {y+150} {x+288} {y+130} C{x+280} {y+112} {x+236} {y+90} {x+236} {y+20} Z" fill="url(#pvcV)" stroke="#334155" stroke-width="2"/>'
        o += rect(x + 226, y + 6, 268, 18, '#F1F5F9', C['ink'], 2, 9)
        o += rect(x + 335, y + 150, 50, 30, '#F8FAFC', C['ink'], 2, 6)
        o += callouts([(x + 360, y + 160, 'Toilet horn (outlet)'), (x + 400, y + 178, 'Wax ring, compressed by the toilet'),
                       (x + 410, y + 197, 'Flange top sits on or slightly above the finished floor'), (x + 360, y + 300, 'Drain pipe')], x + 520, INNER - 520, 16, y + 50, 26)
        return o
    d.figure(350, draw)
    d.note('A flange below the finished floor (after new tile, for example) needs a spacer or extension ring, or a thicker wax ring, so the seal is fully compressed.', 'sky', 'i')


@diagram('heat-pump-water-heater-how-it-works', 'How a heat pump water heater works')
def _(d):
    def draw(x, y):
        tx = x + 80
        o = rect(tx, y + 110, 180, 300, '#F8FAFC', C['ink'], 3, 14) + rect(tx, y + 10, 180, 100, '#CBD5E1', C['ink'], 3, 14)
        o += circle(tx + 50, y + 60, 26, '#fff', C['ink'], 2) + f'<path d="M{tx+50} {y+38} v44 M{tx+28} {y+60} h44" stroke="{C["ink"]}" stroke-width="3"/>'
        o += rect(tx + 100, y + 40, 60, 40, C['accent'], C['ink'], 2, 6)
        for k in range(8):
            o += f'<path d="M{tx} {y+140+k*32} h180" stroke="{C["red"]}" stroke-width="4"/>'
        o += water(tx + 4, y + 130, 172, 270) + ''.join(f'<path d="M{tx+4} {y+140+k*32} h172" stroke="{C["red"]}" stroke-width="4" opacity=".75"/>' for k in range(8))
        o += arrow(tx - 60, y + 50, tx - 4, y + 50, C['red'], 3) + text(x - 18, y + 2, 'Warm room air in', 14, 700, C['red'])
        o += arrow(tx + 184, y + 30, tx + 240, y + 30, C['sky'], 3) + text(tx + 245, y + 35, 'Cooler air out', 14, 700, C['sky'])
        o += callouts([(tx + 50, y + 60, 'Fan pulls air over the evaporator'), (tx + 130, y + 60, 'Compressor raises the refrigerant\'s temperature'),
                       (tx + 176, y + 200, 'Hot refrigerant coil heats the tank water'), (tx + 176, y + 360, 'Backup electric elements for high demand')],
                      x + 380, INNER - 380, 16, y + 90, 40)
        return o
    d.figure(420, draw)
    d.note('Heat pump models need space and air around them, and a condensate drain.', 'sky', 'i')


@diagram('sewer-cleanout-locations-house-to-street', 'Where cleanouts are')
def _(d):
    def draw(x, y):
        o = house(x, y, 260, 200)
        o += f'<rect x="{x}" y="{y+200}" width="{INNER}" height="140" fill="url(#soil)"/><path d="M{x} {y+200} H{x+INNER}" stroke="{C["grass"]}" stroke-width="6"/>'
        o += pipe_h(x + 20, y + 180, 220, 16) + pipe_h(x + 230, y + 250, 360, 18) + pipe_h(x + 580, y + 300, 150, 30)
        o += f'<path d="M{x+240} {y+188} L{x+240} {y+250}" stroke="{C["ink"]}" stroke-width="14"/>'
        for px, top, lab in ((x + 60, y + 150, 1), (x + 320, y + 190, 2), (x + 560, y + 190, 3)):
            o += pipe_v(px, top, (y + 250 if px > x + 100 else y + 180) - top, 12) + badge(px, top - 18, lab, C['accent'])
        o += text(x + 650, y + 340, 'City main', 15, 700, C['ink'], 'middle')
        return o
    d.figure(350, draw)
    d.steps([('Indoor cleanout', 'On the building drain or at the base of a stack.'), ('Two-way or exterior cleanout', 'Just outside the foundation; lets a pro snake toward the house or the street.'),
             ('Property-line cleanout', 'Near the property line; where the utility\'s part may begin in some cities.')], arrows=False)


@diagram('how-a-septic-system-works-step-by-step', 'How a septic system works')
def _(d):
    d.figure(340, lambda x, y: sep_system(x, y, [(150, 140), (305, 296), (373, 230), (530, 130), (650, 175), (650, 320)]))
    d.steps([('Wastewater leaves the house', 'Through one building sewer pipe.'), ('Solids settle in the tank', 'Scum floats, sludge sinks; bacteria break some of it down.'),
             ('Effluent passes the outlet and filter', 'Baffles and the filter hold back scum and solids.'), ('Distribution box splits the flow', 'Effluent goes evenly to each trench.'),
             ('Drain field trenches release it', 'Perforated pipes in gravel or chambers.'), ('Soil treats it', 'Soil filters and microbes treat it before it reaches groundwater.')])


@diagram('septic-tank-size-by-bedrooms', 'Tank size goes by bedrooms')
def _(d):
    def draw(x, y):
        o, _h = ground(x, y + 120, INNER, [('', 220, 'url(#soil)')])
        for i, n in enumerate((2, 3, 4, 5)):
            cx, w, h = x + INNER / 8 + i * INNER / 4, 92 + i * 18, 78 + i * 16
            hw = 74 + i * 14
            o += house(cx - hw / 2, y + 118 - hw * 0.86, hw, hw * 0.86)
            ty = y + 178
            for k in (-1, 1):
                o += rect(cx + k * w * 0.26 - 11, y + 122, 22, ty - y - 120, '#16A34A', C['ink'], 1.6, 2)
            o += rect(cx - w / 2, ty, w, h, '#A8A29E', C['ink'], 2, 5)
            o += f'<rect x="{cx-w/2+7:.1f}" y="{ty+16}" width="{w-14}" height="{h-23}" fill="url(#effg)"/><rect x="{cx-w/2+7:.1f}" y="{ty+16}" width="{w-14}" height="9" fill="url(#scum)"/><rect x="{cx-w/2+7:.1f}" y="{ty+h-7-h*0.2:.1f}" width="{w-14}" height="{h*0.2:.1f}" fill="url(#sludge)"/>'
            o += text(cx, y + 332, f'{n} bedrooms', 17, 700, C['navy'], 'middle')
        o += arrow(x + 60, y + 366, x + INNER - 60, y + 366, C['teal'], 3) + text(x + INNER / 2, y + 392, 'More bedrooms, larger required tank', 17, 700, C['teal'], 'middle')
        return o
    d.figure(400, draw)
    d.note('Minimum tank sizes are set by state and local code, usually by bedrooms; check your county permit records for your actual tank.', 'amber', '!')


@diagram('septic-additives-vs-pumping', 'Additives vs pumping')
def _(d):
    def tank(pumped):
        def draw(x, y, w):
            t, lv = septic(x + 70, y + 70, w - 140, 170, scum=0.05 if pumped else 0.2, sludge=0.04 if pumped else 0.35)
            lab = 'After pumping: sludge and scum removed' if pumped else 'With an additive: sludge keeps building up'
            b, _ = tblock(x + 16, y + 262, lab, w - 32, 16, 600, C['navy'])
            return t + b
        return draw
    two_panel(d, 345, [('With additive', tank(False)), ('After pumping', tank(True))])
    d.note('EPA does not recommend relying on additives; only pumping removes the solids.', 'amber', '!')


@diagram('inline-water-filter-installation-flow-direction', 'Installing an inline filter')
def _(d):
    def draw(x, y):
        o = pipe_h(x, y + 90, INNER, 20)
        o += circle(x + 120, y + 90, 22, C['sky'], C['ink']) + text(x + 120, y + 140, 'Shutoff', 16, 700, C['navy'], 'middle')
        o += rect(x + 260, y + 60, 220, 60, C['skyl'], '#0369A1', 3, 30) + text(x + 370, y + 96, 'Inline filter', 17, 700, '#0369A1', 'middle')
        o += arrow(x + 300, y + 40, x + 440, y + 40, C['red'], 4) + text(x + 370, y + 26, 'Arrow on the housing = flow direction', 16, 700, C['red'], 'middle')
        o += rect(x + 238, y + 78, 24, 24, '#94A3B8', C['ink'], 2, 3) + rect(x + 478, y + 78, 24, 24, '#94A3B8', C['ink'], 2, 3)
        o += text(x + 370, y + 150, 'Compression or push-fit fittings', 15, 600, C['muted'], 'middle')
        o += arrow(x + 560, y + 90, x + 700, y + 90, C['sky'], 4) + text(x + 630, y + 70, 'To fridge, ice maker or tap', 15, 700, C['sky'], 'middle')
        return o
    d.figure(170, draw)
    d.steps([('Shut off the water and relieve pressure', ''), ('Install with the arrow pointing downstream', ''), ('Flush the cartridge as the maker directs, then check for leaks', '')], tone='gray')


@diagram('faucet-mount-water-filter-diverter-valve', 'How a faucet-mount filter works')
def _(d):
    def mode(filtered):
        def draw(x, y, w):
            o = rect(x + 16, y + 214, 104, 12, '#CBD5E1', C['ink'], 1.6, 3)
            o += faucet(x + 60, y + 214, 130, 176)
            tx, ty = x + 190, y + 72
            o += rect(tx - 22, ty, 44, 34, '#E2E8F0', C['ink'], 2, 5)                       # adapter and diverter on the spout
            o += rect(tx + 22, ty + 4, 26, 26, '#CBD5E1', C['ink'], 2, 4)
            o += rect(tx + 44, ty - 34, 62, 104, '#F1F5F9', C['ink'], 2, 16)                # cartridge body beside the spout
            o += f'<rect x="{tx+54}" y="{ty-20}" width="42" height="76" rx="8" fill="url(#carbon)" opacity="{0.95 if filtered else 0.35}"/>'
            o += rect(tx + 66, ty + 70, 18, 14, '#94A3B8', C['ink'], 1.6, 3)
            if filtered:
                o += f'<path d="M{tx-34} {ty+17} l-26 -12" stroke="#334155" stroke-width="7" stroke-linecap="round"/>'
                o += arrow(tx + 75, ty + 86, tx + 75, ty + 146, C['sky'], 5)
            else:
                o += f'<path d="M{tx-34} {ty+17} l-26 14" stroke="#334155" stroke-width="7" stroke-linecap="round"/>'
                o += arrow(tx, ty + 36, tx, ty + 146, '#64748B', 5)
            o += circle(tx - 32, ty + 17, 7, '#94A3B8', C['ink'])
            lab = 'Lever on filter: water passes the cartridge' if filtered else 'Lever off: unfiltered water bypasses it'
            return o + tblock(x + 16, y + 240, lab, w - 32, 16, 600, C['navy'])[0]
        return draw
    two_panel(d, 330, [('Filtered', mode(True)), ('Bypass', mode(False))])
    d.note('Fits most standard round faucets; pull-down, sprayer and some designer spouts may not take an adapter.', 'sky', 'i')


@diagram('water-softener-three-valve-bypass', 'Three-valve bypass: service vs bypass')
def _(d):
    def state(service):
        def draw(x, y, w):
            o = pipe_h(x + 20, y + 40, w - 40, 16)
            o += pipe_v(x + 60, y + 40, 140, 16) + pipe_v(x + w - 60, y + 40, 140, 16) + pipe_h(x + 60, y + 180, w - 120, 16)
            o += rect(x + w / 2 - 50, y + 150, 100, 70, '#FDE68A', C['ink'], 2, 8) + text(x + w / 2, y + 190, 'Softener', 15, 700, C['ink'], 'middle')
            def valve(cx, cy, open_):
                return circle(cx, cy, 14, C['green'] if open_ else C['red'], C['ink'])
            o += valve(x + 60, y + 100, service) + valve(x + w - 60, y + 100, service) + valve(x + w / 2, y + 40, not service)
            if service:
                o += polyarrow([(x + 25, y + 20), (x + 75, y + 20)], C['sky']) + arrow(x + 80, y + 70, x + 80, y + 150, C['sky'], 3)
            else:
                o += arrow(x + 40, y + 18, x + w - 40, y + 18, C['sky'], 3)
            lab = 'Inlet and outlet open, bypass closed' if service else 'Bypass open, inlet and outlet closed'
            b, _ = tblock(x + 16, y + 236, lab, w - 32, 16, 600, C['navy'])
            return o + b
        return draw
    two_panel(d, 290, [('Service', state(True)), ('Bypass', state(False))])
    d.legend([('Open valve', C['green']), ('Closed valve', C['red'])])


@diagram('ph-scale-drinking-water-alkaline', 'The pH scale and drinking water')
def _(d):
    def draw(x, y):
        cols = ['#DC2626', '#EA580C', '#F59E0B', '#EAB308', '#84CC16', '#22C55E', '#10B981', '#14B8A6', '#06B6D4', '#0EA5E9', '#3B82F6', '#6366F1', '#7C3AED', '#9333EA', '#A21CAF']
        bw = INNER / 15
        o = ''
        for i in range(15):
            o += f'<rect x="{x+i*bw:.1f}" y="{y+40}" width="{bw+0.5:.1f}" height="50" fill="{cols[i]}"/>' + text(x + i * bw + bw / 2, y + 72, i, 17, 700, '#fff', 'middle')
        o += f'<path d="M{x+6.5*bw} {y+100} v12 H{x+9*bw} v-12" stroke="{C["teal"]}" stroke-width="3" fill="none"/>'
        o += text(x + 7.75 * bw, y + 136, 'EPA guideline for tap water: 6.5–8.5', 16, 700, C['teal'], 'middle')
        o += f'<path d="M{x+8*bw} {y+30} v-12 H{x+10.5*bw} v12" stroke="{C["purple"]}" stroke-width="3" fill="none"/>'
        o += text(x + 9.25 * bw, y + 10, 'Alkaline water products', 16, 700, C['purple'], 'middle')
        o += text(x, y + 170, 'Acidic', 16, 700, C['red']) + text(x + 7.5 * bw, y + 170, 'Neutral 7', 16, 700, C['green'], 'middle') + text(x + INNER, y + 170, 'Basic (alkaline)', 16, 700, C['purple'], 'end')
        return o
    d.figure(180, draw)
    d.note('The 6.5–8.5 range is EPA\'s secondary (non-health) guideline; alkaline products are typically labeled above 8.', 'sky', 'i')


@diagram('home-water-tester-types-what-they-measure', 'Home water testers: what they measure')
def _(d):
    d.table(['Tester', 'Measures', 'Can\'t tell you'], [
        ['TDS meter', 'Total dissolved solids (by conductivity)', 'Which minerals or contaminants'],
        ['Test strips', 'Ranges for hardness, chlorine, pH, nitrate and more', 'Precise values — color reading is approximate'],
        ['Drop-count or color-disc kits', 'Hardness, iron, chlorine more precisely', 'Results if instructions are not followed exactly'],
        ['Digital pH or chlorine meter', 'One parameter', 'Accurate values without calibration'],
        ['Bacteria presence/absence kit', 'Coliform', 'A confirmed result — confirm positives with a certified lab'],
    ], [1, 1.2, 1.2])


@diagram('gravity-water-filter-how-it-works', 'Inside a gravity filter')
def _(d):
    def draw(x, y):
        bx, bw = x + 120, 220
        o = rect(bx, y + 10, bw, 170, '#E2E8F0', C['ink'], 3, 10) + water(bx + 4, y + 60, bw - 8, 116)
        o += rect(bx, y + 190, bw, 200, '#E2E8F0', C['ink'], 3, 10) + water(bx + 4, y + 300, bw - 8, 86)
        for k in (0, 1):
            ex = bx + 50 + k * 90
            o += rect(ex - 18, y + 90, 36, 130, '#F8FAFC', C['ink'], 2, 14)
            o += arrow(ex, y + 160, ex, y + 260, C['sky'], 3)
        o += rect(bx + bw - 10, y + 340, 40, 16, '#94A3B8', C['ink'], 2, 3)
        o += callouts([(bx + bw - 6, y + 100, 'Upper chamber: pour untreated water in'), (bx + 140, y + 150, 'Filter elements hang into the lower chamber'),
                       (bx + bw - 6, y + 320, 'Lower chamber collects filtered water'), (bx + bw + 30, y + 348, 'Spigot')], x + 420, INNER - 420, 16, y + 50, 34)
        return o
    d.figure(400, draw)
    d.note('Gravity does the work, so flow is slow; certified claims depend on the exact elements used.', 'sky', 'i')


@diagram('hard-water-treatment-options-decision', 'Hard water: which option?')
def _(d):
    d.table(['Option', 'Removes hardness?', 'Best for'], [
        ['Ion-exchange softener', 'yes', 'Whole-house scale, soap and spots'],
        ['Salt-free conditioner (TAC)', 'no', 'Reducing scale where salt is not wanted'],
        ['Reverse osmosis (point of use)', 'At one tap', 'Drinking water'],
        ['Descaling and cleaning', 'no', 'Managing deposits'],
    ], [1.3, 0.8, 1.3])
    d.decision([('Want soft water everywhere?', 'Ion-exchange softener', 'teal'), ('Salt or discharge not allowed?', 'TAC conditioner for scale', 'purple')],
               final=('Only drinking water matters — RO at the kitchen tap', 'sky'))


@diagram('aerobic-treatment-unit-and-mound-system', 'Aerobic treatment unit and mound system')
def _(d):
    def atu(x, y):
        o = text(x, y + 22, 'Aerobic treatment unit (ATU)', 20, 700, C['navy'])
        o += f'<rect x="{x}" y="{y+40}" width="{INNER}" height="200" fill="url(#soil)" rx="8"/>'
        for i, (lab, f) in enumerate((('Pretreatment', C['effl']), ('Aeration', '#BFDBFE'), ('Clarifier', '#DBEAFE'))):
            bx = x + 60 + i * 210
            o += rect(bx, y + 70, 190, 140, f, C['ink'], 3, 6) + text(bx + 95, y + 230, lab, 16, 700, C['navy'], 'middle')
            if i == 1:
                for k in range(10):
                    o += circle(bx + 30 + (k % 5) * 32, y + 120 + (k // 5) * 40, 6, '#fff', '#3B82F6', 1.5)
        o += rect(x + 330, y + 46, 80, 26, C['accent'], C['ink'], 2, 4) + text(x + 370, y + 64, 'Air pump', 13, 700, C['ink'], 'middle')
        return o
    d.figure(250, atu)

    def mound(x, y):
        o = text(x, y + 22, 'Mound system', 20, 700, C['navy'])
        o += f'<rect x="{x}" y="{y+150}" width="{INNER}" height="90" fill="url(#soil)" rx="8"/><rect x="{x}" y="{y+210}" width="{INNER}" height="30" fill="url(#aquifer)"/>'
        o += f'<path d="M{x+180} {y+150} L{x+300} {y+60} H{x+560} L{x+680} {y+150} Z" fill="url(#sand)" stroke="{C["ink"]}" stroke-width="2"/>'
        o += f'<path d="M{x+300} {y+60} H{x+560}" stroke="{C["grass"]}" stroke-width="6"/>'
        o += rect(x + 330, y + 100, 200, 24, 'url(#gravel)', None, 0, 2) + pipe_h(x + 330, y + 112, 200, 10)
        o += rect(x + 30, y + 100, 100, 100, C['effl'], C['ink'], 3, 6) + text(x + 80, y + 92, 'Pump chamber', 14, 700, C['navy'], 'middle')
        o += polyarrow([(x + 130, y + 150), (x + 180, y + 150), (x + 330, y + 112)], C['sky'])
        o += text(x + 430, y + 145, 'Sand fill above native soil', 15, 700, C['navy'], 'middle')
        o += text(x + 700, y + 232, 'High water table', 14, 700, '#0369A1', 'end')
        return o
    d.figure(250, mound)
    d.note('Both need regular professional maintenance; ATUs usually need a service contract and yearly inspection.', 'sky', 'i')


@diagram('shower-filter-vs-whole-house-softener', 'Shower filter vs whole-house softener')
def _(d):
    def scene(whole):
        def draw(x, y, w):
            o = house(x + 20, y + 10, w - 40, 220, door=False)
            fx = [(x + 70, y + 160, 'Kitchen'), (x + 160, y + 160, 'Shower'), (x + 250, y + 160, 'Laundry')]
            for k, (fx_, fy, lab) in enumerate(fx):
                treated = whole or lab == 'Shower'
                o += circle(fx_, fy, 18, C['sky'] if treated else '#E2E8F0', C['ink']) + text(fx_, fy + 40, lab, 13, 700, C['navy'], 'middle')
            if whole:
                o += rect(x + 20, y + 250, 90, 40, '#FDE68A', C['ink'], 2, 6) + text(x + 65, y + 276, 'Softener', 14, 700, C['ink'], 'middle')
            else:
                o += rect(x + 150, y + 105, 22, 22, '#FDE68A', C['ink'], 2, 4)
            lab = 'Softens water for every fixture' if whole else 'Treats only the shower; most do not remove hardness'
            b, _ = tblock(x + 16, y + 300, lab, w - 32, 15, 600, C['navy'])
            return o + b
        return draw
    two_panel(d, 360, [('Shower filter', scene(False)), ('Whole-house softener', scene(True))])
    d.legend([('Treated', C['sky']), ('Untreated', '#E2E8F0')])


@diagram('signs-of-hard-water-around-the-home', 'Signs of hard water around the home')
def _(d):
    d.cards([dict(title='Faucets and showerheads', text='White crust, reduced flow', tone='gray'), dict(title='Glassware and dishes', text='Cloudy film, spots', tone='gray'),
             dict(title='Shower and tub', text='Soap scum', tone='gray'), dict(title='Laundry', text='Stiff, dull fabric', tone='gray'),
             dict(title='Water heater', text='Popping or rumbling from sediment', tone='gray'), dict(title='Kettles', text='Scale inside', tone='gray')])
    d.note('Confirm with a hardness test before buying treatment.', 'sky', 'i')


@diagram('labeled-septic-system-diagram-all-parts', 'Septic system: all parts labeled')
def _(d):
    def top(x, y):
        o = rect(x, y, INNER, 200, '#ECFCCB', None, 0, 10)
        o += house(x + 20, y + 40, 110, 110) + pipe_h(x + 130, y + 120, 60, 12)
        o += rect(x + 190, y + 80, 180, 80, '#D6D3D1', C['ink'], 2, 6) + circle(x + 225, y + 120, 14, '#A8A29E', C['ink']) + circle(x + 335, y + 120, 14, '#A8A29E', C['ink'])
        o += pipe_h(x + 370, y + 120, 60, 12) + rect(x + 430, y + 100, 40, 40, '#D6D3D1', C['ink'], 2, 4)
        for k in range(3):
            o += f'<path d="M{x+470} {y+120} L{x+500} {y+50+k*70}" stroke="{C["ink"]}" stroke-width="3"/>' + rect(x + 500, y + 40 + k * 70, 210, 20, 'url(#gravel)', None, 0, 3)
        o += text(x + 10, y + 22, 'Top view', 16, 700, C['muted'])
        return o
    d.figure(200, top)
    d.figure(340, lambda x, y: sep_system(x, y, [(150, 140), (305, 296), (255, 95), (373, 230), (530, 130), (650, 175)]))
    d.steps([('Building sewer', ''), ('Septic tank', ''), ('Risers and lids', ''), ('Effluent filter in the outlet', ''), ('Distribution box', ''), ('Drain field trenches', '')], arrows=False)


@diagram('emergency-water-storage-per-person', 'How much emergency water to store')
def _(d):
    d.formula([('1 gallon', 'per person per day'), '×', ('People', 'in your household'), '×', ('Days', 'at least 3; 2 weeks if possible'), '=', ('Gallons', 'to store')])
    d.note('CDC guidance. Store more for hot climates, illness, pregnancy, nursing and pets.', 'sky', 'i')
    d.table(['Container', 'Notes'], [['Commercial bottled water', 'Simplest; keep sealed, check dates'], ['Food-grade water containers', 'Sized for storage; opaque helps'],
                                     ['Cleaned 2-liter soda bottles', 'Acceptable if cleaned and sanitized'], ['Avoid', 'Milk jugs (hard to clean), containers that held chemicals']], [1, 1.6])


@diagram('hard-water-deposit-prevention-cycle', 'Keeping hard-water deposits down')
def _(d):
    def draw(x, y):
        cx, cy, r = x + INNER / 2, y + 190, 130
        steps_ = ['Wipe and squeegee wet surfaces', 'Soak aerators and showerheads in vinegar', 'Use rinse aid in the dishwasher', 'Test hardness; consider a softener']
        o = circle(cx, cy, r, 'none', C['line'], 10)
        for i, s in enumerate(steps_):
            a = -math.pi / 2 + i * math.pi / 2
            px, py = cx + r * math.cos(a), cy + r * math.sin(a)
            o += badge(px, py, i + 1, C['teal'], 22)
            tx = px + (40 if math.cos(a) > 0.1 else -40 if math.cos(a) < -0.1 else 0)
            anchor = 'start' if math.cos(a) > 0.1 else 'end' if math.cos(a) < -0.1 else 'middle'
            ty = py + (-40 if math.sin(a) < -0.5 else 48 if math.sin(a) > 0.5 else 0)
            w_ = 210 if anchor != 'middle' else 360
            b, _ = tblock(tx, ty - 12, s, w_, 16, 600, C['navy'], anchor)
            o += b
        return o
    d.figure(380, draw)
    d.note('Never mix acidic cleaners (vinegar, lime removers) with bleach — it releases toxic chlorine gas.', 'red', '!')


@diagram('water-tank-pad-and-fittings', 'Poly water tank on a pad')
def _(d):
    def draw(x, y):
        o = f'<rect x="{x}" y="{y+330}" width="{INNER}" height="40" fill="url(#gravel)"/>'
        o += rect(x + 200, y + 40, 300, 290, '#E0F2FE', C['ink'], 3, 30)
        o += rect(x + 320, y + 20, 60, 24, '#94A3B8', C['ink'], 2, 4)
        o += pipe_h(x + 500, y + 300, 80, 14) + pipe_h(x + 500, y + 80, 80, 14) + pipe_h(x + 120, y + 120, 80, 14)
        o += f'<path d="M{x+200} {y+150} Q{x+350} {y+120} {x+500} {y+150}" stroke="{C["accent"]}" stroke-width="5" fill="none"/>'
        o += callouts([(x + 350, y + 32, 'Screened vent and lid'), (x + 160, y + 120, 'Inlet'), (x + 540, y + 80, 'Overflow'), (x + 450, y + 140, 'Anchor straps (wind, flotation)'),
                       (x + 540, y + 300, 'Outlet with shutoff'), (x + 300, y + 345, 'Level, compacted pad')], x + 610, INNER - 610, 14, y + 40, 26)
        return o
    d.figure(380, draw)


@diagram('septic-tank-materials-comparison', 'Septic tank materials')
def _(d):
    d.cards([dict(title='Concrete', items=['Very heavy — needs a crane truck', 'Resists flotation', 'Can crack or corrode over time'], tone='gray'),
             dict(title='Plastic (polyethylene)', items=['Light, easy delivery', 'Must be anchored where groundwater is high', 'Can deform if installed poorly'], tone='sky'),
             dict(title='Fiberglass', items=['Light, does not corrode', 'Needs anchoring against flotation', 'Careful backfill required'], tone='teal')], cols=1)
    d.note('Use a tank listed for septic use and approved in your state; costs vary by material, size, region and site work.', 'sky', 'i')


@diagram('water-softener-benefits-around-home', 'What softened water changes around the home')
def _(d):
    d.cards([dict(title='Water heater', text='Less scale on elements and tank bottom.', tone='sky'), dict(title='Fixtures and glass', text='Fewer spots and crust.', tone='sky'),
             dict(title='Laundry and dishes', text='Soap and detergent work better.', tone='sky'), dict(title='Pipes and appliances', text='Less buildup in lines and valves.', tone='sky'),
             dict(title='Trade-offs', text='Adds some sodium or potassium; uses salt and water to regenerate; needs maintenance.', tone='amber'),
             dict(title='Outdoor taps', text='Usually left on hard water.', tone='gray')])


@diagram('drain-cleaner-types-comparison', 'Drain cleaner types')
def _(d):
    d.table(['Type', 'How it works', 'Concerns'], [
        ['Mechanical: plunger, snake, zip strip', 'Physically removes the clog', 'Safest first choice'],
        ['Enzyme or bacterial', 'Slowly digests organic buildup', 'Slow; for maintenance, not hard clogs'],
        ['Oxidizing (bleach-based)', 'Breaks down organic matter', 'Never mix with acids or ammonia'],
        ['Caustic (lye)', 'Dissolves grease and hair', 'Burns skin and eyes; heat'],
        ['Acid', 'Strong action on clogs', 'Very hazardous; can damage pipes'],
    ], [1.2, 1.1, 1.1])
    d.note('If a chemical is already in the drain, do not plunge or snake it — tell the plumber which product you used.', 'red', '!')


@diagram('gas-water-heater-parts-and-venting', 'Gas water heater parts and venting')
def _(d):
    def draw(x, y):
        tx = x + 70
        o = rect(tx, y + 60, 200, 330, '#F8FAFC', C['ink'], 3, 16) + water(tx + 6, y + 70, 188, 290)
        o += rect(tx + 92, y + 20, 16, 340, '#94A3B8', C['ink'], 2, 3)
        o += f'<path d="M{tx+60} {y+380} q20 -30 40 0 q20 -30 40 0" fill="{C["accent"]}"/>'
        o += rect(tx + 140, y + 60, 12, 220, '#CBD5E1', C['ink'], 2, 3) + rect(tx + 200, y + 100, 40, 16, '#94A3B8', C['ink'], 2, 3)
        o += rect(tx + 20, y + 300, 60, 30, '#CBD5E1', C['ink'], 2, 4)
        o += callouts([(tx + 100, y + 30, 'Flue and vent connector'), (tx + 230, y + 108, 'T&P relief valve and discharge pipe'), (tx + 150, y + 200, 'Anode rod'),
                       (tx + 100, y + 290, 'Flue tube through the tank'), (tx + 50, y + 315, 'Gas control and thermostat'), (tx + 100, y + 380, 'Burner')], x + 400, INNER - 400, 16, y + 40, 26)
        return o
    d.figure(400, draw)
    d.cards([dict(title='Atmospheric', text='Hot gases rise up a vertical chimney or vent.', tone='gray'),
             dict(title='Power vent', text='A fan pushes exhaust out, often through a side wall.', tone='sky'),
             dict(title='Direct vent', text='Sealed: draws outside air and vents outside through a wall.', tone='teal')], cols=3)
    d.note('Gas, venting and relief-valve work need a licensed professional; a carbon monoxide alarm is a must.', 'red', '!')


@diagram('sewage-ejector-basin-cross-section', 'Sewage ejector basin')
def _(d):
    def draw(x, y):
        o = f'<rect x="{x}" y="{y+60}" width="{INNER}" height="330" fill="url(#gravel)"/>' + rect(x, y + 50, INNER, 14, '#D6D3D1', None, 0, 0)
        o += rect(x + 220, y + 50, 260, 330, '#F1F5F9', C['ink'], 3, 8) + rect(x + 210, y + 40, 280, 18, '#94A3B8', C['ink'], 2, 4)
        o += f'<rect x="{x+224}" y="{y+220}" width="252" height="156" fill="{C["effl"]}"/>'
        o += rect(x + 300, y + 300, 90, 70, C['accent'], C['ink'], 2, 8)
        o += pipe_v(x + 345, y - 20, 320, 16) + rect(x + 335, y + 90, 20, 30, C['green'], C['ink'], 2, 3)
        o += pipe_h(x + 40, y + 150, 184, 16) + pipe_v(x + 440, y - 20, 70, 12)
        o += circle(x + 420, y + 230, 12, '#fff', C['ink']) + circle(x + 450, y + 170, 12, C['red'], C['ink'])
        o += callouts([(x + 345, y - 10, 'Discharge pipe up to the sewer line'), (x + 355, y + 105, 'Check valve'), (x + 440, y - 10, 'Vent'),
                       (x + 100, y + 150, 'Inlet from the basement bathroom'), (x + 420, y + 230, 'Pump float'), (x + 450, y + 170, 'High-water alarm float'),
                       (x + 345, y + 335, 'Sewage ejector pump')], x + 520, INNER - 520, 15, y + 10, 18)
        return o
    d.figure(400, draw)
    d.note('Sealed lid with a gasket: sewage basins must be gas-tight. Never open one while the pump has power.', 'red', '!')


@diagram('water-softener-rent-vs-buy-break-even', 'Renting vs buying a softener over time')
def _(d):
    def draw(x, y):
        gx, gy, gw, gh = x + 60, y + 10, INNER - 80, 300
        o = f'<path d="M{gx} {gy} V{gy+gh} H{gx+gw}" stroke="{C["ink"]}" stroke-width="2" fill="none"/>'
        o += f'<path d="M{gx} {gy+gh} L{gx+gw} {gy+20}" stroke="{C["accent"]}" stroke-width="4"/>'
        o += f'<path d="M{gx} {gy+150} H{gx+200} V{gy+140} H{gx+400} V{gy+128} H{gx+gw}" stroke="{C["teal"]}" stroke-width="4" fill="none"/>'
        bx = gx + (gh - 150) / ((gh - 20) / gw)
        o += circle(bx, gy + 150, 9, C['red']) + text(bx + 12, gy + 175, 'Break-even', 16, 700, C['red'])
        o += text(gx + gw - 6, gy + 18, 'Rental: monthly fee adds up', 15, 700, '#B45309', 'end')
        o += text(gx + gw - 6, gy + 118, 'Purchase + install, then upkeep', 15, 700, C['teal'], 'end')
        o += text(gx + gw / 2, gy + gh + 28, 'Months', 15, 700, C['muted'], 'middle')
        o += f'<text x="{gx-20}" y="{gy+gh/2}" font-size="15" font-weight="700" fill="{C["muted"]}" text-anchor="middle" transform="rotate(-90 {gx-20} {gy+gh/2})">Total cost</text>'
        return o
    d.figure(345, draw)
    d.formula([('Purchase + install', '$'), '÷', ('Monthly rent', '$ per month'), '≈', ('Break-even', 'months, before upkeep')])


@diagram('showerhead-filter-cartridge-cutaway', 'Inside a filtered showerhead')
def _(d):
    def draw(x, y):
        o = rect(x, y + 74, 40, 72, '#94A3B8', C['ink'], 2, 6) + pipe_h(x + 36, y + 110, 110, 24, '#CBD5E1')
        o += rect(x + 138, y + 92, 26, 36, '#94A3B8', C['ink'], 2, 4)
        o += rect(x + 160, y + 62, 196, 96, '#F1F5F9', C['ink'], 2, 18)
        for k, f in enumerate(('url(#hatch)', 'url(#carbon)', 'url(#sand)', 'url(#hatch)')):
            o += f'<rect x="{x+176+k*42}" y="{y+74}" width="38" height="72" fill="{f}" stroke="#334155" stroke-width="1"/>'
        o += f'<path d="M{x+356} {y+92} L{x+400} {y+34} Q{x+428} {y+110} {x+400} {y+186} L{x+356} {y+128} Z" fill="url(#steelV)" stroke="#334155" stroke-width="1.8" stroke-linejoin="round"/>'
        o += f'<path d="M{x+400} {y+34} q28 76 0 152" fill="none" stroke="#334155" stroke-width="7"/>'
        for k in range(6):
            o += f'<path d="M{x+420} {y+56+k*21} l64 {(k-2.5)*9:.0f}" stroke="{C["sky"]}" stroke-width="3" stroke-dasharray="10 6" stroke-linecap="round"/>'
        for k, lab in enumerate(('Screen', 'Carbon', 'KDF or similar', 'Outlet screen')):
            tx, lx = x + 195 + k * 42, x + 60 + k * 150
            o += leader(tx, y + 136, lx + 20, y + 218) + text(lx + 20, y + 240, lab, 17, 700, C['navy'], 'middle')
        return o
    d.figure(250, draw)
    d.note('Look up the exact model on the certifier\'s listing; a media list is not a certified claim.', 'sky', 'i')


@diagram('sewer-backup-causes-house-to-main', 'What causes sewer backups')
def _(d):
    def draw(x, y):
        o = house(x, y, 220, 180)
        o += f'<rect x="{x}" y="{y+180}" width="{INNER}" height="160" fill="url(#soil)"/><path d="M{x} {y+180} H{x+INNER}" stroke="{C["grass"]}" stroke-width="6"/>'
        o += pipe_h(x + 20, y + 230, 200, 16) + pipe_h(x + 210, y + 260, 400, 18) + rect(x + 600, y + 250, 136, 50, '#D6D3D1', C['ink'], 2, 6)
        o += f'<path d="M{x+215} {y+238} L{x+215} {y+262}" stroke="{C["ink"]}" stroke-width="14"/>'
        o += rect(x + 260, y + 248, 40, 24, C['green'], C['ink'], 2, 4) + text(x + 280, y + 300, 'Backwater valve', 14, 700, '#15803D', 'middle')
        for n, (px, py) in enumerate(((x + 100, y + 230), (x + 380, y + 260), (x + 500, y + 260), (x + 668, y + 275))):
            o += badge(px, py - 30, n + 1, C['red'])
        return o
    d.figure(345, draw)
    d.steps([('Grease, wipes and debris in the house drain', ''), ('Tree roots in the lateral', ''), ('Broken, sagging or collapsed pipe', ''),
             ('City main overloaded in a storm', 'A backwater valve stops sewage flowing back toward the house.')], arrows=False, tone='red')


@diagram('pur-pitcher-vs-faucet-filter-capacity', 'Pitcher vs faucet filter: cartridge life')
def _(d):
    def draw(x, y):
        o = ''
        for i, (lab, gal, col) in enumerate((('Pitcher cartridge', 40, C['sky']), ('Faucet-mount cartridge', 100, C['teal']))):
            by = y + i * 90
            o += text(x, by + 22, lab, 19, 700, C['navy'])
            o += rect(x, by + 34, (INNER - 120) * gal / 100, 36, col, None, 0, 8) + text(x + (INNER - 120) * gal / 100 + 10, by + 60, f'{gal} gallons', 18, 700, C['navy'])
        return o
    d.figure(175, draw)
    d.note('Up to 40 gallons or 2 months (pitcher) and 100 gallons or 3 months (faucet), as the maker lists them — whichever comes first.', 'sky', 'i')


@diagram('distillation-vs-deionization-vs-reverse-osmosis', 'Distilled, deionized and RO water')
def _(d):
    d.table(['', 'Distilled', 'Deionized (DI)', 'Reverse osmosis'], [
        ['How it is made', 'Boiled; vapor condensed', 'Ion-exchange resin', 'Pressure through a membrane'],
        ['Removes minerals', 'Most', 'Ions very thoroughly', 'Most'],
        ['Removes microbes', 'Many', 'no', 'Most (not a guarantee)'],
        ['Removes organics', 'Some; volatile ones can carry over', 'Little', 'Many'],
        ['Common uses', 'CPAP, irons, labs', 'Labs, aquariums, car washing', 'Drinking water, coffee'],
    ], [1, 1.1, 1.1, 1.1], size=17)


@diagram('air-injection-iron-filter-how-it-works', 'How an air-injection iron filter works')
def _(d):
    def draw(x, y):
        tx = x + 120
        o = tank_v(tx, y + 20, 150, 360, [(0.55, 'url(#sand)'), (0.3, '#DBEAFE')], '#F1F5F9')
        o += rect(tx + 45, y, 60, 30, '#94A3B8', C['ink'], 2, 6) + pipe_v(tx + 75, y + 30, 330, 12)
        for k in range(8):
            o += circle(tx + 30 + (k % 4) * 30, y + 110 + (k // 4) * 30, 7, '#fff', '#3B82F6', 1.5)
        o += callouts([(tx + 75, y + 15, 'Control head'), (tx + 140, y + 125, 'Air pocket oxidizes dissolved iron'),
                       (tx + 140, y + 290, 'Filter media traps the rust particles'), (tx + 75, y + 360, 'Distributor at the bottom')], x + 380, INNER - 380, 16, y + 30, 40)
        return o
    d.figure(400, draw)
    d.cards([dict(title='Service', text='Water passes the air pocket, then down through the media.', tone='sky'),
             dict(title='Backwash', text='Water flows up to flush trapped iron to the drain and refresh the air.', tone='amber')])


@diagram('tank-float-valve-air-gap-backflow', 'Tank float valve and air gap')
def _(d):
    def draw(x, y):
        o = rect(x + 150, y + 60, 420, 300, '#F1F5F9', C['ink'], 3, 6) + water(x + 154, y + 200, 412, 156)
        o += f'<path d="M{x+60} {y+40} H{x+300} V{y+90}" fill="none" stroke="{C["ink"]}" stroke-width="10"/>'
        o += rect(x + 290, y + 90, 22, 26, '#94A3B8', C['ink'], 2, 3)
        o += f'<line x1="{x+301}" y1="{y+110}" x2="{x+420}" y2="{y+190}" stroke="{C["ink"]}" stroke-width="4"/>' + circle(x + 430, y + 195, 22, C['accent'], C['ink'])
        o += pipe_v(x + 520, y + 140, 220, 14)
        o += f'<path d="M{x+330} {y+116} V{y+140}" stroke="{C["red"]}" stroke-width="3"/><path d="M{x+322} {y+116} h16 M{x+322} {y+140} h16" stroke="{C["red"]}" stroke-width="3"/>'
        o += text(x + 345, y + 134, 'Air gap', 15, 700, C['red'])
        o += callouts([(x + 80, y + 40, 'Supply pipe'), (x + 300, y + 100, 'Float valve'), (x + 430, y + 195, 'Float on the water'), (x + 520, y + 150, 'Overflow pipe below the inlet')], x + 600, INNER - 600, 14, y + 30, 30)
        return o
    d.figure(370, draw)
    d.note('The supply outlet must stay above the overflow level so tank water can never be siphoned back into the supply.', 'sky', 'i')


@diagram('how-to-read-consumer-confidence-report-table', 'How to read a Consumer Confidence Report')
def _(d):
    d.table(['Contaminant', 'MCLG', 'MCL', 'Your water', 'Range', 'Violation?', 'Likely source'], [
        ['Name', 'Goal', 'Legal limit', 'Level found', 'Low–high', 'Yes / No', 'Where it comes from']], [1.1, .7, .8, .9, .8, .9, 1.1], size=15)
    d.cards([dict(title='MCLG', text='Health goal with no known risk — not enforceable.', tone='gray'), dict(title='MCL', text='The enforceable legal limit.', tone='teal'),
             dict(title='Your water and range', text='The level reported for the year and its low–high range.', tone='sky'), dict(title='Violation', text='Whether the system broke a rule that year.', tone='red')])
    d.note('The CCR does not cover lead from your own pipes, changes after the reporting year, or private wells.', 'amber', '!')


@diagram('commercial-kitchen-water-treatment-map', 'Commercial kitchen water treatment')
def _(d):
    d.chain([('Incoming water', ''), ('Sediment and carbon', 'Shared pretreatment')], tone='gray')
    d.table(['Equipment', 'Typical treatment goal'], [['Ice machines', 'Scale and taste control; sediment'], ['Coffee and espresso', 'Taste, scale, sometimes blended RO'],
                                                     ['Steam and combi ovens', 'Scale prevention per the equipment maker'], ['Dishwashers', 'Spot-free rinse, scale'],
                                                     ['Drinking fountains, bottle fillers', 'Lead and taste claims']], [1, 1.4])


@diagram('water-ph-scale-effects-on-plumbing', 'Water pH and your plumbing')
def _(d):
    d.cards([dict(title='Below 6.5: acidic', items=['Corrodes copper and metal', 'Blue-green stains', 'Metallic taste', 'Can dissolve lead'], tone='red'),
             dict(title='6.5–8.5: EPA guideline', items=['Range for tap water', 'Secondary (non-health) standard'], tone='green'),
             dict(title='Above 8.5: alkaline', items=['Scale buildup', 'Bitter taste', 'Less effective chlorine'], tone='purple')], cols=3)
    d.note('Low pH is treated with an acid neutralizer; high pH usually points to other water chemistry to test.', 'sky', 'i')


@diagram('point-of-use-water-heater-under-sink', 'Point-of-use water heater under a sink')
def _(d):
    def draw(x, y):
        o = f'<rect x="{x}" y="{y}" width="{INNER}" height="14" fill="#CBD5E1"/>' + rect(x, y + 14, INNER, 300, '#F8FAFC', C['ink'], 3, 6)
        o += tank_v(x + 300, y + 120, 110, 160, [(0.8, '#FECACA')], '#F1F5F9')
        o += circle(x + 120, y + 250, 12, C['sky'], C['ink']) + polyarrow([(x + 120, y + 238), (x + 120, y + 200), (x + 300, y + 200)], C['sky'])
        o += polyarrow([(x + 355, y + 120), (x + 355, y + 60), (x + 220, y + 60), (x + 220, y + 20)], C['red'])
        o += rect(x + 600, y + 80, 50, 70, '#fff', C['ink'], 2, 6) + f'<path d="M{x+600} {y+115} H{x+410}" stroke="{C["ink"]}" stroke-width="3"/>'
        o += f'<path d="M{x+410} {y+150} H{x+480} V{y+300}" stroke="{C["accent"]}" stroke-width="5" fill="none"/>'
        for n, (px, py) in enumerate(((x + 90, y + 250), (x + 250, y + 40), (x + 625, y + 170), (x + 500, y + 290))):
            o += badge(px, py, n + 1, C['accent'])
        return o
    d.figure(320, draw)
    d.steps([('Cold supply in', ''), ('Hot water out to the faucet', ''), ('Electrical outlet (often GFCI)', ''), ('T&P relief discharge line to a safe spot', '')], arrows=False)


@diagram('plumbing-drain-waste-vent-system', 'Drains, traps and vents')
def _(d):
    def draw(x, y):
        o = house(x + 60, y, 520, 420, door=False)
        o += pipe_v(x + 470, y - 30, 440, 18)
        o += f'<path d="M{x+160} {y+250} V{y+200} H{x+470}" stroke="{C["purple"]}" stroke-width="5" stroke-dasharray="10 6" fill="none"/>'
        o += f'<path d="M{x+160} {y+300} V{y+350} H{x+470}" stroke="{C["ink"]}" stroke-width="8" fill="none"/>'
        o += rect(x + 120, y + 270, 80, 30, '#F1F5F9', C['ink'], 2, 4) + f'<path d="M{x+160} {y+300} q0 20 20 20 q20 0 20 -20" stroke="{C["sky"]}" stroke-width="6" fill="none"/>'
        o += pipe_h(x + 470, y + 410, 220, 18)
        o += callouts([(x + 470, y - 20, 'Vent through the roof'), (x + 300, y + 200, 'Vent line (air in)'), (x + 190, y + 320, 'Trap holds a water seal'),
                       (x + 300, y + 350, 'Drain line (water out)'), (x + 600, y + 410, 'Building drain')], x + 600, INNER - 600, 14, y + 60, 34)
        return o
    d.figure(440, draw)
    d.legend([('Drain', C['ink']), ('Vent', C['purple'])])
    d.note('Gurgling drains or sewer smells can mean a blocked or missing vent.', 'sky', 'i')


@diagram('holding-tank-vs-septic-tank', 'Holding tank vs septic tank')
def _(d):
    def draw(x, y, w, holding):
        t, lv = septic(x + 60, y + 70, w - 140, 150, scum=0.06, sludge=0.15, outlet_drop=0.15 if not holding else 0.25)
        o = t
        if holding:
            o += circle(x + w - 120, y + 110, 12, C['red'], C['ink']) + text(x + w / 2, y + 252, 'No outlet: alarm float warns when it is nearly full', 14, 700, C['red'], 'middle')
        else:
            o += arrow(x + w - 10, y + 110, x + w + 4, y + 110, C['green'], 3) + text(x + w / 2, y + 252, 'Outlet to the drain field', 14, 700, '#15803D', 'middle')
        return o
    two_panel(d, 280, [('Holding tank', lambda x, y, w: draw(x, y, w, True)), ('Septic tank', lambda x, y, w: draw(x, y, w, False))])
    d.note('A holding tank must be pumped whenever it fills; a septic tank sends effluent to the field and is pumped every few years.', 'sky', 'i')


@diagram('household-drain-pipe-sizes-by-fixture', 'Household drain lines by role')
def _(d):
    d.chain([('Fixture drains', 'Sinks, tubs, showers, toilets'), ('Branch drains', 'Collect several fixtures'), ('Stacks', 'Vertical drains with vents above'),
             ('Building drain', 'Largest drain inside the house'), ('Building sewer', 'To the city main or septic tank')])
    d.note('Sizes depend on fixture units in the plumbing code your state or city adopted; see the code table on this page. Most drain work needs a permit.', 'sky', 'i')


@diagram('samsung-fridge-filter-locations-by-style', 'Filter location by refrigerator style')
def _(d):
    def fridge(french):
        def draw(x, y, w):
            fx, fw, fh = x + w / 2 - 90, 180, 300
            o = rect(fx, y + 10, fw, fh, '#F8FAFC', C['ink'], 3, 12)
            if french:
                o += f'<line x1="{fx+fw/2}" y1="{y+10}" x2="{fx+fw/2}" y2="{y+190}" stroke="{C["ink"]}" stroke-width="3"/><line x1="{fx}" y1="{y+190}" x2="{fx+fw}" y2="{y+190}" stroke="{C["ink"]}" stroke-width="3"/>'
                o += circle(fx + fw - 30, y + 40, 14, C['accent']) + circle(fx + 30, y + 160, 14, C['accent'])
                lab = 'Inside, upper right, or in the lower compartment'
            else:
                o += f'<line x1="{fx+fw*0.42}" y1="{y+10}" x2="{fx+fw*0.42}" y2="{y+fh+10}" stroke="{C["ink"]}" stroke-width="3"/>'
                o += circle(fx + fw - 30, y + 50, 14, C['accent']) + circle(fx + fw / 2, y + fh - 8, 14, C['accent'])
                lab = 'Inside the fresh-food side, or at the base grille'
            b, _ = tblock(x + 16, y + 320, lab, w - 32, 15, 600, C['navy'])
            return o + b
        return draw
    two_panel(d, 380, [('French door', fridge(True)), ('Side-by-side', fridge(False))])
    d.note('Positions vary by model; the owner\'s manual and the cartridge label give the exact filter number.', 'gray', 'i')


@diagram('salt-free-conditioner-vs-salt-softener', 'Salt-free conditioner vs salt softener')
def _(d):
    def tank_(tac):
        def draw(x, y, w):
            o = tank_v(x + w / 2 - 60, y + 10, 120, 250, [(0.85, '#DDD6FE' if tac else 'url(#resin)')])
            lab = 'TAC media turns hardness into tiny crystals that stay in the water' if tac else 'Resin beads swap hardness for sodium; regenerates with salt'
            b, _ = tblock(x + 16, y + 280, lab, w - 32, 15, 600, C['navy'])
            return o + b
        return draw
    two_panel(d, 350, [('Salt-free (TAC)', tank_(True)), ('Salt softener', tank_(False))])
    d.note('Check the certified or independently tested claim for the exact model before buying either.', 'sky', 'i')


@diagram('low-water-pressure-troubleshooting-flow', 'Low water pressure: where to look')
def _(d):
    d.decision([('Only one fixture is weak?', 'Clean the aerator or replace the faucet cartridge', 'green'),
                ('Only hot water is weak?', 'Water heater: sediment or a valve problem', 'amber'),
                ('Whole house on city water?', 'Pressure-reducing valve, main valve, or ask the utility', 'sky')],
               final=('Whole house on a well? Pressure switch, pressure tank or pump — call a pump contractor', 'purple'))


@diagram('water-softener-resin-healthy-vs-fouled', 'Healthy vs fouled softener resin')
def _(d):
    def beads(kind):
        def draw(x, y, w):
            import random
            rnd = random.Random(7)
            o = ''
            for k in range(18):
                cx, cy = x + 40 + (k % 6) * ((w - 80) / 5), y + 30 + (k // 6) * 50
                if kind == 'ok':
                    o += circle(cx, cy, 18, '#FCD34D', '#B45309', 2)
                elif kind == 'iron':
                    o += circle(cx, cy, 18, '#B45309', '#7C2D12', 2)
                else:
                    o += circle(cx, cy, 14 + rnd.random() * 6, '#FDE68A', '#B45309', 2) + f'<path d="M{cx-8} {cy-6} l10 10" stroke="#7C2D12" stroke-width="2"/>'
            return o
        return draw
    for t, k, lab in (('Healthy', 'ok', 'Round, amber beads'), ('Iron-fouled', 'iron', 'Rust-coated beads lose capacity'), ('Damaged', 'cracked', 'Cracked or mushy beads, often from chlorine')):
        d.heading(f'{t}: {lab}')
        d.figure(150, lambda x, y, k=k: beads(k)(x, y, INNER))


@diagram('annual-well-inspection-checklist-points', 'Annual well check: where to look')
def _(d):
    def draw(x, y):
        o = f'<rect x="{x}" y="{y+120}" width="{INNER}" height="160" fill="url(#soil)"/><path d="M{x} {y+120} H{x+INNER}" stroke="{C["grass"]}" stroke-width="6"/>'
        o += pipe_v(x + 120, y + 70, 210, 22) + rect(x + 100, y + 60, 40, 16, '#475569', C['ink'], 2, 4)
        o += house(x + 380, y, 300, 120)
        o += pipe_h(x + 120, y + 200, 300, 12) + tank_v(x + 440, y + 140, 60, 120, [(0.4, C['water'])])
        o += rect(x + 540, y + 160, 50, 90, C['skyl'], '#0369A1', 2, 8)
        for n, (px, py) in enumerate(((x + 120, y + 50), (x + 160, y + 120), (x + 470, y + 130), (x + 565, y + 150), (x + 640, y + 80))):
            o += badge(px, py, n + 1, C['accent'])
        return o
    d.figure(290, draw)
    d.steps([('Well cap: sealed, vented, undamaged', ''), ('Ground slopes away from the casing; nothing stored near it', ''), ('Pressure tank and gauge: steady cycle, no leaks', ''),
             ('Treatment equipment serviced on schedule', ''), ('Records: test results and service dates', 'Test every year for coliform bacteria, nitrate, TDS and pH (CDC).')], arrows=False)


@diagram('surface-water-and-groundwater-connection', 'How surface water and groundwater connect')
def _(d):
    def draw(x, y):
        o = f'<path d="M{x} {y+120} C{x+150} {y+90} {x+260} {y+170} {x+400} {y+190} L{x+520} {y+190} C{x+600} {y+150} {x+680} {y+110} {x+INNER} {y+100} V{y+420} H{x} Z" fill="url(#soil)"/>'
        o += f'<path d="M{x} {y+260} C{x+200} {y+240} {x+400} {y+220} {x+INNER} {y+240} V{y+420} H{x} Z" fill="url(#aquifer)"/>'
        o += f'<path d="M{x} {y+225} C{x+200} {y+215} {x+380} {y+195} {x+INNER} {y+205}" stroke="#0369A1" stroke-width="3" stroke-dasharray="8 6" fill="none"/>'
        o += f'<path d="M{x+400} {y+190} Q{x+460} {y+225} {x+520} {y+190} Z" fill="{C["water"]}" stroke="#0369A1" stroke-width="2"/>'
        for k in range(5):
            o += f'<line x1="{x+60+k*30}" y1="{y+10}" x2="{x+50+k*30}" y2="{y+40}" stroke="{C["sky"]}" stroke-width="3"/>'
        o += arrow(x + 200, y + 120, x + 380, y + 180, C['sky'], 3) + text(x + 220, y + 110, 'Runoff', 15, 700, C['sky'])
        o += arrow(x + 120, y + 130, x + 120, y + 230, C['green'], 3) + text(x + 130, y + 175, 'Infiltration', 15, 700, '#15803D')
        o += arrow(x + 600, y + 235, x + 525, y + 200, '#0369A1', 3) + text(x + 660, y + 290, 'Baseflow feeds the stream', 15, 700, '#0369A1', 'end')
        o += pipe_v(x + 680, y + 60, 280, 12) + text(x + 680, y + 52, 'Well', 15, 700, C['navy'], 'middle')
        o += text(x + 20, y + 216, 'Water table', 15, 700, '#0369A1') + text(x + 20, y + 330, 'Aquifer', 16, 700, '#0369A1')
        return o
    d.figure(420, draw)
    d.note('Pumping wells near streams can draw in surface water, and polluted runoff can reach groundwater — they are one connected system.', 'sky', 'i')
