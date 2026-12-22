"""Batch 1 diagrams (slots 1-40)."""
from reg import diagram
from lib import C, PAD, INNER, W, TONES, rect, circle, text, tblock, arrow, polyarrow, badge, mark, leader, tw
from art import ground, tank_v, septic, house, pipe_h, pipe_v, callouts, water, drops, gauge, toilet, faucet


@diagram('water-softener-ion-exchange-how-it-works', 'How a water softener works')
def _(d):
    d.steps([
        ('Hard water enters the resin tank', 'Calcium and magnesium (hardness) come in with the water from your well or city line.'),
        ('Resin beads swap the ions', 'The beads hold on to calcium and magnesium and release sodium (or potassium) in their place.'),
        ('Soft water goes to the house', 'Water leaving the tank has little hardness, so less scale and better soap lather.'),
        ('Regeneration recharges the beads', 'Brine from the salt tank rinses the resin; the hardness it held is flushed to the drain.'),
    ])
    d.note('Regeneration timing depends on your hardness, water use and the unit\'s capacity at its salt setting.', 'sky', 'i')


@diagram('water-softener-sizing-formula', 'Sizing grain capacity')
def _(d):
    d.formula([('H', 'hardness in grains per gallon (gpg)'), '×', ('G', 'gallons used per day'), '=', ('Daily grains', 'hardness removed each day')])
    d.formula([('Daily grains', 'from the first line'), '×', ('D', 'days between regenerations'), '=', ('Capacity', 'grains needed at your salt setting')])
    d.cards([
        dict(title='H — hardness', text='From a water test. Convert mg/L to gpg by dividing by 17.1.', tone='sky'),
        dict(title='G — daily use', text='From your water bill or meter, or people × gallons per person per day.', tone='sky'),
        dict(title='D — days', text='Commonly about a week between regenerations; your dealer or the calculator sets it.', tone='sky'),
        dict(title='Iron', text='Iron in well water adds to the load; dealers often add an allowance or treat it first.', tone='amber'),
    ])


@diagram('whole-house-vs-point-of-use-water-treatment-diagram', 'Whole-house vs point-of-use treatment')
def _(d):
    def draw(x, y):
        o = house(x + 60, y + 10, 620, 330, door=False)
        o += pipe_h(x - 10, y + 270, 112)
        o += arrow(x, y + 270, x + 96, y + 270, C['sky'])
        o += text(x, y + 312, 'Main line', 18, 700, C['navy'])
        boxes = [('Sediment', '#E2E8F0'), ('Carbon', '#CBD5E1'), ('Softener', '#FDE68A')]
        bx = x + 100
        for lab, f in boxes:
            o += rect(bx, y + 230, 120, 80, f, C['ink'], 2, 10) + text(bx + 60, y + 277, lab, 17, 700, C['navy'], 'middle')
            bx += 140
        o += polyarrow([(x + 500, y + 270), (x + 520, y + 270), (x + 520, y + 175), (x + 640, y + 175)], C['sky'])
        o += text(x + 520, y + 163, 'Every tap', 18, 700, C['sky'])
        o += rect(x + 560, y + 230, 100, 80, '#E0F2FE', '#0369A1', 2, 10) + text(x + 610, y + 263, 'Under-sink', 15, 700, C['navy'], 'middle') + text(x + 610, y + 285, 'RO', 17, 700, C['navy'], 'middle')
        o += text(x + 610, y + 330, 'Drinking tap only', 16, 700, '#0369A1', 'middle')
        return o
    d.figure(410, draw)
    d.cards([
        dict(title='Whole-house (point-of-entry)', items=['Treats water for every fixture', 'Sized by peak flow (gpm)', 'For sediment, chlorine, hardness, iron'], tone='teal'),
        dict(title='Point-of-use', items=['Treats one tap, usually the kitchen', 'Sized by daily drinking water', 'For lead, PFAS, nitrate, arsenic'], tone='sky'),
    ])


@diagram('whole-house-filter-sizing-peak-flow', 'Sizing by peak flow')
def _(d):
    d.formula([('Fixture A', 'gpm'), '+', ('Fixture B', 'gpm'), '+', ('Fixture C', 'gpm'), '=', ('Peak flow', 'gpm when they run together')])
    d.steps([
        ('List fixtures that run at the same time', 'For example a shower, the kitchen tap and the washing machine on a busy morning.'),
        ('Add their flow rates', 'Use each fixture\'s rating or our peak-flow calculator.'),
        ('Choose a system whose service flow is at least your peak', 'Compare with the rated service flow, not the maximum flow — too small drops pressure.'),
    ], tone='sky')


@diagram('sewer-line-repair-methods-spot-lining-bursting-trench', 'Sewer line repair methods')
def _(d):
    def mini(n, title, sub, kind):
        def draw(x, y):
            o = f'<rect x="{x}" y="{y}" width="{INNER}" height="170" fill="url(#soil)" rx="10"/>'
            o += f'<path d="M{x} {y} H{x+INNER}" stroke="{C["grass"]}" stroke-width="5"/>'
            o += rect(x + 30, y + 112, INNER - 60, 26, '#D6D3D1', C['ink'], 2, 4)
            if kind == 'spot':
                o += f'<path d="M{x+300} {y} L{x+330} {y+150} H{x+430} L{x+460} {y}" fill="#fff" opacity=".85" stroke="{C["accent"]}" stroke-width="3" stroke-dasharray="7 5"/>'
                o += rect(x + 335, y + 112, 90, 26, C['green'], C['ink'], 2, 4)
            elif kind == 'line':
                o += rect(x + 30, y + 117, INNER - 60, 16, C['purple'], None, 0, 4)
                o += rect(x + 30, y + 20, 50, 92, '#fff', C['accent'], 2, 4)
            elif kind == 'burst':
                o += rect(x + 30, y + 112, 380, 26, C['green'], C['ink'], 2, 4)
                o += f'<path d="M{x+410} {y+100} l40 25 l-40 25 z" fill="{C["accent"]}" stroke="{C["ink"]}" stroke-width="2"/>'
                o += arrow(x + 470, y + 125, x + 560, y + 125, C['accent'])
            else:
                o += f'<rect x="{x+30}" y="{y}" width="{INNER-60}" height="150" fill="#fff" opacity=".85" stroke="{C["accent"]}" stroke-width="3" stroke-dasharray="7 5"/>'
                o += rect(x + 30, y + 112, INNER - 60, 26, C['green'], C['ink'], 2, 4)
            o += badge(x + 26, y + 30, n) + text(x + 54, y + 37, title, 21, 700, C['navy'])
            o += text(x + 54, y + 64, sub, 17, 400, C['muted'])
            return o
        d.figure(170, draw)
    mini(1, 'Spot repair', 'One small dig at a single break', 'spot')
    mini(2, 'Pipe lining (CIPP)', 'New liner cured inside the old pipe', 'line')
    mini(3, 'Pipe bursting', 'A head splits the old pipe as new pipe is pulled in', 'burst')
    mini(4, 'Full trench', 'Dig the whole run and replace the pipe', 'trench')
    d.legend([('Old pipe', '#D6D3D1'), ('New pipe', C['green']), ('Liner', C['purple'])])


@diagram('culligan-dealer-quote-process', 'How buying from a water treatment dealer works')
def _(d):
    d.steps([
        ('Water test', 'An in-home test, or better, a certified lab test you can keep.'),
        ('Model and capacity recommendation', 'Based on hardness, iron, flow and household size.'),
        ('Written quote', 'Buy, finance or rent — with the model, capacity, install items and warranty in writing.'),
        ('Installation', 'Bypass valve, drain line with an air gap, permits where required.'),
        ('Service and salt', 'Ask what regular service, salt delivery and repairs cost after year one.'),
    ])


@diagram('whole-house-reverse-osmosis-system-diagram', 'What a whole-house RO system includes')
def _(d):
    d.chain([
        ('Well or city water', ''), ('Sediment + carbon pre-filters', 'Protect the membranes'),
        ('Softener or antiscalant', 'Prevents scale on the membranes'), ('RO skid (membranes)', 'Removes dissolved solids'),
        ('Atmospheric storage tank', 'Holds treated water'), ('Booster pump + pressure tank', 'Restores house pressure'),
        ('Remineralizer and/or UV', 'Adjusts pH; disinfects stored water'), ('House plumbing', ''),
    ], side=[(3, 'Reject water to drain')])


@diagram('template-assisted-crystallization-tac-how-it-works', 'Softener vs TAC conditioner')
def _(d):
    def draw(x, y):
        o = ''
        half = (INNER - 20) / 2
        for i, (t, s1, s2, tone) in enumerate([
                ('Softener (ion exchange)', 'Ca and Mg ions swapped for sodium', 'Hardness removed from the water', 'teal'),
                ('TAC conditioner', 'Ions become tiny crystals on the media', 'Hardness stays in the water but scales less', 'purple')]):
            bx = x + i * (half + 20)
            fill, ink = TONES[tone]
            o += rect(bx, y, half, 330, fill, ink, 2)
            o += text(bx + 16, y + 34, t, 20, 700, ink)
            o += rect(bx + 40, y + 60, half - 80, 120, '#fff', C['ink'], 2, 10)
            for k in range(7):
                cx, cy = bx + 70 + (k % 4) * 52, y + 95 + (k // 4) * 50
                if i == 0:
                    o += circle(cx, cy, 13, '#FDE68A', C['ink'], 1.5) + text(cx, cy + 5, 'Na', 12, 700, C['ink'], 'middle')
                else:
                    o += f'<path d="M{cx} {cy-13} l12 7 v13 l-12 7 l-12 -7 v-13 z" fill="#DDD6FE" stroke="{C["ink"]}" stroke-width="1.5"/>'
            b, h = tblock(bx + 16, y + 196, s1, half - 32, 17, 600, C['navy'])
            b2, h2 = tblock(bx + 16, y + 206 + h, s2, half - 32, 17, 400, C['muted'])
            o += b + b2
        return o
    d.figure(330, draw)
    d.note('TAC does not make water "soft" by a hardness test; look for independent scale-reduction test results (such as DVGW testing) for the exact model.', 'amber')


@diagram('salt-free-vs-softener-decision-chart', 'Salt-free conditioner or softener?')
def _(d):
    d.decision([
        ('Do you want soft water — easy soap lather and no spots?', 'Choose an ion-exchange softener', 'teal'),
        ('Is iron or manganese above treatment limits?', 'Pretreat for iron first, then choose', 'amber'),
        ('Is softener discharge restricted, or do you not want salt?', 'A TAC conditioner with independent scale-reduction evidence', 'purple'),
    ], final=('Either can work — compare cost, maintenance and the evidence for each model', 'gray'))


@diagram('reverse-osmosis-membrane-how-it-works', 'How reverse osmosis works')
def _(d):
    def draw(x, y):
        o = rect(x, y + 20, INNER, 290, C['light'], C['line'], 2)
        mx = x + INNER / 2
        o += f'<rect x="{mx-10}" y="{y+30}" width="20" height="270" fill="url(#hatch)" stroke="{C["teal"]}" stroke-width="3"/>'
        o += text(mx, y + 18, 'Membrane', 18, 700, C['teal'], 'middle')
        import random
        rnd = random.Random(4)
        for _ in range(16):
            cx, cy = x + 40 + rnd.random() * (INNER / 2 - 90), y + 60 + rnd.random() * 220
            o += circle(cx, cy, 9, C['accent'])
        for _ in range(14):
            cx, cy = x + 30 + rnd.random() * (INNER / 2 - 80), y + 60 + rnd.random() * 220
            o += circle(cx, cy, 5, C['sky'])
        for _ in range(12):
            cx, cy = mx + 40 + rnd.random() * (INNER / 2 - 80), y + 60 + rnd.random() * 220
            o += circle(cx, cy, 5, C['sky'])
        o += arrow(x + 20, y + 170, mx - 30, y + 170, C['navy'], 4)
        o += text(x + 20, y + 335, 'Feed water under pressure', 18, 700, C['navy'])
        o += text(mx + 30, y + 335, 'Permeate: treated water', 18, 700, '#0369A1')
        o += arrow(x + 300, y + 312, x + 300, y + 352, C['accent'], 3)
        o += text(x + 20, y + 375, 'Concentrate (salts, contaminants) to drain', 17, 700, '#B45309')
        return o
    d.figure(385, draw)
    d.legend([('Water molecules', C['sky']), ('Dissolved salts and contaminants', C['accent'])])


@diagram('septic-tank-scum-sludge-measurement-rule', 'When to pump: the scum and sludge rule')
def _(d):
    def draw(x, y):
        o, lv = septic(x + 70, y + 60, 460, 260, scum=0.16, sludge=0.30, outlet_drop=0.16)
        ox = x + 70 + 460 - 27
        tee_bottom = lv['outlet_y'] - 8 + (260 - 20) * 0.45
        o += f'<line x1="{x+70+460+90}" y1="{tee_bottom:.1f}" x2="{ox}" y2="{tee_bottom:.1f}" stroke="{C["red"]}" stroke-width="2" stroke-dasharray="6 4"/>'
        sx = x + 70 + 460 + 60
        o += arrow(sx, lv['scum_bottom'], sx, tee_bottom - 2, C['red'], 2.5) + arrow(sx, tee_bottom, sx, lv['scum_bottom'] + 2, C['red'], 2.5)
        o += arrow(sx + 30, tee_bottom, sx + 30, lv['sludge_top'] - 2, C['red'], 2.5) + arrow(sx + 30, lv['sludge_top'], sx + 30, tee_bottom + 2, C['red'], 2.5)
        o += text(x + 90, lv['liquid'] + 30, 'Scum', 18, 700, C['navy'])
        o += text(x + 160, lv['liquid'] + 110, 'Liquid', 18, 700, C['navy'])
        o += text(x + 160, lv['sludge_top'] + 40, 'Sludge', 18, 700, '#fff')
        o += text(x + 70 + 460 + 100, tee_bottom + 5, 'Outlet', 16, 700, C['red'])
        return o
    d.figure(340, draw)
    d.cards([
        dict(title='Pump if the scum bottom is within 6 inches of the outlet bottom', tone='red'),
        dict(title='Pump if the sludge top is within 12 inches of the outlet bottom', tone='red'),
    ])
    d.note('Rule from EPA. Your service provider measures both layers — ask for the numbers in writing.', 'sky', 'i')


@diagram('french-drain-cross-section-gravel-pipe-fabric', 'French drain cross-section')
def _(d):
    def draw(x, y):
        o = f'<rect x="{x}" y="{y}" width="{INNER}" height="380" fill="url(#soil)"/>'
        o += f'<path d="M{x} {y} H{x+INNER}" stroke="{C["grass"]}" stroke-width="8"/>'
        tx, tw_ = x + 140, 300
        o += f'<rect x="{tx}" y="{y+8}" width="{tw_}" height="40" fill="#8B6F47"/>'
        o += f'<rect x="{tx}" y="{y+48}" width="{tw_}" height="320" fill="url(#gravel)" stroke="{C["purple"]}" stroke-width="5" stroke-dasharray="10 6"/>'
        o += circle(tx + tw_ / 2, y + 300, 34, '#F8FAFC', C['ink'], 3)
        import math
        for a in (30, 60, 90, 120, 150):
            o += circle(tx + tw_ / 2 + 24 * math.cos(math.radians(a)), y + 300 + 24 * math.sin(math.radians(a)), 3.5, C['ink'])
        o += callouts([(tx + tw_ - 10, y + 20, 'Sod or topsoil cap'), (tx + tw_ - 4, y + 120, 'Filter fabric wraps the gravel'),
                       (tx + tw_ - 40, y + 200, 'Washed gravel'), (tx + tw_ / 2 + 30, y + 300, 'Perforated pipe, holes facing down')],
                      x + 500, INNER - 500, 18, y + 30, 30)
        return o
    d.figure(385, draw)
    d.steps([('Pipe slopes toward the outlet', 'Water collects in the gravel, enters the pipe and flows downhill.'),
             ('Outlet to daylight, a dry well or approved discharge', 'Never into a septic system or a neighbor\'s property.')], tone='sky', numbered=False)


@diagram('septic-tank-cleaning-checklist-diagram', 'What a complete septic service covers')
def _(d):
    def draw(x, y):
        o, lv = septic(x + 90, y + 70, 520, 250)
        pts = [(x + 90 + 520 * 0.18 + 30, y + 30, ''), (x + 200, lv['liquid'] + 20, ''), (x + 300, lv['sludge_top'] + 30, ''),
               (x + 120, lv['inlet_y'] + 30, ''), (x + 90 + 520 - 35, lv['outlet_y'] + 40, ''), (x + 90 + 520 + 50, lv['outlet_y'], '')]
        for i, (px, py, _) in enumerate(pts):
            o += badge(px, py, i + 1, C['accent'])
        return o
    d.figure(340, draw)
    d.steps([('Open lids or risers', ''), ('Measure scum and sludge before pumping', ''), ('Pump every compartment, breaking up the scum mat', ''),
             ('Inspect inlet and outlet baffles or tees', ''), ('Clean or replace the effluent filter', ''),
             ('Look for backflow, cracks, roots or groundwater leaking in', '')], arrows=False)
    d.note('Ask for a written receipt: gallons removed, measurements and any problems found.', 'sky', 'i')


@diagram('water-filter-type-chooser-by-contaminant', 'Match the filter to the problem')
def _(d):
    d.table(['Concern', 'Technology that works', 'Certification'], [
        ['Chlorine taste and odor', 'Activated carbon', 'NSF/ANSI 42'],
        ['Lead', 'Carbon block or RO certified for lead', 'NSF/ANSI 53 or 58'],
        ['PFAS (PFOA/PFOS)', 'Certified carbon block or RO', 'NSF/ANSI 53 or 58 with a PFOA/PFOS claim'],
        ['Nitrate, arsenic, fluoride', 'Reverse osmosis', 'NSF/ANSI 58'],
        ['Bacteria and viruses (wells)', 'UV disinfection', 'NSF/ANSI 55 Class A'],
        ['Hardness and scale', 'Ion-exchange softener', 'NSF/ANSI 44'],
        ['Sediment', 'Sediment filter', 'NSF/ANSI 42 (particulate class)'],
        ['Iron, manganese, sulfur', 'Oxidizing iron filter', 'Manufacturer and WQA data'],
    ], [1.1, 1.2, 1.1])


@diagram('septic-system-components-labeled-diagram', 'Septic system parts')
def _(d):
    def draw(x, y):
        o = f'<rect x="{x}" y="{y+120}" width="{INNER}" height="200" fill="url(#soil)"/>'
        o += f'<path d="M{x} {y+120} H{x+INNER}" stroke="{C["grass"]}" stroke-width="6"/>'
        o += house(x, y, 130, 120)
        o += pipe_h(x + 110, y + 160, 80, 16)
        t, lv = septic(x + 190, y + 150, 230, 130, compartments=1, filt=True, tee=False)
        o += t
        o += pipe_h(x + 450, y + 170, 60, 16)
        o += rect(x + 505, y + 150, 50, 50, '#D6D3D1', C['ink'], 2, 4)
        for k in range(3):
            o += f'<rect x="{x+570}" y="{y+150+k*45}" width="160" height="22" fill="url(#gravel)"/>' + pipe_h(x + 570, y + 161 + k * 45, 160, 10)
            o += f'<path d="M{x+555} {y+175} L{x+570} {y+161+k*45}" stroke="{C["ink"]}" stroke-width="3"/>'
        for n, (px, py) in enumerate([(x + 305, y + 296), (x + 168, y + 140), (x + 455, y + 140), (x + 373, y + 230),
                                      (x + 255, y + 95), (x + 530, y + 130), (x + 650, y + 285)]):
            o += badge(px, py, n + 1, C['accent'])
        return o
    d.figure(320, draw)
    d.steps([('Septic tank', 'Settles solids; scum floats, sludge sinks'), ('Inlet baffle or tee', 'Slows incoming wastewater and directs it down'),
             ('Outlet baffle or tee', 'Keeps scum and solids in the tank'), ('Effluent filter', 'Screens fine solids before the field'),
             ('Risers and lids', 'Bring access to ground level'), ('Distribution box', 'Splits effluent evenly to the trenches'),
             ('Drain field', 'Soil treats and absorbs the effluent')], arrows=False)
    d.note('Pump systems add a pump chamber, floats and a high-water alarm.', 'sky', 'i')


@diagram('snaking-vs-hydro-jetting-sewer-line', 'Snaking vs hydro jetting')
def _(d):
    def pipe_fig(title, sub, jet):
        def draw(x, y):
            o = text(x, y + 22, title, 21, 700, C['navy']) + text(x, y + 48, sub, 17, 400, C['muted'])
            py = y + 70
            o += rect(x, py, INNER, 110, '#E2E8F0', C['ink'], 3, 14)
            if not jet:
                o += f'<rect x="{x+4}" y="{py+4}" width="{INNER-8}" height="16" fill="{C["soild"]}"/><rect x="{x+4}" y="{py+90}" width="{INNER-8}" height="16" fill="{C["soild"]}"/>'
                o += f'<rect x="{x+420}" y="{py+20}" width="160" height="70" fill="{C["sludge"]}"/>'
                o += f'<rect x="{x+380}" y="{py+42}" width="220" height="26" fill="#F8FAFC"/>'
                o += f'<line x1="{x}" y1="{py+55}" x2="{x+560}" y2="{py+55}" stroke="{C["ink"]}" stroke-width="5"/>'
                o += f'<path d="M{x+560} {py+42} l30 13 l-30 13 z" fill="{C["accent"]}"/>'
            else:
                o += f'<line x1="{x+INNER}" y1="{py+55}" x2="{x+330}" y2="{py+55}" stroke="{C["ink"]}" stroke-width="4"/>'
                o += f'<path d="M{x+330} {py+42} h-40 l-14 13 l14 13 h40 z" fill="{C["accent"]}" stroke="{C["ink"]}" stroke-width="2"/>'
                for dy in (-30, -15, 15, 30):
                    o += arrow(x + 330, py + 55 + dy / 3, x + 420, py + 55 + dy * 1.4, C['sky'], 2.5)
                o += f'<rect x="{x+4}" y="{py+4}" width="260" height="14" fill="{C["soild"]}"/><rect x="{x+4}" y="{py+92}" width="260" height="14" fill="{C["soild"]}"/>'
            return o
        d.figure(190, draw)
    pipe_fig('Snaking (cable auger)', 'Cutter head punches a hole through the clog; grease and residue stay on the walls', False)
    pipe_fig('Hydro jetting', 'Rear-facing water jets scour the full pipe wall and flush debris downstream', True)
    d.note('A camera inspection first shows whether the pipe is sound enough for jetting.', 'sky', 'i')


@diagram('choosing-water-treatment-company-steps', 'How to choose a water treatment company')
def _(d):
    d.steps([
        ('Test first', 'A certified lab test you keep, not only an in-home demo.'),
        ('Get two written quotes', 'From different companies, for the same problem.'),
        ('Compare the same specs', 'Model, capacity, flow rate, warranty and service costs side by side.'),
        ('Verify certification', 'Look the exact model up on the NSF or WQA listing.'),
        ('Read the contract', 'Check the price, financing terms and your cancellation rights before signing.'),
    ])


@diagram('septic-backup-cause-finder', 'What is causing the backup?')
def _(d):
    d.decision([
        ('Is a high-water alarm sounding?', 'Pump or float problem in the pump chamber — call a septic pro', 'red'),
        ('Is the tank level above the outlet?', 'Clogged effluent filter or outlet, or a full tank — needs pumping or service', 'amber'),
        ('Is the drain field soggy or smelly?', 'Drain field is failing or saturated — call for an evaluation', 'amber'),
    ], final=('Tank level normal? The clog is likely in the house sewer line — call a drain service', 'sky'))
    d.note('Do not open the tank yourself: septic gases and confined spaces can kill.', 'red', '!')


@diagram('water-softener-troubleshooting-flowchart', 'Softener troubleshooting: first checks')
def _(d):
    d.table(['Symptom', 'Check first', 'Then'], [
        ['Hard water returns', 'Salt level, bypass valve, salt bridge', 'Retest hardness; reset the setting'],
        ['Salt not dropping', 'Break the salt bridge', 'Clean the injector per the manual'],
        ['Brine tank full of water', 'Drain line kinks; run a manual regeneration', 'Call if the level stays high'],
        ['Salty taste', 'Salt dose setting', 'Run a regeneration; call if it continues'],
        ['Low pressure', 'Pre-filter', 'Resin cleaning or an iron filter'],
        ['Runs nonstop or leaks', 'Put it in bypass', 'Call for service'],
    ], [1, 1.2, 1.1])
    d.note('Not fixed after the first check? Call a water treatment technician.', 'sky', 'i')


@diagram('sewer-line-repair-or-replace-decision', 'Reading the camera results')
def _(d):
    d.decision([
        ('One defect in an otherwise sound pipe?', 'Spot repair', 'green'),
        ('Continuous cracks or joint leaks, pipe still round?', 'Pipe lining (CIPP)', 'sky'),
        ('Collapsed or badly broken pipe on a straight run?', 'Pipe bursting', 'purple'),
    ], final=('Belly, wrong slope or several failures — trench replacement', 'amber'))


@diagram('well-pump-symptom-cause-chart', 'Well pump symptom finder')
def _(d):
    d.cards([
        dict(title='No water at all', items=['Tripped breaker (you can check)', 'Pressure switch, control box or pump (pro)'], tone='red'),
        dict(title='Low pressure', items=['Clogged sediment filter (you)', 'Switch setting or failing pump (pro)'], tone='amber'),
        dict(title='Pump cycles on and off fast', items=['Waterlogged tank or wrong pre-charge', 'Failed pressure switch (pro)'], tone='amber'),
        dict(title='Pump runs constantly', items=['Leak or broken drop pipe', 'Worn pump or low well level (pro)'], tone='red'),
        dict(title='Air or sputtering', items=['Low water level', 'Drop-pipe leak or failed check valve (pro)'], tone='sky'),
        dict(title='Dirty or sandy water', items=['Pump set too low or screen failing', 'Pump wear — pro plus a water test'], tone='sky'),
    ])
    d.note('Pressure switches and control boxes carry line voltage — leave them to a licensed pump contractor.', 'red', '!')


@diagram('low-yield-well-cistern-booster-pump-system', 'How a cistern system works')
def _(d):
    d.chain([('Low-yield well', 'Well pump runs on a slow, steady fill'), ('Fill line', ''),
             ('Cistern (storage tank)', 'High and low floats control filling'), ('Booster pump', 'Low-water cutoff protects it'),
             ('Pressure tank', ''), ('House', '')], side=[(0, 'Pump-saver or low-water cutoff')])


@diagram('refrigerator-model-number-and-filter-locations', 'Where the filter and model label usually are')
def _(d):
    def draw(x, y):
        fx, fw, fh = x + 40, 300, 480
        o = rect(fx, y, fw, fh, '#F8FAFC', C['ink'], 3, 14)
        o += f'<line x1="{fx+fw/2}" y1="{y}" x2="{fx+fw/2}" y2="{y+300}" stroke="{C["ink"]}" stroke-width="3"/>'
        o += f'<line x1="{fx}" y1="{y+300}" x2="{fx+fw}" y2="{y+300}" stroke="{C["ink"]}" stroke-width="3"/>'
        o += rect(fx + 20, y + fh - 40, fw - 40, 22, '#CBD5E1', C['ink'], 2, 4)
        spots = [(fx + fw - 40, y + 40, 'A'), (fx + 30, y + 250, 'B'), (fx + fw / 2, y + fh - 29, 'C'), (fx + fw / 2 + 50, y + 150, 'D'), (fx + 40, y + 60, 'E')]
        for px, py, lab in spots:
            o += circle(px, py, 18, C['accent'] if lab != 'E' else C['teal']) + text(px, py + 7, lab, 18, 700, '#fff', 'middle')
        items = [('A', 'Inside, upper right corner'), ('B', 'Inside, back-left corner'), ('C', 'Base grille at the bottom front'),
                 ('D', 'In the door or the dispenser'), ('E', 'Model label: inside wall, ceiling or behind a crisper drawer')]
        ty = y + 30
        for lab, s in items:
            col = C['teal'] if lab == 'E' else C['accent']
            o += circle(x + 410, ty, 16, col) + text(x + 410, ty + 6, lab, 16, 700, '#fff', 'middle')
            b, h = tblock(x + 438, ty - 22, s, INNER - 440, 18, 600, C['navy'])
            o += b
            ty += max(h, 30) + 34
        return o
    d.figure(490, draw)


@diagram('well-pressure-gauge-cut-in-cut-out-cycle', 'A normal pump cycle')
def _(d):
    def draw(x, y):
        gx, gy, gw, gh = x + 60, y + 20, 470, 260
        o = rect(gx, gy, gw, gh, '#fff', C['line'], 2, 0)
        lo, hi = 30, 70
        def py(p):
            return gy + gh - (p - lo) / (hi - lo) * gh
        pts = []
        t = 0
        for cyc in range(2):
            pts += [(gx + t, py(40)), (gx + t + 60, py(60)), (gx + t + 230, py(40))]
            t += 230
        path = 'M' + ' L'.join(f'{a:.0f} {b:.0f}' for a, b in pts)
        o += f'<path d="{path}" fill="none" stroke="{C["sky"]}" stroke-width="4"/>'
        for p, lab, col in ((60, 'Cut-out (pump stops)', C['red']), (40, 'Cut-in (pump starts)', C['green'])):
            o += f'<line x1="{gx}" y1="{py(p)}" x2="{gx+gw}" y2="{py(p)}" stroke="{col}" stroke-dasharray="7 5" stroke-width="2"/>'
            o += text(gx - 10, py(p) + 6, str(p), 17, 700, col, 'end')
        o += text(gx + 70, py(60) - 12, 'Cut-out', 17, 700, C['red']) + text(gx + 300, py(40) + 26, 'Cut-in', 17, 700, C['green'])
        o += text(gx + gw / 2, gy + gh + 30, 'Time', 17, 700, C['muted'], 'middle')
        o += text(gx - 40, gy - 8, 'psi', 17, 700, C['muted'])
        o += gauge(x + INNER - 110, y + 140, 100, [0, 20, 40, 60, 80, 100], 50, 0, 100, [(40, C['green'], ''), (60, C['red'], '')])
        return o
    d.figure(320, draw)
    d.legend([('Rising: pump running', C['sky']), ('Falling: tank supplies water (drawdown)', C['line'])])
    d.note('Shown for a 40/60 pressure switch. The needle should climb steadily to cut-out and fall slowly to cut-in; rapid jumps mean a tank or switch problem.', 'sky', 'i')


@diagram('well-pump-types-submersible-jet-constant-pressure', 'Well pump types at a glance')
def _(d):
    def draw(x, y):
        cw = (INNER - 30) / 4
        o = ''
        names = [('Submersible', 'Pump down in the well'), ('Shallow jet', 'Pump above ground; lifts water'), ('Deep jet', 'Pump above ground; jet down in the well'), ('Constant pressure', 'Submersible with a variable-speed drive')]
        for i, (n, s) in enumerate(names):
            bx = x + i * (cw + 10)
            o += f'<rect x="{bx}" y="{y+70}" width="{cw}" height="330" fill="url(#soil)"/>'
            o += f'<rect x="{bx}" y="{y+220}" width="{cw}" height="180" fill="url(#aquifer)"/>'
            o += f'<path d="M{bx} {y+70} H{bx+cw}" stroke="{C["grass"]}" stroke-width="5"/>'
            o += f'<line x1="{bx}" y1="{y+220}" x2="{bx+cw}" y2="{y+220}" stroke="#0369A1" stroke-width="2" stroke-dasharray="6 4"/>'
            o += rect(bx + cw / 2 - 12, y + 50, 24, 360, '#E2E8F0', C['ink'], 2, 3)
            if i in (0, 3):
                o += rect(bx + cw / 2 - 10, y + 340, 20, 55, C['accent'], C['ink'], 2, 4)
                if i == 3:
                    o += rect(bx + cw / 2 - 30, y + 10, 60, 34, C['purple'], C['ink'], 2, 6) + text(bx + cw / 2, y + 33, 'VFD', 14, 700, '#fff', 'middle')
            else:
                o += rect(bx + cw / 2 - 34, y + 20, 68, 40, C['accent'], C['ink'], 2, 6)
                if i == 2:
                    o += rect(bx + cw / 2 - 8, y + 330, 16, 30, C['teal'], C['ink'], 2, 3)
            b, h = tblock(bx + cw / 2, y + 412, n, cw - 6, 17, 700, C['navy'], 'middle')
            b2, _ = tblock(bx + cw / 2, y + 416 + h, s, cw - 6, 14, 400, C['muted'], 'middle')
            o += b + b2
        return o
    d.figure(500, draw)
    d.legend([('Pump', C['accent']), ('Water table', C['water'])])


@diagram('how-to-read-water-filter-performance-data-sheet', 'How to read a filter performance data sheet')
def _(d):
    def draw(x, y):
        sx, sw = x, 380
        o = rect(sx, y, sw, 430, '#fff', C['ink'], 2, 6)
        o += rect(sx + 20, y + 20, 200, 18, C['navy'], None, 0, 3) + rect(sx + 20, y + 46, 140, 12, C['line'], None, 0, 3)
        o += rect(sx + 20, y + 80, 300, 14, C['line'], None, 0, 3) + rect(sx + 20, y + 100, 240, 14, C['line'], None, 0, 3)
        o += rect(sx + 20, y + 140, sw - 40, 140, C['light'], C['line'], 2, 4)
        for r in range(5):
            o += f'<line x1="{sx+20}" y1="{y+168+r*24}" x2="{sx+sw-20}" y2="{y+168+r*24}" stroke="{C["line"]}" stroke-width="2"/>'
        o += rect(sx + 20, y + 300, 160, 40, C['skyl'], '#0369A1', 2, 4) + rect(sx + 200, y + 300, 160, 40, C['skyl'], '#0369A1', 2, 4)
        o += rect(sx + 20, y + 360, sw - 40, 46, C['accl'], C['accent'], 2, 4)
        pts = [(sx + 220, y + 29), (sx + 320, y + 92), (sx + sw - 20, y + 210), (sx + 180, y + 320), (sx + sw - 20, y + 383)]
        labels = ['Model number — match it exactly to the box and listing', 'Standards: NSF/ANSI 42, 53, 58, 401 or P473',
                  'Reduction table: each contaminant, influent and effluent levels', 'Rated capacity and flow rate — change at gallons or months, whichever first',
                  'Operating limits: pressure and temperature range']
        ty = y + 20
        for i, ((px, py), lab) in enumerate(zip(pts, labels)):
            o += badge(px, py, i + 1, C['accent'], 15)
            b, h = tblock(x + 440, ty, lab, INNER - 440, 17, 600, C['navy'])
            o += badge(x + 420, ty + 12, i + 1, C['accent'], 13) + b
            ty += h + 26
        return o
    d.figure(440, draw)


@diagram('septic-maintenance-calendar-monthly-yearly', 'Septic maintenance calendar')
def _(d):
    d.steps([
        ('Every month', 'Walk the drain field for soggy spots or odors; check the alarm light on pump systems.'),
        ('Every year', 'Clean the effluent filter if your provider recommends it; alternative systems need yearly inspection.'),
        ('Every 1–3 years', 'Professional inspection (EPA).'),
        ('Every 3–5 years', 'Pumping, typically (EPA) — based on measured sludge and scum.'),
        ('Always', 'Keep records of every service, measurement and repair.'),
    ], arrows=False, numbered=False)


@diagram('emergency-water-purification-methods-chart', 'Emergency water treatment: what each method handles')
def _(d):
    d.table(['Method', 'Bacteria', 'Viruses', 'Giardia', 'Crypto', 'Chemicals'], [
        ['Boiling (1 min; 3 min above 6,500 ft)', 'yes', 'yes', 'yes', 'yes', 'no'],
        ['Unscented bleach (30 min wait)', 'yes', 'yes', 'some', 'no', 'no'],
        ['Filter, absolute 1 micron or smaller', 'some', 'no', 'yes', 'yes', 'no'],
        ['Chlorine dioxide tablets', 'yes', 'yes', 'yes', 'some', 'no'],
    ], [2.2, 1, 1, 1, 1, 1.1], size=17)
    d.legend([('Highly effective', C['green']), ('Partly or slowly', C['accent']), ('Not effective', C['red'])])
    d.note('Based on CDC guidance for backcountry and emergency use. None of these removes chemical contaminants; filtering plus disinfecting covers the most.', 'sky', 'i')


@diagram('which-drain-clog-is-it-branch-vs-main-line', 'One slow drain or a main line clog?')
def _(d):
    d.cards([
        dict(title='One fixture is slow', items=['Clog is in that branch line', 'Try a plunger or a hand auger on that drain'], tone='green'),
        dict(title='Several drains back up, lowest first', items=['Clog is in the main sewer line', 'Water rises in a floor drain, tub or lower toilet', 'Call a pro for a cleanout and camera'], tone='red'),
    ])
    def draw(x, y):
        o = house(x + 120, y, 460, 300)
        o += pipe_v(x + 230, y + 150, 150, 16) + pipe_v(x + 470, y + 150, 150, 16)
        o += pipe_h(x + 150, y + 300, 500, 22)
        o += circle(x + 230, y + 200, 16, C['accent']) + text(x + 230, y + 206, '1', 15, 700, '#fff', 'middle')
        o += circle(x + 620, y + 300, 18, C['red']) + text(x + 620, y + 306, '2', 15, 700, '#fff', 'middle')
        o += text(x + 120, y + 345, '1: clog in one branch   ·   2: clog in the main line', 17, 600, C['muted'])
        return o
    d.figure(355, draw)


@diagram('deionization-cation-anion-resin-exchange', 'How deionization works')
def _(d):
    d.chain([('Feed water', 'Dissolved ions such as Na⁺, Ca²⁺, Cl⁻, SO₄²⁻'),
             ('Cation resin bed', 'Captures positive ions, releases H⁺'),
             ('Anion resin bed', 'Captures negative ions, releases OH⁻'),
             ('H⁺ + OH⁻ → H₂O', 'Released ions combine into water'),
             ('Deionized water', 'Very low conductivity')])
    d.note('Two-bed systems use separate tanks; mixed-bed tanks blend both resins for higher purity.', 'sky', 'i')


@diagram('refrigerator-filter-certification-check-steps', 'Check a refrigerator filter before you buy')
def _(d):
    d.steps([
        ('Find the model number on the box', 'Use the filter\'s own model, not only the fridge it fits.'),
        ('Open the certifier\'s listing', 'NSF, WQA or IAPMO — search their online database.'),
        ('Match the exact model', 'Same number, same certifier, not a "comparable" one.'),
        ('Check which contaminants are listed', 'Chlorine taste, lead, PFAS or others — only listed claims count.'),
    ])


@diagram('cesspool-vs-septic-tank-vs-seepage-pit', 'Cesspool, septic tank and seepage pit')
def _(d):
    def mini(title, sub, kind):
        def draw(x, y):
            o = text(x, y + 22, title, 21, 700, C['navy'])
            b, h = tblock(x, y + 30, sub, INNER, 17, 400, C['muted'])
            o += b
            gy = y + 40 + h
            o += f'<rect x="{x}" y="{gy}" width="{INNER}" height="200" fill="url(#soil)" rx="8"/>'
            o += f'<path d="M{x} {gy} H{x+INNER}" stroke="{C["grass"]}" stroke-width="5"/>'
            o += f'<rect x="{x}" y="{gy+170}" width="{INNER}" height="30" fill="url(#aquifer)"/>'
            if kind == 'cess':
                o += f'<rect x="{x+250}" y="{gy+30}" width="180" height="130" fill="{C["effl"]}" stroke="{C["ink"]}" stroke-width="3" stroke-dasharray="10 6"/>'
                o += f'<rect x="{x+252}" y="{gy+120}" width="176" height="38" fill="url(#sludge)"/>'
                o += arrow(x + 340, gy + 160, x + 340, gy + 195, C['red'], 3)
            elif kind == 'tank':
                o += f'<rect x="{x+120}" y="{gy+30}" width="200" height="110" fill="{C["effl"]}" stroke="{C["ink"]}" stroke-width="4"/>'
                o += f'<rect x="{x+123}" y="{gy+105}" width="194" height="32" fill="url(#sludge)"/>'
                o += pipe_h(x + 320, gy + 50, 140, 12)
                o += f'<rect x="{x+460}" y="{gy+40}" width="220" height="24" fill="url(#gravel)"/>'
                for k in range(4):
                    o += arrow(x + 490 + k * 50, gy + 66, x + 490 + k * 50, gy + 120, C['green'], 2.5)
            else:
                o += f'<rect x="{x+120}" y="{gy+30}" width="160" height="90" fill="{C["effl"]}" stroke="{C["ink"]}" stroke-width="4"/>'
                o += f'<rect x="{x+123}" y="{gy+90}" width="154" height="28" fill="url(#sludge)"/>'
                o += pipe_h(x + 280, gy + 50, 120, 12)
                o += f'<rect x="{x+400}" y="{gy+30}" width="160" height="120" fill="url(#gravel)" stroke="{C["ink"]}" stroke-width="3" stroke-dasharray="10 6"/>'
                o += arrow(x + 480, gy + 150, x + 480, gy + 185, C['accent'], 3)
            return o
        d.figure(250, draw)
    mini('Cesspool', 'One pit with open walls: solids and liquid go straight into the soil', 'cess')
    mini('Septic tank + drain field', 'Solids settle in a sealed tank; effluent spreads through a shallow field', 'tank')
    mini('Seepage pit', 'Tank first; effluent then goes to a deep pit with open walls', 'pit')
    d.legend([('Sludge', C['sludge']), ('Effluent', C['effl']), ('Groundwater', C['water'])])


@diagram('utility-vs-transfer-vs-trash-pump-comparison', 'Which pump for which job')
def _(d):
    d.cards([
        dict(title='Utility pump (portable electric)', text='Clear water with small debris', items=['Draining a water heater', 'Flooded window wells, pool covers'], tone='sky'),
        dict(title='Transfer pump', text='Clear water between containers', items=['Moving water from a barrel or tank', 'Draining a hot tub'], tone='teal'),
        dict(title='Trash pump (usually gas)', text='Water with leaves, sand and small stones', items=['Construction sites, flooded areas', 'Ponds'], tone='amber'),
        dict(title='Sump pump', text='Groundwater in a sump pit', items=['Permanent basement protection'], tone='green'),
    ])


@diagram('watershed-diagram-ridges-streams-reservoir-tap', 'How a watershed reaches your tap')
def _(d):
    def draw(x, y):
        o = f'<path d="M{x} {y+200} L{x+120} {y+40} L{x+260} {y+150} L{x+420} {y+20} L{x+560} {y+140} L{x+INNER} {y+60} V{y+420} H{x} Z" fill="#D9F99D" stroke="{C["grass"]}" stroke-width="3"/>'
        o += f'<path d="M{x} {y+200} L{x+120} {y+40} L{x+260} {y+150} L{x+420} {y+20} L{x+560} {y+140} L{x+INNER} {y+60}" fill="none" stroke="{C["teal"]}" stroke-width="4" stroke-dasharray="12 8"/>'
        o += text(x + 400, y + 12, 'Ridge line = watershed boundary', 17, 700, C['teal'], 'middle')
        o += f'<path d="M{x+120} {y+60} C{x+170} {y+180} {x+260} {y+230} {x+330} {y+300} M{x+420} {y+40} C{x+400} {y+150} {x+370} {y+240} {x+330} {y+300} M{x+640} {y+90} C{x+560} {y+200} {x+430} {y+280} {x+330} {y+300}" fill="none" stroke="{C["sky"]}" stroke-width="5"/>'
        o += f'<ellipse cx="{x+330}" cy="{y+320}" rx="110" ry="38" fill="{C["water"]}" stroke="#0369A1" stroke-width="3"/>'
        o += text(x + 330, y + 326, 'Reservoir', 17, 700, '#0369A1', 'middle')
        o += rect(x + 40, y + 300, 80, 50, '#FDE68A', C['ink'], 2, 6) + text(x + 80, y + 330, 'Farm', 15, 700, C['ink'], 'middle')
        o += rect(x + 560, y + 220, 90, 50, '#E2E8F0', C['ink'], 2, 6) + text(x + 605, y + 250, 'Town', 15, 700, C['ink'], 'middle')
        for k in range(4):
            o += f'<path d="M{x+30+k*28} {y+240} l12 -26 l12 26 z" fill="#15803D"/>'
        o += text(x + 85, y + 262, 'Forest', 15, 700, '#15803D', 'middle')
        o += rect(x + 470, y + 360, 120, 46, '#fff', C['ink'], 2, 6) + text(x + 530, y + 389, 'Treatment', 15, 700, C['ink'], 'middle')
        o += arrow(x + 440, y + 330, x + 470, y + 375, C['sky'])
        o += house(x + 640, y + 345, 70, 60) + arrow(x + 590, y + 383, x + 636, y + 383, C['sky'])
        o += text(x + 675, y + 338, 'Your tap', 15, 700, C['navy'], 'middle')
        return o
    d.figure(430, draw)
    d.note('Rain that falls anywhere inside the ridge line drains to the same stream and reservoir — so land use upstream affects your water.', 'sky', 'i')


@diagram('well-pressure-tank-drawdown-sizing', 'Sizing a pressure tank by drawdown')
def _(d):
    def draw(x, y):
        o = ''
        labels = [('Empty, at pre-charge', 0.0, '2 psi below cut-in'), ('At cut-out', 0.55, 'Pump just stopped'), ('At cut-in', 0.15, 'Pump about to start')]
        cw = INNER / 3
        for i, (lab, wf, sub) in enumerate(labels):
            tx = x + i * cw + cw / 2 - 60
            o += tank_v(tx, y, 120, 280, [(wf, C['water'])], '#F1F5F9')
            b, h = tblock(tx + 60, y + 290, lab, cw - 10, 17, 700, C['navy'], 'middle')
            b2, _ = tblock(tx + 60, y + 294 + h, sub, cw - 10, 15, 400, C['muted'], 'middle')
            o += b + b2
        o += f'<path d="M{x+cw*1.5+70} {y+280-238*0.55} V{y+280-238*0.15}" stroke="{C["red"]}" stroke-width="4"/>'
        o += text(x + cw * 1.5 + 80, y + 200, 'Drawdown', 16, 700, C['red'])
        return o
    d.figure(370, draw)
    d.formula([('Pump GPM', 'from the pump\'s rating'), '×', ('Minimum run time', 'minutes, from the pump maker'), '=', ('Drawdown needed', 'gallons per cycle')])


@diagram('under-sink-filter-installation-cold-line-faucet', 'Under-sink filter: two ways to connect')
def _(d):
    def opt(title, dedicated):
        def draw(x, y):
            o = text(x, y + 22, title, 20, 700, C['navy'])
            cy = y + 110
            o += f'<rect x="{x}" y="{cy-14}" width="{INNER}" height="14" fill="#CBD5E1"/>'
            o += rect(x, cy, INNER, 260, '#F8FAFC', C['ink'], 3, 6)
            fx = x + 200
            o += f'<path d="M{fx} {cy-14} v-34 h56 v12" fill="none" stroke="{C["ink"]}" stroke-width="6"/>'
            o += text(fx, cy - 58, 'Main faucet', 15, 600, C['muted'], 'middle')
            o += circle(x + 110, cy + 210, 14, C['sky'], C['ink']) + text(x + 110, cy + 246, 'Cold stop', 15, 600, C['ink'], 'middle')
            o += rect(x + 330, cy + 100, 70, 130, C['skyl'], '#0369A1', 2, 10) + text(x + 365, cy + 170, 'Filter', 16, 700, '#0369A1', 'middle')
            o += polyarrow([(x + 110, cy + 196), (x + 110, cy + 165), (x + 330, cy + 165)], C['sky'])
            if dedicated:
                o += f'<path d="M{x+540} {cy-14} v-44 h36 v10" fill="none" stroke="{C["teal"]}" stroke-width="6"/>'
                o += text(x + 560, cy - 66, 'Filtered-water faucet', 16, 700, C['teal'])
                o += polyarrow([(x + 365, cy + 100), (x + 365, cy + 50), (x + 540, cy + 50), (x + 540, cy + 6)], C['teal'])
            else:
                o += polyarrow([(x + 365, cy + 100), (x + 365, cy + 50), (x + fx - x, cy + 50), (fx, cy + 6)], C['teal'])
                o += text(x + 400, cy + 40, 'Filtered water to the cold side', 15, 700, C['teal'])
            return o
        d.figure(370, draw)
    opt('Option A — dedicated faucet', True)
    opt('Option B — inline on the main faucet\'s cold line', False)
    d.note('Filter only the cold line. Most units connect with a tee at the cold angle stop.', 'sky', 'i')


@diagram('water-test-kit-vs-certified-lab-decision', 'Test kit or certified lab?')
def _(d):
    d.decision([
        ('Testing for a health contaminant (bacteria, lead, nitrate, arsenic, PFAS)?', 'Use a state-certified lab', 'teal'),
        ('Needed for a home sale, lender or legal record?', 'Use a state-certified lab', 'teal'),
        ('Checking hardness, chlorine or whether a filter still works?', 'A home test kit is fine', 'green'),
    ], final=('Not sure? Start with a lab test for the basics', 'gray'))


@diagram('tank-vs-tankless-reverse-osmosis-comparison', 'Tank vs tankless RO')
def _(d):
    def draw(x, y):
        half = (INNER - 20) / 2
        o = ''
        for i, (t, items) in enumerate([('Tank system', ['Filter stages in a row', 'Storage tank holds treated water', 'No power needed', 'Takes more cabinet space']),
                                         ('Tankless system', ['One compact unit', 'Makes water on demand', 'Needs an outlet for its pump', 'Fits small cabinets'])]):
            bx = x + i * (half + 20)
            o += rect(bx, y, half, 220, '#F8FAFC', C['ink'], 3, 6)
            if i == 0:
                for k in range(4):
                    o += rect(bx + 20 + k * 42, y + 60, 32, 110, C['skyl'], '#0369A1', 2, 8)
                o += tank_v(bx + half - 110, y + 50, 90, 150, [(0.6, C['water'])])
            else:
                o += rect(bx + 70, y + 50, half - 140, 150, C['skyl'], '#0369A1', 2, 14)
                o += circle(bx + half / 2, y + 90, 12, C['green'])
                o += rect(bx + half - 50, y + 20, 26, 34, '#fff', C['ink'], 2, 4)
            o += text(bx + half / 2, y + 252, t, 20, 700, C['navy'], 'middle')
            ty = y + 272
            for it in items:
                b, h = tblock(bx + 26, ty, it, half - 30, 16, 400, C['ink'])
                o += circle(bx + 12, ty + 11, 4, C['teal']) + b
                ty += h + 6
        return o
    d.figure(400, draw)


@diagram('water-distiller-how-it-works', 'How a countertop distiller works')
def _(d):
    d.chain([('Boiling chamber', 'Water is heated to a boil'), ('Steam rises', 'Minerals and most contaminants stay behind as scale'),
             ('Cooling coil and fan', 'Steam condenses back into water'), ('Carbon post-filter', 'Catches volatile compounds that boil with water'),
             ('Collection jug', 'Distilled water')], side=[(1, 'Scale residue to clean out'), (2, 'Some units vent volatile gases')])


@diagram('water-hardness-scale-mg-l-grains-per-gallon', 'Water hardness scale')
def _(d):
    d.scale([('Soft', '0–60 mg/L', '#DCFCE7'), ('Moderately hard', '61–120 mg/L', '#FEF9C3'),
             ('Hard', '121–180 mg/L', '#FED7AA'), ('Very hard', 'over 180 mg/L', '#FECACA')],
            'Bands as calcium carbonate, from USGS.')
    d.formula([('mg/L', 'as calcium carbonate'), '÷', ('17.1', ''), '=', ('gpg', 'grains per gallon')])
