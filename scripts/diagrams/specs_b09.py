"""Batch 9 diagrams: one new picture for each of the 30 pages deepened in the second batch of Dec 22, 2026."""
from reg import diagram
from lib import C, PAD, INNER, rect, circle, text, tblock, arrow, badge
from specs_b07 import bars

LOW, MID, TOP, HOT = C['waterd'], C['sky'], C['teal'], '#F2B8A0'


@diagram('home-filter-by-household', 'Where to start, by household')
def _(d):
    d.cards([dict(title='Renter, city water', items=['Certified pitcher or faucet filter', 'Takes minutes, leaves no holes'], tone='sky'), dict(title='Owner, chlorine smell', items=['Whole-house carbon', 'Or one kitchen filter'], tone='teal'),
             dict(title='Home built before 1986', items=['Test for lead first', 'NSF/ANSI 53 filter at the tap'], tone='red'), dict(title='Private well', items=['Yearly lab test', 'Sediment filter, then what the test calls for'], tone='amber'),
             dict(title='Nitrate or arsenic found', items=['Reverse osmosis at the kitchen sink', 'Retest after installation'], tone='purple'), dict(title='White scale everywhere', items=['Water softener', 'RO tap if you want low sodium'], tone='green')])


@diagram('free-water-test-red-flags', 'At the kitchen table: should you wait?')
def _(d):
    d.decision([('Is a health claim made with no lab report?', 'Wait. Lead, arsenic and germs need a laboratory.', 'red'), ('Did drops or rods turn your water brown?', 'Wait. That shows ordinary minerals or dissolving metal.', 'red'),
                ('Is the price good “today only”?', 'Wait. Ask for it in writing for 30 days.', 'amber'), ('Is there no model number or certification?', 'Wait. You cannot check the claim.', 'amber'),
                ('Is the total of all payments missing?', 'Wait. Ask for cash price and full loan cost.', 'amber')], ('None of these? Still compare it with two other quotes.', 'green'))


@diagram('softener-repair-decision', 'My softener is not softening')
def _(d):
    d.decision([('Is the bypass open or half turned?', 'Put it fully in service and retest.', 'green'), ('Is there a hollow crust in the salt?', 'Salt bridge. Break it gently with a wooden stick.', 'green'),
                ('Is the clock wrong or the display blank?', 'Reset the time and hardness. Check the outlet.', 'green'), ('Does the brine level stay the same in a manual cycle?', 'Clogged injector or brine line.', 'amber'),
                ('Does water run to the drain without stopping?', 'Worn seals or stuck piston. Bypass it and call.', 'red')], ('All fine, but water is hard: suspect the resin.', 'gray'))


@diagram('softener-size-by-people-and-hardness', 'Grains to remove in a week')
def _(d):
    rows = []
    for g in (10, 15, 20, 25):
        rows.append([f'{g} gpg'] + [f'{p * 75 * g * 7:,}' for p in (2, 4, 6)])
    d.table(['Hardness', '2 people', '4 people', '6 people'], rows, [1, 1, 1, 1], size=20)
    d.formula([('people', ''), '×', ('75 gal', 'a day'), '×', ('gpg', 'hardness'), '×', ('7', 'days')])
    d.note('Iron counts too: add about 5 gpg of hardness for each 1 ppm of iron.', 'amber')


@diagram('under-sink-filter-fit-check', 'Measure these five before you buy')
def _(d):
    d.cards([dict(title='1. Height', text='Filter height plus the drop needed to remove a cartridge.', tone='teal'), dict(title='2. Valve', text='Cold shut-off valve that closes fully and has a thread for the adapter.', tone='sky'),
             dict(title='3. Faucet hole', text='A spare hole or soap dispenser opening for the drinking tap.', tone='purple'), dict(title='4. Moving parts', text='Pull-down hose, bins and disposal must not hit the filter.', tone='amber'),
             dict(title='5. Wall', text='Solid cabinet wall for screws. Particle board needs short, wide screws.', tone='gray'), dict(title='Bonus: leak alarm', text='A small battery alarm on the cabinet floor.', tone='green')])


@diagram('hardness-drop-test-steps', 'Drop test, step by step')
def _(d):
    d.steps([('Rinse and fill', 'Run the cold tap for 2 minutes. Rinse the tube twice, fill to the line.'), ('Add the buffer and indicator', 'Hard water turns red or pink in most kits.'), ('Add one drop, swirl, count', 'Hold the bottle straight up.'),
             ('Stop when the color stays blue', 'Do not count drops after the change.'), ('Multiply', 'Use the factor on your kit. Often 1 drop = 1 grain per gallon.'), ('Repeat', 'Two tests should agree within one drop.')], tone='sky')


@diagram('tds-meter-factor-comparison', 'One glass of water, three readings')
def _(d):
    bars(d, [('Meter using 0.5', 250, '250 ppm', LOW), ('Meter using 0.6', 300, '300 ppm', MID), ('Meter using 0.7', 350, '350 ppm', TOP)], 380,
         'All three measured the same 500 microsiemens. Compare readings only from the same meter.', 220)


@diagram('storage-tank-days-of-supply', 'How many days will it last?')
def _(d):
    bars(d, [('500 gallons', 500 / 240, '2 days', LOW), ('1,000 gallons', 1000 / 240, '4 days', MID), ('1,500 gallons', 1500 / 240, '6 days', TOP), ('2,500 gallons', 2500 / 240, '10 days', C['green'])], 11.6,
         'Four people using 60 gallons each a day (240 in total). Water in the tank only, with no well refill.', 220)


@diagram('shower-filter-expectations', 'What to expect from a shower filter')
def _(d):
    d.table(['Claim', 'Realistic?', 'Better answer'], [['Less chlorine smell', 'yes', 'NSF/ANSI 177 listing'], ['Removes chloramine', 'some', 'Whole-house catalytic carbon'], ['Softens water', 'no', 'Water softener'],
             ['Stops white spots', 'no', 'Softener, or a squeegee'], ['Cures eczema', 'no', 'Ask a doctor'], ['Makes well water safe', 'no', 'Disinfect the well or add UV']], [1.5, 0.8, 1.7], size=19)


@diagram('portable-filter-by-trip', 'Which filter for which trip?')
def _(d):
    d.cards([dict(title='Day hike', items=['Squeeze or bottle filter', 'Two tablets as backup'], tone='green'), dict(title='Group camp', items=['Gravity bag', 'Let muddy water settle first'], tone='teal'),
             dict(title='Travel, viruses possible', items=['Purifier, UV or tablets', 'Not a plain 0.1 micron filter'], tone='purple'), dict(title='Freezing nights', items=['Tablets or boiling', 'Keep the filter warm; ice ruins it'], tone='sky'),
             dict(title='Flood at home', items=['Stored water first', 'Boil clear water for germs'], tone='amber'), dict(title='Fuel, mine or algae water', items=['Do not use it', 'No portable filter makes it safe'], tone='red')])


@diagram('rv-water-pressure-scale', 'RV water pressure (psi)')
def _(d):
    d.scale([('Weak', 'under 40', C['water']), ('Comfortable', '40 – 55', '#86EFAC'), ('Near the limit', '55 – 60', C['accent']), ('Risk of leaks', 'over 60', '#FCA5A5')], 'Range suggested by Camping World. Your owner’s manual decides.')
    d.chain([('Spigot', 'Disinfect and run it'), ('Regulator', 'With a gauge'), ('Filter', 'Then the hose'), ('RV inlet', 'City water')])


@diagram('carbon-contact-time-examples', 'How long does water stay in the carbon?')
def _(d):
    d.formula([('bed volume', 'gallons'), '÷', ('flow', 'gallons a minute'), '=', ('contact time', 'minutes')])
    d.heading('A tank with 1.5 cubic feet of carbon (11.2 gallons)')
    d.table(['Flow', 'Contact time', 'In daily life'], [['3 gpm', '3.7 minutes', 'One shower'], ['5 gpm', '2.2 minutes', 'Shower and washer'], ['10 gpm', '1.1 minutes', 'Busy morning']], [0.8, 1.1, 1.4], size=20)


@diagram('pitcher-or-another-filter', 'Is a pitcher enough?')
def _(d):
    d.decision([('Did a test find nitrate, arsenic or germs?', 'Use reverse osmosis or disinfection instead.', 'red'), ('Is there lead, or a baby drinking formula?', 'Lead-certified under-sink filter or RO is safer to rely on.', 'amber'),
                ('Do you use more than 2 gallons a day?', 'Faucet or under-sink filter saves waiting.', 'sky'), ('Is the refrigerator already full?', 'Faucet or countertop filter.', 'sky')], ('Mostly taste, one to three people: a pitcher is a good choice.', 'green'))


@diagram('three-well-water-layouts', 'Three wells, three answers')
def _(d):
    d.heading('Hard water with a little iron')
    d.chain([('Sediment', 'Catches grit'), ('Softener', 'Rated for iron')])
    d.heading('High iron, sulfur smell and bacteria')
    d.chain([('Sediment', ''), ('Air filter', 'Iron and sulfur'), ('Softener', 'If hard'), ('UV', 'Last')])
    d.heading('Clear, soft water with nitrate')
    d.chain([('Reverse osmosis', 'Kitchen tap only. No whole-house tanks')])


@diagram('hard-soft-room-by-room', 'Hard or soft: who wins where?')
def _(d):
    d.table(['Place', 'Hard water', 'Soft water'], [['Shower and bath', 'no', 'yes'], ['Laundry and dishes', 'no', 'yes'], ['Water heater', 'no', 'yes'], ['Drinking', 'yes', 'some'], ['Garden and plants', 'yes', 'no'], ['Running cost', 'yes', 'some']], [1.6, 1, 1], size=20)
    d.note('A tick means the better choice for that place. Softened water adds a little sodium.', 'sky')


@diagram('septic-riser-two-barriers', 'Two barriers in a septic riser')
def _(d):
    def draw(x, y):
        o = rect(x, y + 62, INNER, 268, '#E9D9BD', None, r=0) + rect(x, y + 46, INNER, 18, '#A9CF8E', None, r=0)
        cx = x + 250
        # riser walls
        o += rect(cx - 92, y + 50, 14, 170, '#7D8B97', None, r=0) + rect(cx + 78, y + 50, 14, 170, '#7D8B97', None, r=0) + rect(cx - 78, y + 50, 156, 170, '#F4F7F9', None, r=0)
        # outer lid
        o += rect(cx - 104, y + 32, 208, 18, '#3F7D54', None, r=6) + circle(cx - 84, y + 41, 4, '#fff') + circle(cx + 84, y + 41, 4, '#fff')
        # screen
        o += rect(cx - 78, y + 112, 156, 8, C['accent'], None, r=0)
        for i in range(9):
            o += rect(cx - 72 + i * 17, y + 108, 4, 16, C['accent'], None, r=0)
        # tank
        o += rect(cx - 210, y + 220, 420, 16, '#97A3AD', None, r=0) + rect(cx - 78, y + 220, 156, 16, '#F4F7F9', None, r=0) + rect(cx - 210, y + 236, 420, 94, '#C9B48A', None, r=0) + rect(cx - 210, y + 236, 420, 26, '#F4F7F9', None, r=0)
        o += text(cx, y + 302, 'Septic tank', 19, 700, anchor='middle')
        lx = x + INNER - 250
        for yy, ty, n, t in ((41, 8, 'Outer lid', 'Screwed down, checked four times a year'), (115, 100, 'Safety screen', 'Catches a child, pet or adult if the lid fails'), (228, 206, 'Never enter', 'Call 911 for confined space rescue')):
            o += rect(lx - 14, y + ty - 4, 262, 78, '#fff', '#D5DEE5', 2, 12) + text(lx, y + ty + 22, n, 19, 800) + tblock(lx, y + ty + 28, t, 236, 16)[0]
        o += arrow(lx - 16, y + 41, cx + 108, y + 41, C['teal'], 3) + arrow(lx - 16, y + 124, cx + 84, y + 116, C['teal'], 3)
        return o
    d.figure(336, draw)


@diagram('ro-tank-size-and-refill', 'Hours to refill 3 gallons')
def _(d):
    bars(d, [('12 gallons a day', 6, '6 hours', HOT), ('25 gallons a day', 2.88, '2.9 hours', LOW), ('50 gallons a day', 1.44, '1.4 hours', MID), ('75 gallons a day', 0.96, '1 hour', TOP)], 6.9,
         'Real output in your home, not the number on the box. Cold water and low pressure slow it down.', 230)


@diagram('rainwater-system-levels', 'Three levels of rainwater collection')
def _(d):
    d.cards([dict(title='Rain barrel: 50 – 100 gallons', text='For pots and beds. Screen, tight lid and overflow hose. One afternoon of work.', tone='green'), dict(title='Garden tank: 500 – 5,000 gallons', text='For drip irrigation and washing. Needs a solid base, a filter and usually a pump. Ask about permits.', tone='sky'),
             dict(title='Whole house: 10,000 gallons and up', text='All household water. Needs design, filters, disinfection, regular lab tests and usually a permit.', tone='purple')], cols=1)


@diagram('basement-pump-out-time', 'How long will the pump need?')
def _(d):
    d.formula([('floor area', 'square feet'), '×', ('depth', 'inches'), '×', ('0.623', ''), '=', ('gallons', '')])
    d.heading('Example: 1,000 square feet, 6 inches deep = about 3,740 gallons')
    d.table(['Real pump flow', 'Time'], [['10 gallons a minute', 'About 6.2 hours'], ['20 gallons a minute', 'About 3.1 hours'], ['40 gallons a minute', 'About 1.6 hours']], [1.3, 1], size=20)
    d.note('Deep flood and soaked ground outside? Pump in stages. Emptying too fast can damage walls.', 'red')


@diagram('softener-salt-per-year-by-efficiency', 'Pounds of salt in a year')
def _(d):
    bars(d, [('2,000 grains per pound', 958, '958 lb', HOT), ('3,350 (NSF/ANSI 44)', 572, '572 lb', LOW), ('4,000 (California)', 479, '479 lb', MID), ('4,800 (low salt setting)', 399, '399 lb', TOP)], 1100,
         'For 350 gallons a day at 15 grains per gallon.', 270)


@diagram('septic-inspection-timeline', 'From offer to closing')
def _(d):
    d.steps([('Offer', 'Add a septic inspection with the tank opened, and enough days to do it.'), ('Records', 'Ask the county and the seller for permit, design and pumping receipts.'), ('Inspection day', 'Be there. Levels are measured before anything is pumped.'),
             ('Results', 'Sort findings: minor, moderate, serious.'), ('Decision', 'Repair, price cut, money held back, or walk away.'), ('Closing', 'Get receipts and permits for any repair in writing.')], tone='teal')


@diagram('rainwater-drinking-treatment-options', 'From roof to glass: two options')
def _(d):
    d.heading('Option A')
    d.chain([('First flush', 'Dirty water out'), ('NSF/ANSI 53', 'Certified filter'), ('Chlorine or UV', 'UV: Class A')])
    d.heading('Option B')
    d.chain([('First flush', 'Dirty water out'), ('3 – 5 micron', 'Sediment filter'), ('UV', 'Class A')])
    d.note('Based on Texas guidance for a single household, as summarized by EPA. Test the treated water regularly.', 'sky')


@diagram('toilet-base-leak-decision', 'Water around the toilet: where from?')
def _(d):
    d.decision([('Are there drops on the outside of the tank?', 'Condensation. Dry it and watch again.', 'sky'), ('Is the supply line or valve wet?', 'Tighten or replace the line.', 'green'),
                ('Is water running down from the tank bolts?', 'New bolt washers.', 'green'), ('Does it appear only after a flush?', 'Wax ring or flange. Stop using it and reseal.', 'amber'),
                ('Does the bowl rock, or is the floor soft?', 'Pull the toilet. Check flange and floor.', 'red')], ('Still unsure? Put colored toilet paper around the base and wait.', 'gray'))


@diagram('tap-water-safety-scorecard', 'City water: a ten-minute check')
def _(d):
    d.steps([('Find the yearly report', 'Search your utility’s name with “CCR” or “water quality report.”'), ('Look for violations', 'Any “yes” in the violation column? Read the note under the table.'), ('Check your service line', 'Ask the utility: lead, copper, galvanized or unknown?'),
             ('Think about your home', 'Built before 1986? Test the first water of the morning for lead.'), ('Sign up for alerts', 'Boil and do-not-drink notices by text or email.')], tone='teal')


@diagram('find-the-cleanout-steps', 'How to find your sewer cleanout')
def _(d):
    d.steps([('Start at the outside wall', 'Below the main roof vent, near a bathroom.'), ('Walk the line', 'Straight toward the street or the septic tank. Look for a 3 to 6 inch cap.'), ('Probe the plants', 'Mulch and shrubs often hide it.'),
             ('Look inside', 'Basement floor, or the lowest part of the drain stack.'), ('Ask', 'City sewer card, or a plumber with a camera and locator.'), ('Mark it', 'Photo, two measurements, cap kept at ground level.')], tone='green')


@diagram('countertop-filter-chooser', 'Which countertop filter?')
def _(d):
    d.decision([('Did a test find nitrate, arsenic or fluoride?', 'Countertop RO certified for it.', 'amber'), ('Do you have a pull-down faucet?', 'Gravity filter or countertop RO. No hookup.', 'sky'),
                ('Do you want filtered water in seconds?', 'Model that hooks to the faucet.', 'green'), ('Is lifting and pouring hard for you?', 'Avoid tall gravity tanks. Use a faucet model.', 'sky')], ('No counter space at all: faucet-mount or under-sink.', 'gray'))


@diagram('sink-clog-decision', 'Where is the clog?')
def _(d):
    d.decision([('Are other drains in the house slow too?', 'Main line or septic system. Stop running water.', 'red'), ('Does the disposal hum but not turn?', 'Switch it off at the breaker. Free the jam with its wrench.', 'amber'),
                ('Does the dishwasher empty into the sink?', 'Clog is past the shared pipe. Trap, then wall.', 'sky'), ('Are both bowls full?', 'Plunge with one side blocked, then clean the trap.', 'green')], ('Only slow: hot tap water, dish soap and a cleaned trap often do it.', 'gray'))


@diagram('tankless-ro-tds-creep', 'The first glass reads higher')
def _(d):
    bars(d, [('First cup after a night', 60, '60 ppm', HOT), ('After 10 seconds', 32, '32 ppm', LOW), ('After 30 seconds', 18, '18 ppm', MID), ('Running normally', 14, '14 ppm', TOP)], 72,
         'Numbers illustrate the pattern and are not from a test. The reading should fall and stay low.', 270)


@diagram('inline-filter-fridge-decision', 'Does my refrigerator need an inline filter?')
def _(d):
    d.decision([('Does the refrigerator have its own filter?', 'Usually no. Change that one on time instead.', 'gray'), ('Is it fed by a reverse osmosis system?', 'No.', 'gray'), ('Are you worried about lead?', 'Choose one with a lead claim under NSF/ANSI 53.', 'amber'),
                ('Is the ice small or slow already?', 'Fix pressure and the valve first. A filter adds resistance.', 'sky')], ('Ice maker with no filter: yes, a good use.', 'green'))


@diagram('hard-water-options-results', 'What will each option change?')
def _(d):
    d.table(['', 'Softener', 'Salt-free', 'RO tap', 'Descaling'], [['Scale in heater', 'yes', 'some', 'no', 'some'], ['White spots', 'yes', 'no', 'no', 'some'], ['Soap lather', 'yes', 'no', 'no', 'no'],
             ['Scale in kettle', 'yes', 'some', 'yes', 'some'], ['Lower minerals to drink', 'some', 'no', 'yes', 'no']], [1.6, 1, 1, 0.8, 1], size=18)
    d.note('A softener swaps hardness for sodium. An RO tap treats one faucet only.', 'sky')
