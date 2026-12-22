"""Batch 8 diagrams: one new picture for each of the 30 pages deepened on Dec 22, 2026."""
from reg import diagram
from lib import C, PAD, INNER, rect, circle, text, tblock, arrow, badge
from specs_b07 import bars

LOW, MID, TOP, HOT = C['waterd'], C['sky'], C['teal'], '#F2B8A0'


@diagram('well-pump-symptom-decision', 'Well pump trouble: where to look first')
def _(d):
    d.decision([('Breaker trips again after one reset?', 'Electrical fault. Leave it off and call a licensed contractor.', 'red'), ('Gauge at zero and nothing runs?', 'Power, pressure switch or control box. Call a contractor.', 'amber'),
                ('Pump hums but gauge stays low?', 'Dry well, broken pipe or lost prime. Turn the pump off.', 'red'), ('Clicks on and off every few seconds?', 'Pressure tank has lost its air charge.', 'amber'),
                ('Runs on and on?', 'Close the valve to the house. If it now stops, the leak is indoors.', 'sky')], ('Works normally but output is falling: ask for a flow and water-level test.', 'gray'))


@diagram('low-pressure-bucket-test', 'The bucket test')
def _(d):
    d.formula([('gallons', 'in the bucket'), '×', ('60', 'seconds in a minute'), '÷', ('seconds', 'to fill it'), '=', ('gpm', 'your flow')])
    d.heading('Example: a 5-gallon bucket fills in 30 seconds')
    d.formula([('5', ''), '×', ('60', ''), '÷', ('30', ''), '=', ('10 gpm', 'strong flow')])
    d.table(['Time to fill 5 gallons', 'Flow'], [['30 seconds', '10 gpm'], ['50 seconds', '6 gpm'], ['75 seconds', '4 gpm'], ['150 seconds', '2 gpm']], [1.4, 1], size=19)


@diagram('septic-backup-first-hour', 'Septic backup: the first hour')
def _(d):
    d.steps([('Stop all water', 'Toilets, taps, washer, dishwasher and softener.'), ('Keep people and pets out', 'Sewage carries germs. Close the door.'), ('Think about electricity', 'If water is near outlets or appliances, stay out and have the power shut off safely.'),
             ('Take photographs', 'Before you move or clean anything.'), ('Call a septic company', 'Say what backed up first, whether it rained, and when the tank was last pumped.'), ('Clean up with protection', 'Gloves, boots and eye protection. Never open the tank.')], tone='red')


@diagram('three-types-of-water-advisory', 'What the notice means')
def _(d):
    d.cards([dict(title='Boil water', text='Problem: germs. Boil 1 minute (3 above 6,500 ft) for drinking, cooking, ice and teeth. Washing hands and laundry are usually fine.', tone='amber'),
             dict(title='Do not drink', text='Problem: chemicals or toxins. Boiling does NOT help. Use bottled water for drinking, cooking, teeth, formula and pets.', tone='red'),
             dict(title='Do not use', text='Problem: any contact could harm you. Use bottled water for everything. Rare.', tone='purple')], cols=1)


@diagram('rotten-egg-smell-test-steps', 'Five-minute smell test')
def _(d):
    d.steps([('Outside tap, before any treatment', 'Smell here means the well or groundwater.'), ('Kitchen cold tap', 'Smell only here means softener, filter or pipes.'), ('Kitchen hot tap', 'Smell only here means the water heater.'),
             ('Walk away from the sink and smell the glass again', 'No smell now? The drain is the culprit.'), ('Bypass the softener and repeat', 'Tells you whether the equipment is adding the smell.')], tone='amber')


@diagram('filter-leak-decision', 'Where is the filter leaking?')
def _(d):
    d.decision([('A crack in the housing or head?', 'Shut off the water. Replace the part; never glue it.', 'red'), ('Drips from the ring where the bowl screws on?', 'Reseat, clean and grease the O-ring, or replace it.', 'amber'),
                ('Drips from the pipe threads?', 'Reseal the fitting. Do not overtighten plastic.', 'amber'), ('Drips from the relief button?', 'Clean or replace the button seal.', 'sky'), ('Leaks only at night?', 'Check for high pressure with a gauge.', 'sky')],
               ('Damp but no drip: it may be condensation on a cold housing.', 'gray'))


@diagram('pfas-rule-timeline', 'The federal PFAS rule, step by step')
def _(d):
    d.steps([('April 2024', 'EPA sets limits for six PFAS. PFOA and PFOS: 4.0 ppt each.'), ('May 2025', 'EPA says it will keep the PFOA and PFOS limits and give systems more time.'), ('May 2026', 'EPA proposes dropping the other four limits and allowing some systems until 2031.'),
             ('December 2026', 'Neither proposal is final, according to trade press.'), ('April 2029', 'Deadline for water systems to meet the PFOA and PFOS limits.'), ('2031', 'Proposed later date for systems that qualify. Not final.')], tone='sky')


@diagram('chromium-numbers-compared', 'Chromium numbers side by side (µg/L)')
def _(d):
    bars(d, [('EPA limit, total chromium', 100, '100', TOP), ('California limit, total chromium', 50, '50', MID), ('California limit, chromium-6', 10, '10', C['accent']), ('California health goal, chromium-6', 0.02, '0.02', HOT)], 112,
         'There is no separate federal limit for chromium-6. The health goal is not enforceable.', 300)


@diagram('sulfate-level-scale', 'What your sulfate number means')
def _(d):
    d.scale([('Usually no taste. Fine for people and stock', 'under 250', '#BBE7CC'), ('May taste bitter. Under EPA’s advisory level', '250 – 500', '#DDEFA8'), ('Laxative effect possible. Do not use for infant formula or young calves', '500 – 1,000', '#FCE08B'),
             ('Treat drinking water. Ask a veterinarian about livestock', 'over 1,000', '#F6B8A6')], 'Levels in mg/L. Sources: EPA, Minnesota Department of Health, North Dakota State University Extension.')


@diagram('yellow-water-decision', 'Why is the water yellow?')
def _(d):
    d.decision([('City water, and it started suddenly?', 'Flushing or a main repair. Run cold water; call the utility.', 'sky'), ('Only the hot water?', 'Water heater sediment or rust.', 'amber'), ('Orange dust settles in a day?', 'Iron. Test and size a filter.', 'amber'),
                ('Color stronger after rain?', 'Surface water may be getting in. Test for bacteria.', 'red'), ('Even tea color, nothing settles?', 'Tannins. Ask the lab for a tannin test.', 'amber')], ('Still unsure: test iron, manganese, tannins, pH and hardness.', 'gray'))


@diagram('portable-softener-gallons-by-hardness', 'Gallons from a 16,000-grain unit')
def _(d):
    bars(d, [('5 gpg', 3200, '3,200 gal', TOP), ('10 gpg', 1600, '1,600 gal', MID), ('15 gpg', 1067, '1,067 gal', MID), ('20 gpg', 800, '800 gal', LOW), ('25 gpg', 640, '640 gal', LOW)], 3500,
         'Our arithmetic: 16,000 ÷ hardness. Expect less in practice, because hand regeneration is rarely complete.', 120)


@diagram('ro-output-by-temperature', 'What slows a 50-gallon-a-day membrane')
def _(d):
    bars(d, [('77°F, rated pressure', 50, '50 gal/day', TOP), ('50°F, rated pressure', 24, 'about 24', MID), ('77°F, half the pressure', 25, 'about 25', C['accent']), ('50°F and half the pressure', 12, 'about 12', HOT)], 56,
         'Estimates (our arithmetic): 48% of rated output at 50°F, from WaterWorld’s example, and output roughly in line with pressure.', 260)


@diagram('whole-house-filter-type-chooser', 'Which whole-house filter?')
def _(d):
    d.decision([('Only worried about drinking water?', 'A certified filter at the kitchen tap is better value.', 'green'), ('Sand or grit?', 'Spin-down screen, then a cartridge.', 'sky'), ('Iron, manganese or sulfur?', 'Backwashing iron filter tank.', 'amber'),
                ('Chloramine, or a large family?', 'Carbon tank, sized for contact time.', 'sky'), ('Bacteria in the well?', 'Repair the well, then UV. A filter is not enough.', 'red')], ('Chlorine taste in a small home: two big cartridge housings are usually enough.', 'green'))


@diagram('gravity-filter-flow-factors', 'What makes a gravity filter fast or slow')
def _(d):
    d.cards([dict(title='Water height', text='A full top chamber pushes harder. Refill before it is empty.', tone='sky'), dict(title='Number of elements', text='Two elements filter about twice as fast as one.', tone='teal'),
             dict(title='Clogging', text='Dirt on the surface slows flow. Clean as the maker allows.', tone='amber'), dict(title='Air in the element', text='New elements must be primed, or they barely drip.', tone='amber'),
             dict(title='Cold water', text='Thicker, so it passes more slowly.', tone='gray'), dict(title='Cloudy water', text='Let it settle and strain it first.', tone='gray')])


@diagram('well-care-by-season', 'Well care through the year')
def _(d):
    d.cards([dict(title='Spring', items=['Yearly lab test', 'Professional checkup', 'Look for flood or frost damage'], tone='green'), dict(title='Summer', items=['Watch pressure on dry weeks', 'Keep fuel and fertilizer away', 'Trim plants around the casing'], tone='amber'),
             dict(title='Fall', items=['Check the cap and screen', 'Insulate exposed pipe', 'Service filters and softener'], tone='sky'), dict(title='Winter', items=['Listen to the pump cycle', 'Keep snow off the vent', 'Update the well folder'], tone='gray')])


@diagram('iron-manganese-treatment-ranges', 'How much iron + manganese can each method handle?')
def _(d):
    bars(d, [('Phosphate feed (hides it)', 3, '3 mg/L', C['gravel']), ('Water softener', 5, '5 mg/L', LOW), ('Chlorine or permanganate + filter', 10, '10 mg/L', MID), ('Oxidizing filter', 15, '15 mg/L', TOP), ('Pressure aeration', 25, '25 mg/L', TOP)], 28,
         'Upper working limits from Virginia Cooperative Extension. A product’s own rating may be lower.', 270)


@diagram('septic-warning-urgency', 'How soon should you call?')
def _(d):
    d.decision([('Sewage indoors or on the ground?', 'Now. Stop using water and keep people away.', 'red'), ('Ground sinking, or a lid broken?', 'Now. Keep far back.', 'red'), ('Alarm sounding?', 'Today. Use very little water.', 'amber'),
                ('Several drains slow, gurgling, or a smell outdoors?', 'This week.', 'amber'), ('An extra-green strip over the field?', 'This month. Book an inspection.', 'sky')], ('No signs: keep your normal inspection date.', 'green'))


@diagram('softener-days-between-regenerations', 'Days between regenerations')
def _(d):
    bars(d, [('5 gpg', 16, '16 days', TOP), ('10 gpg', 8, '8 days', MID), ('15 gpg', 5.3, '5.3 days', MID), ('20 gpg', 4, '4 days', LOW), ('25 gpg', 3.2, '3.2 days', LOW)], 17.5,
         'Our arithmetic: 24,000 grains ÷ (hardness × 300 gallons a day). A reserve makes the real gap a little shorter.', 120)


@diagram('before-you-buy-septic-additive', 'Before you buy a septic additive')
def _(d):
    d.decision([('Is something backing up or smelling now?', 'Call a septic professional. A bottle will not fix it.', 'red'), ('More than three years since an inspection?', 'Have sludge and scum measured first.', 'amber'), ('Does it contain acids, lye or solvents?', 'Do not use it. It can harm soil and groundwater.', 'red'),
                ('Does your state restrict additives?', 'Check the approved list before you buy.', 'amber'), ('No independent field study offered?', 'Keep your money for pumping.', 'sky')], ('Even then, it does not replace pumping.', 'gray'))


@diagram('sediment-cartridge-surface-comparison', 'Cartridge size and dirt-catching surface')
def _(d):
    bars(d, [('2.5 × 10 in', 1, '1× (baseline)', LOW), ('4.5 × 10 in', 1.8, '1.8×', MID), ('2.5 × 20 in', 2, '2×', MID), ('4.5 × 20 in', 3.6, '3.6×', TOP)], 4.3, 'Compares outer surface only. Thick depth cartridges also hold dirt inside, so the real gain can be larger.', 170)


@diagram('radium-testing-decision', 'Radium: what to test, and when to treat')
def _(d):
    d.decision([('Gross alpha never tested?', 'Test it, above all on a deep Midwest or coastal plain well.', 'amber'), ('Gross alpha 15 pCi/L or more?', 'Above EPA’s limit. Test radium and uranium.', 'red'), ('Gross alpha 5 or more?', 'Test radium-226 and radium-228.', 'amber'),
                ('Radium-226 + 228 above 5?', 'Treat with a certified softener or RO, then retest.', 'red')], ('Below these levels: keep the report and repeat every few years.', 'green'))


@diagram('voc-exposure-routes', 'Three ways solvents can reach you')
def _(d):
    d.cards([dict(title='1  Drinking and cooking', text='Stopped by a certified kitchen filter or bottled water.', tone='sky'), dict(title='2  Breathing in the shower, laundry and dishwasher', text='Hot water releases the vapor. Needs whole-house treatment.', tone='amber'),
             dict(title='3  Vapor through the floor', text='Comes from polluted soil or groundwater under the house. Needs an air test and a vent system.', tone='red')], cols=1)


@diagram('acid-water-method-by-ph', 'Which method for your pH?')
def _(d):
    d.scale([('Soda ash feed pump', 'below 5.3', '#F6B8A6'), ('Calcite blended with magnesium oxide', '5.3 – 6.0', '#FCE08B'), ('Calcite tank', '6.0 – 6.9', '#DDEFA8'), ('Usually no treatment. Check lead and copper if pipes are old', '7.0 – 8.5', '#BBE7CC')],
            'Media blends differ by maker. Test pH at the well, because it changes in the bottle.')


@diagram('boiling-microplastics-hard-soft', 'Boil, then filter: particles removed')
def _(d):
    bars(d, [('Hard water (300 mg/L)', 90, 'up to 90%', TOP), ('Soft water (under 60 mg/L)', 25, 'about 25%', LOW)], 104, 'Laboratory study, 2024: boiled five minutes, cooled, then filtered. Not a certified treatment.', 270)


@diagram('hard-water-spot-or-etching', 'Film, scale or etching?')
def _(d):
    d.decision([('Is the surface natural stone?', 'Stop. No vinegar. Use a stone cleaner.', 'red'), ('Does it wipe off with dish soap?', 'Soap film.', 'green'), ('Does it fizz or fade with vinegar?', 'Calcium scale. Repeat, rinse, then dry.', 'green'), ('Is it orange or brown?', 'Iron stain. Use a rust remover, never bleach.', 'amber')],
               ('Hazy even when wet, no change: the glass is etched.', 'gray'))


@diagram('drain-field-setback-guide', 'What can go where')
def _(d):
    d.table(['Item', 'On the field', 'Beside it'], [['Mowed grass', 'yes', 'yes'], ['Shallow-rooted flowers', 'yes', 'yes'], ['Small shrubs', 'no', 'some'], ['Trees', 'no', 'Beyond their root spread'], ['Vegetables', 'no', 'yes'], ['Shed, patio, deck', 'no', 'Ask the county'], ['Pool', 'no', 'Ask the county'], ['Cars, trucks, livestock', 'no', 'some']], [1.4, 0.9, 1.3], size=19)
    d.note('Oklahoma State Extension: keep trees at least 10 feet beyond their mature root spread.', 'sky', 'i')


@diagram('filter-cartridge-size-guide', 'Common cartridge sizes')
def _(d):
    d.table(['Name', 'Looks like', 'Usual place'], [['2.5 × 10', 'Slim, short', 'Under-sink, RO prefilters, small whole-house'], ['2.5 × 20', 'Slim, long', 'Whole house, more life'], ['4.5 × 10 (“Big Blue”)', 'Fat, short', 'Whole house, good flow'], ['4.5 × 20 (“Big Blue”)', 'Fat, long', 'Whole house, best flow and life'], ['Twist-lock', 'Sealed plastic body', 'One brand only'], ['Inline', 'Tube with fittings', 'Ice makers, RO post-filters']], [1.2, 1, 1.5])


@diagram('distribution-box-check', 'What the open box tells the inspector')
def _(d):
    d.decision([('Sludge on the floor of the box?', 'The tank is losing solids. Check baffle, filter and pumping.', 'amber'), ('Water standing above the outlets?', 'The field is not absorbing. Inspect it.', 'red'), ('One outlet takes most of the flow?', 'Box has tilted. Re-level it or add flow levelers.', 'amber'), ('Cracks, roots or crumbling walls?', 'Repair or replace the box.', 'amber')],
               ('Clear water, level outlets: healthy. Record the date.', 'green'))


@diagram('brown-water-three-glass-test', 'The three-glass test')
def _(d):
    d.steps([('Glass 1: first cold water of the day', 'Shows what sat in your pipes overnight.'), ('Glass 2: cold after five minutes', 'Shows what comes from the well or the main.'), ('Glass 3: hot water', 'Shows what is in the water heater.'), ('Stand them on white paper', 'Compare color now, and again tomorrow.'), ('Look at the bottom', 'Orange grit is iron. Black specks are often manganese.')], tone='amber')


@diagram('kdf-backwash-flow-comparison', 'Backwash flow needed in a 10-inch tank')
def _(d):
    bars(d, [('Calcite (12 gpm per sq ft)', 6.5, '6.5 gpm', LOW), ('KDF (30 gpm per sq ft)', 16.4, '16.4 gpm', TOP)], 19, 'Check your pump: many home wells supply 5 to 10 gallons a minute. Our arithmetic, using 0.545 square feet.', 270)
