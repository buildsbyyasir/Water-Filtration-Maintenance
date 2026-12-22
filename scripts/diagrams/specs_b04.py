"""Batch 4 diagrams."""
import math
from reg import diagram
from lib import C, PAD, INNER, W, TONES, rect, circle, text, tblock, arrow, polyarrow, badge, mark, leader, tw
from art import ground, tank_v, septic, house, pipe_h, pipe_v, callouts, water, drops, gauge, toilet, faucet
from specs_b02 import two_panel
from specs_b03 import sep_system


def softener_fig(x, y, nums=True):
    o = tank_v(x + 80, y + 70, 130, 330, [(0.75, 'url(#resin)')], '#F1F5F9')
    o += rect(x + 70, y + 20, 150, 56, '#334155', C['ink'], 2, 10) + rect(x + 95, y + 34, 60, 22, '#DCFCE7', None, 0, 4)
    o += pipe_v(x + 145, y + 76, 300, 10)
    o += rect(x + 300, y + 150, 150, 250, '#F8FAFC', C['ink'], 3, 10) + f'<rect x="{x+304}" y="{y+250}" width="142" height="146" fill="#E2E8F0"/>'
    o += pipe_v(x + 330, y + 160, 236, 18) + circle(x + 330, y + 300, 12, C['accent'], C['ink'])
    o += f'<path d="M{x+220} {y+50} H{x+330} V{y+160}" stroke="{C["ink"]}" stroke-width="4" fill="none"/>'
    if nums:
        for n, (px, py) in enumerate(((x + 160, y + 46), (x + 120, y + 250), (x + 145, y + 380), (x + 330, y + 300), (x + 400, y + 220), (x + 210, y + 380))):
            o += badge(px, py, n + 1, C['accent'])
    return o


def ro_fig(x, y):
    """Under-sink cabinet with a complete RO system: feed, three pre-filters, membrane, tank, faucet, drain."""
    tube = lambda pts, col: f'<path d="M{" L".join(f"{a} {b}" for a, b in pts)}" fill="none" stroke="#334155" stroke-width="7" stroke-linejoin="round"/><path d="M{" L".join(f"{a} {b}" for a, b in pts)}" fill="none" stroke="{col}" stroke-width="4.5" stroke-linejoin="round"/>'
    o = rect(x, y + 14, INNER, 330, '#F8FAFC', C['ink'], 3, 4) + f'<rect x="{x-8}" y="{y}" width="{INNER+16}" height="16" rx="3" fill="url(#concH)" stroke="#334155" stroke-width="1.4"/>'
    o += rect(x + 330, y + 16, 200, 56, '#CBD5E1', C['ink'], 2, 10) + pipe_v(x + 430, y + 72, 160, 26, '#F1F5F9') + pipe_h(x + 430, y + 236, 96, 26, '#F1F5F9')   # sink bowl and drain
    o += tube([(x + 34, y + 300), (x + 34, y + 116), (x + 100, y + 116), (x + 100, y + 138)], '#38A9E4') + rect(x + 20, y + 296, 28, 26, '#E8A33D', C['ink'], 2, 5)
    o += tube([(x + 262, y + 140), (x + 262, y + 112), (x + 300, y + 112)], '#38A9E4')
    o += tube([(x + 500, y + 112), (x + 604, y + 112), (x + 604, y + 160)], '#7CC98B') + tube([(x + 604, y + 112), (x + 660, y + 112), (x + 660, y + 16)], '#7CC98B')
    o += tube([(x + 480, y + 126), (x + 480, y + 160), (x + 446, y + 160)], '#E06B5E') + rect(x + 412, y + 148, 36, 24, '#334155', C['ink'], 1.6, 4)
    o += rect(x + 72, y + 132, 222, 18, '#94A3B8', C['ink'], 2, 4)
    for k in range(3):
        cx = x + 80 + k * 70
        o += rect(cx + 2, y + 146, 54, 16, '#E2E8F0', C['ink'], 1.8, 4) + rect(cx + 6, y + 160, 46, 138, '#F1F5F9', C['ink'], 2, 12)
        o += ''.join(f'<path d="M{cx+14+i*10} {y+172} v112" stroke="#AEBBC8" stroke-width="1.6"/>' for i in range(4))
    o += rect(x + 300, y + 92, 200, 40, '#F1F5F9', C['ink'], 2, 14) + rect(x + 292, y + 88, 26, 48, '#CBD5E1', C['ink'], 2, 6) + rect(x + 482, y + 88, 26, 48, '#CBD5E1', C['ink'], 2, 6)
    o += tank_v(x + 556, y + 172, 96, 146, [(0.5, C['water'])]) + rect(x + 594, y + 156, 20, 20, '#94A3B8', C['ink'], 1.8, 3)
    o += rect(x + 566, y + 318, 14, 14, '#334155', C['ink'], 1, 2) + rect(x + 628, y + 318, 14, 14, '#334155', C['ink'], 1, 2)
    return o


@diagram('water-softener-parts-wear-timeline', 'Softener parts and how they wear')
def _(d):
    d.figure(410, lambda x, y: softener_fig(x, y, False) + callouts([(x + 200, y + 46, 'Control valve: seals, pistons, motor wear out'), (x + 140, y + 250, 'Resin: loses capacity or fouls'),
                                                                  (x + 330, y + 300, 'Brine tank: float, safety valve, salt bridges'), (x + 200, y + 380, 'Tank: leaks')], x + 470, INNER - 470, 16, y + 40, 40))
    d.table(['Part', 'What fails', 'Fix'], [['Resin', 'Capacity loss, fouling', 'Clean or rebed'], ['Control valve', 'Seals, pistons, motor', 'Rebuild kit or valve replacement'],
                                           ['Brine tank', 'Float, safety valve, bridging', 'Clean, replace parts'], ['Tank', 'Leaks', 'Replace the tank or system']], [0.8, 1.1, 1.1])


@diagram('drain-field-trench-cross-section-biomat', 'Drain field trench cross-section')
def _(d):
    def draw(x, y):
        o, h = ground(x, y, INNER, [('', 60, 'url(#soil)'), ('', 220, 'url(#soil)'), ('', 40, 'url(#aquifer)')])
        tx = x + 200
        o += f'<rect x="{tx}" y="{y+60}" width="300" height="140" fill="url(#gravel)"/><rect x="{tx}" y="{y+60}" width="300" height="10" fill="{C["purple"]}" opacity=".6"/>'
        o += circle(tx + 150, y + 110, 24, '#F8FAFC', C['ink'], 3)
        for a in (40, 90, 140):
            o += circle(tx + 150 + 18 * math.cos(math.radians(a)), y + 110 + 18 * math.sin(math.radians(a)), 3, C['ink'])
        o += f'<path d="M{tx} {y+200} H{tx+300}" stroke="#3F2A14" stroke-width="8"/>'
        for k in range(5):
            o += arrow(tx + 30 + k * 60, y + 206, tx + 30 + k * 60, y + 262, C['green'], 3)
        o += callouts([(tx + 290, y + 66, 'Barrier fabric over the gravel'), (tx + 170, y + 110, 'Perforated pipe, holes down'),
                       (tx + 290, y + 200, 'Biomat: a thin bacterial layer at the trench bottom'), (tx + 270, y + 250, 'Unsaturated soil treats effluent')], x + 540, INNER - 540, 15, y + 70, 30)
        return o
    d.figure(320, draw)
    d.note('Chamber systems replace the gravel with open-bottom plastic chambers. Keep vehicles, roof drains and deep roots off the field.', 'sky', 'i')


@diagram('private-well-anatomy-cross-section', 'Anatomy of a private well')
def _(d):
    def draw(x, y):
        y += 48
        o, h = ground(x, y + 60, INNER, [('Soil', 80, 'url(#soil)'), ('Clay', 50, 'url(#clay)'), ('Sand and gravel', 90, 'url(#sand)'), ('Aquifer', 150, 'url(#aquifer)')])
        wx = x + 200
        o += rect(wx - 18, y + 20, 36, 410, '#E2E8F0', C['ink'], 2, 3) + rect(wx - 24, y + 12, 48, 16, '#475569', C['ink'], 2, 4)
        o += f'<path d="M{wx-30} {y+60} L{wx-70} {y+80} M{wx+30} {y+60} L{wx+70} {y+80}" stroke="{C["accent"]}" stroke-width="5"/>'
        o += f'<rect x="{wx-22}" y="{y+70}" width="44" height="40" fill="#A8A29E" opacity=".9"/>'
        o += rect(wx - 18, y + 330, 36, 100, 'url(#hatch)', C['ink'], 2, 3)
        o += pipe_v(wx, y + 30, 360, 8) + rect(wx - 9, y + 380, 18, 40, C['accent'], C['ink'], 2, 3)
        o += pipe_h(wx, y + 120, 300, 10) + rect(wx - 10, y + 114, 20, 14, C['green'], C['ink'], 2, 2)
        o += house(x + 500, y - 40, 220, 100)
        o += tank_v(x + 560, y + 70, 60, 110, [(0.4, C['water'])])
        for n, (px, py) in enumerate(((wx + 40, y + 12), (wx + 80, y + 70), (wx - 50, y + 95), (wx + 60, y + 140), (wx + 40, y + 340), (wx + 40, y + 400), (x + 640, y + 120))):
            o += badge(px, py, n + 1, C['accent'])
        return o
    d.figure(488, draw)
    d.steps([('Sanitary well cap', 'Sealed and vented.'), ('Ground slopes away from the casing', ''), ('Grout seal around the casing', 'Blocks surface water.'),
             ('Pitless adapter', 'Connects the well to the buried house line below frost.'), ('Well screen', 'Lets water in, keeps sand out.'), ('Submersible pump', ''), ('Pressure tank', '')], arrows=False)


@diagram('well-pressure-tank-tee-assembly', 'Pressure tank tee: parts in order')
def _(d):
    def draw(x, y):
        o = pipe_h(x + 20, y + 120, INNER - 40, 22)
        parts = [('Union', '#94A3B8'), ('Check valve', C['green']), ('Pressure switch', '#64748B'), ('Gauge', '#fff'), ('Relief valve', C['red']), ('Drain valve', C['accent']), ('Shutoff to house', C['sky'])]
        for i, (lab, col) in enumerate(parts):
            px = x + 70 + i * 95
            o += rect(px - 18, y + 100, 36, 40, col, C['ink'], 2, 6) + badge(px, y + 70, i + 1, C['teal'], 15)
        o += pipe_v(x + INNER / 2 - 40, y + 140, 70, 20) + tank_v(x + INNER / 2 - 90, y + 210, 100, 140, [(0.4, C['water'])])
        o += text(x + INNER / 2 + 30, y + 300, 'Tank on the tee', 16, 700, C['navy'])
        o += arrow(x + 10, y + 40, x + 120, y + 40, C['sky']) + text(x + 130, y + 46, 'From the well', 15, 700, C['sky'])
        return o
    d.figure(360, draw)
    d.steps([('Union', 'Lets the tee come apart'), ('Check valve', 'If used here, per the pump setup'), ('Pressure switch', 'Line voltage — licensed work'), ('Pressure gauge', ''),
             ('Pressure relief valve', 'Protects against over-pressure'), ('Drain valve', 'For draining and setting pre-charge'), ('Shutoff to the house', '')], arrows=False)
    d.note('Exact order varies by installer and code; replacing a tank involves line-voltage controls, so use a licensed pump contractor.', 'amber', '!')


@diagram('ro-system-troubleshooting-points', 'RO troubleshooting: where to look')
def _(d):
    d.figure(350, lambda x, y: ro_fig(x, y) + ''.join(badge(px, py, n + 1, C['red']) for n, (px, py) in enumerate(
        ((x + 530, y + 90), (x + 262, y + 112), (x + 686, y + 48), (x + 400, y + 112), (x + 604, y + 262), (x + 430, y + 186))) ))
    d.table(['Symptom', 'Part to check', 'Typical action'], [
        ['1  Water runs to drain constantly', 'Automatic shut-off or check valve', 'Test or replace the valve per the manual'],
        ['2  Leak at a fitting', 'Push-fit connection, tubing cut', 'Recut tubing square and reseat'],
        ['3  Bad taste or odor', 'Post-carbon filter, sanitation', 'Replace filters; sanitize per the manual'],
        ['4  TDS higher than before', 'Membrane, pre-filters, feed pressure', 'Run the RO analyzer; check pressure'],
        ['5  No water at the faucet', 'Tank valve, tank pre-charge, supply valve', 'Check valves and tank air pressure'],
        ['6  Gurgling at the drain', 'Drain saddle and air gap', 'Usually normal; check drain line slope']], [1.2, 1.1, 1.1], size=16)


@diagram('how-to-get-water-tested-certified-lab', 'How to get water tested by a certified lab')
def _(d):
    d.steps([('Find a lab certified in your state', 'For the exact tests you need — bacteria, nitrate, lead, arsenic, PFAS.'), ('Get their bottles and instructions', 'Sampling rules differ by test.'),
             ('Collect the sample as directed', 'Cold water, the right tap, the right time.'), ('Ship or drop off within the hold time', 'Bacteria samples have short hold times.'),
             ('Read results in units and limits', 'Ask how results are reported, then compare with EPA levels.')])


@diagram('septic-distribution-box-even-vs-uneven-flow', 'Distribution box: level vs tilted')
def _(d):
    def box(level):
        def draw(x, y, w):
            cx, cy = x + w / 2, y + 146
            o = rect(cx - 70, cy - 70, 140, 140, '#D6D3D1', C['ink'], 3, 6)
            o += arrow(cx - 150, cy, cx - 72, cy, C['sky'], 4)
            for k, (dx, dy) in enumerate(((0, -1), (1, 0), (0, 1))):
                ex, ey = cx + dx * 70, cy + dy * 70
                wdt = 4 if level else (8 if k == 2 else 1.5)
                o += arrow(ex, ey, ex + dx * 80, ey + dy * 58, C['green'] if level or k == 2 else C['muted'], wdt)
            lab = 'Level: effluent splits evenly' if level else 'Tilted: one trench gets most of the flow and fails first'
            b, _ = tblock(x + 16, y + 290, lab, w - 32, 15, 600, C['navy'])
            return o + b
        return draw
    two_panel(d, 320, [('Level box', box(True)), ('Tilted or settled box', box(False))])
    d.note('A professional relevels the box or fits adjustable flow levelers (speed levelers) on the outlets. Never lean into or enter a D-box opening.', 'amber', '!')


@diagram('main-sewer-line-clog-symptoms', 'Signs of a main sewer line clog')
def _(d):
    def draw(x, y):
        o = house(x + 40, y, 380, 300)
        o += f'<rect x="{x}" y="{y+300}" width="{INNER}" height="70" fill="url(#soil)"/>'
        o += pipe_h(x + 40, y + 320, INNER - 40, 22)
        o += f'<rect x="{x+480}" y="{y+311}" width="70" height="18" fill="{C["sludge"]}"/>'
        o += rect(x + 100, y + 230, 120, 50, '#F1F5F9', C['ink'], 2, 8) + water(x + 104, y + 250, 112, 26)
        o += badge(x + 515, y + 295, '!', C['red']) + badge(x + 160, y + 215, 1, C['accent'])
        return o
    d.figure(380, draw)
    d.steps([('Water backs up at the lowest drain first', 'A basement floor drain, tub or lower toilet.'), ('Several fixtures are slow at once', ''),
             ('Gurgling when a toilet is flushed or the washer drains', ''), ('Sewage odor near floor drains or the cleanout', '')], arrows=False, tone='red')
    d.note('Stop using water and call a drain professional; main lines need the right cable or jetter and often a camera.', 'sky', 'i')


@diagram('water-hardness-scale-gpg-mg-l', 'Water hardness classes')
def _(d):
    d.scale([('Soft', '0–60 mg/L', '#DCFCE7'), ('Moderately hard', '61–120 mg/L', '#FEF9C3'), ('Hard', '121–180 mg/L', '#FED7AA'), ('Very hard', '>180 mg/L', '#FECACA')],
            'USGS classes, as calcium carbonate. In grains per gallon: about 0–3.5, 3.5–7, 7–10.5 and over 10.5 gpg (mg/L ÷ 17.1).')


@diagram('manganese-treatment-options-by-level', 'Manganese: from test result to treatment')
def _(d):
    d.chain([('Lab test: manganese, iron, pH', 'Manganese often comes with iron')], tone='gray')
    d.cards([dict(title='Low levels with hardness', text='A softener rated for manganese may handle it.', tone='sky'),
             dict(title='Higher levels', text='Oxidizing filter (for example manganese greensand or catalytic media); many need pH above about 8 to work well.', tone='teal'),
             dict(title='Low pH water', text='Raise pH first with a neutralizer so oxidation works.', tone='amber'),
             dict(title='Drinking water only', text='Reverse osmosis at the kitchen tap.', tone='purple')])
    d.note('EPA\'s secondary standard is 0.05 mg/L (staining and taste) and its health advisory is 0.3 mg/L. Confirm sizing with a lab result.', 'sky', 'i')


@diagram('wellhead-protection-zone-and-sanitary-cap', 'Protecting the wellhead')
def _(d):
    def draw(x, y):
        cx, cy = x + 250, y + 210
        o = ''
        for r, col in ((200, '#FEF3C7'), (130, '#FEE2E2'), (60, '#DCFCE7')):
            o += circle(cx, cy, r, col, C['line'])
        o += circle(cx, cy, 14, '#475569', C['ink'])
        for (dx, dy, lab) in ((-150, -90, 'Septic'), (140, -110, 'Fuel / chemicals'), (-160, 110, 'Livestock'), (150, 100, 'Fertilizer')):
            o += rect(cx + dx - 62, cy + dy - 17, 124, 34, '#fff', C['ink'], 2, 6) + text(cx + dx, cy + dy + 6, lab, 14, 700, C['ink'], 'middle')
        o += text(cx, cy + 228, 'Keep hazards beyond your state\'s setback distances', 15, 700, '#B45309', 'middle')
        ix = x + 520
        o += rect(ix, y + 60, 200, 260, '#F8FAFC', C['line'], 2, 10) + text(ix + 100, y + 86, 'Sanitary cap', 16, 700, C['navy'], 'middle')
        o += rect(ix + 70, y + 150, 60, 160, '#E2E8F0', C['ink'], 2, 3) + rect(ix + 60, y + 128, 80, 24, '#475569', C['ink'], 2, 4)
        o += f'<path d="M{ix+100} {y+128} v-20 q0 -10 10 -10 h14" stroke="{C["ink"]}" stroke-width="3" fill="none"/>'
        o += text(ix + 100, y + 340, 'Sealed, screened vent', 14, 600, C['muted'], 'middle')
        return o
    d.figure(440, draw)


@diagram('sediment-filter-staging-coarse-to-fine', 'Staging sediment filters coarse to fine')
def _(d):
    d.chain([('Spin-down screen', 'Coarse sand and grit'), ('Larger-micron cartridge', 'Catches the bigger particles'),
             ('Smaller-micron cartridge', 'Fine particles'), ('To other treatment', 'Carbon, softener, UV')])
    d.note('Going coarse to fine spreads the load so fine cartridges do not clog fast; the micron sizes depend on your water and the next equipment\'s needs.', 'sky', 'i')


@diagram('failing-drain-field-signs-cross-section', 'Signs of a failing drain field')
def _(d):
    def draw(x, y):
        o, h = ground(x, y + 40, INNER, [('', 260, 'url(#soil)')])
        o += f'<path d="M{x+180} {y+40} q40 -14 80 0 q40 14 80 0 q40 -14 80 0" fill="{C["effl"]}" stroke="#65A30D" stroke-width="3"/>'
        for k in range(3):
            tx = x + 160 + k * 150
            o += f'<rect x="{tx}" y="{y+120}" width="120" height="70" fill="url(#gravel)"/><rect x="{tx}" y="{y+120}" width="120" height="70" fill="{C["effl"]}" opacity=".7"/>'
            o += arrow(tx + 60, y + 118, tx + 60, y + 60, '#65A30D', 3)
        o += f'<path d="M{x+150} {y+195} H{x+600}" stroke="#3F2A14" stroke-width="10"/>'
        o += text(x + INNER, y + 26, 'Soggy, smelly ground', 15, 700, C['red'], 'end')
        o += text(x + INNER, y + 222, 'Clogged biomat', 15, 700, C['red'], 'end')
        return o
    d.figure(310, draw)
    d.steps([('Soggy ground or standing effluent over the field', ''), ('Sewage odor in the yard', ''), ('Bright green, fast-growing grass over the trenches', ''),
             ('Slow drains or backups in the house', '')], arrows=False, tone='red')


@diagram('whole-house-filter-cartridge-replacement-steps', 'Changing a whole-house filter cartridge')
def _(d):
    d.cards([dict(title='1  Bypass or close the valves', text='Before and after the filter.', tone='gray'),
             dict(title='2  Relieve pressure', text='Press the relief button or open a tap downstream.', tone='gray'),
             dict(title='3  Unscrew the housing', text='Use the correct filter wrench; have a bucket ready.', tone='gray'),
             dict(title='4  Clean and sanitize', text='Wash the housing; sanitize if the manual says to.', tone='gray'),
             dict(title='5  O-ring and new cartridge', text='Clean and lightly lubricate the O-ring; refit hand-tight.', tone='gray'),
             dict(title='6  Restore water slowly', text='Purge air and check for drips. Record the date and part number.', tone='green')])


@diagram('countertop-reverse-osmosis-how-it-works', 'How a countertop RO unit works')
def _(d):
    def draw(x, y):
        o = rect(x + 120, y, 460, 380, '#F8FAFC', C['ink'], 3, 20)
        o += rect(x + 140, y + 20, 200, 120, '#F1F5F9', C['ink'], 2, 10) + water(x + 144, y + 60, 192, 76) + text(x + 240, y + 50, 'Tap water tank', 15, 700, C['navy'], 'middle')
        o += rect(x + 360, y + 20, 200, 120, '#F1F5F9', C['ink'], 2, 10) + water(x + 364, y + 80, 192, 56) + text(x + 460, y + 50, 'Treated water tank', 15, 700, C['navy'], 'middle')
        o += rect(x + 160, y + 180, 380, 60, C['skyl'], '#0369A1', 2, 30) + text(x + 350, y + 216, 'Pre-filters → pump → RO membrane → post-filter', 15, 700, '#0369A1', 'middle')
        o += arrow(x + 240, y + 140, x + 240, y + 178, C['sky'], 3) + arrow(x + 460, y + 180, x + 460, y + 142, C['sky'], 3)
        o += rect(x + 160, y + 270, 380, 90, '#FEF3C7', C['accent'], 2, 10) + text(x + 350, y + 322, 'Reject water collects here — empty it', 15, 700, '#B45309', 'middle')
        o += arrow(x + 350, y + 242, x + 350, y + 268, C['accent'], 3)
        return o
    d.figure(385, draw)
    d.note('No installation, but it needs power, regular refills and emptying the reject tank; check NSF/ANSI 58 for the exact model.', 'sky', 'i')


@diagram('birm-iron-filter-oxidation-process', 'How a catalytic iron filter (Birm) works')
def _(d):
    d.formula([('Fe²⁺', 'dissolved iron (clear)'), '+', ('O₂', 'dissolved oxygen'), '→', ('Fe³⁺', 'rust particles the bed traps')])
    d.figure(300, lambda x, y: tank_v(x + 100, y, 140, 280, [(0.7, '#57534E')], '#F1F5F9') + callouts([(x + 240, y + 150, 'Catalytic media speeds the reaction'),
                                                       (x + 240, y + 260, 'Backwash lifts the bed and flushes trapped iron to the drain')], x + 320, INNER - 320, 16, y + 100, 60))
    d.note('Needs enough dissolved oxygen and a suitable pH, and little organic matter or hydrogen sulfide — check the media maker\'s limits against your test.', 'amber', '!')


@diagram('hot-water-recirculation-dedicated-vs-crossover', 'Hot water recirculation: two setups')
def _(d):
    def setup(dedicated):
        def draw(x, y, w):
            o = rect(x + 20, y + 180, 60, 90, '#FCA5A5', C['ink'], 2, 8) + text(x + 50, y + 290, 'Heater', 13, 700, C['navy'], 'middle')
            o += f'<path d="M{x+50} {y+180} V{y+40} H{x+w-40}" stroke="{C["red"]}" stroke-width="5" fill="none"/>'
            o += rect(x + w - 60, y + 40, 40, 40, '#F1F5F9', C['ink'], 2, 6) + text(x + w - 70, y + 66, 'Far fixture', 14, 700, C['navy'], 'end')
            if dedicated:
                o += f'<path d="M{x+w-40} {y+80} V{y+150} H{x+70} V{y+200}" stroke="{C["purple"]}" stroke-width="4" stroke-dasharray="8 5" fill="none"/>'
                o += circle(x + 100, y + 150, 14, C['accent'], C['ink'])
                lab = 'Dedicated return line; pump at the heater'
            else:
                o += f'<path d="M{x+w-40} {y+80} V{y+150} H{x+120} V{y+260} H{x+80}" stroke="{C["sky"]}" stroke-width="4" fill="none"/>'
                o += circle(x + w - 40, y + 120, 12, C['purple'], C['ink']) + circle(x + 100, y + 200, 14, C['accent'], C['ink'])
                lab = 'No return line: a crossover valve sends water back through the cold line'
            b, _ = tblock(x + 16, y + 300, lab, w - 32, 15, 600, C['navy'])
            return o + b
        return draw
    two_panel(d, 370, [('Dedicated return', setup(True)), ('Crossover (retrofit)', setup(False))])
    d.legend([('Pump', C['accent']), ('Crossover valve', C['purple'])])


@diagram('rv-black-and-gray-tank-dumping-order', 'RV tank dumping order')
def _(d):
    def draw(x, y):
        o = rect(x + 20, y + 20, INNER - 40, 100, '#F8FAFC', C['ink'], 3, 20)
        o += rect(x + 80, y + 130, 200, 80, C['sludge'], C['ink'], 2, 10) + text(x + 180, y + 176, 'Black tank', 16, 700, '#fff', 'middle')
        o += rect(x + 330, y + 130, 200, 80, '#CBD5E1', C['ink'], 2, 10) + text(x + 430, y + 176, 'Gray tank', 16, 700, C['ink'], 'middle')
        o += pipe_h(x + 180, y + 230, 400, 16) + f'<path d="M{x+180} {y+210} V{y+230} M{x+430} {y+210} V{y+230}" stroke="{C["ink"]}" stroke-width="10"/>'
        o += badge(x + 180, y + 262, 1, C['red']) + badge(x + 430, y + 262, 2, C['sky'])
        o += f'<path d="M{x+580} {y+238} C{x+640} {y+240} {x+640} {y+300} {x+700} {y+310}" stroke="{C["ink"]}" stroke-width="10" fill="none"/>'
        o += rect(x + 660, y + 310, 70, 30, '#94A3B8', C['ink'], 2, 4) + text(x + 695, y + 360, 'Dump station', 14, 700, C['navy'], 'middle')
        return o
    d.figure(370, draw)
    d.steps([('Open the black tank valve first', 'Let it drain fully.'), ('Then open the gray tank valve', 'Gray water rinses the hose.'), ('Close valves, rinse and store the hose', 'Wear gloves; keep the sewer hose away from fresh-water gear.')], arrows=False)


@diagram('water-heater-comparison-checklist', 'Compare water heaters on these points')
def _(d):
    d.steps([('First-hour rating or flow at your temperature rise', 'FHR for tanks; GPM at your rise for tankless.'), ('UEF on the EnergyGuide label', 'Higher is more efficient.'),
             ('Tank and parts warranty years', ''), ('Fuel, venting and space needs', 'Fit your home without costly changes?'), ('Local service and parts', '')], arrows=False, tone='green')


@diagram('submersible-vs-jet-well-pump-setup', 'Submersible, shallow jet and deep jet setups')
def _(d):
    def setup(kind):
        def draw(x, y):
            o = f'<rect x="{x}" y="{y+40}" width="{INNER}" height="200" fill="url(#soil)" rx="8"/><rect x="{x}" y="{y+150}" width="{INNER}" height="90" fill="url(#aquifer)"/>'
            o += f'<path d="M{x} {y+40} H{x+INNER}" stroke="{C["grass"]}" stroke-width="5"/>'
            wx = x + 160
            o += rect(wx - 16, y + 30, 32, 210, '#E2E8F0', C['ink'], 2, 3)
            if kind == 'sub':
                o += pipe_v(wx, y + 20, 180, 6) + rect(wx - 9, y + 190, 18, 40, C['accent'], C['ink'], 2, 3)
                lab = 'Pump in the well pushes water up a single drop pipe'
            elif kind == 'shallow':
                o += pipe_v(wx, y + 10, 210, 6) + rect(wx + 40, y, 90, 40, C['accent'], C['ink'], 2, 6) + f'<path d="M{wx} {y+15} H{wx+40}" stroke="{C["ink"]}" stroke-width="5"/>'
                lab = 'Pump above ground pulls water up one suction line (shallow water only)'
            else:
                o += pipe_v(wx - 6, y + 10, 200, 6) + pipe_v(wx + 6, y + 10, 200, 6) + rect(wx - 10, y + 205, 20, 26, C['teal'], C['ink'], 2, 3)
                o += rect(wx + 40, y, 90, 40, C['accent'], C['ink'], 2, 6)
                lab = 'Pump above ground with two pipes to an ejector (jet) down in the well'
            b, _ = tblock(x + 330, y + 70, lab, INNER - 340, 17, 600, C['navy'])
            return o + b
        return draw
    for t, k in (('Submersible', 'sub'), ('Shallow jet', 'shallow'), ('Deep jet', 'deep')):
        d.heading(t)
        d.figure(245, setup(k))


@diagram('kdf-copper-zinc-redox-chlorine', 'How KDF media reduces chlorine')
def _(d):
    def draw(x, y):
        o = ''
        for k in range(5):
            cx, cy = x + 80 + k * 70, y + 120 + (k % 2) * 40
            o += circle(cx, cy, 30, '#FCD34D' if k % 2 else '#CBD5E1', C['ink'], 2)
        o += text(x + 220, y + 220, 'Copper-zinc granules', 16, 700, C['navy'], 'middle')
        o += rect(x + 450, y + 60, 120, 50, C['greenl'], C['green'], 2, 10) + text(x + 510, y + 92, 'Cl₂', 20, 800, '#15803D', 'middle')
        o += arrow(x + 510, y + 112, x + 510, y + 170, C['accent'], 4) + text(x + 525, y + 148, 'electrons from zinc', 14, 700, '#B45309')
        o += rect(x + 450, y + 172, 120, 50, C['skyl'], '#0369A1', 2, 10) + text(x + 510, y + 204, 'Cl⁻', 20, 800, '#0369A1', 'middle')
        o += text(x + 510, y + 248, 'chlorine → chloride', 15, 600, C['muted'], 'middle')
        return o
    d.figure(260, draw)
    d.note('Common in shower filters because it works in hot water; it is not certified for chloramine, lead or most chemicals unless the listing says so.', 'sky', 'i')


@diagram('pressure-switch-low-pressure-cutoff-lever', 'Low-pressure cutoff switch and its lever')
def _(d):
    def draw(x, y):
        bx = x + 40
        o = rect(bx, y + 10, 300, 300, '#E2E8F0', C['ink'], 3, 10)
        for cx in (bx + 70, bx + 120, bx + 180, bx + 230):
            o += rect(cx - 16, y + 40, 32, 26, '#CBD5E1', C['ink'], 2, 4)
        o += f'<path d="M{bx+300} {y+200} h80" stroke="{C["ink"]}" stroke-width="8" stroke-linecap="round"/>' + circle(bx + 300, y + 200, 8, C['ink'])
        o += arrow(bx + 390, y + 200, bx + 390, y + 140, C['accent'], 3)
        o += f'<path d="M{bx+60} {y+260} l-24 42 h48 z" fill="{C["accent"]}" stroke="{C["ink"]}" stroke-width="2"/>' + text(bx + 60, y + 294, '!', 22, 800, C['ink'], 'middle')
        b, _ = tblock(x + 470, y + 40, 'Side lever: on low-pressure cutoff switches, the pump shuts off if pressure falls very low (for example a pump losing water).', INNER - 470, 16, 600, C['navy'])
        b2, _ = tblock(x + 470, y + 190, 'A pro finds the cause before holding the lever to restart.', INNER - 470, 16, 600, '#B45309')
        return o + b + b2
    d.figure(320, draw)
    d.note('The terminals carry line voltage even when the pump is off. Leave the cover on unless you are qualified.', 'red', '!')


@diagram('ro-membrane-spiral-wound-cross-section', 'Inside a spiral-wound RO membrane')
def _(d):
    def draw(x, y):
        o = rect(x + 40, y + 60, 520, 160, '#E0F2FE', '#0369A1', 3, 30)
        for k in range(9):
            o += f'<path d="M{x+60+k*55} {y+66} q20 74 0 148" stroke="#0369A1" stroke-width="2" fill="none" opacity=".6"/>'
        o += rect(x + 40, y + 128, 560, 24, '#fff', C['ink'], 2, 8)
        o += arrow(x - 10, y + 100, x + 40, y + 100, C['navy'], 4) + text(x, y + 88, 'Feed', 15, 700, C['navy'])
        o += arrow(x + 560, y + 100, x + 620, y + 40, C['accent'], 4) + text(x + INNER, y + 30, 'Reject (concentrate)', 15, 700, '#B45309', 'end')
        o += arrow(x + 600, y + 140, x + 680, y + 140, C['sky'], 4) + text(x + INNER, y + 248, 'Permeate (product water)', 15, 700, '#0369A1', 'end') + f'<path d="M{x+INNER-60} {y+230} L{x+670} {y+152}" stroke="#0369A1" stroke-width="1.6"/>'
        o += text(x + 10, y + 248, 'Membrane sheets around a perforated center tube', 15, 600, C['muted'])
        return o
    d.figure(270, draw)


@diagram('hiring-a-well-contractor-steps', 'Hiring a well contractor')
def _(d):
    d.steps([('Check the state license', 'Driller or pump installer license, as your state requires.'), ('Get written, itemized quotes', ''), ('Confirm permits and who files the well log', ''),
             ('Agree on testing after the work', 'Disinfection and a bacteria test after any well work.'), ('Keep the records', 'Well log, pump model and depth, tank and switch settings, water tests.')])


@diagram('refrigerator-filter-replacement-steps', 'Replacing a refrigerator water filter')
def _(d):
    d.cards([dict(title='1  Find the filter', text='Inside, in the base grille or in the door.', tone='gray'), dict(title='2  Turn or push to release', text='Have a towel ready for drips.', tone='gray'),
             dict(title='3  Match the part number', text='Use the exact model or a certified match.', tone='gray'), dict(title='4  Insert and lock', text='Until it clicks or the arrow lines up.', tone='gray'),
             dict(title='5  Flush', text='Run water through the dispenser as the manual says.', tone='gray'), dict(title='6  Reset the indicator', text='And note the date.', tone='green')])


@diagram('quick-change-sanitary-cartridge-vs-housing', 'Quick-change cartridge vs standard housing')
def _(d):
    d.cards([dict(title='Quick-change (sanitary) cartridge', items=['Quarter-turn on a fixed head', 'Filter media sealed inside the cartridge', 'Little mess; no housing to clean'], tone='teal'),
             dict(title='Standard housing', items=['Unscrew the sump with a wrench', 'Drop-in cartridge; drain and clean the sump', 'Inspect and lubricate the O-ring'], tone='gray')])
    d.note('Either way, verify the cartridge model on the certifier\'s listing.', 'sky', 'i')


@diagram('lead-sources-from-main-to-tap', 'Where lead can enter your water')
def _(d):
    def draw(x, y):
        o = house(x + 360, y, 360, 260)
        o += f'<rect x="{x}" y="{y+260}" width="{INNER}" height="100" fill="url(#soil)"/><path d="M{x} {y+260} H{x+INNER}" stroke="{C["grass"]}" stroke-width="6"/>'
        o += pipe_h(x, y + 320, 80, 30) + text(x + 10, y + 355, 'Water main', 14, 700, C['ink'])
        o += rect(x + 80, y + 314, 300, 14, '#94A3B8', C['red'], 3, 4)
        o += rect(x + 200, y + 280, 40, 40, '#E2E8F0', C['ink'], 2, 4)
        o += pipe_v(x + 400, y + 140, 180, 12) + f'<path d="M{x+400} {y+140} H{x+560}" stroke="{C["ink"]}" stroke-width="10"/>'
        o += circle(x + 470, y + 140, 8, C['red']) + rect(x + 560, y + 120, 40, 40, '#F1F5F9', C['ink'], 2, 6)
        for n, (px, py) in enumerate(((x + 160, y + 300), (x + 220, y + 270), (x + 470, y + 118), (x + 600, y + 100))):
            o += badge(px, py, n + 1, C['red'])
        return o
    d.figure(370, draw)
    d.steps([('Lead service line', 'The pipe from the main to the home — the largest source where present.'), ('Meter setting and connectors', 'Some older fittings contain lead.'),
             ('Lead solder on copper pipes', 'Common in homes plumbed before 1986.'), ('Brass faucets and valves', 'Older fixtures can leach lead.')], arrows=False, tone='red')
    d.note('Test with a first-draw sample from a certified lab, following its instructions.', 'sky', 'i')


@diagram('acid-neutralizer-calcite-tank', 'How an acid neutralizer works')
def _(d):
    def draw(x, y):
        o = tank_v(x + 260, y + 20, 160, 360, [(0.65, '#F5F5F4')], '#F1F5F9')
        o += f'<rect x="{x+264}" y="{y+150}" width="152" height="226" fill="url(#sand)" opacity=".8"/>'
        o += rect(x + 60, y + 60, 120, 70, '#FEE2E2', C['red'], 2, 10) + text(x + 120, y + 92, 'Low pH', 16, 700, C['red'], 'middle') + text(x + 120, y + 116, 'in', 14, 600, C['muted'], 'middle')
        o += rect(x + 500, y + 60, 160, 70, '#DCFCE7', C['green'], 2, 10) + text(x + 580, y + 92, 'Near neutral', 16, 700, '#15803D', 'middle') + text(x + 580, y + 116, 'out', 14, 600, C['muted'], 'middle')
        o += arrow(x + 180, y + 95, x + 258, y + 95, C['sky'], 3) + arrow(x + 422, y + 95, x + 498, y + 95, C['sky'], 3)
        o += callouts([(x + 410, y + 250, 'Calcite (calcium carbonate) dissolves slowly and raises pH')], x + 460, INNER - 460, 15, y + 240, 0)
        return o
    d.figure(400, draw)
    d.note('The media is used up as it works: top it up on schedule. Raising pH adds some hardness, so a softener may follow.', 'sky', 'i')


@diagram('bath-filter-options-tub-spout-vs-whole-house', 'Bath water filter options')
def _(d):
    d.cards([dict(title='Tub-spout filter', text='Screws onto the spout; treats only bath water. Short media life with hot water.', tone='sky'),
             dict(title='Filtered showerhead or inline shower filter', text='Treats the shower only.', tone='teal'),
             dict(title='Whole-house filter at the main', text='Treats every fixture, including the tub; sized by peak flow.', tone='green')], cols=1)
    d.note('Check certified claims (for example NSF/ANSI 177 for shower filters) for the contaminant you care about.', 'sky', 'i')


@diagram('artesian-well-confined-aquifer-pressure', 'How an artesian well works')
def _(d):
    def draw(x, y):
        o = f'<path d="M{x} {y+40} L{x+180} {y+40} L{x+INNER} {y+200} V{y+420} H{x} Z" fill="url(#soil)"/>'
        o += f'<path d="M{x} {y+90} L{x+INNER} {y+270} L{x+INNER} {y+330} L{x} {y+150} Z" fill="url(#aquifer)"/>'
        o += f'<path d="M{x} {y+60} L{x+INNER} {y+240} L{x+INNER} {y+270} L{x} {y+90} Z" fill="url(#clay)"/><path d="M{x} {y+150} L{x+INNER} {y+330} L{x+INNER} {y+360} L{x} {y+180} Z" fill="url(#clay)"/>'
        o += f'<path d="M{x} {y+40} L{x+180} {y+40} L{x+INNER} {y+200}" fill="none" stroke="{C["grass"]}" stroke-width="5"/>'
        o += f'<path d="M{x} {y+50} L{x+INNER} {y+110}" stroke="{C["red"]}" stroke-width="3" stroke-dasharray="9 6"/>'
        o += text(x + 10, y + 30, 'Recharge area (hills)', 15, 700, C['green'])
        o += text(x + INNER, y + 98, 'Pressure level', 15, 700, C['red'], 'end')
        for wx, flow in ((x + 400, False), (x + 640, True)):
            gy = y + 40 + (wx - x - 180) * 160 / (INNER - 180)
            o += pipe_v(wx, gy - 20, (y + 300) - gy, 12)
            if flow:
                o += f'<path d="M{wx} {gy-24} q-14 -20 -28 0 M{wx} {gy-24} q14 -20 28 0" stroke="{C["sky"]}" stroke-width="4" fill="none"/>' + text(wx - 40, gy - 4, 'Flowing well', 15, 700, '#0369A1', 'end')
            else:
                o += text(wx - 14, gy - 34, 'Water rises partway', 15, 700, '#0369A1', 'middle')
        o += text(x + 20, y + 125, 'Confined aquifer between clay layers', 15, 700, '#0369A1')
        return o
    d.figure(420, draw)
    d.note('Where the ground is below the pressure level, water flows out on its own. Flowing wells need proper control to stop waste and erosion.', 'sky', 'i')


@diagram('septic-permit-process-steps', 'Septic permit process')
def _(d):
    d.steps([('Site and soil evaluation', ''), ('System design', 'By an approved designer or engineer.'), ('Permit application and fees', 'To the local health department.'),
             ('Installation', 'Licensed installer or a permitted homeowner.'), ('Inspection before backfill', ''), ('Final approval and as-built record', 'Keep it with your house records.')])


@diagram('two-compartment-septic-tank-effluent-filter', 'Two-compartment tank with an effluent filter')
def _(d):
    def draw(x, y):
        t, lv = septic(x + 90, y + 70, 540, 250, compartments=2, filt=True, tee=False)
        o = t
        for n, (px, py) in enumerate(((x + 140, lv['liquid'] + 14), (x + 220, lv['sludge_top'] + 30), (x + 90 + 540 * 0.66 + 14, y + 140), (x + 90 + 540 - 27, lv['outlet_y'] + 50))):
            o += badge(px, py, n + 1, C['accent'])
        return o
    d.figure(330, draw)
    d.steps([('Scum layer', ''), ('Sludge layer', ''), ('Dividing wall with a transfer port', 'Second compartment gets clearer effluent.'), ('Effluent filter in the outlet', '')], arrows=False)
    d.note('Signs of a clogged filter: slow drains, gurgling, or an alarm on pump systems. Filters are cleaned from above ground by a service provider.', 'sky', 'i')


@diagram('water-softener-parts-labeled-cutaway', 'Parts of a water softener')
def _(d):
    d.figure(410, lambda x, y: softener_fig(x, y))
    d.steps([('Control valve', 'Runs service, backwash and regeneration.'), ('Resin bed', 'Holds and exchanges hardness.'), ('Riser tube and distributor', 'Carries water through the bed.'),
             ('Brine float and safety valve', 'Stops overfilling.'), ('Salt and brine', 'Salt dissolves into brine for regeneration.'), ('Drain and bypass connections', 'Drain to an air gap; bypass for service.')], arrows=False)


@diagram('microbe-sizes-and-treatment-barriers', 'Microbe sizes and what stops them')
def _(d):
    d.table(['Group', 'Examples', 'What works'], [
        ['Protozoa (largest)', 'Giardia, Cryptosporidium', 'Filtration to 1 micron or finer, UV; resistant to chlorine'],
        ['Bacteria', 'E. coli, Legionella', 'Disinfection (chlorine, UV); some filters'],
        ['Viruses (smallest)', 'Norovirus, hepatitis A', 'Disinfection; reverse osmosis or purifiers rated for viruses']], [1, 1, 1.5])
    d.note('Indicator bacteria (total coliform, E. coli) signal a pathway for contamination. After a positive test, fix the source, disinfect and retest.', 'sky', 'i')


@diagram('yard-drainage-catch-basin-to-outlet', 'Yard drain: catch basin to outlet')
def _(d):
    def draw(x, y):
        o = f'<path d="M{x} {y+60} L{x+INNER} {y+120} V{y+320} H{x} Z" fill="url(#soil)"/><path d="M{x} {y+60} L{x+INNER} {y+120}" stroke="{C["grass"]}" stroke-width="6"/>'
        o += rect(x + 100, y + 60, 90, 120, '#E2E8F0', C['ink'], 3, 4) + rect(x + 96, y + 56, 98, 10, '#475569', C['ink'], 2, 2)
        o += f'<path d="M{x+190} {y+160} L{x+620} {y+200}" stroke="{C["ink"]}" stroke-width="16"/>'
        o += arrow(x + 300, y + 150, x + 500, y + 168, C['sky'], 3) + text(x + 400, y + 140, 'Pipe slopes to the outlet', 15, 700, C['sky'], 'middle')
        o += rect(x + 620, y + 180, 60, 40, '#94A3B8', C['ink'], 2, 4) + text(x + 650, y + 250, 'Outlet or pop-up emitter', 14, 700, C['navy'], 'middle')
        o += text(x + 145, y + 40, 'Grate: keep it clear', 15, 700, C['navy'], 'middle')
        return o
    d.figure(320, draw)
    d.note('Call a professional if water ponds after rain, the line keeps clogging, or the outlet would discharge toward a neighbor.', 'sky', 'i')


@diagram('pfas-filter-technologies-compared', 'How PFAS filters work')
def _(d):
    d.cards([dict(title='Activated carbon (GAC or carbon block)', text='PFAS molecules stick to the carbon surface; shorter-chain PFAS break through sooner.', tone='gray'),
             dict(title='Ion-exchange resin', text='Charged PFAS molecules are held by the resin; often paired with carbon.', tone='sky'),
             dict(title='Reverse osmosis', text='The membrane rejects most PFAS at the drinking tap.', tone='teal')], cols=1)
    d.note('Look for NSF/ANSI 53 or 58 with a PFOA/PFOS claim. Point-of-use units treat one tap; whole-house systems treat every fixture.', 'sky', 'i')


@diagram('types-of-septic-systems-overview', 'Types of septic systems')
def _(d):
    d.table(['Type', 'Used where', 'Extra needs'], [
        ['Conventional (gravel trenches)', 'Good, deep soil', 'Least maintenance'], ['Chamber', 'Similar sites; lighter install', 'Same as conventional'],
        ['Drip distribution', 'Shallow soil', 'Dose tank, pump, controls'], ['Aerobic treatment unit', 'Poor soil, sensitive water', 'Electricity; service contract'],
        ['Mound', 'Shallow soil or high water table', 'Pump; larger footprint'], ['Recirculating sand filter', 'Higher treatment needed', 'Pumps; media upkeep'],
        ['Evapotranspiration', 'Arid climates', 'Lined bed; climate-limited'], ['Constructed wetland', 'Specific sites', 'Plant and media care']], [1.2, 1.1, 1.1], size=16)


@diagram('how-to-find-septic-tank-from-house', 'Finding your septic tank')
def _(d):
    def draw(x, y):
        o = rect(x, y, INNER, 320, '#ECFCCB', None, 0, 10)
        o += rect(x + 40, y + 60, 220, 180, '#F8FAFC', C['ink'], 3, 4) + text(x + 150, y + 156, 'House', 18, 700, C['navy'], 'middle')
        o += circle(x + 262, y + 150, 10, C['accent'], C['ink'])
        o += f'<path d="M{x+272} {y+150} H{x+500}" stroke="{C["muted"]}" stroke-width="4" stroke-dasharray="10 8"/>'
        o += rect(x + 500, y + 110, 160, 80, '#D6D3D1', C['ink'], 2, 8) + text(x + 580, y + 156, 'Tank', 16, 700, C['ink'], 'middle')
        o += f'<path d="M{x+420} {y+60} v80" stroke="{C["ink"]}" stroke-width="4"/>' + circle(x + 420, y + 56, 8, C['ink'])
        o += text(x + 290, y + 186, 'Drain exits here', 14, 700, '#B45309') + text(x + 420, y + 40, 'Probe gently', 14, 700, C['ink'], 'middle')
        return o
    d.figure(320, draw)
    d.steps([('Check permit records and old pumping invoices', 'County health departments often have a site plan.'), ('Find where the sewer leaves the house', 'In the basement or crawlspace.'),
             ('Follow that line out and probe gently', 'Call 811 before digging.'), ('Or ask your septic company to locate it', 'Some use a transmitter flushed down the drain.')], arrows=False)


@diagram('tankless-water-heater-sizing-flow-and-rise', 'Sizing a tankless water heater')
def _(d):
    d.formula([('Fixture A', 'gpm'), '+', ('Fixture B', 'gpm'), '=', ('Flow needed', 'gpm at the same time')])
    d.formula([('Set point', '°F you want'), '−', ('Inlet water', '°F, colder in winter'), '=', ('Temperature rise', '°F')])
    d.note('Choose a model that delivers your flow at your winter temperature rise — check the maker\'s flow-vs-rise chart.', 'sky', 'i')


@diagram('septic-component-lifespan-overview', 'How long septic parts last')
def _(d):
    d.table(['Component', 'EPA guidance'], [['Concrete tank', 'May last 50 years or more'], ['Pumps and controls', 'Often replaced every 10–20 years'],
                                           ['Whole system / drain field', 'Plan an upgrade past 25–30 years']], [1, 1.4])
    d.steps([('Pump and inspect on schedule', ''), ('Spread out water use; fix leaks', ''), ('Protect the field from traffic, roots and roof water', ''), ('Use an effluent filter and keep it clean', '')], arrows=False, tone='green', numbered=False)


@diagram('six-stage-ro-with-remineralization', 'Six-stage RO with remineralization')
def _(d):
    d.chain([('1  Sediment filter', ''), ('2  Carbon filter', ''), ('3  Carbon block', ''), ('4  RO membrane', ''), ('5  Storage tank and carbon post-filter', ''),
             ('6  Remineralization filter', 'Adds calcium and magnesium back'), ('RO faucet', '')], side=[(3, 'Reject water to the drain')])
    d.note('Verify NSF/ANSI 58 for the exact model; the remineralization stage changes taste, not safety.', 'sky', 'i')


@diagram('dealer-water-treatment-quote-checklist', 'What a dealer quote should show')
def _(d):
    d.steps([('Exact model number', ''), ('Certifier listing (NSF, WQA or IAPMO R&T)', '"Tested to" is not "certified to".'), ('Which contaminants are certified', ''),
             ('Rated capacity, flow and daily production', 'Compare with the marketing figures.'), ('Water test used for sizing', ''), ('Installed price, itemized', ''),
             ('Service, salt and warranty terms in writing', '')], arrows=False, tone='green')


@diagram('brown-water-source-decision-tree', 'Brown water: find the source')
def _(d):
    d.decision([('Sudden, on city water, neighbors affected?', 'Utility main work or hydrant flushing — run cold water until clear', 'sky'),
                ('Hot water only?', 'Water heater corrosion or sediment', 'amber'),
                ('First draw only, in an older home?', 'Rusting galvanized pipes', 'amber'),
                ('Private well with orange stains, always present?', 'Dissolved iron — test and treat', 'teal')],
               final=('Black or dark brown stains point to manganese — test for it', 'purple'))


@diagram('cloudy-water-glass-test-air-vs-particles', 'The glass test for cloudy water')
def _(d):
    def glass(kind):
        def draw(x, y, w):
            cx = x + w / 2
            o = f'<path d="M{cx-60} {y+20} h120 l-14 200 h-92 z" fill="#F8FAFC" stroke="{C["ink"]}" stroke-width="3"/>'
            if kind == 'air':
                o += f'<path d="M{cx-58} {y+30} h116 l-6 90 h-104 z" fill="#E2E8F0"/>'
                for k in range(4):
                    o += arrow(cx - 30 + k * 20, y + 200, cx - 30 + k * 20, y + 140, C['sky'], 2)
                lab = 'Clears from the bottom up in a few minutes: dissolved air, usually harmless'
            elif kind == 'sed':
                o += f'<path d="M{cx-48} {y+190} h96 l-2 28 h-92 z" fill="{C["soild"]}"/>'
                lab = 'Particles settle: sediment, sand or scale — check pre-filters'
            else:
                o += f'<path d="M{cx-58} {y+30} h116 l-14 186 h-88 z" fill="#CBD5E1" opacity=".8"/>'
                lab = 'Stays hazy, changed suddenly: test for coliform; use bottled water'
            b, _ = tblock(x + 12, y + 236, lab, w - 24, 14, 600, C['navy'])
            return o + b
        return draw
    def draw(x, y):
        cw = (INNER - 20) / 3
        o = ''
        for i, k in enumerate(('air', 'sed', 'haze')):
            o += rect(x + i * (cw + 10), y, cw, 320, '#fff', C['line'], 2) + glass(k)(x + i * (cw + 10), y, cw)
        return o
    d.figure(320, draw)


@diagram('brine-tank-salt-bridge-vs-mush', 'Brine tank: normal, salt bridge and salt mush')
def _(d):
    def tank(kind):
        def draw(x, y, w):
            cx = x + w / 2 - 70
            o = rect(cx, y, 140, 260, '#F8FAFC', C['ink'], 3, 10)
            if kind == 'ok':
                o += f'<rect x="{cx+4}" y="{y+80}" width="132" height="176" fill="url(#salt)"/><rect x="{cx+4}" y="{y+200}" width="132" height="56" fill="#4AA6D6" opacity=".5"/>'
                lab = 'Salt sits loose above the water line'
            elif kind == 'bridge':
                o += f'<rect x="{cx+4}" y="{y+60}" width="132" height="50" fill="url(#salt)"/><path d="M{cx+4} {y+110} q33 14 66 0 t66 0" fill="none" stroke="#7E90A1" stroke-width="3"/>' + water(cx + 4, y + 200, 132, 56)
                lab = 'Hard crust with a gap below: no brine is made'
            else:
                o += f'<rect x="{cx+4}" y="{y+120}" width="132" height="136" fill="url(#salt)"/><rect x="{cx+4}" y="{y+200}" width="132" height="56" fill="url(#sludge)"/>' + water(cx + 4, y + 170, 132, 30)
                lab = 'Sludge at the bottom blocks the brine well'
            o += pipe_v(cx + 30, y + 10, 246, 16)
            b, _ = tblock(x + 10, y + 272, lab, w - 20, 14, 600, C['navy'])
            return o + b
        return draw
    def draw(x, y):
        cw = (INNER - 20) / 3
        o = ''
        for i, k in enumerate(('ok', 'bridge', 'mush')):
            o += tank(k)(x + i * (cw + 10), y, cw)
        return o
    d.figure(330, draw)
    d.note('Break a bridge gently from the top; clean out mush. Higher-purity salt and not overfilling help prevent both.', 'sky', 'i')


@diagram('slow-sand-filter-layers-schmutzdecke', 'Slow sand filter layers')
def _(d):
    def draw(x, y):
        o = rect(x + 100, y, 300, 380, '#F8FAFC', C['ink'], 3, 8)
        o += water(x + 104, y + 30, 292, 90) + f'<rect x="{x+104}" y="{y+120}" width="292" height="10" fill="#65A30D"/>'
        o += f'<rect x="{x+104}" y="{y+130}" width="292" height="150" fill="url(#sand)"/><rect x="{x+104}" y="{y+280}" width="292" height="96" fill="url(#gravel)"/>'
        o += pipe_h(x + 100, y + 350, 360, 14) + arrow(x + 250, y + 10, x + 250, y + 70, C['sky'], 3)
        o += callouts([(x + 396, y + 80, 'Water above the sand'), (x + 396, y + 125, 'Biological layer (schmutzdecke) does much of the work'),
                       (x + 396, y + 200, 'Fine sand'), (x + 396, y + 320, 'Gravel support'), (x + 450, y + 350, 'Underdrain outlet')], x + 470, INNER - 470, 15, y + 30, 30)
        return o
    d.figure(390, draw)
    d.note('Slow sand filters reduce particles and many germs but are not a complete treatment; disinfection is still needed for drinking water.', 'amber', '!')


@diagram('iron-test-results-to-treatment', 'Iron test results: what they usually mean')
def _(d):
    d.scale([('Below EPA aesthetic standard', 'under 0.3 mg/L', '#DCFCE7'), ('Staining likely; a softener rated for iron may handle small amounts', '0.3–1 mg/L', '#FEF9C3'),
             ('Dedicated iron filter usually needed', 'over 1 mg/L', '#FED7AA')], 'Typical meanings only — confirm the type of iron and sizing with a lab result and the equipment maker.')


@diagram('tap-vs-purified-vs-spring-water-sources', 'Tap, purified, spring and distilled water')
def _(d):
    d.table(['Water', 'What it is', 'Regulated by'], [['Tap (public system)', 'Treated source water delivered by pipe', 'EPA (Safe Drinking Water Act)'],
                                                    ['Purified', 'Treated by RO, distillation or deionization', 'FDA (bottled)'], ['Spring', 'From an underground spring, minimal processing', 'FDA (bottled)'],
                                                    ['Distilled', 'Boiled and condensed', 'FDA (bottled)']], [0.9, 1.4, 1])
    d.note('An under-sink RO system makes tap water comparable to "purified" bottled water at home.', 'sky', 'i')
