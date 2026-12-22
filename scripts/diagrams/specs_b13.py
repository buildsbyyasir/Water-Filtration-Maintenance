"""Batch 13 diagrams: one new picture for each of the last 34 short topic pages, Dec 22, 2026."""
from reg import diagram
from lib import C
from specs_b07 import bars

LOW, MID, TOP, HOT = C['waterd'], C['sky'], C['teal'], '#F2B8A0'
OKG, YEL, ORA, BAD = '#86EFAC', '#FDE68A', '#FDBA74', '#FCA5A5'


@diagram('asbestos-water-concern-decision', 'Is asbestos a question for your tap?')
def _(d):
    d.decision([('Private well, no old cement pipe?', 'Very unlikely. Test for bacteria and nitrate instead.', 'green'), ('Utility result close to 7 MFL?', 'Certified carbon block or RO at the kitchen tap.', 'red'), ('Main break on your street this week?', 'Wait for the utility’s OK, then flush and clean the aerators.', 'amber'),
                ('Street main of asbestos cement?', 'Ask for the last test result and the replacement plan.', 'amber')], ('None of these: no action needed.', 'green'))


@diagram('sodium-chloride-source-decision', 'Where does the salt come from?')
def _(d):
    d.decision([('Sodium high only after the softener?', 'The softener. Normal; use an unsoftened kitchen tap.', 'green'), ('Near the coast, and rising?', 'Sea water may be moving in. Ask the state well program.', 'red'), ('Higher after winter, near a salted road?', 'Road salt. Tell the town or road department.', 'amber'),
                ('Nitrate or bacteria high too?', 'Septic or animal waste. Test the well.', 'red'), ('Softener drains near the well?', 'Its brine may come back to you. Move the outlet.', 'amber')], ('None of these: natural salt in the rock.', 'gray'))


@diagram('metals-pipe-or-ground', 'Two bottles from one tap')
def _(d):
    d.table(['First draw', 'After 5 minutes', 'Look here'], [['High', 'Low', 'Pipes, solder, faucet'], ['High', 'High', 'Well or city source, or very corrosive water'], ['Low', 'High', 'Water main, service line or source'], ['Low', 'Low', 'Fine today. Keep the report']], [1, 1.1, 1.8], size=20)
    d.note('Mark the bottles before you fill them. Two unmarked bottles are worth nothing.', 'amber')


@diagram('boil-water-notice-uses', 'Boil-water notice: what may I do?')
def _(d):
    d.table(['Use', 'Tap water as it is?', 'Do this'], [['Drinking, ice, formula', 'No', 'Boiled or bottled'], ['Brushing teeth', 'No', 'Boiled or bottled'], ['Washing salad and fruit', 'No', 'Boiled or bottled'], ['Dishwasher', 'If it runs hot', 'Sanitizing cycle, 150°F or more'], ['Shower', 'Yes, with care', 'Do not swallow'], ['Laundry', 'Yes', 'Dry fully'], ['Pets', 'No', 'Boiled or bottled']], [1.2, 1, 1.3], size=18)


@diagram('pesticide-test-decision', 'Should I order a pesticide test?')
def _(d):
    d.decision([('Spill, or sprayer hose sucked back?', 'Now. Stop drinking the water meanwhile.', 'red'), ('Nitrate over about 3 mg/L?', 'Yes. Water from the surface reaches you.', 'amber'), ('Shallow or dug well near crops?', 'Yes, after spring spraying and rain.', 'amber'),
                ('Other pesticides found next door?', 'Yes. Ask for the same panel.', 'amber')], ('Deep, tight well and low nitrate: less urgent.', 'green'))


@diagram('lab-report-reading-order', 'Read the report in this order')
def _(d):
    d.steps([('Is it my sample?', 'Address, date, tap, raw or treated.'), ('Bacteria', 'Anything but “absent” comes first.'), ('Health limits', 'Nitrate, lead, arsenic and others.'), ('Units', 'Same unit for result and limit.'), ('“Not detected”', 'Is the reporting limit below the health limit?'), ('Taste and stains', 'Iron, manganese, hardness.')], tone='teal')


@diagram('tthm-result-scale', 'Total trihalomethanes, in µg/L')
def _(d):
    d.scale([('Common range. Nothing special to do', 'under 40', OKG), ('Legal. Look at the summer results', '40 – 60', YEL), ('Close to the limit. Kitchen filter is sensible', '60 – 80', ORA), ('Over the limit, if it is the yearly average', 'over 80', BAD)], 'The steps are our planning guide. Only the limit of 80 is law.')


@diagram('arsenic-result-scale', 'Your arsenic result, in ppb (µg/L)')
def _(d):
    d.scale([('Keep the report. Test again in some years', 'under 3', OKG), ('Lower it if you easily can', '3 – 5', YEL), ('Over the NJ and NH limit. Treat drinking water', '5 – 10', ORA), ('Over the federal limit. Other water now', 'over 10', BAD)], 'Health goal: zero. Boiling makes arsenic stronger, not weaker.')


@diagram('uranium-result-decision', 'What to do with a uranium result')
def _(d):
    d.decision([('Over 30 µg/L?', 'Other water for drinking now. Then RO or anion exchange.', 'red'), ('Between 20 and 30?', 'Legal by EPA, but Vermont treats from 20.', 'amber'), ('Found, but under 20?', 'Test again within five years.', 'green'),
                ('Gross alpha over 15 pCi/L?', 'Test for radium too.', 'amber')], ('Not found: test again if the well is changed.', 'green'))


@diagram('copper-first-draw-decision', 'High copper: where is it from?')
def _(d):
    d.decision([('Is the pH under 7?', 'Acidic water. Neutralize it, then test again.', 'red'), ('Copper pipes under a year old?', 'New metal. Flush daily and test in some months.', 'amber'), ('High only in the first water?', 'Standing time. Flush until cold.', 'amber'),
                ('High on the hot side only?', 'Heater temperature or a pump that never stops.', 'amber')], ('High everywhere, all day: ask a water professional.', 'gray'))


@diagram('unknown-cartridge-steps', 'Name an unknown cartridge')
def _(d):
    d.steps([('Water off, housing open', 'Red button first, if there is one.'), ('Length', 'Without loose rubber rings.'), ('Outside width', 'About 2-1/2 or 4-1/2 inches?'), ('Look at the ends', 'Open, capped, O-rings or a fin.'), ('Look at the media', 'White string, folded paper or black carbon.'), ('Photo with a ruler', 'Then match size, micron and certification.')], tone='sky')


@diagram('sand-timing-decision', 'When does the sand appear?')
def _(d):
    d.decision([('Only from the hot tap?', 'Scale or sediment from the water heater.', 'green'), ('Small round amber beads?', 'Softener resin. Set the softener to bypass.', 'amber'), ('A puff at each pump start?', 'Pump too low, or starts too hard.', 'amber'),
                ('More after long watering?', 'Pump pulls harder than the well can give.', 'amber'), ('All the time, and new?', 'Screen or casing. Call a driller soon.', 'red')], ('New well: it may need more cleaning by the driller.', 'gray'))


@diagram('pressure-tank-or-other-decision', 'Tank, switch or leak?')
def _(d):
    d.decision([('Taps closed, needle still falls?', 'Leak, running toilet or check valve.', 'amber'), ('Water from the air valve?', 'New tank. The bladder is torn.', 'red'), ('Needle jumps or sticks?', 'Gauge or small pipe is clogged.', 'amber'),
                ('Air pressure too low, tank empty?', 'Add air. Check again in a month.', 'green'), ('Pump runs under a minute per start?', 'Tank may be too small.', 'amber')], ('Pump never reaches cut-out: pump or well.', 'red'))


@diagram('sample-bottle-order', 'Several bottles, one visit')
def _(d):
    d.steps([('First draw: lead and copper', 'Before any tap or toilet runs.'), ('Aerator off, run cold water', 'As long as the sheet says.'), ('Bacteria bottle', 'Clean hands. Do not rinse.'), ('Large bottles', 'Minerals and nitrate.'), ('Vials with no bubble', 'Solvents or radon.'), ('Label, ice, lab', 'Same day, not frozen.')], tone='teal')


@diagram('taste-five-glass-test', 'Five glasses, one answer')
def _(d):
    d.table(['Glass', 'Filled from', 'If this one is bad'], [['1', 'Kitchen cold, first water', 'Pipes or faucet, if 2 is fine'], ['2', 'Kitchen cold, after 2 minutes', 'Compare with 3'], ['3', 'Tap before the softener', 'Well or city water'], ['4', 'After your filter', 'Old cartridge, if 2 is fine'], ['5', 'Bottled water', 'Your glasses or your nose']], [0.5, 1.5, 1.5], size=19)
    d.note('Skip the test if water smells like fuel or solvent, or after a flood.', 'red')


@diagram('no-hot-water-decision', 'No hot water: follow the clues')
def _(d):
    d.decision([('Smell of gas?', 'Go outside and call the gas company or 911.', 'red'), ('Water on the floor by the heater?', 'Close the cold valve, power or gas off. Call.', 'red'), ('Is only one tap cold?', 'Mixing valve in that fixture.', 'green'),
                ('Used a lot in the last hour?', 'Wait 1 to 2 hours.', 'green'), ('Breaker off, or pilot out?', 'Reset or relight once, by the label.', 'amber')], ('Still cold: element, thermostat or gas valve. Technician.', 'gray'))


@diagram('septic-slow-drain-triage', 'Slow drains on a septic system')
def _(d):
    d.decision([('Has sewage come up indoors?', 'Stop all water. Emergency call.', 'red'), ('Is only one drain slow?', 'Clog in that pipe.', 'green'), ('Is a red light or buzzer on?', 'Pump, float or power. Use little water.', 'amber'),
                ('Wet or smelly ground over the field?', 'Field is overloaded. Keep people away.', 'red'), ('Days of heavy rain?', 'Save water. Often better when the soil dries.', 'amber')], ('Else: main line, tank level or outlet filter.', 'gray'))


@diagram('precharge-drawdown-bars', 'Water per pump cycle, 44-gallon tank, 40/60 switch')
def _(d):
    bars(d, [('38 psi of air (right)', 11.3, '11.3 gal', TOP), ('30 psi', 9.6, '9.6 gal', MID), ('20 psi', 7.5, '7.5 gal', LOW), ('10 psi', 5.3, '5.3 gal', HOT)], 11.3, 'Our arithmetic from the gas law. Less water per cycle means more pump starts.', 220)


@diagram('freeze-risk-scale', 'Lowest temperature beside the filters')
def _(d):
    d.scale([('Safe. Nothing to do', 'over 50°F', OKG), ('Watch it. Close drafts', '40 – 50°F', YEL), ('Add heat, or relieve pressure and drain', '33 – 40°F', ORA), ('Ice can form. Check for cracks before use', '32°F or less', BAD)], 'Two 3M softener manuals ask owners to drain below 33°F or 40°F. Read yours.')


@diagram('tank-material-site-decision', 'Which septic tank suits the site?')
def _(d):
    d.decision([('Only one type on the county’s list?', 'That decides it.', 'gray'), ('Will cars drive over it?', 'Traffic-rated tank. Usually concrete.', 'amber'), ('High groundwater in spring?', 'Concrete, or a light tank with straps and slab.', 'amber'),
                ('No way in for a crane truck?', 'Plastic or fiberglass.', 'sky'), ('Acid or sulfate soil?', 'Plastic or fiberglass.', 'sky')], ('None of these: compare full quotes, not tank prices.', 'green'))


@diagram('old-well-options-decision', 'What to do with an unused well')
def _(d):
    d.decision([('Is the hole open or badly covered?', 'Cover and fence it today.', 'red'), ('Is the casing broken, or is it a dug well?', 'Have it sealed.', 'red'), ('House now on city water?', 'Ask the state: seal it, or keep it fully separate.', 'amber'),
                ('Will you use it within a year?', 'Tight cap, and a permit if your state asks.', 'amber')], ('No use for it: licensed sealing, and keep the record.', 'green'))


@diagram('shock-or-not-decision', 'Should this well be shocked?')
def _(d):
    d.decision([('Cap, casing or drainage damaged?', 'Repair first. Chlorine closes no hole.', 'red'), ('Well in a pit, dug or without records?', 'Professional only.', 'red'), ('Positive again after an earlier shock?', 'Stop. Find the source, or fit UV or a feeder.', 'amber'),
                ('Arsenic common in your area?', 'Ask the health department. Test arsenic after.', 'amber')], ('Sound well after a repair or one positive test: yes.', 'green'))


@diagram('specialty-media-needed-decision', 'Special media, or something simpler?')
def _(d):
    d.decision([('No certified lab report yet?', 'Test first. Buy nothing.', 'red'), ('Only drinking water matters?', 'Certified RO at the sink covers several at once.', 'green'), ('Mostly arsenic III?', 'Oxidize it first, whatever comes next.', 'amber'),
                ('Much iron or hardness as well?', 'Treat those before the special tank.', 'amber')], ('Whole house needs it: two tanks in a row, test tap between.', 'teal'))


@diagram('septic-freeze-risk-decision', 'Will my septic system freeze?')
def _(d):
    d.decision([('House empty for weeks?', 'Risk. Plan heat and warm water, or a shutdown.', 'red'), ('Does a drip or furnace drain into it?', 'Fix it, or collect it in a small pump.', 'red'), ('New system with bare soil?', 'Cover it with mulch or straw in fall.', 'amber'),
                ('Snow packed by cars or paths?', 'Move the traffic.', 'amber'), ('Field already wet in fall?', 'Call a professional before the frost.', 'red')], ('Used daily, grass long, no drips: low risk.', 'green'))


@diagram('filter-life-scale', 'How long did the cartridge last?')
def _(d):
    d.scale([('Look at the seal: water may be passing by', 'over 6 months', '#BAE6FD'), ('Normal', '2 – 6 months', OKG), ('Go wider, or add a coarse stage', '2 – 8 weeks', YEL), ('Find the source: well, rust or slime', 'under 2 weeks', BAD)], 'Our planning guide for a whole-house sediment cartridge. Go by the gauge if you have one.')


@diagram('arkansas-well-test-by-area', 'Arkansas: what to test, by area')
def _(d):
    d.table(['Area', 'Known from studies', 'Test for'], [['Delta (east)', 'Iron and manganese; arsenic in some shallow wells', 'Arsenic, iron, manganese, nitrate'], ['Ozarks (northwest)', 'Limestone and karst; arsenic low', 'Bacteria after rain, nitrate, hardness'], ['Ouachitas and river valley', 'Mixed rock and river sand', 'Bacteria, iron, pH'], ['Everywhere', '—', 'Bacteria and nitrate every year']], [1, 1.4, 1.4], size=18)


@diagram('backup-battery-runtime-bars', 'Hours from one 100 amp-hour battery')
def _(d):
    bars(d, [('Pump never stops', 5, '5 hours', HOT), ('Runs half the time', 10, '10 hours', LOW), ('1 minute in 5', 25, '25 hours', MID), ('1 minute in 9', 45, '45 hours', TOP)], 45, 'Our arithmetic: half of the battery used, pump draws 10 amps. Old or cold batteries give less.', 220)


@diagram('propane-tankless-ready-decision', 'Is the house ready for propane tankless?')
def _(d):
    d.decision([('Small cylinders only, no large tank?', 'Too little gas. Ask the supplier first.', 'red'), ('Has nobody added up all the BTUs?', 'Get the sum and the pipe size in writing.', 'amber'), ('Water harder than about 7 grains?', 'Plan a softener or yearly descaling.', 'amber'),
                ('No outlet or drain nearby?', 'Add both to the quote.', 'amber')], ('All settled: size it for January’s cold water.', 'green'))


@diagram('prv-pressure-reading-decision', 'What the gauge says about the valve')
def _(d):
    d.decision([('Over 80 psi all day?', 'Valve missing or failed. Plumber.', 'red'), ('Climbs with the heater off and no water used?', 'Valve seat leaks.', 'amber'), ('Climbs only when the heater runs?', 'Heat expansion. Check the expansion tank.', 'amber'),
                ('Falls by half when two taps run?', 'Clogged strainer or narrow pipe.', 'amber'), ('Low all day?', 'Setting, or a half-closed valve.', 'amber')], ('Steady at 50 to 60: good. Note the date.', 'green'))


@diagram('legionella-return-home-steps', 'First minutes back home')
def _(d):
    d.steps([('Window open, fan on', 'Children stay out of the bathroom.'), ('Shower head off or under water', 'Keeps the mist down.'), ('Hot water', 'Until fully hot, then some minutes more.'), ('Cold water', 'Some minutes.'), ('Every other tap', 'Guest bath, basement, outdoors.'), ('Humidifier, ice, pitcher', 'Empty and start fresh.')], tone='sky')


@diagram('tank-tankless-payback', 'Years until tankless pays back')
def _(d):
    d.table(['Extra price', 'Saves $50 a year', 'Saves $100', 'Saves $150'], [['$1,000', '20 years', '10', '7'], ['$1,500', '30 years', '15', '10'], ['$2,000', '40 years', '20', '13'], ['$2,500', '50 years', '25', '17']], [1, 1.3, 1, 1], size=20)
    d.note('Our arithmetic, without descaling or repairs. Put in your own quotes and bills.', 'sky', 'i')


@diagram('tankless-fault-decision', 'Tankless heater: first step')
def _(d):
    d.decision([('Smell of gas or burning?', 'Leave. Call from outside.', 'red'), ('Display dark?', 'Plug, outlet and breaker.', 'green'), ('Below freezing, and no water at all?', 'Frozen. Water, gas and power off. Let it thaw.', 'red'),
                ('Error code on the display?', 'Photo, manual, one reset.', 'amber'), ('Hot water weak or uneven?', 'Clean the inlet screen, then descale.', 'green')], ('Still not right: technician trained on that brand.', 'gray'))


@diagram('outdoor-faucet-drip-decision', 'Outdoor faucet: where does it leak?')
def _(d):
    d.decision([('Inside the wall or basement?', 'Water off now. Split pipe. Plumber.', 'red'), ('From the spout when closed?', 'Washer or seat.', 'green'), ('Around the handle?', 'Packing nut, a quarter turn.', 'green'),
                ('From the cap on top?', 'Vacuum breaker kit.', 'green')], ('Only at the hose: new rubber washer.', 'green'))


@diagram('sump-pump-fault-decision', 'Sump pump: find the fault')
def _(d):
    d.decision([('Water near outlets or cords?', 'Stay out. Power off from a dry place.', 'red'), ('Outlet dead?', 'Reset GFCI or breaker once.', 'amber'), ('Pump silent, float up?', 'Float switch or motor.', 'amber'),
                ('Hums, but moves no water?', 'Unplug. Clear the inlet or outlet pipe.', 'amber'), ('Pit refills when it stops?', 'Check valve.', 'green')], ('Runs well but cannot keep up: larger pump or backup.', 'gray'))
