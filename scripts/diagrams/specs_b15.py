"""Batch 15 diagrams: 20 toilet, drain and faucet pages, Dec 23, 2026. Part 2: charts, steps and tables."""
from reg import diagram
from lib import C
from specs_b07 import bars

LOW, MID, TOP, HOT = C['waterd'], C['sky'], C['teal'], '#F2B8A0'
OKG, YEL, ORA, BAD = '#86EFAC', '#FDE68A', '#FDBA74', '#FCA5A5'


@diagram('toilet-clog-or-main-line', 'Toilet clog or main line?')
def _(d):
    d.decision([('Water coming up in a tub or floor drain?', 'Main line. Stop all water and call.', 'red'), ('Does the toilet gurgle when the washer or tub drains?', 'Shared drain or vent. Do not plunge. Call.', 'amber'), ('Are all drains slow?', 'Main line, or a full septic tank.', 'amber'),
                ('Do paper and water go down slowly here only?', 'Partial clog. Soap and hot water.', 'green'), ('Is the bowl full and still?', 'Toilet clog. Plunger, then auger.', 'green')], ('Works again: check what was flushed.', 'gray'))


@diagram('unclog-toilet-no-plunger-steps', 'Unclog it without a plunger')
def _(d):
    d.steps([('Stop the water', 'Flapper down, valve closed.'), ('Make room', 'Scoop some water into a bucket.'), ('Dish soap', 'About half a cup. Wait ten minutes.'), ('Hot tap water', 'Half a gallon to a gallon, from waist height. Never boiling.'), ('Wait 20 to 30 minutes', 'A falling level means it works.'), ('Test with a bucket', 'Flush only when it runs away freely.')], tone='teal')


@diagram('toilet-unclog-tool-reach', 'How far does each method reach?')
def _(d):
    bars(d, [('Soap and hot water', 1.5, 'the bend', LOW), ('Flange plunger', 3, 'bend and flange', MID), ('Toilet auger, 3 to 6 ft', 6, 'to about 6 ft', TOP), ('Drain machine from the cleanout', 15, '50 ft and more', HOT)], 15, 'Bars show the order and not exact lengths.', 270)


@diagram('fill-valve-or-flapper', 'Fill valve or flapper?')
def _(d):
    d.decision([('Is water running into the overflow pipe?', 'Lower the float. If it still runs: fill valve.', 'amber'), ('Does the level sink by itself?', 'Flapper or chain. Do the dye test.', 'amber'), ('Hiss, but the level is right?', 'Clean the seal in the fill valve cap.', 'green'),
                ('Tank fills very slowly?', 'Grit in the valve, or stop valve half closed.', 'green')], ('No water at all: supply closed or valve stuck.', 'gray'))


@diagram('replace-fill-valve-steps', 'Replace a fill valve in eight steps')
def _(d):
    d.steps([('Close the valve and flush', 'Sponge out the rest.'), ('Undo hose and nut', 'Bucket below.'), ('Lift out the old valve', 'Wipe the hole.'), ('Set the height', 'Cap about 3 in above the overflow pipe.'), ('Washer on, valve in', 'Flat on the tank floor.'), ('Nut by hand', 'Plus a quarter to a half turn.'), ('Clip the refill tube', 'Into the pipe from above, not pushed down.'), ('Water on', 'Check for drips. Set the level.')], tone='sky')


@diagram('open-fill-valve-water-waste', 'What a leak in the tank wastes')
def _(d):
    bars(d, [('Small leak', 30, '30 gal/day', LOW), ('Medium leak', 250, '250 gal/day', MID), ('Open fill valve', 4000, 'up to 4,000 gal/day', HOT)], 4000, 'Source: New York City Department of Environmental Protection.', 190)


@diagram('running-toilet-decision', 'Why does it keep running?')
def _(d):
    d.decision([('Does it stop when you press the flapper?', 'Chain too short or caught, or a worn flapper.', 'green'), ('Is water going into the overflow pipe?', 'Lower the float to 1/2 inch below the pipe.', 'green'), ('Still rising with the float held up?', 'Clean or replace the fill valve.', 'amber'),
                ('Dye in the bowl after 15 minutes?', 'New flapper. Clean the seat.', 'amber')], ('No dye, but it refills: refill tube is too deep in the pipe.', 'gray'))


@diagram('ghost-flush-timing', 'How big is the leak? Time the refills')
def _(d):
    d.table(['Tank refills every', 'Gallons a day', 'What to do'], [['2 hours', '6', 'New flapper soon'], ['1 hour', '12', 'New flapper this week'], ['30 minutes', '24', 'This week'], ['10 minutes', '72', 'Today'], ['5 minutes', '144', 'Close the valve now']], [1.3, 1, 1.5], size=20)
    d.note('Our arithmetic, at half a gallon for each refill.', 'sky', 'i')


@diagram('replace-flapper-steps', 'Change a flapper')
def _(d):
    d.steps([('Close the valve and flush', ''), ('Unhook chain and ears', 'Note how the chain was set.'), ('Match the size', '2-inch or 3-inch opening.'), ('Clean the seat', 'Cloth or plastic pad. It must feel smooth.'), ('New flapper on', 'About 1/2 inch of slack in the chain.'), ('Fill and dye test', 'No color in 15 minutes: done.')], tone='teal')


@diagram('running-toilet-water-cost', 'Gallons lost each day')
def _(d):
    bars(d, [('Small, silent', 30, '30', LOW), ('Often quoted average', 200, '200', MID), ('Medium', 250, '250', TOP), ('Large, by NYC', 6000, 'up to 6,000', HOT)], 6000, 'New York City’s chart; Texas, Florida and Kentucky water programs for the average.', 230)


@diagram('bucket-test-weak-flush', 'The bucket test')
def _(d):
    d.cards([dict(title='Pour 1-1/2 gallons quickly', text='From waist height, into the hole, in about three seconds.'), dict(title='Watch the bowl', text='Does it empty with a gulp, or rise and hang?'), dict(title='Strong with the bucket', text='The drain is clear. Look in the tank and at the rim holes.'), dict(title='Weak with the bucket', text='Something is in the way: bend, vent or main line.')], cols=2, tone='teal')


@diagram('weak-flush-causes-table', 'Weak flush: match the sign')
def _(d):
    d.table(['You see', 'Cause', 'Fix'], [['Low tank level', 'Float too low', 'Raise it'], ['Flapper drops at once', 'Chain too long', 'Shorten to 1/2 in slack'], ['One side of the bowl stays dry', 'Rim holes blocked', 'Vinegar overnight'], ['Bowl fills slowly, no gulp', 'Siphon jet blocked', 'Clean the jet'], ['Paper goes, solids stay', 'Partial clog', 'Auger'], ['Gurgle in sink or tub', 'Vent or shared drain', 'Plumber']], [1.4, 1.1, 1.1], size=19)


@diagram('flush-without-water', 'Water off? Two ways to flush')
def _(d):
    d.cards([dict(title='Fill the tank', text='Pour to the line inside, then press the handle. Use clean water without sand.'), dict(title='Bucket into the bowl', text='About 1-1/2 gallons, poured quickly. The handle is not needed.'), dict(title='Good water for this', text='Bath, pool, rain or melted snow. Keep drinking water for drinking.'), dict(title='Do not flush when', text='Sewage is backing up, or the city has given a sewer warning.')], cols=2, tone='sky')


@diagram('toilet-leak-paper-test', 'Read the paper test')
def _(d):
    d.decision([('Is the paper wet at the hose or valve?', 'Supply side. Close the valve now.', 'red'), ('Wet under the tank, in tank color?', 'Fill valve nut or tank bolts.', 'amber'), ('Outside of the tank wet all over?', 'Sweat. Dry the air, insulate the tank.', 'green'),
                ('Wet at the base only after a flush?', 'Wax seal or flange. Stop using it.', 'red')], ('All dry: repeat with someone sitting, and three flushes.', 'gray'))


@diagram('wax-ring-replacement-steps', 'Set a toilet on a new seal')
def _(d):
    d.steps([('Empty it', 'Valve closed, flush, sponge.'), ('Undo hose and nuts', ''), ('Lift straight up', 'Two people. 70 to 120 pounds.'), ('Rag in the drain', 'Scrape off all old wax.'), ('Check flange and floor', 'Repair them now, not later.'), ('New bolts, new seal', 'Rag out. Lower straight down.'), ('Press, tighten, test', 'Quarter turns. Shims if it rocks.')], tone='teal')


@diagram('toilet-not-filling-decision', 'Tank does not fill')
def _(d):
    d.decision([('Is the nearest sink dry too?', 'No water in the house. Main, pump or freeze.', 'red'), ('Is the stop valve closed or half open?', 'Open it fully, counterclockwise.', 'green'), ('Does water start when you push the float down?', 'The float was stuck. Free it.', 'green'),
                ('Strong stream from the loose hose?', 'Clean or replace the fill valve.', 'amber')], ('Only a trickle: hose or stop valve.', 'amber'))


@diagram('toilet-refill-time-scale', 'How long should the tank take?')
def _(d):
    d.scale([('Normal at house pressure', '1 – 2 min', OKG), ('Slow. Clean the valve, open the stop fully', '2 – 4 min', YEL), ('Something is choking it', '4 – 8 min', ORA), ('Nearly blocked, or very low pressure', 'over 8 min', BAD)], 'Our planning guide for a 1.28 to 1.6 gallon tank.')


@diagram('bowl-level-drops-decision', 'The bowl loses water')
def _(d):
    d.decision([('Does it drop when a tub or sink drains?', 'Vent or shared drain pulls it out.', 'amber'), ('Is a strand of paper hanging in the bend?', 'Wicking. Run an auger through.', 'green'), ('Does food coloring fade, floor dry?', 'Crack inside the bend. New toilet.', 'red'),
                ('Is the bathroom rarely used?', 'Evaporation. Flush once a month.', 'green')], ('Only sways in the wind: normal.', 'gray'))


@diagram('toilet-stain-color-guide', 'The color names the stain')
def _(d):
    d.table(['Color', 'What it is', 'Use'], [['White, gray', 'Lime scale', 'Vinegar or citric acid'], ['Yellow, brown', 'Scale with iron', 'Citric acid, rust and lime cleaner'], ['Orange, red', 'Iron, rust', 'Rust remover, no bleach'], ['Black', 'Manganese, or mold above the water', 'Acid, or disinfectant'], ['Pink', 'Bacteria film', 'Disinfectant, weekly'], ['Blue-green', 'Copper', 'Mild acid; test the pH']], [1, 1.4, 1.5], size=19)
    d.note('Acid and bleach never on the same day in the same bowl.', 'red')


@diagram('toilet-cleaner-never-mix', 'Never together')
def _(d):
    d.table(['One', 'Plus', 'Makes'], [['Bleach', 'Vinegar, citric acid, lime remover', 'Chlorine gas'], ['Bleach', 'Ammonia, many glass cleaners', 'Chloramine gas'], ['Chlorine tank tablet', 'Any acid cleaner', 'Chlorine gas'], ['Drain opener (lye)', 'Acid cleaner', 'Heat and spitting']], [1.1, 1.7, 1.1], size=20)
    d.note('Fumes? Leave the room. Poison Help: 1-800-222-1222.', 'red')


@diagram('remove-toilet-scale-steps', 'Take off a hard water ring')
def _(d):
    d.steps([('Empty the bowl', 'Valve closed, flush, push the water down.'), ('Warm vinegar or citric acid', 'Bath temperature. No bleach anywhere.'), ('Paper strips on the ring', 'Soak them. They hold the acid in place.'), ('Wait', 'Three hours, or overnight.'), ('Nylon brush', 'Repeat if some is left.'), ('Water on', 'Flush twice.')], tone='teal')


@diagram('hardness-grains-toilet-scale', 'Hardness and your toilet')
def _(d):
    d.scale([('Soft. A brush now and then', '0 – 3.5', OKG), ('Moderate. Mild acid cleaner weekly', '3.5 – 7', YEL), ('Hard. Ring within weeks. Think of a softener', '7 – 10.5', ORA), ('Very hard. Scale in jets, valves and heater', 'over 10.5', BAD)], 'Grains per gallon. Multiply by 17.1 for mg/L.')


@diagram('how-a-toilet-works', 'One flush, four stages')
def _(d):
    d.steps([('At rest', 'Tank full. Water in the bend keeps sewer gas out.'), ('The tank drops', 'Water rushes through the rim holes and the siphon jet.'), ('The siphon pulls', 'The bend fills completely and sucks the bowl empty.'), ('Refill', 'Flapper closes. Tank and bowl fill again.')], tone='sky')


@diagram('toilet-types-compared', 'Toilet types side by side')
def _(d):
    d.table(['Type', 'Needs power', 'Noise', 'Best for'], [['Gravity', 'No', 'Low', 'Most homes'], ['Dual flush', 'No', 'Low', 'Saving water'], ['Pressure-assisted', 'No', 'High', 'Clogs, rentals'], ['Flushometer', 'No', 'High', 'Public buildings'], ['Electric tankless', 'Yes', 'Medium', 'Tight, modern baths'], ['Upflush', 'Yes', 'Medium', 'Basements']], [1.4, 1, 0.9, 1.4], size=19)


@diagram('gallons-per-flush-by-era', 'Gallons for one flush')
def _(d):
    bars(d, [('Old models, up to', 6, '6 gal', HOT), ('Common in the 1980s', 3.5, '3.5 gal', '#FDBA74'), ('Federal limit today', 1.6, '1.6 gal', MID), ('WaterSense', 1.28, '1.28 gal', TOP)], 6, 'EPA and the US Department of Energy; 3.5 is the usual figure for that time.', 230)


@diagram('map-score-scale', 'Reading a MaP score')
def _(d):
    d.scale([('Weak. Expect second flushes', 'under 350 g', BAD), ('Fair, for a guest bathroom', '350 – 500 g', YEL), ('Good for a family', '600 – 800 g', OKG), ('Top score. Fewest clogs', '1,000 g', '#4ADE80')], 'Our reading guide. Free list: map-testing.com.')


@diagram('toilet-replacement-cost-bars', 'Toilet installed: what is published')
def _(d):
    bars(d, [('HomeAdvisor average', 374, '$374', LOW), ('Fixr average', 450, '$450', MID), ('HomeAdvisor, upper typical', 533, '$533', TOP), ('Fixr, upper range', 800, '$800', HOT)], 800, 'Lower ends: $224 (HomeAdvisor) and $250 (Fixr). Checked Dec 23, 2026.', 240)


@diagram('toilet-repair-or-replace', 'Repair or replace?')
def _(d):
    d.decision([('Crack you can feel in tank or bowl?', 'Replace it soon.', 'red'), ('Uses 3.5 gallons or more?', 'Replace. Ask for a rebate first.', 'amber'), ('Third repair this year?', 'Replace.', 'amber'),
                ('Only running, hissing or slow to fill?', 'Repair. Parts cost a few dollars.', 'green'), ('Leaks at the base, bowl sound?', 'New seal. Check flange and floor.', 'green')], ('Works, but you want another height: your choice.', 'gray'))


@diagram('remove-toilet-steps', 'Take the old toilet out')
def _(d):
    d.steps([('Water off, tank and bowl empty', 'Sponge out the last inch.'), ('Undo the hose', 'Bucket below.'), ('Undo or cut the floor bolts', ''), ('Cut the caulk, rock gently', ''), ('Lift straight up', 'With a helper.'), ('Rag in the drain', 'Then scrape the wax.')], tone='amber')


@diagram('install-toilet-steps', 'Set the new toilet')
def _(d):
    d.steps([('Dry fit', 'Mark where it needs shims.'), ('Bolts and seal', 'Rag out of the drain.'), ('Lower once, straight', 'No twisting.'), ('Press and tighten', 'Quarter turns, side to side.'), ('Tank and hose', 'Hand tight, then a quarter turn.'), ('Five test flushes', 'Dry paper at every joint.'), ('Caulk', 'Leave the back open.')], tone='teal')


@diagram('toilet-swap-water-saved', 'Gallons a year for flushing')
def _(d):
    bars(d, [('3.5-gallon toilet', 19163, '19,163', HOT), ('1.6-gallon toilet', 8760, '8,760', MID), ('1.28-gallon toilet', 7008, '7,008', TOP)], 19163, 'Our arithmetic: 15 flushes a day.', 200)


@diagram('gurgling-toilet-decision', 'What does the gurgle mean?')
def _(d):
    d.decision([('Water rising in the tub or shower?', 'Main line. Stop all water. Call now.', 'red'), ('Several drains slow or noisy?', 'Main line, or a full septic tank.', 'red'), ('Bubbles only when the tub or sink drains?', 'Shared branch or vent.', 'amber'),
                ('Bubbles only when you flush here?', 'Partial clog in this toilet. Auger.', 'green')], ('At random: vent, wind or the city line.', 'gray'))


@diagram('toilet-keeps-clogging-causes', 'Clogs again and again')
def _(d):
    d.table(['Reason', 'How to check', 'Cost'], [['Wipes, thick paper', 'Ask at home', 'Free'], ['Low tank level', 'Look in the tank', 'Free'], ['Scale in jets or bend', 'Mirror, rough bowl', 'A little'], ['Stuck object', 'Water passes, paper stops', 'Auger or plumber'], ['Weak old toilet', 'Date, MaP list', 'New toilet'], ['Roots or a sag', 'Camera', 'Highest']], [1.3, 1.4, 1], size=20)


@diagram('where-is-main-shutoff', 'Where to look for the main valve')
def _(d):
    d.cards([dict(title='Basement', text='Front wall, where the pipe comes through.'), dict(title='Crawl space', text='Near the access door or front foundation.'), dict(title='Slab, warm climate', text='Outside by the front tap, or in the meter box.'), dict(title='Slab, cold climate', text='By the water heater, garage or utility closet.'), dict(title='Condo', text='Access panel in bath, kitchen or laundry. Ask.'), dict(title='Private well', text='After the pressure tank. Pump breaker off first.')], cols=2, tone='sky')


@diagram('free-stuck-valve-steps', 'Free a stuck valve gently')
def _(d):
    d.steps([('Find plan B first', 'Curb stop and the utility’s number.'), ('Lubricate the stem', 'Food-safe silicone. Wait 15 minutes.'), ('Loosen the packing nut', 'An eighth of a turn.'), ('Warm the body', 'Hair dryer. Never a flame.'), ('Small turns both ways', 'A little further each time.'), ('Bends or grinds? Stop', 'Call. Replace it with a ball valve.')], tone='amber')


@diagram('yearly-valve-check-table', 'Ten minutes a year')
def _(d):
    d.table(['Valve', 'Test', 'Pass'], [['Main', 'Close it, open a tap', 'Water stops'], ['Toilets', 'Close, flush', 'Tank stays empty'], ['Sinks', 'Close, open the tap', 'No drip'], ['Washer', 'Close after every trip', 'Turns easily'], ['Water heater', 'Quarter turn and back', 'Moves'], ['Outdoor taps', 'Close inside before frost', 'Line drains']], [1, 1.4, 1.1], size=20)


@diagram('sewer-smell-decision', 'Track down a sewer smell')
def _(d):
    d.decision([('Strong rotten eggs, or near a gas appliance?', 'Go outside. Call the gas company or 911.', 'red'), ('Gone after water in every drain?', 'It was a dry trap. Water monthly.', 'green'), ('Strongest at the floor by the toilet?', 'Toilet seal. Does the bowl rock?', 'amber'),
                ('Worst when the shower runs?', 'Slime above the trap. Brush it out.', 'green'), ('Gurgling, or on windy, cold days?', 'Vent. Call a plumber.', 'amber')], ('Still there: smoke test.', 'gray'))


@diagram('smell-water-or-drain-test', 'Smelly water or smelly drain?')
def _(d):
    d.table(['Glass of water, smelled outside', 'So it is'], [['No smell', 'The drain'], ['Hot water smells, cold does not', 'The water heater'], ['Both smell, every tap', 'The well or supply'], ['Smells only for the first seconds', 'The pipes or the faucet']], [1.5, 1.1], size=21)
    d.note('Carry the glass away from the sink. At the sink you cannot tell.', 'sky', 'i')


@diagram('smoke-test-sewer-leak', 'How a smoke test works')
def _(d):
    d.steps([('Tell people', 'Neighbors, tenants, fire department.'), ('Fill the traps, plug the vent', 'Smoke must stay in the pipes.'), ('Blow in test smoke', 'Low pressure, at a cleanout or the roof.'), ('Walk the house', 'Look at walls, floors, cabinets.'), ('Mark the spot', 'Repair, then test again.')], tone='sky')


@diagram('baking-soda-vinegar-reaction', 'What the fizz turns into')
def _(d):
    d.cards([dict(title='Baking soda + vinegar', text='A weak base meets a weak acid.'), dict(title='Carbon dioxide', text='The foam. Escapes up the open drain within minutes.'), dict(title='Water', text='Most of what is left.'), dict(title='Sodium acetate', text='A mild salt. Does not dissolve hair or grease.')], cols=2, tone='teal')
    d.note('Once the fizz stops, the cleaning power is gone. Waiting longer changes nothing.', 'amber')


@diagram('baking-soda-vinegar-amounts', 'Vinegar needed for half a cup of soda')
def _(d):
    bars(d, [('To use up the soda', 1.43, 'about 1.4 liters', HOT), ('Usual recipe: 1 cup', 0.24, '0.24 liter', MID)], 1.43, 'Our arithmetic for 100 grams of soda and 5 percent vinegar.', 220)


@diagram('baking-soda-vinegar-steps', 'Freshen a slow or smelly drain')
def _(d):
    d.steps([('Pull the stopper and the hair', 'The step that helps most.'), ('Hot tap water', 'One minute.'), ('Half a cup of baking soda', 'Push it down with a brush.'), ('One cup of vinegar', 'Cover loosely with a cloth.'), ('Wait 15 minutes', ''), ('Hot tap water again', 'Two minutes. Not boiling in plastic pipe.')], tone='teal')


@diagram('clog-type-tool-match', 'What is stuck, and what gets it out')
def _(d):
    d.table(['Drain', 'Usually', 'First tool'], [['Bathroom sink', 'Hair on the stopper', 'Lift out and clean'], ['Shower, tub', 'Hair', 'Plastic zip strip'], ['Kitchen sink', 'Grease, food', 'Plunger, then the trap'], ['Toilet', 'Paper', 'Soap, plunger, auger'], ['Floor drain', 'Dirt, or the main line', 'Plumber if water rises']], [1.1, 1.3, 1.3], size=20)


@diagram('monthly-drain-routine', 'Five minutes a month')
def _(d):
    d.steps([('Stoppers and hair catchers', 'Pull, clean, put back.'), ('Kitchen drain', 'Dish soap and hot tap water.'), ('Unused drains', 'A quart of water in each.'), ('Under the sinks', 'Feel for drips.'), ('Slow anywhere?', 'Act now, while it still runs.')], tone='green')


@diagram('tub-drain-thread-sizes', 'Two drain threads, two posts')
def _(d):
    d.table(['', 'Coarse', 'Fine'], [['Sold as', '1-1/2 inch', '1-3/8 inch'], ['Threads per inch', '11.5', '16'], ['Real width over threads', 'about 1-7/8 in', 'about 1-5/8 in'], ['Stopper post', '3/8 or 5/16 in', '3/8 or 5/16 in']], [1.4, 1, 1], size=21)
    d.note('Not sure? A kit with a bushing and both posts fits either one.', 'sky', 'i')


@diagram('remove-tub-drain-steps', 'Take out a stuck tub drain')
def _(d):
    d.steps([('Stopper out, hair out', ''), ('Warm the flange', 'Hair dryer, five minutes.'), ('Lubricate the edge', 'Wait.'), ('Drain wrench in the cross', 'Counterclockwise, steady.'), ('Cross broken?', 'Drain extractor.'), ('Pipe turns too?', 'Stop. Call a plumber.')], tone='amber')


@diagram('tub-leak-test-decision', 'Where does the tub leak?')
def _(d):
    d.decision([('Leak while the shower runs straight into the drain?', 'Drain joint or trap.', 'amber'), ('Leak with the tub full but still?', 'Shoe gasket under the tub.', 'amber'), ('Leak when you splash the overflow plate?', 'Overflow gasket.', 'green'),
                ('Leak when you spray the walls?', 'Grout, caulk or the wall behind.', 'amber')], ('Leak all the time: a supply pipe. Close the water.', 'red'))


@diagram('aav-can-i-use-one', 'Is an AAV right here?')
def _(d):
    d.decision([('Does your code forbid them?', 'Use a real vent or a loop vent.', 'red'), ('Is it for a sump or sewage basin?', 'No. It needs an open vent.', 'red'), ('Would it be the only vent of the house?', 'No. One open vent must stay.', 'red'),
                ('Buried in insulation, or walled in?', 'Move it, or add a box with a grille.', 'amber')], ('Fine: ASSE 1051, right DFU, 4 inches up.', 'green'))


@diagram('aav-install-steps', 'A correct AAV installation')
def _(d):
    d.steps([('Tee after the trap', 'Branch points up.'), ('Riser of the same size', 'As high as the cabinet allows.'), ('Pressure test first', 'The valve goes on afterward.'), ('Adapter', 'Glue on the pipe only, never on the valve.'), ('Film off, valve on by hand', 'Upright, thread tape, hand tight.'), ('Fill and drain the sink', 'A soft click is fine. No gurgle.')], tone='teal')


@diagram('faucet-type-identify', 'Name your faucet')
def _(d):
    d.table(['Handle', 'Movement', 'Type'], [['Two', 'Several turns, pressed tight', 'Compression'], ['One or two', 'Smooth quarter or half turn', 'Cartridge'], ['One, over a dome', 'Every direction', 'Ball'], ['One, wide body', 'Very light, up and down', 'Ceramic disk']], [1.1, 1.6, 1.1], size=21)


@diagram('replace-faucet-cartridge-steps', 'Change a faucet cartridge')
def _(d):
    d.steps([('Both valves closed', 'Drain plugged.'), ('Handle off', 'Screw under the cap or at the back.'), ('Clip or nut off', 'Keep it safe.'), ('Mark the direction, pull up', 'Vinegar if it sticks.'), ('Match the number', 'Similar is not the same.'), ('Grease, push in, close up', 'Open the water slowly.')], tone='teal')


@diagram('faucet-drip-waste-bars', 'Small drips, whole years')
def _(d):
    bars(d, [('Faucet, 1 drip a second', 3000, 'over 3,000 gal/year', HOT), ('Showerhead, 10 drips a minute', 500, 'over 500 gal/year', MID)], 3000, 'Source: US EPA WaterSense.', 270)


@diagram('shower-leak-decision', 'Which shower leak is it?')
def _(d):
    d.decision([('Wet ceiling or soft wall?', 'Hidden leak. Test step by step, or call.', 'red'), ('Drips for hours when it is off?', 'Cartridge, or washers in old valves.', 'amber'), ('Sprays at the neck while running?', 'Washer and thread tape.', 'green'),
                ('Water from the tub spout too?', 'Diverter in the spout.', 'green')], ('Stops after 5 to 15 minutes: normal draining.', 'gray'))


@diagram('replace-shower-cartridge-steps', 'Change a shower cartridge')
def _(d):
    d.steps([('Main water off', 'Open the shower to drain it.'), ('Cover the drain', ''), ('Handle, plate, clip', 'Photo at each step.'), ('Pull it straight', 'Brand’s puller if it sticks.'), ('Rinse the body', 'Grease the new O-rings.'), ('Same way round, clip in', ''), ('Reset the hot limit', '120°F at most. Use a thermometer.')], tone='teal')


@diagram('scald-time-scale', 'How fast hot water burns')
def _(d):
    d.scale([('About 5 minutes. The usual limit for a shower', '120°F', OKG), ('30 seconds', '130°F', YEL), ('6 seconds', '140°F', ORA), ('2 seconds', '150°F', BAD)], 'Third-degree burns in adults, US Consumer Product Safety Commission. Children burn faster.')


@diagram('sink-leak-test-order', 'Four tests, in this order')
def _(d):
    d.steps([('Nothing runs, 15 minutes', 'Wet: supply valve, hose or nut.'), ('Faucet into a bowl', 'Wet: faucet base or sprayer hose.'), ('Full sink, let it go at once', 'Wet: strainer, slip nut or trap.'), ('Dishwasher and disposal', 'Wet: their hose, clamp or seal.')], tone='sky')
    d.note('Dry paper around every joint before each test.', 'amber')


@diagram('outdoor-faucet-washer-steps', 'New washer in an outdoor faucet')
def _(d):
    d.steps([('Inside valve closed, tap open', 'Let it drain.'), ('Undo the nut, turn the stem out', ''), ('Old washer off', 'Take it to the store.'), ('Feel the seat', 'Rough: dress it, or a new faucet.'), ('New washer, brass screw', ''), ('Put together and test', 'Look inside the house too.')], tone='teal')


@diagram('faucet-freeze-protection-compare', 'What really stops freezing?')
def _(d):
    d.table(['Protection', 'One cold night', 'Weeks of frost'], [['Foam cover', 'yes', 'no'], ['Soft sock', 'some', 'no'], ['Line closed and drained', 'yes', 'yes'], ['Frost-free, hose off', 'yes', 'yes'], ['Frost-free, hose on', 'no', 'no'], ['Trickling tap', 'some', 'no']], [1.5, 1, 1], size=20)


@diagram('hydrant-bury-depth-scale', 'From frost depth to bury depth')
def _(d):
    d.table(['Frost depth where you live', 'Choose at least'], [['Under 1 foot', '2-foot bury'], ['1 to 2 feet', '3-foot bury'], ['2 to 3 feet', '4-foot bury'], ['3 to 4 feet', '5-foot bury'], ['4 to 5 feet', '6-foot bury']], [1.4, 1], size=22)
    d.note('One foot to spare. Under a plowed driveway, take the next longer one.', 'sky', 'i')


@diagram('install-yard-hydrant-steps', 'Install a yard hydrant')
def _(d):
    d.steps([('Call 811, then dig', '2 feet wide, 1 foot deeper than the bury depth.'), ('Gravel and a block', 'Stand the hydrant on it.'), ('Flush the line', 'Sand ruins plungers.'), ('Connect with two wrenches', 'Tie it to a post, upright.'), ('Test before you fill', 'It must drain after closing.'), ('Gravel over the valve', 'At least 3 inches above the body.'), ('Fabric, then soil', '')], tone='teal')


@diagram('yard-hydrant-problem-table', 'Yard hydrant: sign and repair')
def _(d):
    d.table(['Sign', 'Cause', 'Repair'], [['Drips when closed', 'Plunger or linkage', 'Adjust, new plunger'], ['Leaks at the rod', 'Packing', 'Tighten the nut'], ['Wet ground', 'Plunger, or hole in pipe', 'Plunger first, then dig'], ['Does not drain', 'Silted gravel or hole', 'New gravel bed'], ['Handle moves, no water', 'Rod or set screw', 'Tighten or replace'], ['Frozen', 'Hose on, or no drain', 'Thaw, then find out why']], [1.2, 1.2, 1.2], size=19)
