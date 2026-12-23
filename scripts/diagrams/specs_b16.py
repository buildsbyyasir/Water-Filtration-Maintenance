"""Batch 16 diagrams: 20 pipe, valve, heater, humidifier and appliance pages, Dec 23, 2026. Part 1: charts, steps, tables."""
from reg import diagram
from lib import C
from specs_b07 import bars

LOW, MID, TOP, HOT = C['waterd'], C['sky'], C['teal'], '#F2B8A0'
OKG, YEL, ORA, BAD = '#86EFAC', '#FDE68A', '#FDBA74', '#FCA5A5'


def dec(name, title, qs, end):
    @diagram(name, title)
    def _(d): d.decision(qs, end)


def steps(name, title, items, tone='teal', note=None):
    @diagram(name, title)
    def _(d):
        d.steps(items, tone=tone)
        if note: d.note(*note)


def table(name, title, head, rows, ws, size=20, note=None):
    @diagram(name, title)
    def _(d):
        d.table(head, rows, ws, size=size)
        if note: d.note(*note)


def bar(name, title, rows, top, note, lw=230):
    @diagram(name, title)
    def _(d): bars(d, rows, top, note, lw)


dec('pipe-noise-decision', 'Match the noise to its cause', [('One hard bang when a valve shuts?', 'Water hammer. Check pressure, then arrestor.', 'amber'), ('Ticking while hot water runs?', 'Pipe grows and rubs. Pad it.', 'green'), ('Hum or whistle while water runs?', 'High pressure or a half-open valve.', 'amber'), ('Rumble from the heater?', 'Sediment. Flush the tank.', 'green'), ('Bang when the well pump stops?', 'Check valve or pressure tank.', 'amber')], ('Only one tap rattles: new washer.', 'gray'))
dec('backflow-device-selector', 'Which device do you need?', [('Hose faucet only?', 'Hose bib vacuum breaker.', 'green'), ('Fertilizer, antifreeze or chemicals in the line?', 'Reduced pressure (RP).', 'red'), ('Yard higher than the device?', 'RP, or a double check where allowed.', 'amber'), ('Normal lawn system, device can stand 12 in above all heads?', 'Pressure vacuum breaker.', 'green')], ('Not sure: ask the water supplier for its list.', 'gray'))
table('backflow-leak-guide', 'Where does the water come out?', ['Water from', 'Means', 'Do this'], [['RP relief port, drip', 'Worn check or dirt', 'Rubber kit, retest'], ['RP relief port, pouring', 'Check stuck open', 'Close valves, call'], ['PVB top, at start only', 'Normal', 'Nothing'], ['PVB top, all the time', 'Float or bonnet', 'Clean or replace'], ['Crack in the body', 'Frost', 'New device']], [1.3, 1.1, 1.1])
bar('vacuum-breaker-heights', 'Least height above the highest outlet', [('Atmospheric (AVB)', 6, '6 inches', MID), ('Pressure type (PVB)', 12, '12 inches', TOP)], 12, 'Source: Minnesota Department of Health. Local rules can ask for more.', 230)
dec('vacuum-breaker-leak-decision', 'Is this leak normal?', [('Short spit when you close the faucet?', 'Normal. It works.', 'green'), ('Drip at the faucet thread?', 'New flat washer.', 'green'), ('Hose runs uphill?', 'Lower it. The limit is about 10 feet.', 'amber'), ('Sprays from the side while water runs?', 'Rinse it. Still sprays: replace.', 'red')], ('Built-in type under the cap: repair kit.', 'gray'))
dec('sprinkler-zone-decision', 'One zone does not start', [('Does it run when you open the valve by hand?', 'Water is fine. Fault is electrical.', 'green'), ('Solenoid reads 20 to 60 ohms at the valve?', 'Solenoid is good. Check the splice and wire.', 'green'), ('Below 20 or no reading?', 'New solenoid.', 'amber'), ('No water even by hand?', 'Shutoff, backflow handles, blocked valve.', 'amber')], ('All tests good: controller.', 'gray'))
steps('replace-sprinkler-head-steps', 'Change a sprinkler head', [('Cut the turf in a circle', 'Lift it out in one piece.'), ('Dig to the fitting', 'Keep soil out of the pipe.'), ('Unscrew the old head', 'Hold the riser still.'), ('New head, same height', 'Level with the soil.'), ('Flush without the nozzle', 'Half a minute.'), ('Nozzle in, set the arc', 'Not on walls or walks.')])
bar('drip-200-rule-bars', 'Most emitters on one 1/2-inch line', [('0.5 gallon per hour', 400, '400 emitters', LOW), ('1 gallon per hour', 200, '200 emitters', MID), ('2 gallons per hour', 100, '100 emitters', TOP)], 400, 'Our arithmetic from the 200 gallons per hour limit. Line under 200 feet.')
dec('leak-detector-chooser', 'Which leak detector fits?', [('Often away, or a second home?', 'Shutoff valve plus sensors.', 'red'), ('Upstairs laundry or finished basement?', 'Wi-Fi sensors; think about a shutoff.', 'amber'), ('No Wi-Fi where the heater stands?', 'Hub system with long range.', 'amber'), ('Someone at home every day?', 'Simple battery alarms.', 'green')], ('Renting: sensors need no permission.', 'gray'))
steps('leak-detector-test-steps', 'Test it in two minutes', [('Wet a cloth', 'Lay the sensor on it. No bucket.'), ('Alarm sounds?', 'Within seconds.'), ('Phone message arrives?', 'Test with Wi-Fi off on the phone.'), ('Dry the contacts', 'The alarm must stop.'), ('Write the date', 'New battery once a year.')], 'sky')
steps('smart-shutoff-timeline', 'What happens when a hose bursts', [('Normal day', 'Showers, washer, faucets. The device knows the pattern.'), ('Unusual flow', 'Water runs longer or faster than ever.'), ('Message on your phone', 'You can answer: this is me, or close it.'), ('Valve closes', 'By itself, if you do not answer.')], 'sky')
bar('smart-shutoff-cost-bars', 'Moen Flo over three years, device only', [('Bought at Ace', 680, '$680', MID), ('Subscription, 36 months', 698, '$698', TOP), ('1-inch model at Moen', 1000, '$1,000', HOT)], 1000, 'Prices of Dec 23, 2026. Subscription is our arithmetic. Installation is extra.', 250)
dec('relief-valve-leak-decision', 'What is the valve telling you?', [('Steam or very hot water?', 'Power or gas off. Keep away. Call.', 'red'), ('Some water after each heating, then dry?', 'Thermal expansion. Expansion tank.', 'amber'), ('House pressure above 80 psi?', 'Pressure reducing valve.', 'amber'), ('Drips day and night, pressure normal?', 'Worn valve. Replace.', 'amber')], ('Wet at the thread only: reseal.', 'gray'))
steps('relief-valve-replacement-steps', 'A proper replacement', [('Heat off, water cool', 'Breaker or gas control. It takes hours.'), ('Cold valve closed', 'Hot faucet open.'), ('Drain below the valve', 'Some gallons.'), ('Old valve out', ''), ('Same ratings', '150 psi, 210°F, BTU, probe length.'), ('New valve and pipe on', 'Outlet points down, never capped.'), ('Fill, check, then heat', 'In this order.')], 'amber')
dec('short-hot-water-decision', 'Hot water runs out too soon', [('Only one shower is lukewarm?', 'Its cartridge or temperature limit.', 'green'), ('White bits that float in water?', 'Dip tube.', 'amber'), ('Hot at first, then suddenly cold (electric)?', 'Lower element.', 'amber'), ('Never really hot?', 'Thermostat, or dip tube.', 'amber'), ('Popping noise, old tank?', 'Sediment.', 'amber')], ('Began with a new shower head: check its flow.', 'gray'))
steps('replace-dip-tube-steps', 'Replace a dip tube', [('Power or gas off', ''), ('Cold valve closed, hot tap open', ''), ('Drain 5 to 10 gallons', 'It is hot.'), ('Cold pipe off', ''), ('Nipple out, tube out', 'A helper steadies the tank.'), ('Cut the new tube', 'Ends 6 to 8 inches above the bottom.'), ('Put it together', 'No torch near the tank.'), ('Fill, then heat', 'Full stream at a hot tap first.')])
dec('instant-hot-water-chooser', 'Which one fits your sink?', [('Tea, coffee, pasta?', 'Near-boiling dispenser.', 'green'), ('Bridge a short wait at one sink?', 'Mini tank, 2.5 gallons.', 'green'), ('Several rooms wait for hot water?', 'Recirculation pump.', 'amber'), ('No space, 240 volts possible?', 'Tankless, sized by flow.', 'amber')], ('Only a normal outlet: dispenser or mini tank.', 'gray'))
bar('tankless-kw-by-flow', 'Power for a 60°F rise', [('0.35 gallon per minute', 3.1, '3.1 kW', LOW), ('0.5', 4.4, '4.4 kW', MID), ('1.0', 8.8, '8.8 kW', TOP), ('1.5', 13.2, '13.2 kW', HOT)], 13.2, 'Our arithmetic. A normal 120-volt, 15-amp outlet gives about 1.8 kW.')
dec('outdoor-tankless-decision', 'Outdoor tankless: yes or no?', [('Electric unit?', 'Indoors.', 'red'), ('Weeks of hard frost every winter?', 'Indoor gas unit is safer.', 'red'), ('Long power outages in winter?', 'Backup power or drain-down valves.', 'amber'), ('Window, door or low porch at the wall?', 'Find another wall.', 'amber')], ('All no: a good place for an outdoor unit.', 'green'))


@diagram('outdoor-tankless-freeze-scale', 'What frost means for an outdoor unit')
def _(d):
    d.scale([('No risk for unit or pipes', 'above 40°F', OKG), ('Open pipes can freeze. Heat cable on', '32 to 20°F', YEL), ('Unit needs power. Trickle a faucet', '20 to 0°F', ORA), ('Rinnai manual: limit of outdoor models', '−4°F', BAD), ('Some Rheem units, by SlashGear', '−30°F', '#DDD6FE')], 'Limits count with power on and shelter from wind.')


steps('outdoor-tankless-drain-steps', 'Power out in a freeze: drain it', [('Gas off, plug out', 'At the unit.'), ('Cold valve closed', 'Hot one as well.'), ('Hot faucets open', 'Inside the house.'), ('Open both service drains', 'Bucket below.'), ('Take out the inlet filter', 'And the drain plug, if the manual shows one.'), ('Leave it open', 'Until frost is over and power is back.')], 'amber')
table('breaker-trip-timing', 'Watch the clock after one reset', ['Trips', 'Think of', 'Call'], [['At once', 'Shorted element, wet wire', 'Electrician or plumber'], ['After minutes', 'Cracked element', 'Electrician or plumber'], ['After an hour', 'Small or weak breaker, loose screw', 'Electrician'], ['With heavy use only', 'Lower element', 'Electrician or plumber'], ['When it rains', 'Water in the wiring', 'Electrician']], [1, 1.5, 1.1], 20, ('Trips again after one reset? Leave it off.', 'red'))
bar('water-heater-breaker-size', 'Current drawn at 240 volts', [('3,500-watt element', 14.6, '14.6 amps', LOW), ('4,500-watt element', 18.8, '18.8 amps', MID), ('5,500-watt element', 22.9, '22.9 amps', TOP), ('30-amp breaker, 80 percent', 24, '24 amps', '#BBF7D0')], 24, 'Our arithmetic. A heater may use 80 percent of its breaker all the time.', 270)
steps('clean-humidifier-steps', 'Every third day', [('Unplug', ''), ('Empty tank and base', ''), ('Half vinegar, half water', '20 to 30 minutes.'), ('Soft brush', 'Swab for the small disk.'), ('Rinse two or three times', 'No smell left.'), ('Wipe dry', ''), ('Fresh water', 'Distilled for ultrasonic.')], 'sky', ('Never vinegar and bleach together.', 'red'))
table('humidifier-vinegar-or-bleach', 'What removes what?', ['', 'Scale', 'Slime', 'Germs'], [['Vinegar and water', 'yes', 'some', 'no'], ['Brush and dish soap', 'no', 'yes', 'some'], ['Bleach mix, 1 tsp per gallon', 'no', 'some', 'yes']], [1.7, .8, .8, .8], 21, ('Rinse fully between vinegar and bleach.', 'red'))
bar('humidifier-mineral-load', 'Minerals left by 30 gallons', [('Distilled', .1, '0.1 gram', LOW), ('Reverse osmosis', 2.3, '2.3 grams', MID), ('Average tap', 22.7, '23 grams', TOP), ('Hard well water', 56.8, '57 grams', HOT)], 56.8, 'Our arithmetic at 1, 20, 200 and 500 mg/L of dissolved minerals.', 200)
bar('whole-house-humidifier-output', 'Most output, gallons per day', [('Small bypass', 12, '12', LOW), ('Large bypass', 18, '17 to 18', MID), ('Fan-powered', 18, '18', TOP), ('Steam', 34, '34', HOT)], 34, 'Source: Carrier, models of 2026.', 190)


@diagram('indoor-humidity-by-outdoor-temp', 'Highest indoor humidity by outdoor temperature')
def _(d):
    d.scale([('45 percent', 'above 40°F', OKG), ('35 to 40 percent', '20 to 40°F', '#BBF7D0'), ('30 to 35 percent', '10 to 20°F', YEL), ('25 to 30 percent', '0 to 10°F', ORA), ('15 to 20 percent', 'below 0°F', BAD)], 'A common guide of heating contractors. Water on the glass means lower it.')


steps('whole-house-humidifier-care-steps', 'Fall service', [('Furnace off, water off', ''), ('Cover off, old pad out', 'Note the top side.'), ('Clean the tray and its holes', 'Vinegar, then rinse.'), ('Clear the drain', 'A cup of water must run away.'), ('New pad in', 'Marked side up.'), ('Damper to winter', 'Water on.'), ('Test', 'Humidistat up. A thin trickle, no drips.')])
bar('white-dust-by-water', 'Mineral dust from one gallon', [('Distilled', 4, '4 mg', LOW), ('Reverse osmosis', 76, '76 mg', MID), ('Average tap', 757, '757 mg', TOP), ('Hard well water', 1893, '1,890 mg', HOT)], 1893, 'Our arithmetic for an ultrasonic unit. All of it goes into the air.', 200)
table('humidifier-water-chooser', 'Water and machine', ['Water', 'Ultrasonic', 'Evaporative', 'Warm mist'], [['Distilled', 'yes', 'yes', 'some'], ['Reverse osmosis', 'yes', 'yes', 'some'], ['Softened', 'no', 'yes', 'some'], ['Hard tap water', 'no', 'some', 'some'], ['Bottled spring water', 'no', 'some', 'some']], [1.4, 1, 1, 1], 20)
bar('water-cooler-monthly-cost', 'Jugs per month at $7 each', [('1 person', 21, '$21', LOW), ('2 people', 42, '$42', MID), ('4 people', 84, '$84', TOP), ('10 people', 210, '$210', HOT)], 210, 'Our arithmetic: half a gallon per person per day.', 160)
dec('water-cooler-chooser', 'Which cooler fits?', [('Tap or well water unsafe or untested?', 'Test first. A cooler does not clean water.', 'red'), ('Cold water line within reach?', 'Bottleless, with the right filter.', 'green'), ('Cannot lift 42 pounds?', 'Bottom-load.', 'green'), ('Little space?', 'Countertop, or a pitcher in the fridge.', 'green')], ('None of these: a simple top-load.', 'gray'))
steps('clean-water-cooler-steps', 'Clean and sanitize a cooler', [('Unplug, hot tank cool', ''), ('Jug off, drain both taps', 'And the plug at the back.'), ('Wash the jug seat', 'Dish soap.'), ('Vinegar and water, 20 minutes', 'Drain, rinse twice.'), ('Bleach mix in the cold tank', '1 tablespoon per gallon, a few minutes.'), ('Rinse with 4 gallons', 'No smell left.'), ('Wipe taps and tray', ''), ('Wipe the new jug', 'Then put it on.')], 'sky')
steps('install-faucet-steps', 'Install a kitchen faucet', [('Deck plate and gasket', 'Clean, dry surface.'), ('Hoses through the hole', ''), ('Set it straight', 'Look from the front.'), ('Washer, bracket, nut', 'A helper holds the faucet.'), ('Spray hose and weight', ''), ('Hot left, cold right', 'Finger-tight plus about one turn.'), ('Flush without the aerator', 'One minute.'), ('Paper test', 'Now, tonight and tomorrow.')])
dec('floor-drain-decision', 'What is wrong with the floor drain?', [('Water rises when you use water?', 'Main line. Stop all water. Call.', 'red'), ('Water rises in heavy rain?', 'Sewer or groundwater. Backwater valve.', 'amber'), ('It only smells?', 'Dry trap. A quart of water and mineral oil.', 'green'), ('Bucket of water drains slowly?', 'Clean the bowl, snake the trap.', 'green')], ('Water stands a few inches down: normal.', 'gray'))
steps('clean-floor-drain-steps', 'Clean a slow floor drain', [('Cover off', ''), ('Scoop out the dirt', 'Gloves, or a wet/dry vacuum.'), ('One bucket of water', 'Drains? Rinse and stop here.'), ('Plunger', 'Petroleum jelly on the rim.'), ('Hand snake', 'Gently through the trap.'), ('Cleanout plug', 'If the bend is blocked.'), ('Flush, close, fill the trap', '')])
table('fridge-line-material-chooser', 'Which tube for your route?', ['Your case', 'Choose', 'Avoid'], [['Valve right behind the fridge', 'Braided hose', 'Long coil'], ['20 feet through cabinets', 'PEX or copper', 'Clear plastic'], ['Mice in the house', 'Copper, stainless', 'Plastic'], ['Reverse osmosis water', 'PEX, stainless', 'Copper'], ['Acidic well water', 'PEX, stainless', 'Copper']], [1.5, 1.1, 1])
steps('install-fridge-line-steps', 'Run a new fridge line', [('Measure, add 6 to 8 feet', 'For the coil.'), ('Water off', ''), ('Tee and shutoff in', 'No saddle valve.'), ('Drill low in the cabinets', 'Look for wires first.'), ('Feed the tube', 'No pinch, no staples.'), ('Flush a quart', 'Into a bucket.'), ('Connect the fridge', 'New nut and sleeve.'), ('Ten-minute leak check', 'Then roll it back slowly.')], 'sky')
dec('washer-hose-check', 'Change the hoses now?', [('Older than 5 years, or age unknown?', 'Change both.', 'red'), ('Bulge, blister or crack?', 'Water off now. Change both.', 'red'), ('Rust at the metal ends?', 'Change both.', 'red'), ('Sharp kink behind the machine?', 'Hose with a 90-degree end.', 'amber'), ('Wet at a joint only?', 'New flat washer.', 'green')], ('All no: look again next month.', 'green'))
steps('replace-washer-hoses-steps', 'Replace washer hoses', [('Unplug, valves closed', ''), ('Pull the washer out', ''), ('Old hoses off', 'Bucket below.'), ('Rinse the inlet screens', ''), ('New flat washers in', 'No old one left behind.'), ('Hot to hot, cold to cold', 'By hand, then a quarter to half turn.'), ('Open the valves slowly', 'Dry joints, five minutes.'), ('Leave 4 inches of space', 'Write the date on the hose.')])
table('washer-inlet-valve-faults', 'Inlet valve: sign and meaning', ['Sign', 'Meaning', 'First step'], [['Fills when switched off', 'Stuck open', 'Close wall valves'], ['Only hot or only cold', 'One coil or screen', 'Clean the screen'], ['Slow fill, humming', 'Grit or scale', 'Clean, then replace'], ['Drip from the body', 'Cracked, frost', 'Replace'], ['Bang at the end of the fill', 'Closes hard', 'Arrestors, pressure']], [1.3, 1.1, 1.1])
