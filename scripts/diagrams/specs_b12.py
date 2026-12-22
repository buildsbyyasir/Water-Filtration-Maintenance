"""Batch 12 diagrams: one new picture for each of the 30 pages deepened in the fifth batch of Dec 22, 2026."""
from reg import diagram
from lib import C
from specs_b07 import bars

LOW, MID, TOP, HOT = C['waterd'], C['sky'], C['teal'], '#F2B8A0'
OKG, YEL, ORA, BAD = '#86EFAC', '#FDE68A', '#FDBA74', '#FCA5A5'


@diagram('sand-point-site-decision', 'Will a sand point work here?')
def _(d):
    d.decision([('Is the soil clay, or full of cobbles?', 'No. Ask about a drilled well.', 'red'), ('Is there rock within 25 feet?', 'No. Ask about a drilled well.', 'red'), ('Is water deeper than about 20 feet?', 'Too deep for a pump at the top.', 'red'),
                ('Is a septic system or barnyard close by?', 'Ask the county for the legal distance first.', 'amber'), ('Do you want to drink it?', 'Only after a clean lab test, and with disinfection if advised.', 'amber')], ('Sand, shallow water, garden use: a good candidate.', 'green'))


@diagram('septic-full-overfull-decision', 'What does “full” mean in your tank?')
def _(d):
    d.decision([('Is the level above the outlet pipe?', 'Filter, pump or field is holding water back.', 'red'), ('Is the level below the outlet pipe?', 'The tank is leaking. Have it checked.', 'red'), ('Does water run back in while pumping?', 'The drain field is soaked.', 'red'),
                ('Are sludge and scum over a third of the depth?', 'Time to pump.', 'amber'), ('Drains slow, but the level is normal?', 'Clog in the house line.', 'amber')], ('Water up to the outlet, thin layers: a normal, healthy tank.', 'green'))


@diagram('water-cost-per-gallon-compared', 'Cost of one gallon of drinking water')
def _(d):
    bars(d, [('Tap water', 1, 'about 1 cent', LOW), ('Tap through a filter', 26, '10 to 40 cents', MID), ('Bottled water', 307, '$3.07', HOT)], 307, 'Bottled: 2.4 cents an ounce, International Bottled Water Association, 2025. Tap: North Carolina average, 2026.', 220)


@diagram('which-sand-filter', 'Four machines called “sand filter”')
def _(d):
    d.table(['Type', 'Speed', 'How it is cleaned', 'Job'], [['Slow sand', 'Very slow', 'Scrape off a thin layer', 'Drinking water, then disinfect'], ['Biosand', 'Very slow, by bucket', 'Stir the top layer', 'One household, then disinfect'], ['Pressure sand', 'Fast', 'Backwash', 'Dirt before other treatment'], ['Pool sand', 'Very fast', 'Backwash', 'Pools only']], [1, 1.1, 1.2, 1.4], size=18)
    d.note('Never backwash a slow filter. It washes away the living layer that does the work.', 'amber')


@diagram('well-record-search-order', 'Where to look for a well record')
def _(d):
    d.steps([('Papers at home', 'Closing file, pump invoices, inspection report.'), ('Tag on the casing', 'Note the number. Do not open the cap.'), ('State well database', 'Map first, then name and address.'), ('County health office', 'Permits and old water tests.'), ('The driller', 'Name on the tag or the log next door.'), ('Neighbors’ logs', 'The best estimate, if yours is lost.')], tone='sky')


@diagram('leak-location-decision', 'Where is the hidden leak?')
def _(d):
    d.decision([('Main valve closed, dial still turns?', 'Yard line between meter and house.', 'red'), ('Stops when a toilet valve is closed?', 'That toilet. Flapper or fill valve.', 'green'), ('Stops when the heater’s cold valve is closed?', 'Hot water side.', 'amber'),
                ('Stops when the outdoor valve is closed?', 'Hose tap or irrigation.', 'green')], ('Still turning: wall or floor. Call leak detection.', 'gray'))


@diagram('faucet-mount-fit-check', 'Will a faucet filter fit?')
def _(d):
    d.decision([('Is it a pull-down or pull-out faucet?', 'It will not fit. Pitcher or under-sink filter.', 'red'), ('Does the tip not unscrew?', 'It will not fit without a new faucet.', 'red'), ('Is there less than a hand of space above the sink?', 'Pots will bump into it. Try a countertop filter.', 'amber'),
                ('Is the tip square, or an unusual size?', 'Ask the maker for an adapter first.', 'amber')], ('Round tip that unscrews, with threads: it should fit.', 'green'))


@diagram('sewer-and-water-share', 'An average combined monthly bill')
def _(d):
    bars(d, [('Sewer, about 59%', 51, 'about $51', TOP), ('Water, about 41%', 35, 'about $35', LOW)], 60, 'Total $86.41 for 4,800 gallons: Teodoro survey, 2025. Share: Bluefield Research. Split: our arithmetic.', 220)


@diagram('supply-vs-drain-pipes', 'Supply pipe or drain pipe?')
def _(d):
    d.table(['', 'Supply', 'Drain'], [['Inside', 'Always full', 'Mostly empty'], ['Pressure', 'About 40 to 80 psi', 'None. Gravity only'], ['Size', '1/2 to 1 inch', '1-1/4 to 4 inches'], ['Direction', 'Any, even up', 'Must slope down'], ['Also needs', 'Shut-off valves', 'Traps and vents'], ['When it leaks', 'Sprays all the time', 'Only when used']], [1, 1.4, 1.4], size=20)


@diagram('hardness-lookup-next-step', 'You have looked up the number. Now what?')
def _(d):
    d.decision([('Is a seller’s number far above the lookup?', 'Test again yourself before you sign.', 'red'), ('Is there a softener already?', 'Test before and after it.', 'amber'), ('Are you on city water?', 'Ask the utility for hardness at your address.', 'sky')],
               ('On a well: test your own tap. Neighbors can differ.', 'green'))


@diagram('tannin-or-iron-test', 'Yellow or brown water: tannins or iron?')
def _(d):
    d.table(['Home test', 'Tannins', 'Iron'], [['Glass overnight', 'Color stays even', 'Orange powder sinks'], ['White bucket', 'Like weak tea, clear', 'Cloudy or rusty'], ['Drops of bleach', 'Color fades', 'Orange specks form'], ['Taste', 'Earthy, a little tart', 'Like metal']], [1.1, 1.4, 1.4], size=20)
    d.note('Do not drink the bleach test. Both can be present, so let a lab confirm.', 'amber')


@diagram('ro-diy-or-plumber', 'Install RO yourself, or call someone?')
def _(d):
    d.decision([('Do you rent, with no written permission?', 'Countertop RO instead.', 'amber'), ('Stone counter with no spare hole?', 'Stone worker, or a three-way faucet.', 'red'), ('Does the shut-off valve not close fully?', 'Plumber first. Replace the valve.', 'red'),
                ('Is there no space for a tank?', 'Tankless model. Needs an outlet.', 'amber'), ('Never connected a faucet before?', 'Ask a handy friend, or a plumber.', 'amber')], ('None of these: a good afternoon job.', 'green'))


@diagram('tub-stopper-types', 'What holds your tub stopper?')
def _(d):
    d.cards([dict(title='Lift and turn', text='Knob in the middle. Unscrew it, or find a small screw under the knob.'), dict(title='Toe touch', text='Spring inside. Open it, hold the shaft and unscrew the cap.'), dict(title='Push and pull', text='Pull up, unscrew the knob, then the shaft.'), dict(title='Trip lever', text='Lever on the overflow plate. Two screws, then pull the rod out.')], cols=2, tone='sky')
    d.note('Lay a towel in the tub first, so no screw falls into the drain.', 'amber')


@diagram('uv-ready-checklist', 'Is the water clear enough for UV?')
def _(d):
    d.table(['Test', 'Common maker’s limit', 'If higher'], [['Iron', '0.3 mg/L', 'Iron filter first'], ['Manganese', '0.05 mg/L', 'Filter first'], ['Hardness', '7 grains per gallon', 'Softener first'], ['Turbidity', '1 NTU', '5 micron filter first'], ['Tannins', '0.1 mg/L', 'Treat, and ask the maker'], ['UV transmittance', 'At least 75%', 'Ask the maker (if lower)']], [1.1, 1.3, 1.4], size=19)


@diagram('service-line-leak-test', 'Is the leak in the yard line?')
def _(d):
    d.steps([('Turn off all water', 'Ice maker, softener and sprinklers too.'), ('Open the meter lid', 'Find the small leak dial.'), ('Dial turning?', 'Close the main valve in the house.'), ('Still turning', 'The leak is between the meter and the house.'), ('Stopped', 'The leak is indoors.')], tone='teal')


@diagram('air-in-water-clock', 'When does the tap spit?')
def _(d):
    d.table(['When', 'Look at'], [['First thing in the morning', 'Check valve or drop pipe'], ['After long use', 'Well level has dropped to the pump'], ['Each time the pump starts', 'Hole in the pipe above the water'], ['Hot tap only', 'Water heater'], ['One tap only', 'Aerator or a new filter'], ['All the time, tiny bubbles', 'Gas in the groundwater. Test it'], ['After a repair', 'Trapped air. It clears by itself']], [1.2, 1.4], size=20)


@diagram('aquarium-water-choice', 'Which water for your tank?')
def _(d):
    d.decision([('Is it a reef or marine tank?', 'RO/DI water plus salt mix.', 'teal'), ('Soft-water fish or sensitive shrimp?', 'RO mixed with tap, or RO plus minerals.', 'sky'), ('Are nitrate or phosphate high in the tap?', 'RO mixed with tap.', 'sky'),
                ('Does the tap swing through the year?', 'RO plus minerals, for steady water.', 'amber')], ('Hardy fish, steady tap: tap water with dechlorinator.', 'green'))


@diagram('heater-scale-by-hardness', 'How often to clean the heater')
def _(d):
    d.table(['Hardness', 'Tank heater', 'Tankless heater'], [['Under 3.5 gpg', 'Flush once a year', 'Descale every 2 years'], ['3.5 to 7', 'Flush once a year', 'Once a year'], ['7 to 10.5', 'Twice a year', 'Once or twice a year'], ['Over 10.5', 'Twice a year; think about softening', 'Twice a year; soften first']], [1, 1.4, 1.4], size=20)
    d.note('Our planning guide. The manual for your heater comes first.', 'sky', 'i')


@diagram('radon-air-then-water', 'Radon: test air first, then water')
def _(d):
    d.decision([('Is the air under 4 pCi/L?', 'Water is seldom urgent. Test again in some years.', 'green'), ('Are you on city water?', 'It is soil gas. Call a radon contractor.', 'amber'), ('Well water over 10,000 pCi/L?', 'Usually aeration. Ask the state radon office.', 'red'),
                ('Well water between 4,000 and 10,000?', 'Ask which level your state uses.', 'sky')], ('Well water lower than that: treat the soil gas first.', 'gray'))


@diagram('vfd-worth-it-decision', 'Is a constant pressure system worth it?')
def _(d):
    d.decision([('Does the well run out of water?', 'No. Storage tank or well work first.', 'red'), ('Does the pump click on and off?', 'Check the pressure tank first.', 'amber'), ('Is one filter causing the weak flow?', 'Change the cartridge.', 'green'),
                ('Is the pump near the end of its life?', 'Wait, and buy pump and drive together.', 'amber')], ('Good well, several showers and irrigation: worth a quote.', 'green'))


@diagram('apartment-filter-picker', 'Which filter for your apartment?')
def _(d):
    d.decision([('Nitrate, arsenic or fluoride to remove?', 'Countertop RO certified for it.', 'teal'), ('Pull-down faucet?', 'Pitcher or countertop filter.', 'sky'), ('Faucet tip unscrews?', 'Faucet filter. Easy to take along.', 'sky'),
                ('Landlord says yes in writing?', 'Under-sink filter with a push-fit adapter.', 'green')], ('Not sure: a certified pitcher is a safe start.', 'gray'))


@diagram('softener-for-iron-decision', 'Can the softener handle this iron?')
def _(d):
    d.decision([('Is water already rusty at the tap?', 'Filter first. Rust clogs resin.', 'red'), ('Is iron above about 2 to 3 ppm?', 'Iron filter first.', 'red'), ('Is there slime in the toilet tank?', 'Treat iron bacteria first.', 'red'),
                ('Is manganese above 0.05 ppm?', 'Filter made for manganese.', 'amber'), ('Is the pH above 8?', 'Iron turns to rust early. Ask a professional.', 'amber')], ('Clear water, low iron: softener with resin cleaner.', 'green'))


@diagram('nitrate-result-action-scale', 'Your nitrate result, in mg/L as nitrogen')
def _(d):
    d.scale([('Close to natural. Test once a year', 'under 1', OKG), ('People add some. Keep testing', '1 – 3', YEL), ('Look for the source; test in spring', '3 – 10', ORA), ('Not for babies. Treat before drinking', 'over 10', BAD)], 'If the lab reports “nitrate as NO3,” divide by 4.4 first. Boiling makes it worse.')


@diagram('housing-size-by-bathrooms', 'Which filter housing for the main line?')
def _(d):
    d.table(['Home', 'Peak flow', 'Housing', 'Ports'], [['One tap', '1 – 2 gpm', '2.5 × 10 in', '1/4 – 1/2 in'], ['1 bathroom', '4 – 6 gpm', '4.5 × 10 in', '3/4 in'], ['2 – 3 bathrooms', '7 – 12 gpm', '4.5 × 20 in', '1 in'], ['4 or more', '12 – 20 gpm', 'Two 4.5 × 20 in, side by side', '1-1/2 in']], [1.1, 1, 1.4, 1], size=19)
    d.note('Our planning guide. Check the flow on the cartridge’s own data sheet.', 'sky', 'i')


@diagram('greensand-or-other-media', 'Greensand, or something simpler?')
def _(d):
    d.decision([('Is the pH below 6.5?', 'Neutralizer first.', 'amber'), ('Is the well too weak to backwash?', 'Smaller tanks, or another method.', 'amber'), ('Manganese, sulfur or arsenic as well?', 'Greensand with chlorine feed.', 'teal'),
                ('Clear water, iron under 2 ppm, and hard?', 'A softener may do both.', 'green')], ('Only iron, under about 5 ppm: air injection.', 'green'))


@diagram('water-odor-where-when', 'Where does the smell come from?')
def _(d):
    d.decision([('Like gasoline, paint or solvent?', 'Stop using it. Call the health department.', 'red'), ('Gone when the glass leaves the sink?', 'The drain, not the water.', 'green'), ('Only in hot water?', 'Water heater. Often the anode.', 'amber'),
                ('Only at one tap?', 'Aerator, hose or branch pipe.', 'green'), ('Only after the softener or filter?', 'Clean it or change the cartridge.', 'amber')], ('Everywhere, hot and cold: the well or the city’s source.', 'sky'))


@diagram('septic-label-reader', 'Words on the bottle, in septic terms')
def _(d):
    d.table(['The label says', 'For your tank'], [['Septic safe', 'The seller’s claim. No federal test'], ['Safer Choice (EPA)', 'Milder ingredients'], ['Biodegradable', 'Breaks down one day. Says little about speed'], ['Flushable', 'Does not mean it falls apart'], ['Antibacterial', 'Small amounts only'], ['Danger, Poison, Corrosive', 'Keep it out of the drain']], [1, 1.6], size=20)


@diagram('which-limit-what-action', 'Over a limit: how fast to act?')
def _(d):
    d.decision([('Nitrate or E. coli over the MCL?', 'Today. Use other water for drinking.', 'red'), ('Another MCL, such as arsenic?', 'Confirm, then treat within weeks.', 'amber'), ('Lead at or over the action level?', 'Certified filter now. Then find the source.', 'red'),
                ('Over an SMCL, such as iron?', 'When the taste or stains bother you.', 'green')], ('Only above the goal (MCLG): legal, but lower is better.', 'sky'))


@diagram('two-wire-three-wire-identify', '2-wire or 3-wire pump?')
def _(d):
    d.decision([('Gray box on the wall with a horsepower label?', '3-wire pump with a control box.', 'teal'), ('Box with a display and a fan?', 'Constant pressure drive. Ask its maker.', 'sky'), ('Cable straight from switch to well?', 'Probably a 2-wire pump.', 'green'),
                ('Is the motor above 1-1/2 hp?', 'Nearly always 3-wire.', 'teal')], ('Still unsure: old invoice or well log. Leave covers on.', 'gray'))


@diagram('disposal-and-softener-load', 'Gallons a week into the septic tank')
def _(d):
    bars(d, [('Garbage disposal', 14, 'about 14', LOW), ('Softener, 2 cycles', 100, 'about 100', MID), ('Laundry, 7 loads', 140, 'about 140', TOP), ('Slow toilet leak', 700, 'about 700', HOT)], 700, 'Our arithmetic: 2 gal a day, 50 gal a cycle, 20 gal a load, 100 gal a day. Your numbers will differ.', 220)
