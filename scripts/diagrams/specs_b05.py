"""Batch 5 diagrams."""
import math
from reg import diagram
from lib import C, PAD, INNER, W, TONES, rect, circle, text, tblock, arrow, polyarrow, badge, mark, leader, tw
from art import ground, tank_v, septic, house, pipe_h, pipe_v, callouts, water, drops, gauge, toilet, faucet
from specs_b02 import two_panel
from specs_b03 import sep_system
from specs_b04 import ro_fig


def three(d, h, items):
    def draw(x, y):
        cw = (INNER - 20) / 3
        o = ''
        for i, (t, fn) in enumerate(items):
            bx = x + i * (cw + 10)
            o += rect(bx, y, cw, h, '#F8FAFC', C['line'], 2) + text(bx + cw / 2, y + 28, t, 17, 700, C['navy'], 'middle') + fn(bx, y + 40, cw)
        return o
    d.figure(h, draw)


@diagram('septic-tank-sludge-scum-levels-when-to-pump', 'Is the tank due for pumping?')
def _(d):
    def tank(full):
        def draw(x, y, w):
            t, lv = septic(x + 60, y + 60, w - 120, 160, scum=0.22 if full else 0.1, sludge=0.42 if full else 0.18)
            lab = 'Overdue: solids near the outlet can reach the drain field' if full else 'OK: clear liquid zone between the layers'
            b, _ = tblock(x + 14, y + 250, lab, w - 28, 15, 600, C['red'] if full else '#15803D')
            return t + b
        return draw
    two_panel(d, 320, [('Not yet', tank(False)), ('Pump now', tank(True))])
    d.note('Pump when the scum bottom is within 6 inches, or the sludge top within 12 inches, of the outlet (EPA). Household size, tank size and water use set the interval.', 'sky', 'i')


@diagram('home-water-booster-pump-installation', 'Booster pump installation layout')
def _(d):
    d.chain([('Incoming supply', 'After the meter and main shutoff'), ('Isolation valve', ''), ('Booster pump', 'With its own controls; check-valve protected'),
             ('Small pressure tank', 'Reduces short cycling'), ('Isolation valve', ''), ('House plumbing', '')], side=[(2, 'Bypass loop with a valve lets water flow if the pump is off')])
    d.note('Check local rules first: some utilities restrict boosters on city mains or require a backflow preventer.', 'amber', '!')


@diagram('free-vs-total-chlorine-explained', 'Free, combined and total chlorine')
def _(d):
    def draw(x, y):
        o = rect(x, y + 20, 380, 60, '#A7F3D0', C['ink'], 2, 0) + text(x + 190, y + 58, 'Free chlorine', 18, 700, C['ink'], 'middle')
        o += rect(x + 380, y + 20, 260, 60, '#FDE68A', C['ink'], 2, 0) + text(x + 510, y + 58, 'Combined (chloramines)', 17, 700, C['ink'], 'middle')
        o += f'<path d="M{x} {y+100} v12 H{x+640} v-12" stroke="{C["teal"]}" stroke-width="3" fill="none"/>' + text(x + 320, y + 136, 'Total chlorine', 18, 700, C['teal'], 'middle')
        return o
    d.figure(145, draw)
    d.cards([dict(title='Utility uses chlorine', text='Most of the total is free chlorine.', tone='green'), dict(title='Utility uses chloramine', text='Most of the total is combined; free stays low.', tone='amber')])
    d.note('A DPD kit reads free chlorine first, then total after a second reagent. Your CCR says which disinfectant your utility uses.', 'sky', 'i')


@diagram('water-softener-maintenance-calendar', 'Water softener maintenance calendar')
def _(d):
    d.steps([('Monthly', 'Check the salt level and look for a salt bridge.'), ('Every few months', 'Look at the drain line and air gap; check the bypass and fittings for leaks.'),
             ('Yearly', 'Test softened water hardness; clean the brine tank if sludge builds up; check the clock and settings.'),
             ('As needed', 'Resin cleaner on iron water; service when hard water returns.')], arrows=False, numbered=False)
    d.note('Call for service when water stays hard after a manual regeneration, the brine tank overfills, water runs to the drain constantly, or the valve shows an error.', 'amber', '!')


@diagram('aerobic-treatment-unit-chambers', 'Inside an aerobic treatment unit')
def _(d):
    def draw(x, y):
        o = f'<rect x="{x}" y="{y+40}" width="{INNER}" height="260" fill="url(#soil)" rx="8"/><path d="M{x} {y+40} H{x+INNER}" stroke="{C["grass"]}" stroke-width="5"/>'
        for i, (lab, f) in enumerate((('Pretreatment (settling)', C['effl']), ('Aeration', '#BFDBFE'), ('Clarifier', '#DBEAFE'))):
            bx = x + 40 + i * 200
            o += rect(bx, y + 80, 190, 170, f, C['ink'], 3, 4) + text(bx + 95, y + 275, lab, 15, 700, C['navy'], 'middle')
            if i == 1:
                for k in range(15):
                    o += circle(bx + 25 + (k % 5) * 35, y + 120 + (k // 5) * 40, 6, '#fff', '#3B82F6', 1.5)
                o += pipe_v(bx + 95, y + 10, 220, 8)
        o += rect(x + 210, y - 5, 110, 40, C['accent'], C['ink'], 2, 6) + text(x + 265, y + 21, 'Air compressor', 13, 700, C['ink'], 'middle')
        o += rect(x + 600, y - 5, 120, 50, '#334155', C['ink'], 2, 6) + circle(x + 625, y + 20, 9, C['red']) + text(x + 670, y + 25, 'Alarm', 14, 700, '#fff', 'middle')
        return o
    d.figure(300, draw)
    d.note('If the alarm sounds: limit water use, check the breaker for the compressor, and call your service provider. Never open the tank yourself.', 'red', '!')


@diagram('how-to-read-a-well-log', 'How to read a well log')
def _(d):
    def draw(x, y):
        o, h = ground(x + 440, y, 150, [('', 70, 'url(#soil)'), ('', 60, 'url(#clay)'), ('', 90, 'url(#sand)'), ('', 140, 'url(#aquifer)')], grass=True)
        o += rect(x + 507, y - 10, 16, 380, '#E2E8F0', C['ink'], 2, 3) + rect(x + 507, y + 280, 16, 80, 'url(#hatch)', C['ink'], 2, 3)
        o += f'<line x1="{x+440}" y1="{y+150}" x2="{x+590}" y2="{y+150}" stroke="#0369A1" stroke-width="3" stroke-dasharray="8 5"/>'
        rows = [('Well ID / owner / location', 20), ('Date drilled, driller license', 60), ('Depth drilled and casing depth', 110), ('Material log (soil and rock layers)', 160),
                ('Static water level', 200), ('Screen or open-hole interval', 250), ('Yield (gallons per minute) from the test', 300)]
        for lab, ty in rows:
            o += rect(x, y + ty - 18, 400, 34, '#F8FAFC', C['line'], 2, 6) + text(x + 12, y + ty + 5, lab, 15, 600, C['navy'])
        o += leader(x + 400, y + 110, x + 507, y + 110) + leader(x + 400, y + 160, x + 440, y + 100) + leader(x + 400, y + 200, x + 440, y + 150) + leader(x + 400, y + 250, x + 507, y + 300)
        return o
    d.figure(380, draw)
    d.note('Search tips: try the original owner and year; older wells may be filed by township, range and section; check the well cap for an ID tag.', 'sky', 'i')


@diagram('well-drop-pipe-wiring-torque-arrestor', 'Drop pipe, wiring and torque arrestor')
def _(d):
    def draw(x, y):
        o, h = ground(x, y + 30, INNER, [('', 120, 'url(#soil)'), ('', 280, 'url(#aquifer)')])
        wx = x + 200
        o += rect(wx - 30, y, 60, 430, '#E2E8F0', C['ink'], 2, 3)
        o += pipe_v(wx, y + 10, 380, 14)
        o += f'<path d="M{wx+10} {y+10} V{y+400}" stroke="{C["accent"]}" stroke-width="3"/>'
        for k in range(5):
            o += rect(wx - 10, y + 60 + k * 70, 26, 8, '#111827', None, 0, 2)
        o += rect(wx - 22, y + 300, 44, 14, C['green'], C['ink'], 2, 4) + rect(wx - 12, y + 390, 24, 40, C['accent'], C['ink'], 2, 3)
        o += rect(wx - 22, y + 70, 44, 14, '#94A3B8', C['ink'], 2, 4)
        o += callouts([(wx + 10, y + 130, 'Drop pipe (poly, PVC or steel)'), (wx + 14, y + 200, 'Pump wire taped to the pipe at intervals'), (wx + 22, y + 307, 'Torque arrestor centers the pump'),
                       (wx, y + 77, 'Check valve(s) in the drop pipe'), (wx + 12, y + 410, 'Submersible pump and motor')], x + 330, INNER - 330, 15, y + 60, 40)
        return o
    d.figure(440, draw)
    d.note('Symptoms here: pump runs but little water, air spitting, or pressure that drops when idle. Pulling a pump is a job for a licensed pump contractor.', 'amber', '!')


@diagram('macerating-toilet-vs-sewage-ejector-basin', 'Macerating toilet vs sewage ejector')
def _(d):
    def setup(mac):
        def draw(x, y, w):
            o = f'<rect x="{x+10}" y="{y+220}" width="{w-20}" height="14" fill="#D6D3D1"/>'
            o += toilet(x + 28 if not mac else x + 70, y + 220, 0.82)
            if mac:
                o += rect(x + 22, y + 168, 50, 52, '#F1F5F9', C['ink'], 2, 8) + circle(x + 47, y + 194, 12, C['accent'], C['ink']) + pipe_v(x + 36, y + 20, 150, 10)
                lab = 'Unit behind the toilet grinds waste and pumps it through a small pipe'
            else:
                o += rect(x + 130, y + 234, 110, 80, '#F1F5F9', C['ink'], 3, 4) + rect(x + 160, y + 270, 50, 40, C['accent'], C['ink'], 2, 6)
                o += pipe_v(x + 185, y + 20, 214, 14) + pipe_v(x + 225, y + 60, 174, 10)
                lab = 'Sealed floor basin with an ejector pump, check valve and vent'
            b, _ = tblock(x + 12, y + 320, lab, w - 24, 14, 600, C['navy'])
            return o + b
        return draw
    two_panel(d, 380, [('Macerating toilet', setup(True)), ('Sewage ejector basin', setup(False))])
    d.note('Ask your plumber about permits, venting, the vertical lift needed and what each system can handle.', 'sky', 'i')


@diagram('yellow-water-tannins-vs-iron-glass-test', 'Yellow water: tannins or iron?')
def _(d):
    def glass(tint, settle, t):
        def draw(x, y, w):
            cx = x + w / 2
            o = f'<path d="M{cx-60} {y+10} h120 l-14 200 h-92 z" fill="{tint}" stroke="{C["ink"]}" stroke-width="3"/>'
            if settle:
                o += f'<path d="M{cx-48} {y+180} h96 l-2 28 h-92 z" fill="#C2410C"/>'
            o += text(cx, y + 236, t, 15, 700, C['navy'], 'middle')
            return o
        return draw
    def draw(x, y):
        cw = (INNER - 30) / 4
        o = ''
        for i, (tint, settle, t) in enumerate((('#FEF3C7', False, 'Tannins: start'), ('#FEF3C7', False, 'Tannins: 24 hours'), ('#FED7AA', False, 'Iron: start'), ('#FFFBEB', True, 'Iron: 24 hours'))):
            o += glass(tint, settle, t)(x + i * (cw + 10), y, cw)
        return o
    d.figure(250, draw)
    d.cards([dict(title='Tannins', text='Even tea-colored tint that does not settle. Anion-exchange resin is a common treatment.', tone='amber'),
             dict(title='Iron', text='Clear at first, then orange particles settle. Oxidizing iron filters are common.', tone='red')])


@diagram('sand-point-driven-well-cross-section', 'Sand point (driven) well')
def _(d):
    def draw(x, y):
        o, h = ground(x, y + 40, INNER, [('', 50, 'url(#soil)'), ('', 90, 'url(#sand)'), ('Water-bearing sand', 140, 'url(#aquifer)')])
        o += f'<line x1="{x}" y1="{y+170}" x2="{x+INNER}" y2="{y+170}" stroke="#0369A1" stroke-width="3" stroke-dasharray="8 5"/>' + text(x + 10, y + 162, 'Water table', 15, 700, '#0369A1')
        o += pipe_v(x + 300, y + 20, 270, 10) + f'<path d="M{x+293} {y+290} h14 l-7 24 z" fill="{C["ink"]}"/>' + rect(x + 293, y + 240, 14, 50, 'url(#hatch)', C['ink'], 2, 2)
        o += rect(x + 330, y, 90, 40, C['accent'], C['ink'], 2, 6) + f'<path d="M{x+300} {y+20} H{x+330}" stroke="{C["ink"]}" stroke-width="5"/>'
        o += callouts([(x + 375, y + 20, 'Pump at the surface (suction lift)'), (x + 307, y + 265, 'Screened drive point')], x + 470, INNER - 470, 15, y + 60, 60)
        return o
    d.figure(330, draw)
    d.note('Only works where water is shallow, in sand. Check permits and setbacks; shallow wells are more exposed to surface contamination, so test regularly.', 'amber', '!')


@diagram('refrigerator-filter-flush-after-install', 'After installing a fridge filter')
def _(d):
    d.steps([('Install the new filter', 'Until it locks.'), ('Dispense water into a pitcher', 'For as long or as many gallons as the manual says.'), ('Discard the flush water', 'It clears air and carbon fines.'),
             ('Reset the filter indicator', '')], tone='sky')


@diagram('solid-carbon-block-filter-structure', 'How a solid carbon block filter works')
def _(d):
    def draw(x, y):
        cx, cy = x + 200, y + 170
        o = circle(cx, cy, 140, '#334155') + f'<circle cx="{cx}" cy="{cy}" r="140" fill="url(#carbon)" stroke="#0B1016" stroke-width="3"/>' + circle(cx, cy, 40, '#F8FAFC', C['ink'], 3)
        for k in range(8):
            a = k * math.pi / 4
            o += arrow(cx + 175 * math.cos(a), cy + 175 * math.sin(a), cx + 52 * math.cos(a), cy + 52 * math.sin(a), C['sky'], 3)
        o += text(cx, cy + 6, 'Out', 15, 700, C['navy'], 'middle')
        b, _ = tblock(x + 400, y + 60, 'Water flows from the outside of the block inward to the center core.', INNER - 400, 17, 600, C['navy'])
        b2, _ = tblock(x + 400, y + 150, 'Tightly packed carbon gives fine filtration and long contact time; claims depend on the exact certified model.', INNER - 400, 16, 400, C['muted'])
        return o + b + b2
    d.figure(350, draw)


@diagram('five-stage-ro-system-stages-explained', 'Five-stage RO: what each stage does')
def _(d):
    d.chain([('1  Sediment filter', 'Sand, rust, particles'), ('2  Carbon filter', 'Chlorine, taste and odor'), ('3  Carbon block', 'More chlorine and organics; protects the membrane'),
             ('4  RO membrane', 'Dissolved solids, many metals and salts'), ('5  Carbon post-filter', 'Polishes taste from the tank'), ('RO faucet', '')], side=[(3, 'Reject water to the drain')])
    d.note('Only the contaminants on the model\'s NSF/ANSI 58 listing are certified claims.', 'sky', 'i')


@diagram('pitcher-filter-comparison-method', 'How to compare two pitcher filters')
def _(d):
    d.table(['Check', 'Pitcher A', 'Pitcher B'], [['Certified contaminants (listing)', '', ''], ['Rated gallons per cartridge', '', ''], ['Cartridge price', '', ''], ['Cost per gallon', '', '']], [1.4, 1, 1])
    d.note('Fill it in from each maker\'s certified listing and data sheet; cost per gallon = cartridge price ÷ rated gallons.', 'sky', 'i')


@diagram('tannin-removal-anion-exchange-system', 'How a tannin filter works')
def _(d):
    def draw(x, y):
        o = tank_v(x + 180, y + 20, 140, 330, [(0.75, '#FDE68A')], '#F1F5F9')
        o += rect(x + 170, y, 160, 40, '#334155', C['ink'], 2, 8) + tank_v(x + 400, y + 160, 90, 190, [(0.5, '#F1F5F9')])
        o += rect(x + 20, y + 80, 110, 50, '#FEF3C7', '#B45309', 2, 10) + text(x + 75, y + 112, 'Tea-colored', 14, 700, '#B45309', 'middle')
        o += rect(x + 560, y + 80, 110, 50, '#F0F9FF', '#0369A1', 2, 10) + text(x + 615, y + 112, 'Clear', 15, 700, '#0369A1', 'middle')
        o += arrow(x + 130, y + 105, x + 176, y + 105, C['sky'], 3) + arrow(x + 324, y + 60, x + 556, y + 100, C['sky'], 3)
        o += text(x + 250, y + 380, 'Anion resin holds tannins', 15, 700, C['navy'], 'middle') + text(x + 445, y + 380, 'Brine (salt) tank', 15, 700, C['navy'], 'middle')
        return o
    d.figure(390, draw)
    d.note('Like a softener, it regenerates with salt brine. Iron and hardness usually need their own treatment first.', 'sky', 'i')


@diagram('air-in-well-water-lines-causes', 'Air in the water lines: what it points to')
def _(d):
    d.table(['Clue', 'Points toward'], [['Air after heavy use', 'Water level drawn down near the pump'], ['Air after the pump sits idle', 'Leaking check valve or drop pipe'],
                                        ['Air only from hot taps', 'Water heater gas buildup'], ['Constant fizzing, milky water', 'Dissolved gases — test for methane'], ['Air after a new filter', 'Trapped air in the housing; bleed it']], [1, 1.3])
    d.note('If water fizzes or a test shows methane, gas can build up in enclosed spaces: vent the wellhead and contact your health department or a well contractor.', 'red', '!')


@diagram('softener-capacity-reserve-and-regeneration', 'Capacity, reserve and regeneration')
def _(d):
    def draw(x, y):
        bw = INNER / 10
        o = ''
        cap = 1.0
        use = [.18, .22, .15, .2, .17, .2, .16, .2, .18, .2]
        reserve = 0.25
        for k in range(10):
            hh = cap * 240
            o += rect(x + k * bw + 6, y + 260 - hh, bw - 12, hh, C['sky'], None, 0, 4)
            cap -= use[k]
            if cap < reserve:
                o += circle(x + k * bw + bw / 2, y + 280, 11, C['accent'])
                cap = 1.0
        o += f'<line x1="{x}" y1="{y+260-reserve*240}" x2="{x+INNER}" y2="{y+260-reserve*240}" stroke="{C["red"]}" stroke-width="3" stroke-dasharray="8 6"/>'
        o += text(x + INNER, y + 250 - reserve * 240, 'Reserve', 15, 700, C['red'], 'end') + text(x + INNER / 2, y + 310, 'Days', 15, 700, C['muted'], 'middle')
        return o
    d.figure(320, draw)
    d.legend([('Capacity left', C['sky']), ('Regeneration', C['accent'])])
    d.note('A metered valve regenerates when remaining capacity drops below the reserve. Hard water before regeneration means the hardness or capacity setting is off.', 'sky', 'i')


@diagram('rodi-system-stages-for-aquarium', 'RO/DI for aquariums')
def _(d):
    d.chain([('Tap water', 'TDS meter: input reading'), ('Sediment + carbon pre-filters', 'Remove chlorine and chloramine'), ('RO membrane', 'Removes most dissolved solids'),
             ('DI resin', 'Polishes remaining ions'), ('Product water', 'TDS meter: target near zero')], side=[(2, 'Reject water to the drain')])
    d.note('Replace DI resin when the output TDS starts rising; extra carbon is needed where the utility uses chloramine.', 'sky', 'i')


@diagram('microplastic-particle-size-vs-filter-pore', 'Microplastics: sizes and filter claims')
def _(d):
    d.scale([('Larger microplastic fragments', '1–5 mm', '#FEF3C7'), ('Small particles, many fibers', '1–1,000 µm', '#FED7AA'),
             ('NSF/ANSI 401 microplastics claim', '0.5–<1 µm', '#DBEAFE'), ('Nanoplastics', '<1 µm', '#E9D5FF')], 'There is no EPA drinking-water standard for microplastics.')
    d.table(['Filter type', 'Often listed for microplastics?'], [['Reverse osmosis', 'Common'], ['Carbon block (fine)', 'Some models'], ['Pitchers', 'A few models'], ['Shower filters', 'Not a drinking-water claim']], [1, 1])


@diagram('uv-water-disinfection-system-cutaway', 'Inside a UV disinfection system')
def _(d):
    def draw(x, y):
        o = rect(x + 140, y + 80, 460, 120, '#E2E8F0', C['ink'], 3, 30) + rect(x + 160, y + 128, 420, 24, '#E0F2FE', '#0369A1', 2, 12)
        o += rect(x + 170, y + 134, 400, 12, '#A78BFA', None, 0, 6)
        o += f'<path d="M{x+150} {y+95} C{x+220} {y+190} {x+290} {y+90} {x+360} {y+185} C{x+430} {y+90} {x+500} {y+190} {x+580} {y+100}" stroke="{C["sky"]}" stroke-width="3" fill="none"/>'
        o += pipe_v(x + 170, y + 20, 60, 16) + pipe_v(x + 570, y + 20, 60, 16)
        o += rect(x + 20, y + 230, 110, 70, C['skyl'], '#0369A1', 2, 10) + text(x + 75, y + 270, 'Pre-filter', 15, 700, '#0369A1', 'middle')
        o += rect(x + 620, y + 220, 100, 80, '#334155', C['ink'], 2, 8) + text(x + 670, y + 266, 'Controller', 14, 700, '#fff', 'middle')
        for n, (px, py) in enumerate(((x + 370, y + 112), (x + 230, y + 70), (x + 600, y + 120))):
            o += badge(px, py, n + 1, C['accent'])
        return o
    d.figure(310, draw)
    d.steps([('UV lamp inside a quartz sleeve', ''), ('Water spirals around the sleeve', 'Every drop gets enough UV dose at the rated flow.'), ('UV sensor', 'Required on Class A units; alarms if the dose drops.')], arrows=False)
    d.note('Look for NSF/ANSI 55 Class A for disinfecting well water. Pretreat iron, manganese, hardness and turbidity so the sleeve stays clear.', 'sky', 'i')


@diagram('water-meter-leak-test', 'The water meter leak test')
def _(d):
    def draw(x, y):
        o = circle(x + 150, y + 140, 120, '#F8FAFC', C['ink'], 5)
        o += f'<path d="M{x+150} {y+70} l16 28 h-32 z" fill="{C["red"]}"/>' + text(x + 150, y + 125, 'Leak indicator', 14, 700, C['red'], 'middle')
        o += rect(x + 90, y + 150, 120, 36, '#111827', None, 0, 4) + text(x + 150, y + 175, '0 1 2 3 4', 18, 700, '#fff', 'middle')
        b, _ = tblock(x + 320, y + 30, '1. Turn off every tap and water-using appliance.', INNER - 320, 17, 600, C['navy'])
        b2, _ = tblock(x + 320, y + 100, '2. Watch the leak indicator, or note the reading and check again after a set time without using water.', INNER - 320, 17, 600, C['navy'])
        b3, _ = tblock(x + 320, y + 190, '3. Any movement means water is flowing somewhere.', INNER - 320, 17, 600, C['red'])
        return o + b + b2 + b3
    d.figure(280, draw)
    d.decision([('Does the meter stop when you close the house main valve?', 'The leak is inside the house — check toilets, faucets and the water heater', 'amber')],
               final=('Still moving with the house valve closed: the leak is likely on the service line — call a plumber or the utility', 'red'))


@diagram('how-sewer-charges-are-calculated', 'How sewer charges are usually calculated')
def _(d):
    d.formula([('Base fee', 'fixed per bill'), '+', ('Billed water use', 'often a winter average'), '×', ('Sewer rate', 'per unit of water'), '=', ('Sewer charge', '')])
    d.note('Many utilities base sewer use on winter water use, when little is used outdoors. Check your own utility\'s rate sheet; homes on septic usually pay no sewer charge.', 'sky', 'i')


@diagram('bathroom-sink-pop-up-stopper-pivot-rod', 'Bathroom sink pop-up stopper parts')
def _(d):
    def draw(x, y):
        o = f'<path d="M{x+120} {y+40} h360 q0 80 -80 90 h-200 q-80 -10 -80 -90 z" fill="#F8FAFC" stroke="{C["ink"]}" stroke-width="3"/>'
        o += pipe_v(x + 300, y + 120, 180, 30) + rect(x + 292, y + 80, 16, 110, '#94A3B8', C['ink'], 2, 4)
        o += f'<line x1="{x+300}" y1="{y+190}" x2="{x+470}" y2="{y+220}" stroke="{C["ink"]}" stroke-width="6"/>' + circle(x + 300, y + 190, 8, C['accent'], C['ink'])
        o += f'<line x1="{x+470}" y1="{y+140}" x2="{x+470}" y2="{y+260}" stroke="{C["ink"]}" stroke-width="5"/>'
        o += f'<path d="M{x+285} {y+180} q15 25 30 0" stroke="#78350F" stroke-width="5" fill="none"/>'
        o += callouts([(x + 300, y + 100, 'Pop-up stopper'), (x + 308, y + 182, 'Hair collects here, on the stopper and pivot rod'), (x + 400, y + 205, 'Pivot rod and nut'),
                       (x + 470, y + 240, 'Clevis strap to the lift rod'), (x + 300, y + 300, 'Tailpiece to the P-trap')], x + 520, INNER - 520, 15, y + 40, 26)
        return o
    d.figure(320, draw)
    d.note('Loosen the pivot nut to lift the stopper out and clean it. A clog past the trap or in several fixtures is a deeper problem.', 'sky', 'i')


@diagram('ro-installation-connections-under-sink', 'RO installation: the connection points')
def _(d):
    d.figure(350, lambda x, y: ro_fig(x, y) + ''.join(badge(px, py, n + 1, C['accent']) for n, (px, py) in enumerate(
        ((x + 62, y + 286), (x + 386, y + 160), (x + 640, y + 158), (x + 686, y + 48), (x + 175, y + 316))) ))
    d.steps([('Feed valve on the cold angle stop', ''), ('Drain saddle on the sink drain, above the trap', ''), ('Storage tank connection', 'Set tank air pressure first.'),
             ('Faucet through the sink or counter', 'With an air gap if your code requires it.'), ('Flush and leak-check', 'Discard the first tanks of water as the manual says.')], arrows=False)


@diagram('whole-house-plumbing-supply-and-drain-diagram', 'How home plumbing is laid out')
def _(d):
    def draw(x, y):
        o = house(x + 40, y, 600, 440, door=False)
        o += f'<line x1="{x+40}" y1="{y+290}" x2="{x+640}" y2="{y+290}" stroke="{C["ink"]}" stroke-width="3"/>'
        o += rect(x + 80, y + 360, 60, 70, '#FCA5A5', C['ink'], 2, 6) + text(x + 110, y + 400, 'WH', 14, 700, C['ink'], 'middle')
        o += f'<path d="M{x} {y+420} H{x+80}" stroke="{C["sky"]}" stroke-width="6"/><path d="M{x+60} {y+420} V{y+200} H{x+400}" stroke="{C["sky"]}" stroke-width="5" fill="none"/>'
        o += f'<path d="M{x+110} {y+360} V{y+220} H{x+400}" stroke="{C["red"]}" stroke-width="5" fill="none"/>'
        o += f'<path d="M{x+420} {y+200} V{y+430} H{x+INNER}" stroke="#64748B" stroke-width="10" fill="none"/>'
        o += f'<path d="M{x+520} {y-10} V{y+200} H{x+420}" stroke="{C["purple"]}" stroke-width="4" stroke-dasharray="9 6" fill="none"/>'
        o += rect(x + 380, y + 230, 80, 30, '#F1F5F9', C['ink'], 2, 4) + text(x + 372, y + 251, 'Upstairs bath', 16, 700, C['navy'], 'end')
        o += rect(x + 300, y + 380, 90, 30, '#F1F5F9', C['ink'], 2, 4) + text(x + 292, y + 401, 'Kitchen', 16, 700, C['navy'], 'end')
        o += f'<path d="M{x+345} {y+410} V{y+430} H{x+420}" stroke="#64748B" stroke-width="6" fill="none"/>'
        return o
    d.figure(450, draw)
    d.legend([('Cold supply', C['sky']), ('Hot supply', C['red']), ('Drain', '#64748B'), ('Vent', C['purple'])])


@diagram('boil-water-advisory-what-to-use', 'During a boil water advisory')
def _(d):
    d.cards([dict(title='Use boiled or bottled water for', items=['Drinking', 'Cooking and preparing food', 'Ice', 'Brushing teeth', 'Baby formula'], tone='red'),
             dict(title='Follow your local notice for', items=['Dishwashing', 'Bathing (avoid swallowing water; take care with babies)', 'Handwashing'], tone='amber')])
    d.note('Keep using boiled water even if you have a home filter, unless officials say otherwise. After the advisory is lifted, flush taps as directed.', 'sky', 'i')


@diagram('water-service-line-ownership-meter-to-house', 'Who owns the water service line?')
def _(d):
    def draw(x, y):
        o = house(x + 500, y, 220, 160)
        o += f'<rect x="{x}" y="{y+160}" width="{INNER}" height="140" fill="url(#soil)"/><path d="M{x} {y+160} H{x+INNER}" stroke="{C["grass"]}" stroke-width="6"/>'
        o += pipe_h(x, y + 250, 90, 34) + text(x + 8, y + 292, 'Water main', 14, 700, C['ink'])
        o += pipe_h(x + 90, y + 250, 520, 14) + pipe_v(x + 610, y + 140, 110, 14)
        o += rect(x + 260, y + 180, 50, 60, '#E2E8F0', C['ink'], 2, 4) + text(x + 320, y + 216, 'Meter / curb stop', 15, 700, C['ink'])
        o += f'<path d="M{x} {y+320} H{x+285}" stroke="{C["sky"]}" stroke-width="5"/><path d="M{x+285} {y+320} H{x+INNER}" stroke="{C["accent"]}" stroke-width="5"/>'
        o += text(x + 140, y + 345, 'Often the utility', 15, 700, '#0369A1', 'middle') + text(x + 500, y + 345, 'Often the homeowner', 15, 700, '#B45309', 'middle')
        o += f'<line x1="{x+285}" y1="{y+140}" x2="{x+285}" y2="{y+330}" stroke="{C["red"]}" stroke-width="3" stroke-dasharray="7 5"/>'
        return o
    d.figure(355, draw)
    d.note('The split point varies: check your utility\'s rules before you hire anyone.', 'amber', '!')


@diagram('salt-free-system-what-it-does-and-does-not', 'What a salt-free system does and does not do')
def _(d):
    d.cards([dict(title='Can do (with good test data)', items=['Reduce scale on heaters and fixtures', 'Run without salt or a drain', 'Keep minerals in the water'], tone='green'),
             dict(title='Does not do', items=['Make water "soft" by a hardness test', 'Remove iron, manganese or sulfur', 'Stop spots or improve soap lather much'], tone='red')])
    d.note('Ask for the maximum hardness the model handles, pretreatment needs, independent scale-reduction data and media replacement cost.', 'sky', 'i')


@diagram('refrigerator-filter-indicator-reset', 'Resetting the filter indicator')
def _(d):
    def draw(x, y):
        o = rect(x + 120, y, 480, 200, '#1F2937', C['ink'], 3, 18)
        for k, lab in enumerate(('Ice', 'Water', 'Light', 'Filter')):
            bx = x + 160 + k * 105
            hl = lab == 'Filter'
            o += rect(bx, y + 60, 85, 70, C['accent'] if hl else '#374151', '#fff' if hl else None, 3 if hl else 0, 10)
            o += text(bx + 42, y + 102, lab, 16, 700, C['ink'] if hl else '#E5E7EB', 'middle')
        o += text(x + 360, y + 175, 'Press and hold for about 3 seconds (varies by model)', 15, 700, '#FDE68A', 'middle')
        return o
    d.figure(210, draw)
    d.note('The exact button and hold time are in your owner\'s manual.', 'gray', 'i')


@diagram('softener-control-valve-piston-and-seals', 'Inside a softener control valve')
def _(d):
    def draw(x, y):
        o = rect(x + 60, y + 40, 460, 160, '#E2E8F0', C['ink'], 3, 14)
        o += rect(x + 100, y + 100, 380, 40, '#94A3B8', C['ink'], 2, 8)
        for k in range(5):
            o += rect(x + 140 + k * 70, y + 92, 14, 56, '#111827', None, 0, 4)
        o += rect(x + 520, y + 110, 80, 20, '#475569', C['ink'], 2, 4) + rect(x + 600, y + 80, 110, 80, '#334155', C['ink'], 2, 10)
        o += rect(x + 260, y + 200, 60, 50, '#CBD5E1', C['ink'], 2, 6)
        for n, (px, py) in enumerate(((x + 300, y + 80), (x + 175, y + 80), (x + 655, y + 60), (x + 290, y + 270))):
            o += badge(px, py, n + 1, C['accent'])
        return o
    d.figure(290, draw)
    d.steps([('Piston', 'Slides to set each cycle.'), ('Seals and spacer stack', ''), ('Drive motor and timer or meter', ''), ('Injector', 'Draws brine during regeneration.')], arrows=False)
    d.note('Worn seals and pistons cause leaks to the drain or hard water; rebuild kits must match the exact valve model.', 'sky', 'i')


@diagram('meter-immediate-vs-meter-delayed-regeneration', 'Meter-immediate vs meter-delayed regeneration')
def _(d):
    def track(title, immediate):
        def draw(x, y):
            o = text(x, y + 22, title, 19, 700, C['navy'])
            o += rect(x, y + 40, INNER, 40, C['light'], C['line'], 2, 8)
            for h in range(0, 25, 6):
                px = x + INNER * h / 24
                o += text(px, y + 102, f'{h:02d}:00', 13, 600, C['muted'], 'middle')
            rx = x + INNER * (14 / 24 if immediate else 2 / 24)
            o += rect(rx - 20, y + 42, 40, 36, C['accent'], None, 0, 6)
            lab = 'Regenerates as soon as capacity runs out — even mid-day' if immediate else 'Waits for the set time (often overnight) and keeps a reserve'
            b, _ = tblock(x, y + 112, lab, INNER, 15, 600, C['muted'])
            return o + b
        d.figure(145, draw)
    track('Meter-immediate', True)
    track('Meter-delayed', False)
    d.legend([('Regeneration', C['accent'])])


@diagram('big-housing-whole-house-filter-sizes', 'Filter housing sizes')
def _(d):
    def draw(x, y):
        o = ''
        sizes = [('Standard 10"', 2.5, 10), ('Standard 20"', 2.5, 20), ('Big 10"', 4.5, 10), ('Big 20"', 4.5, 20)]
        for i, (lab, dia, ln) in enumerate(sizes):
            bx = x + 40 + i * 175
            w_, h_ = dia * 22, ln * 14
            o += rect(bx, y + 300 - h_, w_, h_, C['skyl'], '#0369A1', 2, 10) + rect(bx - 6, y + 290 - h_, w_ + 12, 16, '#94A3B8', C['ink'], 2, 4)
            o += text(bx + w_ / 2, y + 330, lab, 16, 700, C['navy'], 'middle')
        return o
    d.figure(340, draw)
    d.table(['Housing', 'Typical cartridge', 'Use'], [['Standard (slim) 10"', 'About 2.5" × 10"', 'Under-sink, RO pre-filters'], ['Standard 20"', 'About 2.5" × 20"', 'Light whole-house'],
                                                    ['Big (4.5") 10"', 'About 4.5" × 10"', 'Whole-house, moderate flow'], ['Big (4.5") 20"', 'About 4.5" × 20"', 'Whole-house, higher flow, longer life']], [1, 1, 1.2])


@diagram('arsenic-iii-vs-v-treatment-path', 'Arsenic treatment path')
def _(d):
    d.steps([('Test, with speciation', 'Ask the lab whether arsenic III or V is present.'), ('If arsenic III: oxidize first', 'Often a chlorine feed or manganese-dioxide media turns it into arsenic V.'),
             ('Remove arsenic V', 'RO at the tap (NSF/ANSI 58), adsorptive media whole-house, or oxidation plus filtration with iron.'), ('Retest', 'A few weeks after installation, then at least yearly.')])
    d.note('EPA\'s limit is 10 µg/L. Treatment design depends on pH, iron, phosphate and silica — have a qualified professional design it.', 'amber', '!')


@diagram('water-heater-flush-and-tankless-descale', 'Flushing a tank and descaling a tankless heater')
def _(d):
    def tankp(x, y, w):
        o = rect(x + 60, y + 20, 110, 230, '#F8FAFC', C['ink'], 3, 14) + f'<rect x="{x+64}" y="{y+220}" width="102" height="26" fill="{C["soild"]}"/>'
        o += circle(x + 170, y + 230, 8, C['accent'], C['ink']) + f'<path d="M{x+176} {y+232} C{x+220} {y+240} {x+230} {y+280} {x+260} {y+285}" stroke="{C["green"]}" stroke-width="6" fill="none"/>'
        b, _ = tblock(x + 12, y + 290, 'Hose on the drain valve flushes sediment out', w - 24, 14, 600, C['navy'])
        return o + b
    def tankless(x, y, w):
        o = rect(x + 60, y + 30, 120, 150, '#F8FAFC', C['ink'], 3, 10)
        o += rect(x + 200, y + 200, 90, 70, '#FEF3C7', C['ink'], 2, 8) + rect(x + 70, y + 210, 50, 40, C['accent'], C['ink'], 2, 6)
        o += f'<path d="M{x+95} {y+210} V{y+180} M{x+150} {y+180} V{y+230} H{x+200}" stroke="{C["sky"]}" stroke-width="4" fill="none"/>'
        b, _ = tblock(x + 12, y + 290, 'Pump circulates descaler through the service ports', w - 24, 14, 600, C['navy'])
        return o + b
    two_panel(d, 360, [('Tank heater', tankp), ('Tankless heater', tankless)])
    d.note('Turn off the power or gas first and follow the manufacturer\'s steps; hot water and gas controls are hazards.', 'red', '!')


@diagram('chlorine-vs-chloramine-removal-methods', 'Removing chlorine vs chloramine')
def _(d):
    d.table(['Method', 'Chlorine', 'Chloramine'], [['Standard carbon (taste)', 'yes', 'some'], ['Catalytic carbon', 'yes', 'yes'], ['Letting water stand or boiling', 'some', 'no'],
                                                  ['Reverse osmosis (with carbon pre-filters)', 'yes', 'yes'], ['Vitamin C (shower, short contact)', 'yes', 'yes']], [2, 1, 1])
    d.note('Chloramine is harmful to fish; aquarium and pond owners need a dechlorinator rated for it. Check certified claims for the exact product.', 'sky', 'i')


@diagram('rotten-egg-smell-hot-vs-cold-source', 'Rotten-egg smell: water heater or well?')
def _(d):
    d.decision([('Smell only from hot water?', 'Water heater: the anode rod reacts with sulfate — a different anode or a disinfection by a pro helps', 'amber'),
                ('Smell from hot and cold, on a well?', 'Hydrogen sulfide in the groundwater — test and treat (aeration, oxidation or catalytic carbon)', 'teal'),
                ('Smell only at one sink?', 'Could be the drain, not the water — smell a glass of water away from the sink', 'sky')],
               final=('On city water? Tell your utility', 'gray'))


@diagram('constant-pressure-vfd-well-system', 'Constant-pressure (VFD) well system')
def _(d):
    def draw(x, y):
        o, h = ground(x, y + 60, 260, [('', 300, 'url(#soil)')])
        o += rect(x + 112, y + 40, 36, 320, '#E2E8F0', C['ink'], 2, 3) + rect(x + 121, y + 300, 18, 50, C['accent'], C['ink'], 2, 3)
        o += f'<path d="M{x+139} {y+300} V{y+20} H{x+330}" stroke="{C["accent"]}" stroke-width="3" fill="none"/>'
        o += rect(x + 330, y, 100, 60, '#334155', C['ink'], 2, 8) + text(x + 380, y + 36, 'VFD', 16, 700, '#fff', 'middle')
        o += pipe_h(x + 130, y + 120, 380, 12) + circle(x + 420, y + 120, 12, '#fff', C['ink']) + text(x + 420, y + 100, 'Pressure sensor', 13, 700, C['navy'], 'middle')
        o += tank_v(x + 470, y + 130, 50, 90, [(0.4, C['water'])]) + text(x + 495, y + 240, 'Small tank', 13, 700, C['navy'], 'middle')
        gx, gy = x + 560, y + 20
        o += f'<path d="M{gx} {gy} V{gy+160} H{gx+170}" stroke="{C["ink"]}" stroke-width="2" fill="none"/>'
        o += f'<path d="M{gx} {gy+120} L{gx+20} {gy+40} L{gx+60} {gy+120} L{gx+80} {gy+40} L{gx+120} {gy+120} L{gx+140} {gy+40} L{gx+170} {gy+120}" stroke="{C["muted"]}" stroke-width="2.5" fill="none"/>'
        o += f'<path d="M{gx} {gy+80} H{gx+170}" stroke="{C["sky"]}" stroke-width="4"/>'
        o += text(gx + 85, gy + 190, 'Steady vs sawtooth pressure', 13, 700, C['navy'], 'middle')
        return o
    d.figure(370, draw)
    d.note('The drive speeds the pump up and down to hold one pressure, so a small tank is enough. Drives and wiring are licensed electrical work.', 'amber', '!')


@diagram('renter-friendly-water-filter-options', 'Water filters that work in a rental')
def _(d):
    d.table(['Option', 'Install', 'Notes'], [['Pitcher or dispenser', 'None', 'Cheapest; slow'], ['Faucet-mount', 'Screws on aerator threads', 'Not for pull-down faucets'], ['Countertop diverter', 'Hose to the faucet', 'Takes counter space'],
                                            ['Countertop RO', 'None; refill by hand', 'Needs an outlet'], ['Shower filter', 'Screws onto the shower arm', 'Keep the original head to restore']], [1.1, 1.1, 1.1])
    d.steps([('Read your utility\'s Consumer Confidence Report', ''), ('Test for lead if the building is older', ''), ('Match certified claims (NSF 42, 53, 58, 401) to your concerns', ''), ('Budget for replacement filters', '')], tone='gray')


@diagram('radon-from-well-water-to-indoor-air', 'How radon in well water reaches indoor air')
def _(d):
    def draw(x, y):
        y += 26
        o = house(x + 260, y, 440, 300, door=False)
        o += f'<rect x="{x}" y="{y+300}" width="{INNER}" height="100" fill="url(#rock)"/>'
        o += pipe_v(x + 100, y + 240, 160, 18) + pipe_h(x + 100, y + 280, 220, 10)
        o += rect(x + 300, y + 200, 80, 90, '#E0F2FE', '#0369A1', 2, 8) + text(x + 340, y + 250, 'Aeration', 13, 700, '#0369A1', 'middle')
        o += f'<path d="M{x+340} {y+200} V{y-30}" stroke="{C["purple"]}" stroke-width="4" stroke-dasharray="8 5"/>' + text(x + 350, y - 10, 'Vent above the roof', 13, 700, C['purple'])
        o += f'<path d="M{x+560} {y+150} v-30 h30" stroke="{C["ink"]}" stroke-width="5" fill="none"/>'
        for k in range(4):
            o += f'<path d="M{x+560+k*16} {y+170} q8 -20 0 -40" stroke="{C["purple"]}" stroke-width="3" fill="none" opacity=".7"/>'
        b_, _ = tblock(x + 470, y + 200, 'Shower and laundry release radon into the air', 220, 13, 700, C['purple'])
        o += b_
        o += text(x + 130, y + 388, 'Granite and other bedrock', 16, 700, C['ink'])
        return o
    d.figure(426, draw)
    d.note('Test both water and indoor air. Whole-house aeration or carbon treats radon in water; VOCs need different testing and treatment.', 'sky', 'i')


@diagram('softener-vs-iron-filter-by-iron-type', 'Softener or iron filter?')
def _(d):
    d.decision([('Iron below about 1 mg/L, dissolved (clear when drawn), with hardness?', 'A softener rated for iron may handle it — use iron-removing salt or resin cleaner', 'teal'),
                ('Iron higher, or already orange when it comes out?', 'Iron filter first, then the softener', 'amber'),
                ('Iron bacteria slime or tannins too?', 'Treat those first; ask a water treatment pro to plan the order', 'red')])
    d.note('EPA secondary standards: iron 0.3 mg/L and manganese 0.05 mg/L (aesthetic). Follow the softener maker\'s iron rating.', 'sky', 'i')


@diagram('langelier-saturation-index-scale', 'Reading the Langelier Saturation Index')
def _(d):
    def draw(x, y):
        o = f'<defs><linearGradient id="lsi" x1="0" x2="1"><stop offset="0" stop-color="#DC2626"/><stop offset=".5" stop-color="#22C55E"/><stop offset="1" stop-color="#7C3AED"/></linearGradient></defs>'
        o += rect(x, y + 40, INNER, 40, 'url(#lsi)', None, 0, 10)
        for v, lab in ((-1, '−'), (0, '0'), (1, '+')):
            px = x + INNER / 2 + v * INNER / 2.4
            o += text(px, y + 108, lab, 20, 700, C['ink'], 'middle')
        o += text(x, y + 140, 'Negative: dissolves calcium, corrodes metal', 15, 700, C['red'])
        o += text(x + INNER / 2, y + 170, 'Near zero: balanced', 15, 700, '#15803D', 'middle')
        o += text(x + INNER, y + 200, 'Positive: deposits scale, especially when heated', 15, 700, C['purple'], 'end')
        return o
    d.figure(210, draw)
    d.note('Inputs: pH, calcium hardness, total alkalinity, TDS and temperature. LSI does not capture every corrosion factor — test lead and copper directly if you suspect corrosion.', 'sky', 'i')


@diagram('septic-backup-where-blockage-is', 'Where is the septic blockage?')
def _(d):
    d.figure(340, lambda x, y: sep_system(x, y, [(150, 140), (373, 230), (650, 175)]))
    d.steps([('House sewer line', 'Tank level normal, but drains back up: clog between the house and tank.'), ('Tank outlet or effluent filter', 'Tank level above the outlet.'),
             ('Drain field', 'Soggy ground or odor over the field; tank refills fast after pumping.')], arrows=False, tone='red')
    d.note('Clean-up: wear gloves, boots and eye protection, keep children and pets away, ventilate, and disinfect hard surfaces.', 'amber', '!')


@diagram('nitrate-sources-to-private-well', 'Where nitrate in well water comes from')
def _(d):
    def draw(x, y):
        o, h = ground(x, y + 120, INNER, [('', 140, 'url(#soil)'), ('', 120, 'url(#aquifer)')])
        o += text(x + 20, y + 350, 'Aquifer', 15, 700, '#0369A1')
        o += rect(x + 20, y + 60, 200, 60, '#D9F99D', C['ink'], 2, 6) + text(x + 120, y + 96, 'Fertilized field', 15, 700, C['ink'], 'middle')
        o += rect(x + 250, y + 60, 140, 60, '#FDE68A', C['ink'], 2, 6) + text(x + 320, y + 96, 'Livestock', 15, 700, C['ink'], 'middle')
        o += house(x + 420, y + 20, 120, 100) + rect(x + 560, y + 140, 90, 44, '#D6D3D1', C['ink'], 2, 4) + text(x + 605, y + 168, 'Septic', 15, 700, C['ink'], 'middle')
        for sx, sy in ((x + 120, 130), (x + 320, 130), (x + 605, 188)):
            o += arrow(sx, y + sy, sx + 20, y + 270, C['accent'], 3)
        o += pipe_v(x + 700, y + 40, 330, 14) + text(x + 700, y + 32, 'Well', 15, 700, C['navy'], 'middle')
        return o
    d.figure(380, draw)
    d.note('Nitrate moves down with rain and irrigation water. Shallow wells and wells near fields or septic systems are most at risk; test yearly (CDC).', 'sky', 'i')


@diagram('turbidity-shields-microbes-from-disinfection', 'Why cloudy water blocks UV disinfection')
def _(d):
    def panel(clear):
        def draw(x, y, w):
            o = rect(x + 20, y + 10, w - 40, 240, '#F0F9FF', C['line'], 2, 8)
            import random
            rnd = random.Random(3)
            for k in range(10):
                mx, my = x + 60 + rnd.random() * (w - 120), y + 40 + rnd.random() * 180
                if not clear:
                    o += circle(mx - 14, my - 10, 18, C['soild'])
                o += circle(mx, my, 7, C['green'])
            for k in range(5):
                o += arrow(x + 30 + k * 60, y - 10, x + 50 + k * 60, y + (60 if not clear else 230), C['purple'], 2)
            lab = 'Particles shade germs from the UV light' if not clear else 'After filtration, UV reaches every germ'
            b, _ = tblock(x + 14, y + 262, lab, w - 28, 14, 600, C['navy'])
            return o + b
        return draw
    two_panel(d, 330, [('Turbid water', panel(False)), ('Filtered water', panel(True))])
    d.legend([('Germs', C['green']), ('Particles', C['soild']), ('UV light', C['purple'])])


@diagram('uv-system-sizing-and-pretreatment', 'Sizing and pretreating a UV system')
def _(d):
    d.chain([('Sediment filter', 'Clears particles'), ('Iron, manganese or hardness treatment', 'If your test shows them'), ('UV chamber', 'Rated at or above your peak flow'), ('House', '')])
    d.table(['', 'Class A', 'Class B'], [['Intended use', 'Disinfect microbiologically unsafe water', 'Supplemental treatment of already-safe water'], ['UV sensor and alarm', 'Required', 'Not required'],
                                         ['Best for', 'Wells with bacteria risk', 'Extra protection on treated water']], [0.9, 1.2, 1.2])
    d.note('Check UV transmittance (UVT) in your water test, and plan for a bypass and power supply.', 'sky', 'i')


@diagram('filter-housing-size-comparison', 'Choosing a filter housing size')
def _(d):
    d.cards([dict(title='Standard 10" (2.5")', text='Under-sink and RO pre-filters.', tone='gray'), dict(title='Standard 20" (2.5")', text='Light whole-house use.', tone='gray'),
             dict(title='Big 10" (4.5")', text='Whole-house, moderate flow.', tone='sky'), dict(title='Big 20" (4.5")', text='Whole-house, higher flow and longer cartridge life.', tone='teal')])
    d.note('Before buying: peak flow vs the cartridge\'s rated flow, port size, pressure-gauge ports, and room below to change cartridges.', 'sky', 'i')


@diagram('well-pump-symptom-to-component-map', 'Well pump symptoms and the parts behind them')
def _(d):
    d.table(['Symptom', 'Possible causes'], [['Runs constantly', 'Leak, worn pump, broken drop pipe, low water level, switch fault'], ['Will not start', 'No power, tripped breaker, failed control or switch, failed motor'],
                                             ['Starts and stops rapidly', 'Waterlogged pressure tank, switch issue, stuck check valve'], ['Sputtering or air', 'Low water level, leak in the drop pipe'],
                                             ['Trips the breaker', 'Electrical fault — stop resetting it']], [1, 1.8])
    d.note('Homeowners can check breakers, filters and tank pre-charge (power off). Switches, control boxes, wiring and the pump are licensed work.', 'red', '!')


@diagram('greensand-filter-oxidation-and-regeneration', 'How a greensand iron filter works')
def _(d):
    def draw(x, y):
        o = tank_v(x + 140, y + 20, 150, 340, [(0.2, 'url(#gravel)'), (0.55, '#166534')], '#F1F5F9')
        o += rect(x + 130, y, 170, 40, '#334155', C['ink'], 2, 8)
        o += rect(x + 380, y + 180, 100, 180, '#F8FAFC', C['ink'], 2, 8) + f'<rect x="{x+384}" y="{y+250}" width="92" height="106" fill="#A855F7" opacity=".5"/>'
        o += text(x + 430, y + 380, 'Regenerant tank', 14, 700, C['navy'], 'middle')
        o += callouts([(x + 290, y + 200, 'Manganese-dioxide coating oxidizes iron, manganese and hydrogen sulfide'), (x + 290, y + 320, 'Gravel support bed')], x + 510, INNER - 510, 14, y + 80, 40)
        return o
    d.figure(390, draw)
    d.cards([dict(title='Service', text='Iron is oxidized and trapped in the bed.', tone='sky'), dict(title='Regeneration', text='Backwash, then potassium permanganate or chlorine restores the coating.', tone='purple')])
    d.note('Potassium permanganate is a strong oxidizer: store and handle it exactly as the maker says, away from children.', 'red', '!')


@diagram('water-odor-glass-test-sink-vs-water', 'Water odor: the glass test')
def _(d):
    d.steps([('Fill a glass at the tap', ''), ('Walk to another room', 'Away from the sink and drain.'), ('Swirl and smell the water', '')], tone='sky')
    d.decision([('Does the water itself smell?', 'The source is the water — note hot or cold and test', 'amber')], final=('No smell away from the sink: the drain or trap is the source — clean it', 'green'))


@diagram('septic-safe-vs-avoid-chart', 'What is septic-safe?')
def _(d):
    d.table(['Product', 'Septic guidance'], [['Toilet paper', 'yes'], ['Normal cleaners and detergents', 'Normal amounts are generally fine'], ['"Flushable" wipes', 'no'],
                                             ['Bleach in large amounts', 'no'], ['Grease, oils', 'no'], ['Paint, solvents, chemicals', 'no'], ['Medicines', 'Use take-back programs, not drains']], [1.3, 1])
    d.note('Use in moderation: bleach and disinfectants, antibacterial soaps in large volumes. Use mechanical drain cleaning instead of drain chemicals.', 'amber', '!')
