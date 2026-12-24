"""Batch 20 diagrams: calculator pages, Dec 24, 2026. They are placed by source/new-pages/tools_more_*.py."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'source', 'new-pages'))
from reg import SLOTS, REG
from lib import C, rect, circle, text, arrow
from specs_b07 import bars
from specs_b14 import path, tube, WAT, GRY, INK
from specs_b16 import LOW, MID, TOP, HOT, OKG, YEL, ORA, BAD
from specs_b17 import cap, head, panel, legend, nums, RED, BLU
from tools_more_a import ID_CU, loss100, vel, draw as dd
from tools_more_c import area, tcf
import glob, importlib

IMG = {}
for f in glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'source', 'new-pages', 'tools_more_*.py')):
    m = importlib.import_module(os.path.basename(f)[:-3])
    for d in m.MORE.values():
        for g in d['guide']:
            if g.get('img'): IMG[g['img']['src'][10:-4]] = g['img']['alt']


def dg(name, title):
    def deco(fn):
        SLOTS[name] = {'name': name, 'alt': IMG[name]}
        REG[name] = (title, None, fn)
        return fn
    return deco


def bar(name, title, rows, note, lw=230):
    top = max(r[1] for r in rows)
    @dg(name, title)
    def _(d): bars(d, [r if len(r) == 4 else (*r, [LOW, MID, TOP, HOT, '#C4B5FD', '#CBD5E1'][i]) for i, r in enumerate(rows)], top, note, lw)


def dec(name, title, qs, end):
    @dg(name, title)
    def _(d): d.decision(qs, end)


def steps(name, title, items, tone='teal'):
    @dg(name, title)
    def _(d): d.steps(items, tone=tone)


def scale(name, title, rows, note):
    @dg(name, title)
    def _(d): d.scale(rows, note)


OA = 'Our arithmetic with the formula on this page.'
bar('pipe-speed-10-gpm', 'Water speed at 10 GPM', [(f'Copper {k}', vel(10, v), f'{vel(10, v):.1f} ft/s') for k, v in ID_CU.items()], OA + ' Under 8 feet per second is a common goal.')
bar('friction-loss-10-gpm-100-ft', 'Pressure lost in 100 feet at 10 GPM', [(f'Copper {k}', loss100(10, 140, v), f'{loss100(10, 140, v):.1f} psi') for k, v in ID_CU.items()], OA)
bar('storage-by-well-recovery', 'Storage needed', [(f'{r} GPM recovery', max(0, 300 - r * 120) + 100, f'{max(0, 300 - r * 120) + 100:.0f} gallons') for r in (.25, .5, 1, 2, 3)], 'Our arithmetic: 300 gallons in a two-hour peak, 100 gallons of reserve.')
bar('drawdown-share-by-switch', 'Usable share of the tank', [(f'{a}/{b} psi', dd(100, a - 2, a, b), f'{dd(100, a - 2, a, b):.0f} percent') for a, b in ((30, 50), (40, 60), (50, 70))], 'Our arithmetic with air 2 psi below cut-in.')
bar('pump-starts-per-day', 'Pump starts per day at 300 gallons', [(f'{g} gallons of drawdown', 300 / g, f'{300 / g:.0f} starts') for g in (3, 6, 11, 22)], OA, 250)
bar('booster-pressure-steps', 'Pressure on the way to the shower', [('At the meter', 35, '35 psi'), ('After the pump', 70.8, '71 psi'), ('Second-floor shower', 60, '60 psi')], 'Our arithmetic: shower 25 feet above the meter, before friction.')
bar('well-cost-by-depth', 'Complete well, by published price per foot', [('100 ft, low', 2500, '$2,500', LOW), ('100 ft, high', 6100, '$6,100', LOW), ('200 ft, low', 5000, '$5,000', MID), ('200 ft, high', 12200, '$12,200', MID), ('300 ft, low', 7500, '$7,500', TOP), ('300 ft, high', 18300, '$18,300', TOP)], 'HomeGuide, $25 to $61 per foot, checked Dec 17, 2026. Totals are our arithmetic.')
bar('septic-size-by-bedrooms', 'Calculated volume for two days', [(f'{b} bedrooms', 300 * b, f'{300 * b:,} gallons') for b in (3, 4, 5, 6)], 'Our arithmetic. Many codes ask for at least 1,000 gallons, whatever the result.')
bar('drain-field-area-by-rate', 'Field area for 450 gallons a day', [(f'Rate {r}: {s}', 450 / r, f'{450 / r:,.0f} sq ft') for r, s in ((1.0, 'medium sand'), (.8, 'fine sand'), (.6, 'sandy loam'), (.4, 'loam'), (.2, 'clay loam'))], OA + ' Use the rate of your own code.', 260)
bar('water-use-by-activity', 'Gallons per use', [('Toilet flush', 1.6, '1.6', LOW), ('Dishwasher load', 4, '4', LOW), ('8-minute shower', 16, '16', MID), ('Washer load', 20, '20', MID), ('Bath', 35, '35', TOP), ('Hose, 30 minutes', 150, '150', HOT)], 'Default rates of this page. Bath: middle of 30 to 40 gallons.')
bar('uv-dose-vs-flow', 'Dose at four flow rates', [(f'{q} GPM', 400 / q, f'{400 / q:.0f} mJ/cm²') for q in (5, 10, 15, 20)], 'Our arithmetic for a unit rated 40 mJ/cm² at 10 GPM. Your data sheet decides.')
bar('iron-filter-backwash-by-tank', 'Backwash flow at 10 GPM per square foot', [(f'{d}-inch tank', area(d) * 10, f'{area(d) * 10:.1f} GPM') for d in (8, 10, 12, 14, 16)], OA + ' Heavy media need more.')
bar('salt-per-month-by-hardness', 'Salt per month, four people', [(f'{h} grains', 6 * 30.4 / (20000 / (300 * h)), f'{6 * 30.4 / (20000 / (300 * h)):.0f} pounds') for h in (10, 15, 25)], 'Our arithmetic: 1 cubic foot of resin, 6 pounds of salt per charge.')
bar('softener-real-capacity', 'What “32,000 grains” really gives', [('6 pounds of salt', 20000, '20,000 grains'), ('10 pounds', 25000, '25,000 grains'), ('15 pounds', 30000, '30,000 grains')], 'Typical published values for one cubic foot of resin.')
bar('ro-water-temperature-factor', '50 GPD membrane in cold water', [(f'{f}°F', 50 * tcf(f), f'{50 * tcf(f):.0f} gallons a day') for f in (77, 70, 60, 50, 40)], 'Our arithmetic with a standard membrane correction formula.')
bar('filter-days-by-household', 'Days until 300 gallons are used', [(f'{p} {"person" if p == 1 else "people"}', 300 / p, f'{300 / p:.0f} days') for p in (1, 2, 4, 6)], 'Our arithmetic at one gallon per person a day. The months on the label still count.')
bar('filter-cost-start-vs-years', '$200 filter, $100 of cartridges a year', [('Purchase', 200, '$200'), ('Cartridges, 5 years', 500, '$500'), ('Total, 5 years', 700, '$700')], 'Our arithmetic. Put in your own prices.')
bar('bottled-vs-filter-break-even', 'Money spent, two people', [('Bottled, 4 months', 243, '$243', LOW), ('Filter, 4 months', 227, '$227', MID), ('Bottled, 1 year', 730, '$730', TOP), ('Filter, 1 year', 280, '$280', HOT)], 'Our arithmetic: $1 a gallon; filter $200 plus $80 a year.')

scale('ro-rejection-scale', 'What your rejection means', [('Very good', '95% and more', OKG), ('Good', '90 to 95%', '#BBF7D0'), ('Watch it. Test again in a month', '80 to 90%', YEL), ('Plan a new membrane', '75 to 80%', ORA), ('Worn out, or a seal leaks', 'under 75%', BAD)], 'Change the prefilters before you judge the membrane.')
scale('hardness-classes-gpg', 'Hardness classes', [('Soft: 0 to 60 mg/L', '0 to 3.5 gpg', OKG), ('Moderately hard: 61 to 120 mg/L', '3.5 to 7 gpg', '#BBF7D0'), ('Hard: 121 to 180 mg/L', '7 to 10.5 gpg', YEL), ('Very hard: over 180 mg/L', 'over 10.5 gpg', BAD)], 'U.S. Geological Survey classes, as calcium carbonate.')

dec('septic-pumping-decision', 'Pump now or wait?', [('Sewage in the house or yard?', 'Stop using water. Call today.', 'red'), ('Sludge within 12 inches of the outlet?', 'Pump now.', 'amber'), ('Scum within 6 inches of the outlet?', 'Pump now.', 'amber'), ('More than a quarter full of solids?', 'Pump now.', 'amber')], ('Below all limits: measure again in one to three years.', 'green'))
dec('water-problem-first-questions', 'Where is the fault?', [('Whole street has it?', 'Call the utility.', 'amber'), ('Only one tap?', 'Aerator, cartridge, stop valve.', 'green'), ('Only hot water?', 'Water heater.', 'amber'), ('Gone when a filter or softener is on bypass?', 'That unit is the cause.', 'green')], ('Everywhere, hot and cold: main filter, pressure, well or main line.', 'amber'))
steps('septic-year-at-a-glance', 'One year with a septic system', [('Early spring', 'Walk over the field when the snow has melted.'), ('Early summer', 'Test pump and alarm. Fix running toilets.'), ('Fall', 'Clean the effluent filter. Mark the lids.'), ('Every third year', 'Inspection with sludge and scum measured.'), ('File', 'Date, inches, gallons, receipts.')])
steps('home-water-year', 'Twelve jobs in four seasons', [('Winter', 'Cold pipes, salt, filters due.'), ('Spring', 'Sump pump, well test, outdoor faucets.'), ('Summer', 'Septic walk, washer hoses, aerators.'), ('Fall', 'Heater flush, drain outdoor lines, UV lamp.'), ('Year end', 'Meter overnight, file receipts.')])
steps('home-water-risk-order', 'Test in this order', [('Lead', 'House or service line from before 1986.'), ('Bacteria', 'Private well, spring or cistern. Every year.'), ('Nitrate', 'Well near fields, animals or septic. Every year.'), ('Arsenic, uranium, radon', 'What the rock in your area is known for.'), ('PFAS, solvents, fuel', 'Airport, factory, old gas station.'), ('Iron, hardness, pH', 'Comfort, stains and pipes.')])
steps('compare-filters-order', 'Compare in this order', [('What did the test find?', 'One or two substances.'), ('Certified for it?', 'Exact model, in the listing.'), ('Enough flow?', 'At or above your need.'), ('Cost over five years?', 'With all cartridges.'), ('Easy to keep?', 'Standard size, room to change.')])
steps('lab-report-five-steps', 'Read it in this order', [('Units', 'mg/L or µg/L? As N or as NO₃?'), ('Bacteria', 'Any positive result: act today.'), ('Health limits', 'Nitrate, arsenic, lead, uranium.'), ('Stains and scale', 'Iron, manganese, hardness.'), ('pH and alkalinity', 'Will the water eat the pipes?'), ('Next step', 'Retest, repair, treat.')])
steps('treatment-train-order', 'The full train', [('Sediment', 'Sand, rust.'), ('pH correction', 'Under 6.5.'), ('Iron, manganese, sulfur', 'Oxidize and filter.'), ('Softener', 'Hardness.'), ('Carbon', 'Taste, chlorine, chemicals.'), ('5-micron filter', 'Clear water for the lamp.'), ('UV', 'Germs.'), ('Reverse osmosis', 'At the kitchen sink.')], 'sky')


@dg('well-pump-head-stack', 'Four parts of total head')
def _(d):
    def draw(x, y):
        o = ''; Y = y + 10
        for lab, v, c, t in (('Pressure at the tank', 138.6, HOT, '60 psi × 2.31 = 139 ft'), ('Friction', 30, YEL, 'about 15 ft'), ('Rise to the tank', 30, '#BBF7D0', 'about 10 ft'), ('Pumping water level', 110, WAT, 'about 100 ft')):
            h = v * 1.05
            o += rect(x + 20, Y, 190, h, c, INK, 2, 4) + (text(x + 230, Y + h / 2 + 1, lab, 20, 700, C['navy'], 'start') + text(x + 230, Y + h / 2 + 25, t, 17, 500, C['ink'], 'start') if h > 60 else text(x + 230, Y + h / 2 + 7, lab + ', ' + t, 19, 700, C['navy'], 'start'))
            Y += h + 4
        o += arrow(x + 590, y + 160, x + 590, y + 14, BLU, 4) + arrow(x + 590, y + 200, x + 590, Y - 6, BLU, 4) + text(x + 590, y + 178, 'Total', 20, 700, BLU, 'middle') + text(x + 640, y + 178, '264 ft', 20, 700, BLU, 'start')
        return o
    d.figure(354, draw)


@dg('well-test-water-level', 'Two water levels')
def _(d):
    def draw(x, y):
        o = rect(x, y + 40, 460, 330, '#EADFC8', None, 0, 0) + rect(x, y + 34, 460, 10, '#86B36B', None, 0, 0)
        o += rect(x + 190, y + 10, 84, 350, '#FFFFFF', INK, 3, 4) + path(f'M{x+40} {y+140}Q{x+150} {y+150} {x+190} {y+262}M{x+424} {y+140}Q{x+314} {y+150} {x+274} {y+262}', 'none', BLU, 3, ' stroke-dasharray="8 6"')
        o += rect(x + 193, y + 262, 78, 95, WAT, None, 0, 0) + rect(x + 214, y + 306, 36, 44, GRY, INK, 2, 6) + tube(f'M{x+232} {y+304}V{y+4}', 8, GRY)
        o += path(f'M{x+20} {y+140}H{x+190}M{x+274} {y+140}H{x+440}', 'none', BLU, 3) + arrow(x + 300, y + 200, x + 300, y + 146, RED, 3) + arrow(x + 300, y + 200, x + 300, y + 258, RED, 3) + path(f'M{x+274} {y+262}H{x+330}', 'none', RED, 2)
        o += nums([(x + 80, y + 122), (x + 356, y + 262), (x + 326, y + 200), (x + 168, y + 328)])
        return o + legend(x + 490, y + 50, ['Static level: pump at rest', 'Pumping level: steady while the pump runs', 'Drawdown: the distance between them', 'Pump, some feet below the lowest level'], 244, 24)
    d.figure(372, draw)


@dg('hardness-rock-to-tap', 'Rain is soft, rock decides')
def _(d):
    def draw(x, y):
        o = ''
        for i, (rock, col, res, c2) in enumerate((('Limestone', '#E7E0CF', 'Hard water', '#FCA5A5'), ('Granite', '#CBD5E1', 'Soft water', '#86EFAC'))):
            X = x + i * 378
            o += panel(X, y, 358, 330) + rect(X + 14, y + 110, 330, 140, col, '#8A8371', 1.5, 4) + rect(X + 14, y + 100, 330, 12, '#86B36B', None, 0, 0)
            for k in range(5): o += path(f'M{X+50+k*52} {y+34}l-10 34', 'none', '#38BDF8', 4)
            o += path(f'M{X+60} {y+116}q20 50 60 70t90 40', 'none', BLU, 4, ' stroke-dasharray="8 6"') + tube(f'M{X+290} {y+70}V{y+236}', 16, WAT) + rect(X + 276, y + 58, 28, 14, GRY, INK, 2, 3)
            if i == 0:
                for a, b in ((100, 150), (150, 190), (220, 140), (180, 226)): o += circle(X + a, y + b, 9, '#FFFFFF', '#8A8371', 1.5)
            o += text(X + 64, y + 238, rock, 19, 700, INK, 'middle' if False else 'start') + rect(X + 70, y + 268, 218, 44, c2, INK, 1.8, 10) + text(X + 179, y + 297, res, 20, 700, INK, 'middle')
        return o
    d.figure(330, draw)


@dg('anode-rod-wear-stages', 'Four stages of an anode rod')
def _(d):
    def draw(x, y):
        o = ''
        for i, (t, s, c) in enumerate((('New', 'Smooth', '#15803D'), ('Working', 'Rough, pits', '#15803D'), ('Change it', 'Thin, wire shows', '#B45309'), ('Too late', 'Only wire', RED))):
            X = x + 92 + i * 184
            o += rect(X - 22, y + 10, 44, 24, '#94A3B8', INK, 2, 3) + rect(X - 14, y + 34, 28, 14, '#94A3B8', INK, 1.8, 0) + path(f'M{X} {y+48}V{y+330}', 'none', '#475569', 4)
            if i == 0: o += rect(X - 14, y + 48, 28, 270, '#E2E8F0', INK, 2, 6)
            if i == 1: o += path(f'M{X-14} {y+48}H{X+14}L{X+10} {y+90}L{X+13} {y+130}L{X+8} {y+176}L{X+12} {y+226}L{X+8} {y+270}L{X+10} {y+316}H{X-10}L{X-12} {y+270}L{X-8} {y+220}L{X-13} {y+170}L{X-9} {y+120}Z', '#E2E8F0')
            if i == 2: o += path(f'M{X-12} {y+48}H{X+12}L{X+6} {y+90}L{X+8} {y+130}L{X+3} {y+150}H{X-3}L{X-7} {y+110}Z', '#E2E8F0') + path(f'M{X-4} {y+240}H{X+5}L{X+7} {y+290}L{X+4} {y+320}H{X-5}L{X-7} {y+280}Z', '#E2E8F0')
            o += text(X, y + 362, t, 21, 700, c, 'middle') + text(X, y + 388, s, 17, 500, C['ink'], 'middle')
        return o
    d.figure(396, draw)


steps('well-test-calendar', 'Three lists', [('Every year', 'Coliform, E. coli, nitrate, pH, TDS.'), ('Every 3 to 5 years', 'Arsenic, uranium, iron, manganese, hardness.'), ('After a flood or repair', 'Coliform and E. coli.'), ('On suspicion', 'Lead, VOC, pesticides, PFAS, radon.')])
