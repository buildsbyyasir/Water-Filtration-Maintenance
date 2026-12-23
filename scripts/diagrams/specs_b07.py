"""Batch 7 diagrams: the 25 keyword-gap pages of Dec 22, 2026."""
from reg import diagram
from lib import C, PAD, INNER, W, TONES, rect, circle, text, tblock, arrow, polyarrow, badge, mark, leader, tw
from art import ground, tank_v, septic, house, pipe_h, pipe_v, callouts, water, drops, gauge, faucet
from specs_b02 import two_panel

BLUE, WARM, GRAY = '#38A9E4', '#E4694A', '#8A97A6'


def tube(pts, col=BLUE, w=8):
    p = 'M' + ' L'.join(f'{a} {b}' for a, b in pts)
    return f'<path d="{p}" fill="none" stroke="#334155" stroke-width="{w+3}" stroke-linejoin="round"/><path d="{p}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round"/>'


def lab(cx, y, s, width=150, size=17, weight=600, fill=None):
    return tblock(cx, y, s, width, size, weight, fill or C['navy'], 'middle')[0]


def bars(d, rows, top, note=None, lw=250, tone=None):
    """rows: (label, value, shown text, color)."""
    def draw(x, y):
        o, room = '', INNER - lw - max(124, 24 + 10.8 * max(len(r[2]) for r in rows))  # the longest value must fit after its bar
        for i, (l, v, s, col) in enumerate(rows):
            yy = y + i * 62
            b, h = tblock(x, yy, l, lw - 14, 18, 600, C['navy'])
            o += f'<g transform="translate(0 {(44-h)/2:.1f})">{b}</g>' + rect(x + lw, yy, INNER - lw, 44, C['light'], None, 0, 8)
            o += rect(x + lw, yy, max(6, room * v / top), 44, col, None, 0, 8) + text(x + lw + max(6, room * v / top) + 12, yy + 29, s, 19, 700, C['navy'])
        return o
    d.figure(len(rows) * 62 - 16, draw)
    if note:
        d.note(note, tone or 'sky', 'i')


def housing(x, y, col, h=120, w=74):
    return rect(x - 8, y, w + 16, 26, '#475569', C['ink'], 2, 5) + rect(x, y + 26, w, h, '#DCEBF5', C['ink'], 2, 14) + rect(x + 14, y + 34, w - 28, h - 24, col, C['ink'], 1.6, 6)


@diagram('cistern-how-it-works', 'How a cistern system works')
def _(d):
    def draw(x, y):
        g, h = ground(x, y + 210, INNER, [('', 260, C['soil'])])
        o = g + house(x + 440, y + 20, 270, 190, door=False, plain=True)
        o += tube([(x + 428, y + 92), (x + 300, y + 92), (x + 300, y + 252)], '#9CC9E6', 12)           # downspout
        o += rect(x + 150, y + 250, 220, 160, '#A8A29E', C['ink'], 2.5, 8) + rect(x + 162, y + 262, 196, 136, '#F8FAFC') + water(x + 162, y + 300, 196, 98)
        o += rect(x + 178, y + 196, 54, 56, '#A8A29E', C['ink'], 2, 3) + rect(x + 170, y + 186, 70, 14, C['green'], C['ink'], 2, 3)   # hatch
        o += rect(x + 10, y + 142, 74, 48, C['teal'], C['ink'], 2, 8) + rect(x + 86, y + 154, 30, 36, '#CBD5E1', C['ink'], 2, 5) + circle(x + 30, y + 196, 12, C['ink']) + circle(x + 98, y + 196, 12, C['ink'])
        o += tube([(x + 60, y + 142), (x + 60, y + 118), (x + 205, y + 118), (x + 205, y + 184)], BLUE, 8)
        o += rect(x + 318, y + 356, 26, 36, C['accent'], C['ink'], 2, 4)                                    # pump
        o += tube([(x + 331, y + 356), (x + 331, y + 330), (x + 480, y + 330), (x + 480, y + 170)], BLUE, 8)
        o += housing(x + 510, y + 112, '#F1F5F9', 54, 32) + housing(x + 572, y + 112, C['ink'], 54, 32) + rect(x + 628, y + 112, 18, 82, '#C4B5FD', C['ink'], 2, 6)
        o += tube([(x + 480, y + 170), (x + 480, y + 124), (x + 500, y + 124)], BLUE, 8)
        for i, (bx, by) in enumerate(((x + 370, y + 70), (x + 46, y + 100), (x + 266, y + 176), (x + 130, y + 330), (x + 404, y + 356), (x + 676, y + 150))):
            o += badge(bx, by, i + 1, r=17)
        return o
    d.figure(470, draw)
    d.cards([dict(title='1  Roof water', text='Screened gutter and first-flush diverter'), dict(title='2  Delivered water', text='From an approved hauler, through a locked fill pipe'),
             dict(title='3  Raised, locked hatch', text='Keeps surface water, animals and children out', tone='green'), dict(title='4  Sealed tank', text='Concrete, fiberglass or plastic rated for drinking water'),
             dict(title='5  Pump', text='With a low-water cut-off', tone='amber'), dict(title='6  Filter, then UV', text='Treats the water before the taps', tone='purple')])


@diagram('cistern-volume-formula', 'Gallons in a round cistern')
def _(d):
    d.formula([('3.14', 'pi'), '×', ('radius²', 'feet, half the width, times itself'), '×', ('depth', 'feet of water'), '×', ('7.48', 'gallons in a cubic foot')])
    d.heading('Example: 6 feet across, 6 feet of water')
    d.formula([('3.14', ''), '×', ('3 × 3', ''), '×', ('6 ft', ''), '×', ('7.48', ''), '=', ('about 1,268 gal', '')])
    d.note('Read the size from the tank plate or paperwork, or measure from outside. Never climb into a cistern.', 'red', '!')


@diagram('electric-water-heater-cutaway', 'Inside an electric water heater')
def _(d):
    def draw(x, y):
        tx, tw_, th = x + 110, 210, 430
        o = pipe_v(tx + 52, y, 74, 20, BLUE) + pipe_v(tx + 158, y, 74, 20, WARM)
        o += rect(tx, y + 60, tw_, th, '#CBD5E1', C['ink'], 2.5, 26) + rect(tx + 16, y + 78, tw_ - 32, th - 34, '#F6C9A8', C['ink'], 2, 18) + rect(tx + 17, y + 330, tw_ - 34, 143, '#BFE3F5', None, 0, 16)
        o += rect(tx + 46, y + 78, 12, 350, '#E0F2FE', C['ink'], 1.8, 3)                                    # dip tube
        o += rect(tx + 100, y + 78, 11, 230, GRAY, C['ink'], 1.8, 3)                                        # anode
        for ey in (y + 190, y + 400):
            o += rect(tx + tw_ - 22, ey - 24, 40, 62, '#475569', C['ink'], 2, 5)
            o += f'<path d="M{tx+tw_-22} {ey} h-66 q-12 7 0 14 h66" fill="none" stroke="{C["red"]}" stroke-width="7"/>'
        o += rect(tx + tw_, y + 104, 34, 18, C['accent'], C['ink'], 2, 4) + tube([(tx + tw_ + 26, y + 122), (tx + tw_ + 26, y + 470)], '#CBD5E1', 9)
        o += rect(tx - 26, y + 448, 32, 18, C['accent'], C['ink'], 2, 4)
        pts = [(tx + 158, y + 30, 'Hot water out, from the top'), (tx + tw_ + 34, y + 112, 'Relief valve and discharge pipe'), (tx + 106, y + 150, 'Anode rod: corrodes so the tank does not'),
               (tx + tw_ + 18, y + 200, 'Upper element and thermostat: heats first'), (tx + 58, y + 300, 'Dip tube: sends cold water to the bottom'), (tx + tw_ + 18, y + 410, 'Lower element: does most of the work'), (tx + 100, y + 455, 'Sediment and scale collect here')]
        for (px, py, s), ly in zip(pts, (32, 98, 164, 230, 296, 362, 428)):
            b, h = tblock(x + 446, y + ly - 18, s, 290, 18, 600, C['navy'])
            o += leader(px, py, x + 438, y + ly - 18 + h / 2 + 3) + b
        o += text(tx + 52, y + 0, '', 16) + text(x + 6, y + 30, 'Cold in', 18, 700, '#0369A1') + arrow(x + 76, y + 24, tx + 38, y + 24, '#0369A1', 3)
        o += text(x + 4, y + 432, 'Drain', 18, 700, C['navy']) + text(x + 4, y + 454, 'valve', 18, 700, C['navy'])
        return o
    d.figure(506, draw)
    d.note('240 volts: shut off the breaker and test before any cover comes off. Never power an element in an empty tank.', 'red', '!')


@diagram('electric-water-heater-reheat-time', 'How fast an electric tank recovers')
def _(d):
    d.formula([('watts', 'one element'), '÷', ('2.42 × rise', 'temperature rise in °F'), '=', ('gallons / hour', 'recovery')])
    d.heading('At a 90°F rise')
    bars(d, [('3,800 watts', 17, '17 gal/h', C['waterd']), ('4,500 watts (most common)', 21, '21 gal/h', C['sky']), ('5,500 watts', 25, '25 gal/h', C['teal'])], 28)
    d.note('Warmer incoming water means faster recovery: the same 4,500-watt element makes about 37 gallons an hour at a 50°F rise.', 'sky', 'i')


@diagram('water-purification-tablet-types', 'What each type of tablet kills')
def _(d):
    d.table(['Germ', 'Chlorine', 'Iodine', 'Chlorine dioxide'], [['Bacteria', 'yes', 'yes', 'yes'], ['Viruses', 'yes', 'yes', 'yes'], ['Giardia', 'some', 'some', 'yes'], ['Cryptosporidium', 'no', 'no', 'some']], [1.3, 1, 1, 1.2], size=19)
    d.note('Chlorine dioxide works on Cryptosporidium only with the full wait on the label, commonly 4 hours. No tablet removes lead, fuel, salt or other chemicals.', 'amber', '!')


@diagram('water-purification-tablet-steps', 'Using a purification tablet')
def _(d):
    d.steps([('Let it settle, then strain', 'Pour through a clean cloth or coffee filter.'), ('Measure the water', 'Match the amount on the tablet label.'), ('Add the tablet and close the cap', 'Shake once it has dissolved.'),
             ('Wet the cap threads', 'Loosen the cap and let treated water run over the rim.'), ('Wait the full time', 'About 30 minutes for many chlorine tablets; up to 4 hours for chlorine dioxide. Longer in cold water if the label says so.')])


@diagram('types-of-water-map', 'Three ways water gets its name')
def _(d):
    d.cards([dict(title='Where it came from', items=['Tap', 'Well', 'Spring', 'Artesian', 'Mineral', 'Rain', 'Surface'], tone='sky'),
             dict(title='What was done to it', items=['Purified', 'Distilled', 'Deionized', 'Reverse osmosis', 'Filtered', 'Softened'], tone='teal'),
             dict(title='What is in it', items=['Hard or soft', 'Alkaline', 'Sparkling', 'Fluoridated'], tone='amber'),
             dict(title='Often only marketing', items=['“Pure”', '“Glacier-fresh”', '“Premium”'], tone='gray')])
    d.note('One water can have several names: purified water often starts as city tap water.', 'sky', 'i')


@diagram('which-water-for-which-job', 'Which water for which job')
def _(d):
    d.table(['Job', 'Usually suitable', 'Why'], [['Everyday drinking', 'Tested tap, spring or purified', 'Safety depends on testing, not the name'], ['CPAP humidifier', 'Distilled', 'No minerals to leave scale'], ['Lead-acid battery', 'Distilled or deionized', 'Minerals harm the plates'],
             ['Steam iron', 'As the manual says', 'Some want tap, some want a mix'], ['House plants', 'Rain or unsoftened tap', 'Softener sodium builds up in soil'], ['Aquarium', 'Depends on the fish', 'RO water often needs minerals added'], ['Coffee', 'Moderate minerals', 'Very soft water can taste flat']], [1, 1.2, 1.5])


@diagram('filtered-water-faucet-under-sink', 'How a filtered water faucet connects')
def _(d):
    def draw(x, y):
        o = f'<rect x="{x}" y="{y+120}" width="{INNER}" height="18" fill="url(#concH)" stroke="#334155" stroke-width="1.4"/>'
        o += rect(x, y + 138, INNER, 300, '#F8FAFC', C['ink'], 3, 4) + rect(x + 330, y + 138, 230, 74, '#CBD5E1', C['ink'], 2, 12)
        o += faucet(x + 360, y + 122, 110, 96) + faucet(x + 250, y + 122, 66, 84)
        o += rect(x + 60, y + 400, 34, 24, C['accent'], C['ink'], 2, 5)
        o += tube([(x + 77, y + 400), (x + 77, y + 240), (x + 360, y + 240), (x + 360, y + 138)]) + tube([(x + 77, y + 330), (x + 126, y + 330), (x + 126, y + 276), (x + 146, y + 276)], BLUE, 5)
        o += housing(x + 146, y + 264, C['ink'], 120, 74) + tube([(x + 228, y + 276), (x + 250, y + 276), (x + 250, y + 138)], '#7DD3FC', 5)
        for n, bx, by in ((1, 34, 412), (2, 108, 348), (3, 183, 418), (4, 268, 300), (5, 226, 70)):
            o += badge(x + bx, y + by, n, r=17)
        o += callouts([], 0, 0)
        for k, (n, s) in enumerate(((1, 'Cold water shut-off'), (2, 'Tee to the filter'), (3, 'Filter: this cleans the water'), (4, 'Tube, often 1/4 inch'), (5, 'Filtered water faucet'))):
            o += badge(x + 440, y + 256 + k * 37, n, r=14) + text(x + 464, y + 262 + k * 37, s, 18, 600, C['navy'])
        return o
    d.figure(440, draw)
    d.note('Only the small faucet carries filtered water. The main faucet stays as it was, so the cartridge lasts longer.', 'sky', 'i')


@diagram('air-gap-vs-standard-filter-faucet', 'Standard or air-gap faucet?')
def _(d):
    def panel(gap):
        def draw(x, y, w):
            cx = x + 110
            o = faucet(cx, y + 130, 100, 110) + f'<rect x="{x+20}" y="{y+128}" width="{w-40}" height="14" fill="url(#concH)" stroke="#334155" stroke-width="1.2"/>'
            if gap:
                o += rect(cx - 24, y + 90, 48, 40, '#E2E8F0', C['ink'], 2, 6) + circle(cx - 10, y + 104, 4, C['ink']) + circle(cx + 10, y + 104, 4, C['ink'])
                o += tube([(cx - 34, y + 142), (cx - 34, y + 236)], GRAY, 5) + tube([(cx, y + 142), (cx, y + 236)], BLUE, 5) + tube([(cx + 34, y + 142), (cx + 34, y + 236)], GRAY, 8)
                o += text(cx + 60, y + 190, 'Gray: to the drain', 16, 600, C['muted']) + text(cx + 60, y + 214, 'Blue: filtered water', 16, 600, '#0369A1')
                s = 'Three tubes. Air holes in the base stop drain water being pulled back. For reverse osmosis where code or the manual requires it.'
            else:
                o += tube([(cx, y + 142), (cx, y + 236)], BLUE, 5) + text(cx + 30, y + 200, 'Blue: filtered water', 16, 600, '#0369A1')
                s = 'One tube. For carbon filters and any system without a drain line.'
            return o + tblock(x + 18, y + 250, s, w - 36, 17, 500, C['ink'])[0]
        return draw
    two_panel(d, 380, [('Standard', panel(False)), ('Air-gap', panel(True))])


@diagram('lead-filter-certification-check', 'Can you trust this filter with lead?')
def _(d):
    d.decision([('No claim for “lead reduction” under NSF/ANSI 53 (or 58 for RO)?', 'Not a lead filter. Choose another.', 'red'), ('No “particulate Class I” claim under NSF/ANSI 42?', 'It may miss tiny lead flakes. Look for both claims.', 'amber'),
                ('Exact model missing from the certifier’s online listing?', 'Do not rely on the logo printed on the box.', 'red'), ('Capacity too small for your daily use?', 'Pick a larger cartridge, or plan more changes.', 'amber')],
               ('Good choice. Use cold water only, and change it on time.', 'green'))


@diagram('lead-filter-where-to-put-it', 'Which taps need a lead filter?')
def _(d):
    d.cards([dict(title='Kitchen drinking tap', text='First priority: drinking, cooking and baby formula.', tone='green', mark='yes'), dict(title='Refrigerator water and ice', text='Use a filter with its own lead claim, or feed it from the filtered line.', tone='green', mark='yes'),
             dict(title='Bathroom sink', text='Filter it, or keep a cup of filtered water there for teeth and night-time drinks.', tone='amber', mark='some'), dict(title='Shower and bath', text='Skin absorbs little lead. Do not let children swallow bath water.', tone='gray', mark='no'),
             dict(title='Laundry', text='No filter needed.', tone='gray', mark='no'), dict(title='Toilet and hose', text='No filter needed. Do not drink from the hose.', tone='gray', mark='no')])


@diagram('softener-for-well-water-decision', 'Is your well water ready for a softener?')
def _(d):
    d.decision([('Bacteria found?', 'Repair and disinfect the well. Add UV after the softener.', 'red'), ('Sand, grit or cloudy water?', 'Add a screen or sediment filter first.', 'amber'), ('pH under about 6.7?', 'Add an acid neutralizer first.', 'amber'),
                ('Rotten-egg smell?', 'Treat hydrogen sulfide first.', 'amber'), ('Dissolved iron above the softener’s rating, or rusty water?', 'Add an iron filter first.', 'amber')], ('Ready: size the softener by hardness plus iron.', 'green'))


@diagram('well-water-softener-sizing-example', 'Sizing a softener for a well: worked example')
def _(d):
    d.heading('1. Adjusted hardness')
    d.formula([('18 gpg', 'lab hardness'), '+', ('5', 'for 1 mg/L of iron'), '=', ('23 gpg', 'softener setting')])
    d.heading('2. Grains a day')
    d.formula([('23 gpg', ''), '×', ('300 gal', '4 people × 75'), '=', ('6,900', 'grains a day')])
    d.heading('3. Grains between regenerations')
    d.formula([('6,900', ''), '×', ('7 days', ''), '=', ('48,300', 'grains needed')])
    d.note('Compare this with the capacity at the salt dose you will really use, not only the largest number on the box.', 'sky', 'i')


@diagram('filter-or-softener-or-both', 'Filter, softener or both?')
def _(d):
    d.table(['What you notice or test', 'Filter', 'Softener'], [['White scale, spots, stiff laundry', 'no', 'yes'], ['Chlorine taste or smell', 'yes', 'no'], ['Sand, rust flakes, cloudiness', 'yes', 'no'], ['Scale and chlorine taste', 'yes', 'yes'],
             ['Hard well water with iron', 'yes', 'yes'], ['Lead, nitrate or PFAS', 'At the tap', 'no'], ['Bacteria', 'Use UV', 'no']], [1.8, 0.8, 0.8], size=19)


@diagram('city-and-well-filter-softener-order', 'The right order on city and well water')
def _(d):
    def train(items):
        def draw(x, y, w):
            o = ''
            for i, (a, s, col) in enumerate(items):
                yy = y + i * 92
                o += rect(x + 24, yy, w - 48, 64, col, C['ink'], 2, 10) + text(x + w / 2, yy + 27, a, 19, 700, C['navy'], 'middle') + text(x + w / 2, yy + 50, s, 16, 400, C['muted'], 'middle')
                if i < len(items) - 1:
                    o += arrow(x + w / 2, yy + 67, x + w / 2, yy + 89, C['teal'], 3)
            return o
        return draw
    two_panel(d, 490, [('City water', train([('Sediment filter', 'catches rust and grit', '#F1F5F9'), ('Carbon filter', 'takes out chlorine', '#D9DEE5'), ('Water softener', 'protected from chlorine', '#E0F2FE'), ('House taps', 'every faucet and shower', '#FFFFFF'), ('RO at the kitchen tap', 'only if a test calls for it', '#DCFCE7')])),
                        ('Well water', train([('Sediment filter', 'catches sand and silt', '#F1F5F9'), ('Iron filter', 'if iron is high', '#FCE3CF'), ('Water softener', 'protected from iron', '#E0F2FE'), ('UV light', 'if bacteria are a risk', '#EDE9FE'), ('House taps', 'every faucet and shower', '#FFFFFF')]))])


@diagram('commercial-uv-system-layout', 'A commercial UV system')
def _(d):
    def draw(x, y):
        o = tube([(x, y + 130), (x + INNER - 20, y + 130)], BLUE, 16) + arrow(x + INNER - 24, y + 130, x + INNER, y + 130, '#0369A1', 5)
        o += housing(x + 60, y + 116, '#F1F5F9', 130, 84)
        o += rect(x + 240, y + 84, 260, 92, '#D9E1E8', C['ink'], 2.5, 20) + rect(x + 262, y + 114, 216, 32, '#EDE9FE', C['purple'], 2, 14) + rect(x + 274, y + 124, 192, 12, '#A78BFA', None, 0, 6)
        o += rect(x + 350, y + 60, 40, 26, C['accent'], C['ink'], 2, 5) + f'<path d="M{x+370} {y+60} V{y+38} H{x+596}" fill="none" stroke="{C["ink"]}" stroke-width="3" stroke-dasharray="7 5"/>'
        o += rect(x + 540, y + 8, 120, 62, '#334155', C['ink'], 2, 8) + circle(x + 564, y + 39, 9, C['green']) + circle(x + 590, y + 39, 9, C['red']) + text(x + 610, y + 45, 'Alarm', 15, 700, '#fff')
        o += f'<path d="M{x+600} {y+70} V{y+100}" stroke="{C["ink"]}" stroke-width="3" stroke-dasharray="7 5"/>' + rect(x + 576, y + 100, 48, 56, C['red'], C['ink'], 2, 6)
        o += lab(x + 102, y + 278, 'Sediment filter, often 5 micron', 180) + lab(x + 370, y + 190, 'UV chamber: lamp inside a quartz sleeve', 230) + lab(x + 270, y + 28, 'Intensity sensor', 170) + lab(x + 600, y + 170, 'Shut-off valve closes if the dose is low', 180)
        return o
    d.figure(326, draw)
    d.note('Size by peak flow, at the dose your state requires, at the UV transmittance measured in your own water.', 'sky', 'i')


@diagram('commercial-uv-flow-dose-tradeoff', 'Same UV unit, different flow ratings')
def _(d):
    d.formula([('UV dose', 'mJ/cm²'), '=', ('intensity', 'light reaching the water'), '×', ('time', 'seconds in the chamber')])
    d.heading('Why ratings differ (relative flow, same lamp)')
    bars(d, [('At 16 mJ/cm²', 100, '100%', C['waterd']), ('At 30 mJ/cm²', 53, '53%', C['sky']), ('At 40 mJ/cm²', 40, '40%', C['teal'])], 112)
    d.note('Simple arithmetic to show the idea: if intensity stays the same, more dose needs more time, so less flow. Real ratings come from validation tests.', 'gray', 'i')


@diagram('ro-water-minerals-in-context', 'Calcium in two liters of water')
def _(d):
    bars(d, [('FDA daily value', 1300, '1,300 mg', C['teal']), ('Hard tap water (80 mg/L)', 160, '160 mg', C['sky']), ('The same water after RO (95% removed)', 8, '8 mg', C['waterd'])], 1400, 'Our arithmetic: 80 mg/L × 2 liters = 160 mg, about 12% of the daily value. Food supplies the rest. Soft tap water has far less than this example.', 270)


@diagram('should-you-drink-ro-water', 'Does RO drinking water make sense for you?')
def _(d):
    d.decision([('A test shows lead, arsenic, nitrate, PFAS or high fluoride?', 'RO is a strong choice. Check the certified claim.', 'green'), ('On a medical diet, or mixing baby formula?', 'Ask the doctor which water to use.', 'amber'),
                ('Low in calcium or magnesium in your diet?', 'RO is fine with a mineral cartridge or better food sources.', 'sky'), ('You dislike the taste of your tap water?', 'Try carbon first. It costs less and keeps the minerals.', 'sky')], ('Tested tap water is already a good choice.', 'green'))


@diagram('well-pump-check-valve-location', 'Where the check valve sits')
def _(d):
    def draw(x, y):
        g, h = ground(x, y + 130, 470, [('', 420, C['soil'])])
        o = g + rect(x + 90, y + 92, 84, 440, '#E2E8F0', C['ink'], 2.5, 4) + rect(x + 100, y + 104, 64, 418, '#F8FAFC') + water(x + 100, y + 300, 64, 222) + rect(x + 84, y + 80, 96, 16, C['teal'], C['ink'], 2, 4)
        o += tube([(x + 132, y + 420), (x + 132, y + 190), (x + 330, y + 190), (x + 330, y + 70), (x + 372, y + 70)], BLUE, 11)
        o += rect(x + 114, y + 432, 36, 82, '#64748B', C['ink'], 2, 8) + rect(x + 112, y + 392, 40, 38, C['accent'], C['ink'], 2.5, 6) + f'<path d="M{x+132} {y+424} v-20 m-9 9 l9 -10 l9 10" fill="none" stroke="{C["ink"]}" stroke-width="3.5"/>'
        o += rect(x + 340, y + 54, 34, 32, C['accent'], C['ink'], 2.5, 6) + f'<path d="M{x+346} {y+70} h20 m-8 -8 l9 8 l-9 8" fill="none" stroke="{C["ink"]}" stroke-width="3"/>'
        o += tube([(x + 374, y + 70), (x + 424, y + 70)], BLUE, 11) + tank_v(x + 400, y + 14, 62, 112, [(0.45, C['water'])])
        for tx, ty, ly, s in ((374, 58, 20, 'Second check valve before the tank, where code or the installer calls for it'), (150, 190, 130, 'Pitless adapter, below the frost line'), (164, 300, 206, 'Lowest pumping water level (drawdown)'),
                              (152, 410, 290, 'Main check valve: at the pump or within 25 feet of it, below the drawdown level'), (150, 474, 420, 'Submersible pump and motor')):
            b, hh = tblock(x + 500, y + ly, s, 236, 18, 600, C['navy'])
            o += leader(x + tx, y + ty, x + 492, y + ly + hh / 2 + 3) + b
        return o
    d.figure(550, draw)
    d.note('Spring-loaded valves only. Swing-type check valves should never be used with a submersible pump (Franklin Electric).', 'amber', '!')


@diagram('well-check-valve-or-something-else', 'Pressure drops with no water running?')
def _(d):
    d.decision([('Pressure holds when you close the valve after the tank?', 'The leak is in the house. Check toilets first.', 'sky'), ('Pump clicks on and off fast only while water runs?', 'Look at the pressure tank’s air charge.', 'amber'),
                ('Wet ground between the well and the house?', 'The buried line may be leaking.', 'red'), ('You hear water running back in the well?', 'Check valve or drop pipe. Call a well contractor.', 'red')], ('Still unsure: a contractor can pressure-test the line.', 'gray'))


@diagram('small-septic-tank-minimums', 'Smallest tank for a two-bedroom home')
def _(d):
    bars(d, [('Maine', 750, '750 gal', C['waterd']), ('Model code (IPSDC)', 750, '750 gal', C['waterd']), ('Washington', 900, '900 gal', C['sky']), ('Minnesota', 1000, '1,000 gal', C['teal']), ('Nevada', 1000, '1,000 gal', C['teal'])], 1120,
         'State minimums from the rules named on this page. Your county may ask for more. Your permit decides.', 210)


@diagram('small-septic-tank-holding-time', 'How long water stays in the tank')
def _(d):
    d.formula([('tank gallons', 'liquid capacity'), '÷', ('gallons a day', 'household use'), '=', ('days to settle', '')])
    d.heading('At 200 gallons a day')
    bars(d, [('500 gal, clean', 2.5, '2.5 days', C['waterd']), ('500 gal, one-third full of solids', 1.67, '1.7 days', '#F2B8A0'), ('1,000 gal, clean', 5, '5 days', C['teal']), ('1,000 gal, one-third full of solids', 3.33, '3.3 days', C['accent'])], 5.8)


@diagram('refrigerator-filter-200-gallon-life', 'How long 200 gallons lasts')
def _(d):
    bars(d, [('1 gallon a day', 183, '6 months (time limit)', C['teal']), ('1.5 gallons a day', 133, '133 days', C['sky']), ('2 gallons a day', 100, '100 days', C['accent']), ('3 gallons a day', 67, '67 days', '#F2B8A0')], 250,
         'Change the filter at 200 gallons or 6 months, whichever comes first. Count ice as well as water.', 190)


@diagram('amana-filter-change-steps', 'Changing the filter')
def _(d):
    d.steps([('Check the number', 'New and old cartridge numbers should match.'), ('Release the old filter', 'Turn, pull or press the button, depending on the model. Hold a towel under it.'), ('Take the cap off the new one', 'Check that the O-rings are clean and in place.'),
             ('Push in until it locks', 'Never force it. If it will not lock, it is the wrong filter.'), ('Flush, then reset the light', 'Run the gallons your manual gives. Throw away the first batch of ice.')])


@diagram('arsenic-filter-choice', 'Choosing arsenic treatment')
def _(d):
    d.decision([('Total arsenic not tested by a certified lab yet?', 'Test first. Include iron, pH and arsenic form.', 'amber'), ('Mostly arsenic III?', 'Oxidize it first, then RO or iron media.', 'amber'), ('High iron as well?', 'An oxidizing iron filter can take out both. Have it designed.', 'sky'),
                ('Only worried about drinking and cooking?', 'RO at the kitchen tap, certified for arsenic.', 'green')], ('Whole house: two media tanks in a row, with a test tap between.', 'sky'))


@diagram('arsenic-iii-to-v-before-ro', 'Turning arsenic III into arsenic V')
def _(d):
    d.chain([('Well water with arsenic III', 'no electric charge, slips through RO'), ('Chlorine feed and contact time', 'changes III into V'), ('Carbon filter', 'removes chlorine that would harm the membrane'), ('Reverse osmosis', 'holds back arsenic V'), ('Lab test of the treated water', 'the only proof')])


@diagram('fluoride-removal-methods-chart', 'What lowers fluoride?')
def _(d):
    d.table(['Method', 'Lowers fluoride?', 'Note'], [['Reverse osmosis', 'yes', 'NSF/ANSI 58 claim'], ['Distillation', 'yes', 'Slow, uses power'], ['Activated alumina', 'yes', 'Best slightly acidic; wears out'], ['Bone char', 'yes', 'Quality varies'], ['Special-media pitcher', 'some', 'Ask for the NSF/ANSI 53 fluoride claim'],
             ['Standard carbon pitcher', 'no', 'Taste and chlorine'], ['Softener', 'no', 'Hardness only'], ['Boiling', 'no', 'Raises it slightly'], ['UV light', 'no', 'Germs only']], [1.2, 0.9, 1.4], size=19)


@diagram('fluoride-after-ro-example', 'Fluoride left after reverse osmosis')
def _(d):
    d.formula([('start level', 'mg/L'), '×', ('1 − reduction', '0.19 at 81%'), '=', ('what is left', 'mg/L')])
    d.table(['Starting water', 'After 81% reduction', 'After 90% reduction'], [['0.7 mg/L (adjusted city water)', '0.13 mg/L', '0.07 mg/L'], ['2.0 mg/L', '0.38 mg/L', '0.20 mg/L'], ['5.0 mg/L (high well)', '0.95 mg/L', '0.50 mg/L']], [1.3, 1, 1], size=19)
    d.note('81% is the least a certified system must show: 8.0 mg/L down to 1.5 mg/L. A lab test shows what yours really does.', 'sky', 'i')


@diagram('water-treatment-chemicals-by-problem', 'Problem, chemical, and what comes after')
def _(d):
    d.table(['Problem', 'Chemical fed', 'What must follow'], [['Bacteria', 'Chlorine', 'Contact tank; repair the well too'], ['Iron, manganese', 'Chlorine or peroxide', 'Contact tank and filter'], ['Sulfur smell', 'Chlorine or peroxide', 'Carbon filter'], ['Low pH', 'Soda ash', 'Mixing time; pH test'],
             ['Tired greensand', 'Permanganate', 'Rinse to drain'], ['A little iron or scale', 'Polyphosphate', 'Nothing is removed']], [1, 1.1, 1.4])
    d.note('Never mix chemicals. Chlorine and acid make toxic gas. Let a water professional set the dose.', 'red', '!')


@diagram('chemical-feed-system-layout', 'A chemical feed system on a well')
def _(d):
    def draw(x, y):
        o = tube([(x, y + 120), (x + 330, y + 120)], BLUE, 12) + tube([(x + 420, y + 120), (x + 520, y + 120)], BLUE, 12) + tube([(x + 596, y + 120), (x + INNER - 30, y + 120)], BLUE, 12) + arrow(x + INNER - 34, y + 120, x + INNER, y + 120, '#0369A1', 5)
        o += rect(x + 80, y + 210, 110, 120, '#FFF7D6', C['ink'], 2, 10) + rect(x + 83, y + 256, 104, 71, '#FDE68A', None, 0, 8) + rect(x + 96, y + 172, 78, 42, '#334155', C['ink'], 2, 6) + text(x + 135, y + 199, 'Pump', 15, 700, '#fff', 'middle')
        o += tube([(x + 174, y + 190), (x + 222, y + 190), (x + 222, y + 126)], '#FACC15', 5)
        o += tank_v(x + 330, y + 34, 92, 250, [(1, C['water'])]) + tank_v(x + 516, y + 34, 82, 250, [(0.6, '#CBB994'), (0.4, C['water'])])
        o += text(x, y + 98, 'From the well', 17, 600, C['navy']) + lab(x + 135, y + 340, 'Feed pump and solution tank', 180) + lab(x + 376, y + 300, 'Contact tank: gives the chemical time to work', 170) + lab(x + 557, y + 300, 'Filter catches the particles', 150) + text(x + INNER, y + 98, 'To the house', 17, 600, C['navy'], 'end')
        return o
    d.figure(388, draw)
    d.note('The feed pump runs only when the well pump runs, so the dose follows the flow.', 'sky', 'i')


@diagram('propane-tank-water-heater-power-vent', 'A power-vented propane water heater')
def _(d):
    def draw(x, y):
        o = rect(x + 520, y, 26, 400, 'url(#concV)', C['ink'], 2) + f'<rect x="{x}" y="{y+400}" width="{INNER}" height="14" fill="url(#concH)" stroke="#334155" stroke-width="1.4"/>'
        o += rect(x + 200, y + 110, 180, 280, '#D9E1E8', C['ink'], 2.5, 22) + rect(x + 216, y + 126, 148, 186, '#F6C9A8', C['ink'], 1.8, 12) + rect(x + 280, y + 126, 20, 204, '#94A3B8', C['ink'], 1.8)
        o += rect(x + 216, y + 330, 148, 48, '#1E293B', C['ink'], 1.8, 6) + ''.join(f'<path d="M{fx} {y+370} q-9 -14 0 -30 q9 16 0 30z" fill="#38BDF8"/>' for fx in range(x + 240, x + 350, 20))
        o += rect(x + 244, y + 62, 92, 50, '#475569', C['ink'], 2, 8) + circle(x + 272, y + 87, 16, '#CBD5E1') + text(x + 312, y + 92, 'Fan', 15, 700, '#fff', 'middle')
        o += tube([(x + 336, y + 82), (x + 570, y + 82)], '#F1F5F9', 18) + arrow(x + 580, y + 82, x + 622, y + 82, C['muted'], 4)
        o += rect(x + 610, y + 300, 116, 90, '#F8FAFC', C['ink'], 2.5, 40) + text(x + 668, y + 351, 'LP tank', 17, 700, C['navy'], 'middle') + rect(x + 646, y + 268, 46, 32, C['accent'], C['ink'], 2, 5)
        o += tube([(x + 646, y + 284), (x + 440, y + 284), (x + 440, y + 354), (x + 382, y + 354)], '#FACC15', 7) + rect(x + 176, y + 336, 30, 38, C['ink'], C['ink'], 1, 5)
        o += rect(x + 60, y + 214, 34, 48, '#fff', C['ink'], 2, 5) + circle(x + 71, y + 238, 3, C['ink']) + circle(x + 83, y + 238, 3, C['ink']) + f'<path d="M{x+94} {y+238} H{x+160} V{y+82} H{x+244}" fill="none" stroke="{C["ink"]}" stroke-width="3"/>'
        o += text(x + 372, y + 58, 'Plastic vent pipe', 17, 600, C['navy']) + lab(x + 668, y + 100, 'Exhaust leaves through the wall', 130) + lab(x + 77, y + 270, 'Outlet: no power, no hot water', 130) + lab(x + 90, y + 340, 'Gas control valve', 130) + text(x + 566, y + 262, 'Regulator', 17, 600, C['navy']) + lab(x + 450, y + 230, 'Gas line', 100)
        return o
    d.figure(414, draw)
    d.note('Propane is heavier than air and collects low. Smell gas? Leave, then call your supplier or 911 from outside.', 'red', '!')


@diagram('propane-water-heater-fuel-use', 'How much propane a day?')
def _(d):
    d.heading('1. Heat needed')
    d.formula([('60 gal', 'hot water a day'), '×', ('8.34', 'pounds a gallon'), '×', ('70°F', 'temperature rise'), '=', ('35,028 BTU', '')])
    d.heading('2. Allow for losses')
    d.formula([('35,028', 'BTU'), '÷', ('0.68', 'efficiency (UEF)'), '=', ('51,512 BTU', 'burned a day')])
    d.heading('3. Turn it into propane')
    d.formula([('51,512', 'BTU'), '÷', ('91,500', 'BTU in a gallon'), '=', ('0.56 gal', 'a day, about 17 a month')])


@diagram('well-pump-total-head', 'What “total head” adds up to')
def _(d):
    def draw(x, y):
        g, h = ground(x, y + 150, INNER, [('', 330, C['soil'])])
        o = g + house(x + 400, y + 6, 250, 146, door=False, plain=True) + rect(x + 110, y + 110, 76, 360, '#E2E8F0', C['ink'], 2.5, 4) + rect(x + 119, y + 120, 58, 342, '#F8FAFC') + water(x + 119, y + 330, 58, 132) + rect(x + 104, y + 98, 88, 15, C['teal'], C['ink'], 2, 4)
        o += tube([(x + 148, y + 390), (x + 148, y + 208), (x + 470, y + 208), (x + 470, y + 112)], BLUE, 10) + rect(x + 131, y + 392, 34, 62, '#64748B', C['ink'], 2, 8)
        o += tank_v(x + 448, y + 66, 46, 80, [(0.5, C['water'])]) + circle(x + 552, y + 104, 36, '#FFFFFF', C['ink'], 3) + text(x + 552, y + 104, '50', 22, 700, C['navy'], 'middle') + text(x + 552, y + 124, 'psi', 16, 600, C['muted'], 'middle')
        o += f'<path d="M{x+70} {y+154} V{y+328} M{x+58} {y+154} h24 M{x+58} {y+328} h24" stroke="{C["red"]}" stroke-width="3.5"/>'
        o += badge(x + 34, y + 240, 1, r=17) + badge(x + 420, y + 170, 2, r=17) + badge(x + 610, y + 106, 3, r=17) + badge(x + 310, y + 240, 4, r=17)
        for k, (n, s) in enumerate(((1, 'Lift from the pumping water level: 120 ft'), (2, 'Rise from the ground to the tank: 10 ft'), (3, 'Pressure: 50 psi × 2.31 = 115 ft'), (4, 'Pipe friction: 10 ft'))):
            o += rect(x + 236, y + 288 + k * 44, 476, 38, '#FFFFFF', None, 0, 8) + badge(x + 256, y + 307 + k * 44, n, r=14) + text(x + 280, y + 313 + k * 44, s, 18, 600, C['navy'])
        return o
    d.figure(480, draw)
    d.formula([('120', 'lift'), '+', ('10', 'rise'), '+', ('115', 'pressure'), '+', ('10', 'friction'), '=', ('255 ft', 'total head')])


@diagram('half-hp-vs-one-hp-pump-output', '1/2 hp and 1 hp: what they deliver')
def _(d):
    bars(d, [('1/2 hp: 80 ft at 50 psi', 6, '6 gpm', C['waterd']), ('1/2 hp: 100 ft at 40 psi', 7, '7 gpm', C['waterd']), ('1 hp: 200 ft at 40 psi', 10, '10 gpm', C['teal']), ('1 hp: 100 ft at 50 psi', 12, '12 gpm', C['teal'])], 13.5,
         'Red Lion RL12G05 and RL12G10. Shut-off head, where flow stops: 212 ft for the 1/2 hp and 434 ft for the 1 hp.')


@diagram('office-water-filtration-options', 'Office water: four common setups')
def _(d):
    d.table(['Setup', 'Water line?', 'Drain?', 'Cold water?'], [['Under-sink filter and tap', 'yes', 'no', 'no'], ['Bottleless cooler', 'yes', 'some', 'yes'], ['Bottle filling station', 'yes', 'yes', 'yes'], ['Reverse osmosis unit', 'yes', 'yes', 'some'], ['Delivered bottles', 'no', 'no', 'yes']], [1.6, 0.9, 0.8, 0.9], size=19)
    d.note('Yellow marks mean it depends on the model. Coolers with a drip-tray drain, for example, need a drain line.', 'gray', 'i')


@diagram('school-lead-sampling-steps', 'Testing school taps for lead')
def _(d):
    d.steps([('Map every tap', 'Give each drinking and cooking outlet its own number.'), ('Let water sit 8 to 18 hours', 'Overnight on a normal school day works.'), ('Fill a 250 mL bottle', 'First water out, before anyone uses the tap.'), ('Send it to a certified lab', 'Record results tap by tap.'),
             ('Turn off high taps', 'Then replace the part, add a certified filter, or remove the tap.'), ('Share the results', 'Tell staff and families what you found and did.')])


@diagram('tankless-heater-water-protection-layout', 'Protecting a tankless water heater')
def _(d):
    def draw(x, y):
        o = tube([(x, y + 90), (x + 420, y + 90), (x + 420, y + 330), (x + 580, y + 330), (x + 580, y + 252)], BLUE, 11)
        o += housing(x + 90, y + 78, '#F1F5F9', 120, 70) + tank_v(x + 250, y + 40, 76, 210, [(0.55, C['accent']), (0.45, C['water'])])
        o += rect(x + 540, y + 20, 150, 232, '#F8FAFC', C['ink'], 2.5, 12) + ''.join(f'<path d="M{fx} {y+214} q-9 -14 0 -30 q9 16 0 30z" fill="{C["accent"]}"/>' for fx in range(x + 580, x + 660, 18)) + f'<path d="M{x+566} {y+150} h98 v-22 h-98 v-22 h98 v-22 h-98" fill="none" stroke="{WARM}" stroke-width="8" stroke-linejoin="round"/>'
        o += tube([(x + 654, y + 252), (x + 654, y + 330), (x + INNER, y + 330)], WARM, 11) + ''.join(rect(vx, y + 280, 28, 24, C['accent'], C['ink'], 2, 4) for vx in (x + 566, x + 640))
        o += lab(x + 125, y + 238, 'Sediment filter: sand and rust', 150) + lab(x + 288, y + 262, 'Softener: hardness', 130) + lab(x + 614, y + 46, 'Heat exchanger', 140, 16) + text(x + 496, y + 380, 'Isolation valves for flushing', 17, 600, C['navy']) + text(x, y + 68, 'Cold in', 17, 700, '#0369A1') + text(x + 676, y + 316, 'Hot', 17, 700, C['red'])
        return o
    d.figure(388, draw)


@diagram('tankless-heater-hardness-scale', 'Hardness and your tankless heater')
def _(d):
    d.scale([('Low scale risk. Clean the inlet screen and flush as the manual says', '0–4 gpg', '#BBE7CC'), ('Inside most makers’ limits. Flush yearly; one A. O. Smith model stops at 7 in homes', '4–7 gpg', '#DDEFA8'), ('Near the limit. Flush more often and think about treatment', '7–12 gpg', '#FCE08B'),
             ('Above the limit in Rinnai, Navien, Noritz and Rheem documents. Treat the water', 'over 12 gpg', '#F6B8A6')], '1 grain per gallon (gpg) = 17.1 mg/L, so 12 gpg is about 205 mg/L.')


@diagram('sodium-in-softened-water-by-hardness', 'Sodium from two liters of softened water')
def _(d):
    bars(d, [('5 gpg hardness', 80, '80 mg', C['waterd']), ('10 gpg', 160, '160 mg', C['waterd']), ('15 gpg', 240, '240 mg', C['sky']), ('20 gpg', 320, '320 mg', C['sky']), ('30 gpg', 480, '480 mg', C['teal']), ('Daily limit in U.S. guidance', 2300, '2,300 mg', C['accent'])], 2500,
         'Added sodium only. Whatever was in the water before softening comes on top.', 270)


@diagram('softened-water-drinking-choices', 'Three ways to keep a low-sodium tap')
def _(d):
    def draw(x, y):
        o = tube([(x, y + 70), (x + 160, y + 70)], BLUE, 11) + tube([(x + 90, y + 70), (x + 90, y + 300), (x + 330, y + 300), (x + 330, y + 250)], BLUE, 9)
        o += tank_v(x + 160, y + 20, 74, 190, [(0.55, C['accent']), (0.45, C['water'])]) + tube([(x + 234, y + 70), (x + 700, y + 70)], '#A7C7E7', 11)
        o += f'<rect x="{x+290}" y="{y+236}" width="446" height="14" fill="url(#concH)" stroke="#334155" stroke-width="1.2"/>' + faucet(x + 330, y + 238, 80, 92) + faucet(x + 610, y + 238, 70, 92)
        o += tube([(x + 560, y + 70), (x + 560, y + 300)], '#A7C7E7', 7) + rect(x + 536, y + 268, 48, 60, '#E2E8F0', C['ink'], 2, 8) + text(x + 560, y + 304, 'RO', 18, 700, C['navy'], 'middle') + tube([(x + 584, y + 298), (x + 610, y + 298), (x + 610, y + 250)], '#7DD3FC', 5)
        o += rect(x + 26, y + 282, 30, 26, C['accent'], C['ink'], 2, 4) + tube([(x + 90, y + 296), (x + 56, y + 296)], BLUE, 9)
        o += lab(x + 197, y + 214, 'Softener', 120) + badge(x + 370, y + 284, 1, r=17) + badge(x + 650, y + 284, 2, r=17) + badge(x + 40, y + 256, 3, r=17) + text(x + 300, y + 52, 'Softened water to the house', 17, 600, C['muted'])
        return o
    d.figure(336, draw)
    d.cards([dict(title='1  Unsoftened kitchen cold', text='A branch taken before the softener.', tone='sky'), dict(title='2  Reverse osmosis tap', text='Takes out most of the sodium.', tone='green'), dict(title='3  Outside or basement tap', text='Hard water for plants, pets or drinking.', tone='sky')], cols=1)


@diagram('three-stage-filter-flow', 'Three stages, three jobs')
def _(d):
    def draw(x, y):
        o = tube([(x, y + 62), (x + INNER - 30, y + 62)], BLUE, 13) + arrow(x + INNER - 34, y + 62, x + INNER, y + 62, '#0369A1', 5)
        for i, (t, s, col) in enumerate((('1  Sediment', 'Sand, silt and rust. 5 to 20 micron.', '#F8FAFC'), ('2  Carbon', 'Chlorine taste, smell and some chemicals.', '#1E293B'), ('3  Your choice', 'Finer carbon, lead or iron media. Pick it from your water test.', C['accent']))):
            cx = x + 120 + i * 248
            o += housing(cx - 50, y + 48, col, 170, 100) + lab(cx, y + 262, t, 200, 21, 700, C['teal']) + lab(cx, y + 292, s, 206, 17, 400, C['ink'])
        return o
    d.figure(366, draw)
    d.note('Coarse to fine. Carbon placed first clogs with sand and is wasted.', 'amber', '!')


@diagram('three-stage-filter-yearly-cost', 'Working out the yearly cost')
def _(d):
    d.table(['Stage', 'Price each', 'Changes a year', 'Yearly'], [['Sediment', '$15', '4', '$60'], ['Carbon', '$40', '2', '$80'], ['Third stage', '$60', '1', '$60'], ['Total', '', '', '$200']], [1.2, 1, 1.2, 0.9], size=20)
    d.note('Round prices used only to show the arithmetic. Put in the prices and intervals for your own cartridges.', 'gray', 'i')


@diagram('micron-size-chart', 'How big is a micron?')
def _(d):
    import math
    def draw(x, y):
        px = lambda v: x + 40 + (math.log10(1000) - math.log10(v)) / 4 * 660
        o = f'<path d="M{x+20} {y+176} H{x+724}" stroke="{C["ink"]}" stroke-width="3"/>'
        for v, t in ((1000, '1,000'), (100, '100'), (10, '10'), (1, '1'), (0.1, '0.1')):
            o += f'<path d="M{px(v):.0f} {y+168} v16" stroke="{C["ink"]}" stroke-width="3"/>' + text(px(v), y + 206, t, 17, 700, C['navy'], 'middle')
        for a, b, t, col, row in ((1000, 62, 'Sand', '#E2C08D', 0), (62, 4, 'Silt', '#CDB58E', 0), (4, 0.1, 'Clay', '#B9A58A', 0), (90, 50, 'Hair', '#8B5E3C', 1), (15, 8, 'Giardia', '#7DD3FC', 1), (6, 4, 'Crypto', '#38BDF8', 2), (3, 0.3, 'Most bacteria', '#A78BFA', 1)):
            X = px(a); w = px(b) - X
            o += rect(X, y + 120 - row * 52, w, 26, col, C['ink'], 1.5, 6)
            o += text(X + w / 2, y + 114 - row * 52, t, 17, 600, C['navy'], 'middle')
        for v, t in ((50, '50'), (20, '20'), (5, '5'), (1, '1')):
            o += f'<path d="M{px(v):.0f} {y+226} V{y+252}" stroke="{C["teal"]}" stroke-width="4"/>' + circle(px(v), y + 270, 20, C['teal']) + text(px(v), y + 276, t, 17, 700, '#fff', 'middle')
        o += text(x + 20, y + 276, 'Filters', 17, 700, C['teal']) + text(x + 724, y + 236, 'microns', 16, 600, C['muted'], 'end')
        return o
    d.figure(296, draw)
    d.note('A filter stops particles larger than its number. Viruses, salt and hardness minerals are far smaller than this whole chart.', 'sky', 'i')


@diagram('nominal-vs-absolute-micron', 'Two filters, both marked “5 micron”')
def _(d):
    def panel(passed, s, col):
        def draw(x, y, w):
            o = ''
            for i in range(40):
                o += circle(x + 40 + (i % 10) * 30, y + 14 + (i // 10) * 24, 7, '#B8A07E')
            o += rect(x + 20, y + 112, w - 40, 26, 'url(#hatch)', C['ink'], 2, 5)
            for i in range(passed):
                o += circle(x + 62 + i * 50, y + 166 + (i % 2) * 14, 7, '#B8A07E')
            return o + tblock(x + 18, y + 200, s, w - 36, 18, 600, col)[0]
        return draw
    two_panel(d, 300, [('Nominal', panel(6, 'Stops about 85% of particles at that size. About 6 of 40 get through. Fine for grit.', '#B45309')), ('Absolute', panel(0, 'Stops about 99.9%. About 1 in 1,000 gets through. Needed for parasites.', '#15803D'))])
    d.note('No word on the box? Assume nominal. Figures: University of Nebraska–Lincoln Extension.', 'gray', 'i')


@diagram('softener-drain-line-air-gap', 'The air gap: right and wrong')
def _(d):
    def panel(ok):
        def draw(x, y, w):
            cx = x + 130
            end = y + 98 if ok else y + 190
            o = rect(cx - 32, y + 146, 64, 170, '#F1F5F9', C['ink'], 2.5, 4) + rect(cx - 26, y + 236, 52, 78, '#B9C7A4')
            o += tube([(x + 20, y + 24), (cx, y + 24), (cx, end)], '#CBD5E1', 13)
            if ok:
                o += drops(cx, y + 122, 1) + f'<path d="M{cx+50} {y+100} V{y+144} M{cx+40} {y+100} h20 M{cx+40} {y+144} h20" stroke="{C["green"]}" stroke-width="3.5"/>' + text(cx + 72, y + 118, 'At least', 18, 700, '#15803D') + text(cx + 72, y + 142, '1-1/2 inches', 18, 700, '#15803D')
                s = 'The hose ends above the drain and is clamped in place. Drain water cannot be pulled back.'
            else:
                o += tblock(cx + 56, y + 168, 'Hose inside the drain', 120, 18, 700, '#B91C1C')[0]
                s = 'If pressure drops, dirty water can be sucked into the softener and your taps.'
            return o + mark(x + w - 34, y + 20, 'yes' if ok else 'no') + tblock(x + 18, y + 330, s, w - 36, 17, 500, C['ink'])[0]
        return draw
    two_panel(d, 420, [('Right', panel(True)), ('Wrong', panel(False))])


@diagram('softener-two-drain-lines', 'Two separate lines')
def _(d):
    d.table(['', 'Valve drain line', 'Brine tank overflow'], [['Starts at', 'Control valve', 'Side of the salt tank'], ['Pushed by', 'Water pressure', 'Gravity only'], ['Can go up?', 'yes', 'no'], ['When it flows', 'Every regeneration', 'Only if the tank overfills'], ['Air gap', 'yes', 'yes']], [0.9, 1.1, 1.2], size=19)
    d.note('Never join them. Pressurized rinse water would back up into the salt tank and onto the floor.', 'red', '!')


@diagram('well-water-vs-city-water-path', 'From the source to your tap')
def _(d):
    def train(items):
        def draw(x, y, w):
            o = ''
            for i, (a, s, col) in enumerate(items):
                yy = y + i * 90
                o += rect(x + 20, yy, w - 40, 64, col, C['ink'], 2, 10) + text(x + w / 2, yy + 27, a, 19, 700, C['navy'], 'middle') + text(x + w / 2, yy + 50, s, 16, 400, C['muted'], 'middle')
                if i < len(items) - 1:
                    o += arrow(x + w / 2, yy + 66, x + w / 2, yy + 87, C['teal'], 3)
            return o
        return draw
    y_, g_ = '#FEF3C7', '#DCFCE7'
    two_panel(d, 450, [('City water', train([('River, lake or wells', 'utility', g_), ('Treatment plant', 'utility: tests and disinfects', g_), ('Water mains', 'utility', g_), ('Your pipes', 'you', y_), ('Tap', 'you', y_)])),
                        ('Well water', train([('Aquifer', 'you: test it', y_), ('Well and pump', 'you', y_), ('Pressure tank', 'you', y_), ('Treatment, if needed', 'you', y_), ('Tap', 'you', y_)]))])
    d.legend([('Utility’s job', '#86EFAC'), ('Your job', '#FCD34D')])


@diagram('well-vs-city-what-to-check', 'Your yearly check')
def _(d):
    d.cards([dict(title='On a well', items=['Lab test: total coliform, nitrate, TDS, pH', 'Ask locally about arsenic, radon or other risks', 'Look at the cap and casing', 'Watch the pressure gauge', 'Test again after floods or repairs'], tone='amber'),
             dict(title='On city water', items=['Read the yearly water quality report', 'Look up your service line material', 'Test for lead if pipes are old', 'Change filters on time', 'Follow any boil-water notice'], tone='green')])
