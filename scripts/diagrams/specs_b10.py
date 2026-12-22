"""Batch 10 diagrams: one new picture for each of the 30 pages deepened in the third batch of Dec 22, 2026."""
from reg import diagram
from lib import C, PAD, INNER, rect, circle, text, tblock, arrow, badge
from specs_b07 import bars

LOW, MID, TOP, HOT = C['waterd'], C['sky'], C['teal'], '#F2B8A0'
OKG, BAD = '#86EFAC', '#FCA5A5'


@diagram('distiller-or-not-decision', 'Should you buy a distiller?')
def _(d):
    d.decision([('Do you need more than 2 gallons a day?', 'Reverse osmosis is faster and cheaper to run.', 'sky'), ('Is the problem fuel or solvents?', 'Not a distiller alone. Ask a lab about carbon.', 'red'),
                ('Is your electricity expensive?', 'Work out 3 kWh a gallon before you buy.', 'amber'), ('Do you dislike cleaning scale every week?', 'Choose another method, or feed it soft water.', 'amber')],
               ('Small amounts, no plumbing, mineral-free water: a distiller fits well.', 'green'))


@diagram('septic-tank-weight-compared', 'Empty weight of a 1,000-gallon tank')
def _(d):
    bars(d, [('Concrete (American Concrete)', 9590, '9,590 lb', C['steel']), ('Concrete (Jensen Precast)', 10597, '10,597 lb', TOP), ('Plastic (typical)', 300, 'under 300 lb', C['green'])], 13200,
         'Heavy tanks need a crane truck but stay put. Light tanks are easy to place but can float when empty.', 300)


@diagram('bypass-valve-check-decision', 'Is the bypass really closed?')
def _(d):
    d.decision([('Do both taps read the same hardness?', 'Bypass is open, or the softener has stopped working.', 'red'), ('Is the soft tap partly hard?', 'Turn the handle fully to service and test again.', 'amber'),
                ('Still partly hard after a regeneration?', 'Worn bypass seals or tired resin. Replace the seals first.', 'amber')], ('Soft tap reads 0 to 1 grain: the bypass is fine.', 'green'))


@diagram('alkaline-claims-checked', 'Alkaline water: claims and answers')
def _(d):
    d.table(['Claim', 'Supported?', 'In plain words'], [['Tastes smoother', 'some', 'A matter of taste'], ['Removes contaminants', 'no', 'Only the filter inside can'], ['Changes blood pH', 'no', 'Your body controls it'],
             ['Treats disease', 'no', 'Evidence is not sufficient'], ['Protects pipes', 'some', 'True only when low pH is corrected']], [1.3, 0.9, 1.7], size=19)


@diagram('alternative-septic-by-site-problem', 'What is your lot missing?')
def _(d):
    d.decision([('Is groundwater or rock close to the surface?', 'Mound: dry sand is brought in.', 'sky'), ('Is the lot very small or near a lake?', 'Aerobic unit: cleaner water, less soil.', 'teal'),
                ('Is the lot steep, or full of trees?', 'Drip tubing: small doses, little digging.', 'green'), ('Is the soil slow clay?', 'Larger field, pressure dosing or a treatment unit.', 'amber')],
               ('Deep, dry, medium soil: an ordinary drain field may do.', 'green'))


@diagram('shower-softener-capacity-math', 'How many showers until it is full?')
def _(d):
    d.formula([('capacity', 'grains'), '÷', ('gallons', 'per shower'), '÷', ('hardness', 'gpg'), '=', ('showers', '')])
    d.heading('A 2,000-grain cartridge, 16 gallons a shower')
    d.table(['Hardness', 'Showers before it is full'], [['5 gpg', '25'], ['10 gpg', '12'], ['15 gpg', '8'], ['25 gpg', '5']], [1, 1.5], size=20)


@diagram('one-flush-timeline', 'The journey of one flush')
def _(d):
    d.steps([('House sewer', 'Seconds. Gravity carries it downhill.'), ('Septic tank', 'Several days. Solids sink, grease floats.'), ('Outlet filter', 'Holds back lint and larger bits.'), ('Distribution box', 'Shares the water between the trenches.'),
             ('Trench', 'Hours to days. Water spreads through gravel or chambers.'), ('Soil', 'Weeks or longer. Bacteria and soil do most of the cleaning.')], tone='teal')


@diagram('drain-tool-by-drain', 'First tool for each drain')
def _(d):
    d.cards([dict(title='Bathroom sink', text='Lift out the stopper. Plastic zip strip.', tone='sky'), dict(title='Shower or tub', text='Zip strip, then a hand snake.', tone='teal'), dict(title='Kitchen sink', text='Plunger, then clean the trap.', tone='amber'),
             dict(title='Toilet', text='Flange plunger, then a toilet auger.', tone='purple'), dict(title='Laundry drain', text='Lint catcher and hand snake.', tone='green'), dict(title='Several drains at once', text='Stop all water. Call a plumber.', tone='red')])


@diagram('which-water-tester-to-buy', 'Which tester do you need?')
def _(d):
    d.decision([('Is it about safety: germs, lead, nitrate?', 'No home tester. Use a certified lab.', 'red'), ('Do you own a softener?', 'Hardness strips or a drop kit.', 'green'), ('Do you own an RO system?', 'TDS meter: compare before and after.', 'sky'),
                ('Do you own a carbon filter?', 'Free chlorine strips, before and after.', 'teal'), ('Are there blue-green stains?', 'pH strips, then a lab copper test.', 'amber')], ('Just curious? Start with your utility’s yearly report.', 'gray'))


@diagram('water-tank-material-by-use', 'Which tank for which use?')
def _(d):
    d.decision([('Will people drink it?', 'New tank listed to NSF/ANSI/CAN 61.', 'sky'), ('Will it be buried?', 'Cistern rated for burial: plastic, fiberglass or concrete.', 'amber'), ('Is there a wildfire risk?', 'Steel or concrete. Plastic melts.', 'red'),
                ('Will it ride on a truck?', 'Transfer tank with baffles, strapped down.', 'amber')], ('Garden or livestock above ground: UV-rated plastic or steel.', 'green'))


@diagram('softener-five-year-cost-compare', 'Five years: rent or buy?')
def _(d):
    bars(d, [('Rent at $20 a month', 1200, '$1,200', LOW), ('Rent at $35 a month', 2100, '$2,100', MID), ('Rent at $50 a month', 3000, '$3,000', HOT), ('Buy at $1,500 + 1 repair', 1930, '$1,930', C['green'])], 3500,
         'Salt not included. The repair is $430, the national average listed by HomeGuide.', 270)


@diagram('hard-water-clue-check', 'Six places to look')
def _(d):
    d.cards([dict(title='Kettle', text='White or tan crust inside?', tone='sky'), dict(title='Shower head', text='Blocked holes, sideways spray?', tone='sky'), dict(title='Glasses', text='Cloud that wipes off with vinegar?', tone='teal'),
             dict(title='Faucet base', text='Hard white ring?', tone='teal'), dict(title='Towels', text='Stiff after line drying?', tone='amber'), dict(title='Soap', text='Lots of soap, little foam?', tone='amber')])
    d.note('Three or more “yes” answers? Test the hardness. A strip gives you the number.', 'sky')


@diagram('sewage-cleanup-keep-or-throw', 'After a sewer backup: keep or throw away?')
def _(d):
    d.table(['Item', 'What to do'], [['Tile, metal, glass, hard plastic', 'Wash, then disinfect'], ['Clothes and bedding', 'Wash hot, separately'], ['Carpet and pad', 'Throw away'], ['Wet drywall and insulation', 'Cut out and throw away'],
             ['Mattress, sofa', 'Throw away'], ['Food, toys, cosmetics that got wet', 'Throw away']], [1.4, 1.2], size=20)


@diagram('two-week-water-for-four', '56 gallons: what does it look like?')
def _(d):
    bars(d, [('Cases of 24 bottles', 18, '18 cases', LOW), ('5-gallon jugs', 12, '12 jugs', MID), ('7-gallon jugs', 8, '8 jugs', TOP), ('55-gallon drum', 1, '1 drum, plus a gallon', C['green'])], 21,
         'One gallon per person per day for four people and 14 days. Store more for heat, illness and pets.', 230)


@diagram('iron-filter-backwash-check', 'Can your well wash the filter?')
def _(d):
    d.formula([('backwash flow', 'gpm'), '×', ('minutes', ''), '=', ('gallons', 'to the drain')])
    d.table(['Backwash flow', '10 minutes uses', 'Your well must give'], [['5 gpm', '50 gallons', 'More than 5 gpm'], ['7 gpm', '70 gallons', 'More than 7 gpm'], ['10 gpm', '100 gallons', 'More than 10 gpm']], [1, 1, 1.2], size=19)
    d.note('Too little flow never lifts the bed. Iron stays in, and the filter clogs.', 'amber')


@diagram('commercial-water-first-step', 'Small business: where to start')
def _(d):
    d.decision([('Do steam ovens or boilers fail from scale?', 'Softening or RO for that machine, to the maker’s limits.', 'red'), ('Is the ice cloudy, or are there scale repairs?', 'Sediment, carbon and scale control at the ice machine.', 'sky'),
                ('Does coffee taste flat or bitter?', 'Blended RO. Ask the roaster for target numbers.', 'amber'), ('Is there scale on everything?', 'Then price a softener for the whole building.', 'teal')], ('No repairs, good taste: keep testing once a year.', 'green'))


@diagram('trap-to-vent-distance-chart', 'Longest distance from trap to vent (IPC)')
def _(d):
    bars(d, [('1-1/4 inch', 5, '5 ft', LOW), ('1-1/2 inch', 6, '6 ft', LOW), ('2 inch', 8, '8 ft', MID), ('3 inch', 12, '12 ft', TOP), ('4 inch', 16, '16 ft', TOP)], 18.5,
         'Measured along the pipe. Some states allow much less. Check the code used where you live.', 170)


@diagram('drain-fixture-unit-example', 'Adding up one house')
def _(d):
    d.table(['Fixture', 'Units'], [['2 full bathrooms (5 each)', '10'], ['Half bath: toilet 3 + sink 1', '4'], ['Kitchen sink', '2'], ['Clothes washer', '2'], ['Total', '18']], [2.4, 1], size=21)
    d.note('18 units is well under the 42 that a 3-inch building drain may carry at 1/4 inch per foot (IPC).', 'sky')


@diagram('ph-everyday-scale', 'pH in everyday life')
def _(d):
    d.scale([('Lemon juice', 'about 2', '#FCA5A5'), ('Black coffee', 'about 5', '#FDBA74'), ('Acidic well water', '5.5 – 6.4', '#FDE68A'), ('Drinking water range', '6.5 – 8.5', '#86EFAC'), ('Baking soda in water', 'about 8.3', '#A7F3D0'),
             ('Soapy water', '9 – 10', '#BAE6FD'), ('Household bleach', '11 – 13', '#C4B5FD')], 'One step on the scale is ten times more acidic or alkaline.')


@diagram('ccr-line-explained', 'One line from a report, explained')
def _(d):
    d.table(['The report says', 'It means'], [['Lead, 90th percentile: 6 ppb', '9 of 10 homes tested had 6 or less'], ['Range: 0 to 38 ppb', 'One home had 38'], ['Sites above action level: 1 of 60', 'That one home'], ['Violation: No', 'The system met the rule'],
             ['Likely source: home plumbing', 'It comes from pipes and faucets']], [1.2, 1.4], size=19)
    d.note('The report describes other homes. Only a test tells you about yours.', 'amber')


@diagram('float-valve-type-decision', 'Which float valve?')
def _(d):
    d.decision([('Is a pump filling the tank?', 'Electric float switch, not a valve.', 'sky'), ('Is it drinking water?', 'Valve listed for potable water, with an air gap.', 'teal'), ('Does it freeze outdoors?', 'Heated or frost-protected valve.', 'amber'),
                ('Is the tank narrow?', 'Vertical float, no long arm.', 'green'), ('Is it a large tank with high flow?', 'Pilot-operated valve.', 'purple')], ('None of these: a simple ball-and-arm valve.', 'gray'))


@diagram('holding-tank-pumping-cost', 'How many pumping visits a year?')
def _(d):
    d.formula([('gallons', 'a day'), '×', ('365', 'days'), '÷', ('gallons', 'per visit'), '=', ('visits', 'a year')])
    bars(d, [('50 gallons a day', 15, '15', LOW), ('100 gallons a day', 30, '30', MID), ('150 gallons a day', 46, '46', TOP), ('200 gallons a day', 61, '61', HOT)], 68, '1,200 gallons pumped at each visit. Multiply by your local price.', 230)


@diagram('drain-field-size-by-soil', 'Same house, three soils')
def _(d):
    d.formula([('450', 'gallons a day'), '÷', ('rate', 'gal per sq ft'), '=', ('area', 'square feet')])
    bars(d, [('Fast, sandy: 0.8', 563, '563 sq ft', LOW), ('Medium loam: 0.4', 1125, '1,125 sq ft', MID), ('Slow clay: 0.2', 2250, '2,250 sq ft', HOT)], 2750, 'Round rates to show the method. Your county’s table and soil test decide.', 230)


@diagram('ro-slow-flow-decision', 'RO is slow: lift the tank')
def _(d):
    d.decision([('Is the tank heavy (full)?', 'Look after it: post-filter, tube, faucet, tank air.', 'sky'), ('Is the feed valve partly closed?', 'Open it fully.', 'green'), ('Are the prefilters over their date?', 'Change them first.', 'green'),
                ('Is house pressure under about 40 psi?', 'Booster pump, or fix the pressure.', 'amber'), ('Is the tap water very cold?', 'Normal in winter. Expect less water.', 'gray')], ('None of these: test the membrane.', 'red'))


@diagram('resin-volume-by-softener-size', 'How much resin does it hold?')
def _(d):
    d.table(['Sold as', 'Resin', 'At a salt-saving setting'], [['24,000 grains', '0.75 cu ft', 'About 15,000'], ['32,000 grains', '1 cu ft', 'About 20,000'], ['48,000 grains', '1.5 cu ft', 'About 30,000'], ['64,000 grains', '2 cu ft', 'About 40,000'], ['80,000 grains', '2.5 cu ft', 'About 50,000']], [1.2, 1, 1.4], size=20)


@diagram('hardness-pounds-of-rock', 'Pounds of mineral in a year of water')
def _(d):
    bars(d, [('5 gpg', 78, '78 lb', LOW), ('10 gpg', 156, '156 lb', MID), ('15 gpg', 235, '235 lb', TOP), ('25 gpg', 391, '391 lb', HOT)], 455, '300 gallons a day. Most of it goes down the drain; some stays as scale where water is hot.', 120)


@diagram('softener-age-what-to-do', 'What to expect by age')
def _(d):
    d.scale([('Salt, settings, one yearly check', '0 – 5 years', OKG), ('Clean the injector, watch the seals', '5 – 10 years', '#FDE68A'), ('Test the capacity, price new resin', '10 – 15 years', '#FDBA74'), ('Plan and budget a replacement', 'over 15 years', BAD)], 'Chlorine, iron and grit can move these ages forward by years.')


@diagram('well-log-line-by-line', 'A driller’s report, line by line')
def _(d):
    d.table(['Line', 'Sample', 'What it tells you'], [['Total depth', '300 ft', 'Bottom of the hole'], ['Casing', '6 in, to 80 ft', 'Below this, open rock'], ['Static level', '60 ft', 'Water level at rest'], ['Yield', '5 gpm', 'What the ground gives'], ['Pumping level', '180 ft', 'Level while pumping'], ['Pump set at', '260 ft', 'Must stay under water']], [1.1, 1.1, 1.5], size=19)


@diagram('main-sewer-clog-timeline', 'From first gurgle to a clear pipe')
def _(d):
    d.steps([('Stop the water', 'No flushing, laundry, dishwasher or showers.'), ('Bucket test', 'One bucket upstairs. Does the lowest drain rise?'), ('Call the city', 'Ask them to check the public main.'), ('Call a plumber', 'Clear from the outside cleanout.'),
             ('Camera', 'Roots, grease, sag or break? Keep the video.'), ('Prevent', 'Fix the cause, or clear roots on a calendar.')], tone='red')


@diagram('raindrop-to-tap-paths', 'Two paths to your tap')
def _(d):
    d.heading('Path 1: over the ground')
    d.chain([('Rain runs off', 'Roofs, roads, fields'), ('River or lake', 'Days to months'), ('Treatment plant', 'Settle, filter, disinfect'), ('City pipes', 'With some chlorine left')])
    d.heading('Path 2: through the ground')
    d.chain([('Rain soaks in', 'Soil filters it'), ('Aquifer', 'Months to many years'), ('Your well', 'You are the one who tests')], tone='green')
