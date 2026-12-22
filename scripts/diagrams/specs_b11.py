"""Batch 11 diagrams: one new picture for each of the 30 pages deepened in the fourth batch of Dec 22, 2026."""
from reg import diagram
from lib import C, PAD, INNER, rect, circle, text, tblock, arrow, badge
from specs_b07 import bars

LOW, MID, TOP, HOT = C['waterd'], C['sky'], C['teal'], '#F2B8A0'
OKG, YEL, ORA, BAD = '#86EFAC', '#FDE68A', '#FDBA74', '#FCA5A5'


@diagram('water-test-fee-examples', 'One county’s fees for well tests')
def _(d):
    bars(d, [('Coliform bacteria', 25, '$25', LOW), ('Nitrate', 25, '$25', LOW), ('Both together', 50, '$50', MID), ('Arsenic', 39, '$39', TOP), ('Lead', 39, '$39', TOP), ('Manganese', 39, '$39', TOP)], 60,
         'Washington County, Minnesota, checked Dec 22, 2026. Ask your own county for its list.', 220)


@diagram('well-cap-measure-and-choose', 'Casing name and real outside size')
def _(d):
    d.table(['Casing name', 'Outside, steel or PVC', 'String around it'], [['4 inch', '4-1/2 in', '14-1/8 in'], ['5 inch', '5-9/16 in', '17-1/2 in'], ['6 inch', '6-5/8 in', '20-13/16 in'], ['8 inch', '8-5/8 in', '27-1/8 in']], [1, 1.4, 1.2], size=20)
    d.note('Also check: wire opening, screened vent, rubber gasket. Thin-wall casings can differ, so measure yours.', 'amber')


@diagram('well-quote-comparison', 'Compare three quotes, line by line')
def _(d):
    d.table(['Line', 'Ask for'], [['Price per foot', 'Drilling, casing and grout included?'], ['Expected depth', 'From neighbors’ well logs'], ['Stop point', 'Depth at which they must call you'], ['Little or no water', 'What you pay, and the options'], ['Pump and tank', 'Brand, size, depth, warranty'], ['Paperwork', 'Permit, well log, lab test'], ['Clean-up', 'Mud, ruts, lawn']], [1, 1.7], size=19)


@diagram('rv-tank-vs-septic-day', 'One dump compared with one day at home')
def _(d):
    bars(d, [('RV black tank', 35, '35 gal in about a minute', HOT), ('RV gray tank', 45, '45 gal in about a minute', LOW), ('Family of four, one day', 240, '240 gal over the whole day', TOP)], 420, 'It is the speed and the solids that hurt, more than the gallons. Open the valve slowly.', 220)


@diagram('birm-suitability-decision', 'Will Birm work here?')
def _(d):
    d.decision([('Is there a sulfur smell?', 'No Birm. Use air injection or greensand.', 'red'), ('Is the pH below 6.8?', 'Neutralizer first, then Birm.', 'amber'), ('Is there slime in the toilet tank?', 'Iron bacteria. Disinfect the well first.', 'red'),
                ('Is chlorine or polyphosphate fed upstream?', 'Choose another media.', 'red'), ('Is well flow too low to backwash?', 'Smaller twin tanks, or another media.', 'amber')], ('All “no”: Birm is a good candidate. Check oxygen too.', 'green'))


@diagram('service-line-scratch-test', 'What is my service line made of?')
def _(d):
    d.decision([('Does a magnet stick?', 'Galvanized steel. Can hold lead if a lead line was ever upstream.', 'amber'), ('Shiny silver when scratched, and soft?', 'Lead. Call your utility and use filtered water.', 'red'),
                ('Color of a penny when scratched?', 'Copper. Look for old solder at joints.', 'green'), ('Smooth, light, blue, black or white?', 'Plastic.', 'green')], ('Not sure? Send a photo to your utility.', 'gray'))


@diagram('drain-field-or-something-else', 'Is it really the drain field?')
def _(d):
    d.decision([('Is only one fixture slow?', 'Clog in that pipe.', 'green'), ('Is the tank level normal?', 'Clog between the house and the tank.', 'green'), ('Is the outlet filter dirty?', 'Have it cleaned, then watch.', 'green'),
                ('Is there a pump, and is its alarm on?', 'Pump, float or power.', 'amber'), ('Is one trench wet and the others dry?', 'Distribution box or a crushed pipe.', 'amber')], ('Tank refills to above the outlet after pumping: the field.', 'red'))


@diagram('well-pump-restart-steps', 'Restart after a power cut')
def _(d):
    d.steps([('Wait 5 minutes', 'Turn off the water heater’s breaker.'), ('Reset the pump breaker once', 'Fully off, then on.'), ('Watch the gauge', 'It should climb within 1 to 2 minutes.'), ('Still near zero?', 'Breaker off. Stop and call a well contractor.'),
             ('Pressure back?', 'Open a cold tap and let the air out.'), ('Water runs clear', 'Turn the water heater back on.')], tone='sky')


@diagram('ro-membrane-or-tank-decision', 'Membrane, tank or something else?')
def _(d):
    d.decision([('Are the filters over a year old?', 'Change them first and test again.', 'green'), ('Is TDS removal under about 80%?', 'New membrane.', 'red'), ('Does water come out of the air valve?', 'New tank. The bladder is torn.', 'red'),
                ('Is the tank light, with 0 psi of air?', 'Empty it and pump to the maker’s number.', 'amber'), ('Does the drain run all day?', 'Shut-off valve or check valve.', 'amber')], ('All fine but slow in winter: cold water. Normal.', 'gray'))


@diagram('hot-water-wait-calculator', 'Cold water sitting in the pipe')
def _(d):
    d.table(['Pipe to the tap', 'Gallons inside', 'Seconds at 2 gpm'], [['1/2 inch, 25 feet', '0.3', '9'], ['1/2 inch, 50 feet', '0.6', '18'], ['3/4 inch, 50 feet', '1.25', '38'], ['3/4 inch, 100 feet', '2.5', '75']], [1.4, 1, 1.1], size=20)
    d.note('A low-flow bathroom tap at 1 gpm doubles the wait.', 'sky')


@diagram('jet-or-submersible-decision', 'Which well pump fits?')
def _(d):
    d.decision([('Is it a driven sand point?', 'Shallow-well jet pump.', 'sky'), ('Is water deeper than about 25 feet while pumping?', 'Submersible, or a deep-well jet to about 100 feet.', 'teal'), ('Is the casing narrower than 4 inches?', 'Jet pump, or a special 3-inch submersible.', 'amber'),
                ('Do you need a pump you can reach?', 'Shallow-well jet pump.', 'sky')], ('Otherwise a submersible: quiet, efficient, safe from frost.', 'green'))


@diagram('positive-bacteria-test-week', 'Positive test: your first week')
def _(d):
    d.steps([('Day 1: stop and boil', 'Bottled or boiled water for drinking, food, teeth and ice.'), ('Day 1: call', 'Lab or county: was it total coliform only, or E. coli too?'), ('Day 2: inspect', 'Cap, casing, wet ground, recent repairs.'), ('Day 3: repair', 'Fix the way in before you disinfect.'),
             ('Day 4: disinfect', 'Shock chlorinate the well and all pipes, then flush.'), ('1 to 2 weeks later: retest', 'Only when no chlorine is left. Then test again after a month or two.')], tone='amber')


@diagram('effluent-filter-clog-reasons', 'Why did the filter clog so soon?')
def _(d):
    d.table(['What is on it', 'Where it comes from', 'What to change'], [['Gray fuzz', 'Laundry lint', 'Lint filter on the washer'], ['White or tan grease', 'Kitchen', 'Wipe pans; no disposal'], ['Paper and wipes', 'Toilet', 'Toilet paper only'], ['Thick black sludge', 'Tank is overfull', 'Pump the tank'], ['Clean, but water is high', 'Not the filter', 'Look at the field or pump']], [1.1, 1.1, 1.2], size=18)


@diagram('artesian-or-flowing-well', 'Artesian, flowing or neither?')
def _(d):
    d.decision([('Does the water stand no higher than the aquifer?', 'Water-table well. Needs a pump.', 'gray'), ('Does it rise in the pipe but stay below ground?', 'Artesian well. Still needs a pump.', 'sky'), ('Does it run out at the top by itself?', 'Flowing artesian well. Needs a valve.', 'teal')], ('Water bubbling up OUTSIDE the pipe: call a licensed driller now.', 'red'))


@diagram('roof-runoff-flow-chart', 'Gallons a minute from a roof')
def _(d):
    d.table(['Roof area', '1 inch an hour', '2 inches an hour', '4 inches an hour'], [['1,000 sq ft', '10', '21', '42'], ['1,500 sq ft', '16', '31', '62'], ['2,000 sq ft', '21', '42', '83'], ['3,000 sq ft', '31', '62', '125']], [1.2, 1, 1.1, 1.1], size=19)
    d.note('Two inches an hour is a hard thunderstorm. Add driveways and patios that drain to the same pipe.', 'sky')


@diagram('find-septic-tank-order', 'Find the tank: easiest first')
def _(d):
    d.steps([('County records', 'Permit, as-built sketch, repair permits.'), ('Pumping companies', 'Ask whether they have served the address.'), ('Follow the house pipe', 'Straight out, 10 to 25 feet.'), ('Read the yard', 'Lids, dips, bumps, early snowmelt, green patches.'), ('Transmitter or camera', 'A plumber finds the exact spot and depth.'),
             ('Dig by hand', 'Only after calling 811, and only at the marked spot.')], tone='green')


@diagram('septic-age-health-check', 'What to look at, by age')
def _(d):
    d.scale([('Pump by measurement; clean the filter', 'under 10 years', OKG), ('Baffles, lids, first pump and floats', '10 – 20 years', YEL), ('Yearly look at the field; start saving', '20 – 30 years', ORA), ('Full inspection; plan the next system', 'over 30 years', BAD)], 'EPA suggests planning an upgrade past 25 to 30 years. Many systems last longer with care.')


@diagram('septic-type-by-soil-and-space', 'What your lot has, and what fits')
def _(d):
    d.table(['Your lot', 'Often fits'], [['Deep, dry, medium soil', 'Conventional or chamber'], ['Rock or water near the surface', 'Mound'], ['Small lot, or near a lake', 'Aerobic unit with small field'], ['Shallow soil or slope', 'Drip'], ['Dry, sunny region', 'Evapotranspiration'], ['Several homes together', 'Shared cluster system']], [1.3, 1.3], size=20)


@diagram('tankless-winter-flow', 'Electric power needed for hot water (kW)')
def _(d):
    rows = []
    for g in (2, 4, 6):
        rows.append([f'{g} gpm'] + [f'{g * r * 0.1465:.0f} kW' for r in (40, 55, 70)])
    d.table(['Flow', 'Warm: +40°F', 'Mild: +55°F', 'Cold: +70°F'], rows, [0.8, 1, 1, 1], size=20)
    d.formula([('gpm', ''), '×', ('°F rise', ''), '×', ('0.1465', ''), '=', ('kW', '')])
    d.note('A shower uses about 2 gpm. Many homes have a 200-amp panel for everything, or 48 kW in total.', 'amber')


@diagram('softener-part-finder', 'Which softener part is it?')
def _(d):
    d.decision([('Is the display blank?', 'Outlet first, then the transformer.', 'green'), ('Does salt never go down?', 'Salt bridge, then injector and screen.', 'green'), ('Is the brine tank too full?', 'Float, brine valve or injector.', 'amber'), ('Does the drain never stop?', 'Seals, spacers and piston.', 'amber'),
                ('Are there beads in the faucet?', 'Broken distributor. Bypass now.', 'red')], ('Everything runs, but water is hard: settings or resin.', 'gray'))


@diagram('cloudy-water-three-glass-test', 'The three-glass test')
def _(d):
    d.decision([('Does it clear from the bottom up?', 'Air. Harmless.', 'green'), ('Is only the hot glass cloudy?', 'Water heater: air or scale.', 'sky'), ('Is the outside tap clear?', 'Something in the house: filter, softener, aerator.', 'sky'), ('Did it start after heavy rain on a well?', 'Do not drink it. Test for bacteria.', 'red')],
               ('All taps, city water: call the utility.', 'amber'))


@diagram('pfas-filter-choice', 'Which PFAS filter?')
def _(d):
    d.decision([('Have you no test result yet?', 'Check the city report or order a lab test.', 'gray'), ('Are short-chain PFAS on the report?', 'Reverse osmosis certified for PFAS.', 'teal'), ('Do you rent, or want no plumbing?', 'Pitcher certified for PFOA and PFOS.', 'sky'), ('Is it a well with very high levels?', 'Ask your state. Whole-house carbon may be needed.', 'red')],
               ('City water with some PFOA or PFOS: certified under-sink carbon or RO.', 'green'))


@diagram('diy-septic-go-or-no-go', 'DIY septic: go or no go?')
def _(d):
    d.decision([('Does your county forbid it?', 'No go. Hire a licensed installer.', 'red'), ('Does the design need a pump or a mound?', 'No go for a first-timer.', 'red'), ('Have you never run an excavator?', 'Hire the machine with its operator.', 'amber'), ('Is the soil wet?', 'Wait. Wet digging ruins the field.', 'amber'), ('Would you be working alone?', 'Stop. Trenches collapse.', 'red')],
               ('All “no”: get the permit, the design and each inspection.', 'green'))


@diagram('pitcher-cost-per-gallon-method', 'What does a gallon really cost?')
def _(d):
    d.formula([('price', 'of one cartridge'), '÷', ('gallons', 'on the box'), '=', ('cost', 'per gallon')])
    d.table(['Sample price', 'Rated for', 'Per gallon'], [['$10', '40 gallons', '25 cents'], ['$20', '120 gallons', '17 cents'], ['$15', '100 gallons', '15 cents']], [1, 1, 1], size=20)
    d.note('Sample prices only. Compare cartridges that carry the same certified claims.', 'sky')


@diagram('booster-pump-needed-decision', 'Do you need a booster pump?')
def _(d):
    d.decision([('Is only one tap weak?', 'Clean or replace that fixture.', 'green'), ('Is pressure fine at rest but falls when a tap opens?', 'Blocked filter, valve or old pipe.', 'amber'), ('Did it change suddenly?', 'Regulator, leak or street main.', 'amber'), ('Is it 80 psi or more at rest?', 'You need a regulator, not a pump.', 'red')],
               ('Below about 40 psi at rest, day and night: a booster can help.', 'sky'))


@diagram('aerator-alarm-decision', 'Aerator alarm: what you can check')
def _(d):
    d.decision([('Is the breaker or outlet tripped?', 'Reset once. Trips again? Call.', 'amber'), ('Is the air pump silent and cold?', 'Pump or power. Call today.', 'red'), ('Is its foam filter dirty?', 'Switch off, wash, dry, refit.', 'green'), ('Is the air hose cracked or off?', 'Call. Tape is only for tonight.', 'amber'), ('Is it a high-water alarm?', 'Stop using water. Call now.', 'red')],
               ('All fine: silence the alarm and call for a check.', 'gray'))


@diagram('chlorine-test-by-purpose', 'Which chlorine test do you need?')
def _(d):
    d.table(['Your question', 'Test', 'Look for'], [['Is my carbon filter spent?', 'Total', 'Filtered close to 0'], ['Chlorine or chloramine?', 'Free and total', 'Total much higher = chloramine'], ['Is shocked well water flushed?', 'Free', 'Zero before the lab sample'], ['Is city water normal?', 'Total', 'Up to 4.0 mg/L'], ['Is my shock strong enough?', 'High-range strip', 'Your guide’s number']], [1.4, 0.9, 1.4], size=18)


@diagram('iron-glass-test-timeline', 'The overnight glass test')
def _(d):
    d.steps([('Fill a clear glass', 'Cold, untreated tap. No splashing.'), ('Now: already orange?', 'Rust. The iron is solid. Think filter.'), ('After 1 hour: turning yellow?', 'Dissolved iron meeting air.'), ('Next morning: powder at the bottom?', 'Dissolved iron. Now measure it with a kit.'), ('Still tea-colored, no powder?', 'Tannin or bound iron. Ask a lab.')], tone='amber')


@diagram('brine-tank-water-level-decision', 'Is the water level right?')
def _(d):
    d.decision([('Is water at the overflow?', 'Bypass the softener. Float or valve has failed.', 'red'), ('Is the tank half full of water?', 'Brine is not drawn. Clean the injector and screen.', 'amber'), ('Is it dry, and the salt never drops?', 'Bridge, or no refill. Check the brine line.', 'amber'), ('Is water standing above the salt?', 'Add salt, then check the refill setting.', 'sky')],
               ('A few inches of water, hidden below the salt: normal.', 'green'))


@diagram('upflush-or-ejector-decision', 'Which basement system?')
def _(d):
    d.decision([('Is the house sewer deep enough?', 'Gravity drain. No pump needed.', 'green'), ('Is it only a sink or washer?', 'Gray water pump.', 'sky'), ('Is it a full bathroom used every day?', 'Ejector pit with alarm.', 'teal'), ('Must the floor stay whole?', 'Macerating unit, listed to ASME A112.3.4.', 'amber')], ('Unsure? Have a plumber measure the sewer depth first.', 'gray'))
