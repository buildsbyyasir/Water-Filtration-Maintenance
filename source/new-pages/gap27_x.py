# Dec 23, 2026: further sections for the 20 pages of gap27 (gaps found on ranking pages), hub and guide links.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gap25_a import H, P, U, O, T, N, Q, L
MORE = {}


def m(page, blocks, *faq):
    MORE[page + '.dc.html'] = {'blocks': blocks, 'faq_add': Q(*faq), 'sources_add': []}


m('home-water-hammer', [
 H('Did it start after something changed?'),
 T(['What changed', 'Why it bangs now'],
   ['New washer or dishwasher', 'Faster valve than the old one'],
   ['New pressure reducing valve or water meter', 'It has a check valve; the shock has no way out'],
   ['City worked on the street main', 'Pressure went up. Measure again'],
   ['New softener or filter', 'Its valve closes fast when it regenerates'],
   ['Remodel', 'A pipe lost a strap, or an air chamber was cut off']),
 P('This list saves time with a plumber. Say what changed and in which month. A hammer that has been there since the house was built points to pipe size and straps. One that is new points to a part.')])

m('home-backflow-preventers', [
 H('What to check yourself between tests'),
 U('Look at it once a month in the season: dry, upright, nothing piled against it.', 'Both shutoff handles in line with the pipe means open. Half open handles cause low pressure in the sprinklers.', 'The small caps on the test cocks are there to keep dirt and insects out. Replace lost ones.', 'An RP needs free space below its relief port. Leaves and mulch block it.', 'Read the tag: make, model, size, serial number. Keep a photo of it on your phone. The tester, the kit seller and the city all ask for it.'),
 H('Stolen or damaged?'),
 P('Brass devices next to the street are stolen for scrap. A lockable cage or a cover that looks like a rock helps. If yours disappears, water will gush from the pipe. Close the sprinkler shutoff or the main, tell the water supplier, and have the new one tested before you use the system.'),
 H('Buying a house with one'),
 P('Ask the seller for the last test form. If there is none, ask the water supplier whether the address is on its list and whether a test is overdue. A missed test or a missing device then becomes a small item in the negotiation and not a surprise in spring. Ask also where the shutoff for the sprinklers is, and whether the lines were blown out in the fall.')],
 ('How long does a backflow preventer last?', 'With yearly service, 15 to 20 years is a common figure in the trade. Frost and sandy water shorten it.'))

m('home-vacuum-breakers', [
 H('Real situations where it saves you'),
 T(['Situation', 'Without a vacuum breaker'],
   ['Hose left in a swimming pool while you fill it', 'Pool water can be drawn into the house pipes'],
   ['Weed killer sprayer on the hose end', 'Chemical in the pipe'],
   ['Hose in a clogged drain or sewer cleanout', 'Sewage'],
   ['Stock tank or duck pond with the hose under water', 'Germs from animals'],
   ['Washing the car, bucket with the hose in it', 'Soap and oil']),
 P('The simplest protection costs nothing: keep the end of the hose above the water. This is called an air gap, and nothing beats it. The vacuum breaker is there for the day when somebody forgets.'),
 H('On a private well'),
 P('Many owners think that this is a city matter. On a well, the source of suction is your own house. When the pump is off and someone opens a faucet in the basement, water in a hose that lies uphill can run backward. There is no chlorine in the pipe to deal with what comes in. One contaminated hose can mean shock chlorination and a new lab test. A breaker on each outdoor faucet and yard hydrant is cheap insurance.'),
 H('Tell a real one from a look-alike'),
 P('Hose shutoffs, quick connectors and small pressure regulators have the same threads and a similar shape. A vacuum breaker has vent holes or slots around its body and an ASSE number. If there are no holes, it is something else. A plain check valve in a hose fitting is not accepted either, because it cannot let air in.')],
 ('Does a pressure washer need a vacuum breaker?', 'Yes, at the faucet. If the machine draws soap or has a tank, ask your water supplier whether a stronger device is required.'))

m('home-sprinkler-repair', [
 H('After the repair: is the water going where it should?'),
 P('Put six empty cans of the same size around one zone and run it for 15 minutes. The levels should be about the same. If one can has half as much as the next, look for a tilted head, a wrong nozzle or a leak. The same test shows how much water the lawn gets. Multiply the depth by four for the inches per hour, and set the clock by that and not by habit.')])

m('home-drip-irrigation', [
 H('What a small system needs: a shopping list'),
 T(['For a bed of about 4 by 20 feet', 'Amount'],
   ['Timer, backflow preventer, filter, 25 psi regulator, adapter', 'One each, or one combined kit'],
   ['1/2-inch tubing', '50 feet'],
   ['1/4-inch drip line with emitters every 6 or 12 inches', '60 to 80 feet, in three or four rows'],
   ['Barbed connectors, tees, goof plugs', '10 of each'],
   ['Stakes', 'One for every 3 feet'],
   ['End caps', 'Two']),
 P('With three rows of 20 feet and emitters every 12 inches at 0.5 gallon per hour, this bed uses about 30 gallons per hour. That is far below the limit, so three or four such beds can share one faucet.')])

m('home-leak-detectors', [
 H('A plan for a three-pack and for a ten-pack'),
 T(['You buy', 'Put them here'],
   ['Three', 'Water heater, washer, kitchen sink'],
   ['Six', 'Add dishwasher, fridge, upstairs bathroom'],
   ['Ten', 'Add sump pit, second bathroom, softener or filter, air handler']),
 P('Label them before you place them. It is hard to tell ten white pucks apart at three in the morning.'),
 H('What a sensor cannot tell you'),
 P('It does not know how much water there is, where it comes from or whether it is clean. A single drop on the contacts looks the same as a burst hose. So treat each alarm as real until you have looked. If the alarm is in a house you are not in, have a neighbor with a key and a note that shows the main shutoff. This plan is worth as much as the device.'),
 H('Renters and condo owners'),
 P('You may not be allowed to cut into pipes, but a sensor needs no permission. In a condo, water that starts in your unit can become a claim from the people below. Put one under the kitchen sink, one behind the toilet and one at the washer. Ask the association where the shutoff for your unit is, and whether it still turns. Many buildings now ask for sensors in their rules, so look before you buy a brand of your own.'),
 H('Freezing: a second job for the same device'),
 P('Many sensors also report temperature. Put that one near the pipe that is most at risk, such as in a cabinet on an outside wall or in the crawl space. Set the warning at about 40°F. This gives you hours to open the cabinet, let a faucet trickle or call somebody.')])

m('home-smart-shutoff', [
 H('Before you buy: a five-minute check at your main pipe'),
 O('Find where the pipe enters the house. Is there a straight, dry, reachable piece of about a foot or more?', 'Read the size on the pipe or measure around it with a string.', 'Is there an outlet within 10 feet, or can one be added?', 'Stand there with your phone. Do you have Wi-Fi on the 2.4 GHz band?', 'Does the existing main valve close fully? The new device does not replace it. You need both.', 'Is there a pressure reducing valve? The device goes after it.', 'Is it a well? Then find the place after the last filter.'),
 P('If three of these fail, look at the motor that turns your existing ball valve, with floor sensors. It needs no cut in the pipe.'),
 H('Privacy and what the app knows'),
 P('Water use shows when you get up, when you shower and when nobody is at home. Read what the company does with the data, use a strong password with a second step, and take former tenants or partners off the account. If you share data with an insurer for a discount, ask what they see.'),
 H('When you sell the house or change the router'),
 P('Write the login steps in the folder with the house papers. The new owner has to register the device on a new account, or it stays yours. After a new router or Wi-Fi name, the device goes silent without much notice. Test it with a pretend leak: open a faucet a little for an hour and see whether a message comes.'),
 H('Three habits that make it useful'),
 U('Set it to away mode when you leave for a night or longer. In that mode even a small flow closes the valve.', 'Look at the daily use once a week. A normal person uses the same amount from week to week. A step up means a toilet or a faucet.', 'Close the valve from the app before a trip and open it from the road one hour before you are home.')])

m('home-relief-valve', [
 H('Read the tag on your valve'),
 P('A metal tag hangs on the lever. It shows the pressure in psi, the temperature, a figure in BTU per hour and a model number. Compare three things with the label on the heater.'),
 T(['On the tag', 'Must be'],
   ['Pressure', 'Not higher than the working pressure of the tank, usually 150 psi'],
   ['Temperature', '210°F'],
   ['BTU per hour', 'At least the input of the heater'],
   ['Probe length', 'Long enough to sit in the top 6 inches of the water']),
 P('A tag without a temperature rating means that it is a pressure-only valve. It belongs on a boiler or a tankless heater and not on a tank heater.'),
 H('Water on the floor, but where from?'),
 P('Relief valves get blamed for other leaks. Dry everything with a towel. Tape a strip of paper around the valve thread, one around the cold pipe above and one at the end of the discharge pipe. Look again after an hour of heating. The first wet strip shows the source. If all three are dry and the floor is wet, the tank itself is leaking from below, and no valve will cure that.')])

m('home-dip-tube', [
 H('What to tell the plumber'),
 P('Give the brand, the age, gas or electric, and the minutes of hot water you get now and got before. Say whether you found plastic in the screens. With that, a plumber can bring the right tube, a new nipple and flexible connectors. If the heater is electric, ask for the elements to be tested on the same visit. The two faults feel the same in the shower.')])

m('home-instant-hot-water', [
 H('Three households, three answers'),
 T(['Household', 'Fits best', 'Why'],
   ['Two tea drinkers, kitchen close to the heater', 'Near-boiling dispenser, or a kettle', 'Hot water for hands is already quick'],
   ['Guest bath 60 feet from the heater', 'Mini tank in line, 2.5 gallons', 'Bridges the wait. A normal outlet is enough'],
   ['Garage sink with cold water only', 'Mini tank of 4 gallons, or a 240-volt tankless', 'No hot pipe to run'],
   ['Tiny house or cabin, one person', 'Tankless, sized for winter water', 'No tank to drain in frost'],
   ['Big family, everything far away', 'Recirculation pump', 'One machine and not five']),
 H('Safety list before you switch it on'),
 U('Tank full: water runs from the tap without spitting.', 'Outlet has a ground and, near water, GFCI protection.', 'Relief valve and its pipe are free, on any pressurized tank.', 'Nothing flammable is stored against the unit. Move the cleaning bottles.', 'The first time, stay until it has heated once.', 'Everybody in the house knows that the small tap gives near-boiling water.'),
 H('Repair or replace?'),
 P('Dispenser tanks are sealed. When one leaks, the tank is swapped, and the tap can often stay if the brand still sells a matching tank. Mini tanks have an element and a thermostat that can be changed, like a large heater. With tankless units, a flow sensor or an element can fail. Compare the price of the part with a new unit, because small ones cost little.')])

m('home-outdoor-tankless', [
 H('Questions to ask the installer'),
 O('Is this model listed for outdoor use, and what is its frost limit in the manual?', 'What was the lowest temperature here in the last ten years?', 'Is my gas pipe large enough for the full BTU? May I see the calculation?', 'Will you fit service valves, heat cable and a GFCI outlet, and is this in the price?', 'How far is it to the nearest window, door and property line?', 'Who shows me how to drain it, and where are the drain points?', 'Which permit do you take out, and who inspects?', 'Who does the warranty work in this area?'),
 H('Outdoor or indoor? Side by side'),
 T(['', 'Outdoor', 'Indoor'],
   ['Vent pipe', 'None', 'Through a wall or roof'],
   ['Space in the house', 'None', 'A wall of a closet or garage'],
   ['Frost', 'Real risk', 'Small, through the vent in an outage'],
   ['Noise', 'Outside', 'Fan noise inside'],
   ['Carbon monoxide', 'Stays outdoors if placed right', 'Needs a sound vent and an alarm'],
   ['Service in bad weather', 'Unpleasant', 'Easy'],
   ['Theft and damage', 'Possible', 'Unlikely']),
 H('Replacing an outdoor tank heater'),
 P('In parts of California, Texas, Florida and Arizona, tank heaters stand in an outside closet. A tankless unit can often hang on the same wall, with the pipes already there. Three points decide the price: the gas pipe, an outlet, and the closet. If the closet stays, the unit in it may have to be an indoor model with a vent, because the space is enclosed. Have this settled before you order.'),
 H('How long until hot water comes?'),
 P('An outdoor unit is often farther from the taps than the old tank. The water in the pipe has to run out first, and the burner needs some seconds to start. Measure the pipe: 1/2-inch pipe holds about one gallon in 100 feet, and 3/4-inch pipe about two and a half. If the wait is too long, look at a recirculation pump with a timer or a button, and at a model that supports it.')])

m('home-wh-breaker', [
 H('Things that look like the heater but are not'),
 T(['What you find', 'What it is'],
   ['Another appliance stops as well', 'The heater shares a breaker. It should have its own'],
   ['The breaker label is wrong', 'You are resetting a different circuit'],
   ['A timer or load switch from the power company', 'It cuts the heater on purpose at peak hours'],
   ['Breaker is on, no hot water', 'Red button, element or thermostat, and not the breaker'],
   ['Lights flicker when the heater starts', 'Loose connection at the panel or the service. Call today']),
 H('After a flood or a leak'),
 P('If the heater stood in water, do not switch it on again, even if it looks dry. Wiring, insulation and gas controls can be damaged inside. The usual advice of makers after a flood is to replace the unit. If only the top got wet from a pipe above, leave the breaker off, dry the outside, and have the wiring compartments opened and checked.'),
 H('Living without hot water for two days'),
 P('Heat water on the stove for dishes and a sponge bath. Carry it in small pots, because burns from carried water are common. Ask the technician for the first morning visit. If it is a rental, tell the landlord in writing on the same day, since hot water is a basic service in most state laws.')])

m('home-clean-humidifier', [
 H('The five-minute version'),
 T(['Minute', 'Do'],
   ['0', 'Unplug, pour out, lift out the wick'],
   ['1', 'Cover the base with half vinegar and half water'],
   ['2', 'Swirl some in the tank, put it aside'],
   ['3 to 25', 'Do something else'],
   ['26', 'Brush, rinse twice'],
   ['29', 'Wipe, fill, plug in']),
 P('It is less work if you do it at the same time as another habit, such as taking out the trash.'),
 H('Hard-to-reach places'),
 U('The groove around the float: a cotton swab.', 'The valve in the tank cap: press it a few times in vinegar water.', 'The mist tube: a bottle brush, or a cloth pulled through on a string.', 'The rubber seal of the tank: take it out if you can. Slime hides below it.', 'The air inlet at the back or below: vacuum it, or it blows dust into the water.'),
 H('How to tell that it is really clean'),
 P('Run a dry finger over the bottom of the base. It should squeak and not slide. Smell the tank with the cap closed for an hour. There should be nothing. Fill it with clean water and shake. If flakes swim in it, the crust is still loose, so do another round of vinegar.'),
 H('Hard water at home? Fix it once'),
 P('If you scrub crust from the humidifier, the kettle and the shower head, the cause is in the pipes. Look up your hardness with the ZIP tool, or test it with a strip. Above about 7 grains per gallon, a softener or a small reverse osmosis unit for drinking water saves the scrubbing in many places. For the humidifier, reverse osmosis water is the better of the two, because softened water still carries salt.'),
 H('Humidifier in a baby’s room'),
 P('Use a cool model with distilled water. Empty it every morning, clean it every third day, and place it out of reach with the cord behind furniture. Use no oils or vapor products unless your pediatrician has told you to. If you did not manage to clean it, leave it off that night. Dry air is less of a problem than dirty mist.')])

m('home-whole-house-humidifier', [
 H('Leaks: look here first'),
 T(['Where it drips', 'Cause'],
   ['At the small water valve', 'Saddle valve or compression nut'],
   ['From the bottom of the cabinet', 'Blocked drain or a pad fitted wrong'],
   ['Only when the furnace runs', 'Too much water flow; the orifice is missing'],
   ['On top of the furnace', 'Close the water now. The control board is below']),
 P('Water should run as a thin, steady trickle. A full stream only wastes water and splashes.')])

m('home-humidifier-types', [
 H('Pick yours in one minute'),
 T(['If this is you', 'Take'],
   ['Light sleeper, small room, can get distilled water', 'Ultrasonic'],
   ['Hard tap water and no wish to buy water', 'Evaporative'],
   ['Someone has a cold, no children in the house', 'Warm mist'],
   ['Open living area', 'Evaporative console'],
   ['Dry air in all rooms every winter, ducts in the house', 'Whole-house unit'],
   ['You will not clean it every third day', 'None. Dry air is the smaller problem']),
 P('We name types and not models, because we have not tested any.'),
 H('What the box says and what it means'),
 T(['Term', 'Meaning'],
   ['Gallons per day', 'Output in 24 hours at the highest setting'],
   ['Run time', 'At the lowest setting, unless it says otherwise'],
   ['Coverage in square feet', 'With a normal ceiling and closed doors'],
   ['Filter-free', 'No wick, so the minerals go into the air. It is not an advantage with tap water'],
   ['Antimicrobial', 'The plastic is treated. The water is not'],
   ['Smart', 'Humidistat or app. Useful if the sensor is not right beside the mist']),
 H('Check the humidity sensor'),
 P('Built-in sensors sit close to the wet air and often read too high, so the unit stops early. Put a separate hygrometer on the other side of the room. To test that one, set it in a closed bag with a bottle cap of damp table salt for eight hours. It should show about 75 percent. Note the difference and keep it in mind.'),
 H('Musical instruments, wood floors and plants'),
 P('Guitars, pianos and hardwood floors shrink and crack in very dry air. Makers of floors and instruments commonly ask for about 35 to 55 percent. For these an even level is more important than a high one. A single evaporative unit with a humidistat, which runs all winter at 40 percent, does more good than an ultrasonic one that runs for two hours at full power. Keep mist away from wood. Drops leave marks.'),
 H('Large rooms and commercial units'),
 P('Offices, workshops and grow rooms need several gallons an hour. Machines for that connect to a water line and use steam, pressure nozzles or rows of ultrasonic disks. The water has to be treated, usually by reverse osmosis, or the whole room is covered in dust within a week. They also need a hygiene plan, because a spray that nobody cleans can spread Legionella. This is a job for a specialist and not for a bigger home unit.')])

m('filt-water-coolers', [
 H('For an office: how big?'),
 T(['People', 'What works'],
   ['Up to 10', 'One bottom-load or a small bottleless unit'],
   ['10 to 30', 'One bottleless unit with a larger cold tank'],
   ['30 to 50', 'Two units in different places'],
   ['Over 50', 'High-capacity model or several; ask for gallons per hour']),
 P('Culligan Quench gives $283 a month as the average for jug delivery to an office of 50, and about $4,200 a year for bottled water service. This is a company that sells bottleless coolers, so check it against your own bills. Rental contracts often run for years and renew themselves. Read the notice period and who pays for repairs and filters.'),
 H('Moving, storing and first use'),
 O('Drain both tanks and the plug at the back before you move it.', 'Carry it upright. If it lay on its side, let it stand upright for several hours before you plug it in.', 'Leave about four inches behind it for air.', 'Fill it and press both taps until water runs. Only then switch on the hot tank.', 'Throw away the first gallon.', 'Wait an hour or so for cold water.'),
 P('For storage, clean it, drain it and leave the taps and the top open until everything is dry. A cooler that was put away wet greets you with mold.'),
 H('A free water dispenser?'),
 P('Offers of a “free” cooler nearly always come with a contract for jugs or filters. Add up the whole term before you say yes. Used ones are cheap for a reason: look for rust at the hot tank and a smell of mold, and plan new taps and a full cleaning.')])

m('home-install-faucet', [
 H('Kitchen sink or faucet first?'),
 P('If you change both, put the faucet, the strainer and the clips on the new sink while it lies on a blanket. Then set the sink with everything on it. You save the hour on your back. For a drop-in sink, run a bead of silicone under the rim and tighten the clips in turns. An undermount sink hangs from the stone and is a job for the counter installer.'),
 H('A bathroom sink from start to end'),
 O('Water off, trap off, old sink out. Cut the caulk along the wall first.', 'Faucet and drain on the new sink, upside down.', 'Dry fit. Does the tailpiece meet the trap? Adjust before you glue anything.', 'Caulk below the rim or on the vanity top, then set the sink.', 'Trap on by hand. Hoses on the stop valves.', 'Fill the bowl, pull the stopper, and look at every joint while it empties.', 'Caulk the edge at the wall when all is dry.'),
 H('How to save time below the sink'),
 T(['Trick', 'Why'],
   ['Take the cabinet doors off', 'Two minutes that save your shoulders'],
   ['Remove the disposal or the bowl drain if the nut cannot be reached', 'Often quicker than fighting for an hour'],
   ['Tape a flashlight to the pipe', 'Both hands stay free'],
   ['Have a helper above', 'The faucet turns while you tighten'],
   ['Bag the old screws', 'You may need one']),
 H('What to look for in a new faucet'),
 U('A brass or stainless body. Zinc alloy costs less and corrodes earlier.', 'A ceramic disk cartridge that you can buy as a spare part.', 'NSF/ANSI/CAN 61 and 372 on the box, for lead-free parts.', 'A hose with a braided cover and a weight, on pull-down models.', 'A warranty that includes the finish. Keep the receipt and the model number under the sink.', 'With hard water, a brushed finish. It hides spots better than polished chrome.'),
 P('Buy it a few days early and open the box. A missing washer on a Sunday evening is the usual reason for a kitchen without water.')])

m('home-floor-drain', [
 H('A test you can do in ten minutes'),
 O('Take off the cover and look for standing water. Note the level.', 'Run the washer’s drain cycle, or empty a full laundry sink at once.', 'Watch the floor drain. Level rises and falls back slowly: the shared pipe is partly blocked.', 'Flush the nearest toilet twice. Same result: it is the main line.', 'Nothing moves: pour a bucket in the floor drain itself. If it is slow now, the clog is in its own trap.'),
 P('Write down which fixture made the water rise. For the drain company, this is the most useful sentence you can say on the phone.'),
 H('Finishing a basement around the drain'),
 P('The floor drain has to stay open and reachable. Set a frame and a cover flush with the new floor. Have the floor slope toward it in the laundry and at the water heater. Do not carpet that area. In the new bathroom, each fixture needs its own trap and vent. The old floor drain does not replace a shower drain, which must be sized and sealed in a different way.'),
 H('Insects from the drain'),
 P('Small moth-like flies on the wall are drain flies. They breed in the slime and not in the water. Brush the bowl and the neck of the trap with detergent, rinse with hot tap water, and repeat after a few days. To find out which drain it is, stretch tape across it overnight, sticky side down, with a gap for air. The flies on the tape give you the answer.')])

m('home-fridge-water-line', [
 H('Moving the fridge to another wall'),
 P('A line under a wood floor with no way to reach it is a leak that you will not see. Better routes are through the base cabinets, along the basement ceiling, or inside the wall with a recessed box. If the line has to go under a slab or a finished floor, use one unbroken length in a sleeve, with no joint in between. Keep it away from outside walls in a cold climate.'),
 H('Two ice makers, or a second fridge in the garage'),
 P('One valve can feed two lines with a tee, if each branch has its own shutoff. In a garage the line can freeze, and so can the inlet valve. Close and drain that branch before winter, or leave the garage ice maker off.'),
 H('Before you leave for a long time'),
 O('Close the valve at the wall or under the sink.', 'Switch the ice maker off and empty the bin.', 'Leave the fridge running or empty it and prop the door open.', 'When you come back, flush a gallon or two through the dispenser. Change the filter if it is older than six months.'),
 H('Well water and the fridge'),
 T(['In the water', 'What you see', 'What helps'],
   ['Iron', 'Orange ice, stained tray', 'Iron treatment for the house; the fridge filter is not made for it'],
   ['Sand', 'Dispenser slows down after weeks', 'Sediment filter before the line'],
   ['Hydrogen sulfide', 'Ice smells', 'Aeration or carbon treatment'],
   ['Low pH', 'Blue-green stain, copper taste', 'PEX or stainless line; neutralizer'],
   ['Bacteria found in a test', 'Nothing you can see', 'Do not use the ice. Freezing does not kill them'])])

m('home-washer-hoses', [
 H('Shopping list for one afternoon'),
 T(['Part', 'Note'],
   ['Two braided hoses, right length', 'Both at once, never only one'],
   ['Flat rubber washers with screens', 'Usually in the package. Buy two spare'],
   ['Two screw-on arrestors', 'If you hear a bang at the end of the fill'],
   ['Leak sensor', 'On the floor, below the box'],
   ['Marker', 'Write the date on the hose']),
 H('Older homes: valves on open pipes'),
 P('Before outlet boxes were common, two faucets with hose thread were fixed above the laundry sink. They work, but the pipes shake when the washer closes its valve. Fasten them to the wall with a board and clamps. If the faucets are of the old multi-turn kind and drip, a plumber can replace both with one lever valve on a short manifold.'),
 H('A used washer or a move'),
 P('Before you connect a used machine, look into both inlets for scale and cracks, and pour a cup of water into the drum to see whether the pump works. Use new hoses. If the machine was in the cold, let it warm up for a day first. Ice in the valve or pump breaks them at the first start. For your own move, drain the hoses, run the pump, and put the shipping bolts back in a front-loader.'),
 H('If a hose has burst'),
 O('Close the main valve of the house, unless the laundry valve can be reached without stepping in water.', 'Switch off the laundry circuit from a dry place.', 'Take photos, then get the water up.', 'Call the insurer on the same day. Keep the burst hose, because they may want to see it.', 'Lift the flooring at one corner. Water runs under vinyl and laminate and stays there.', 'Dry with fans and a dehumidifier for several days.')])

HUB_LINKS = {
 'hub-maintenance.dc.html': ('More on water heaters', L(('Relief valve leaking', 'home-relief-valve'), ('Dip tube', 'home-dip-tube'), ('Heater trips the breaker', 'home-wh-breaker'), ('Instant hot water at the sink', 'home-instant-hot-water'), ('Outdoor tankless heaters', 'home-outdoor-tankless'))),
 'hub-water-filtration.dc.html': ('Drinking water (point-of-use)', L(('Water coolers and dispensers', 'filt-water-coolers'))),
}
GUIDE_LINKS = {
 'home-pressure-reducing-valves.dc.html': L(('Water hammer', 'home-water-hammer'), ('Backflow preventers', 'home-backflow-preventers')),
 'home-wh-expansion.dc.html': L(('Relief valve leaking', 'home-relief-valve'), ('Water hammer', 'home-water-hammer')),
 'prob-water-heater-leaking.dc.html': L(('Relief valve leaking', 'home-relief-valve'), ('Water leak detectors', 'home-leak-detectors')),
 'home-boiler-expansion.dc.html': L(('Boiler and heater relief valves', 'home-relief-valve'),),
 'prob-no-hot-water.dc.html': L(('Water heater dip tube', 'home-dip-tube'), ('Heater trips the breaker', 'home-wh-breaker')),
 'home-water-heater-repair.dc.html': L(('Heater trips the breaker', 'home-wh-breaker'), ('Dip tube', 'home-dip-tube')),
 'home-electric-water-heaters.dc.html': L(('Heater trips the breaker', 'home-wh-breaker'), ('Dip tube', 'home-dip-tube')),
 'home-wh-maintenance.dc.html': L(('Relief valve: test it yearly', 'home-relief-valve'), ('Dip tube', 'home-dip-tube')),
 'home-small-water-heaters.dc.html': L(('Instant hot water at the sink', 'home-instant-hot-water'),),
 'home-tankless-water-heaters.dc.html': L(('Outdoor tankless heaters', 'home-outdoor-tankless'), ('Instant hot water at the sink', 'home-instant-hot-water')),
 'cost-tankless-water-heater.dc.html': L(('Outdoor tankless heaters', 'home-outdoor-tankless'),),
 'home-recirculation-pumps.dc.html': L(('Instant hot water at the sink', 'home-instant-hot-water'),),
 'home-outdoor-faucets.dc.html': L(('Vacuum breakers', 'home-vacuum-breakers'), ('Drip irrigation', 'home-drip-irrigation')),
 'home-yard-hydrants.dc.html': L(('Vacuum breakers', 'home-vacuum-breakers'), ('Backflow preventers', 'home-backflow-preventers')),
 'filt-rainwater.dc.html': L(('Drip irrigation', 'home-drip-irrigation'),),
 'home-water-main-line.dc.html': L(('Sprinkler system repair', 'home-sprinkler-repair'), ('Smart water shutoff valves', 'home-smart-shutoff')),
 'home-leaking-pipes.dc.html': L(('Water leak detectors', 'home-leak-detectors'), ('Smart water shutoff valves', 'home-smart-shutoff')),
 'home-shutoff-valves.dc.html': L(('Smart water shutoff valves', 'home-smart-shutoff'), ('Washer hoses and valves', 'home-washer-hoses')),
 'home-leaky-faucet.dc.html': L(('Install a new faucet', 'home-install-faucet'),),
 'home-leaking-sink.dc.html': L(('Install a new faucet', 'home-install-faucet'), ('Refrigerator water line', 'home-fridge-water-line')),
 'home-sewer-backup.dc.html': L(('Basement floor drain', 'home-floor-drain'),),
 'home-main-sewer-clog.dc.html': L(('Basement floor drain', 'home-floor-drain'),),
 'home-sewer-smell.dc.html': L(('Basement floor drain', 'home-floor-drain'),),
 'home-sump-pumps.dc.html': L(('Basement floor drain', 'home-floor-drain'), ('Water leak detectors', 'home-leak-detectors')),
 'filt-refrigerator-filters.dc.html': L(('Refrigerator water line', 'home-fridge-water-line'), ('Water coolers', 'filt-water-coolers')),
 'filt-fridge-brands.dc.html': L(('Refrigerator water line', 'home-fridge-water-line'),),
 'filt-countertop.dc.html': L(('Water coolers and dispensers', 'filt-water-coolers'),),
 'prob-hard-water-deposits.dc.html': L(('Clean a humidifier', 'home-clean-humidifier'),),
 'bg-reverse-osmosis.dc.html': L(('Which water for a humidifier?', 'home-humidifier-types'),),
}
for k, s in {
 'home-relief-valve': ['Watts and model plumbing codes — discharge pipe rules (check your local edition)'],
 'home-humidifier-types': ['Carrier; US EPA — indoor humidity range of 30 to 50 percent'],
 'home-install-faucet': ['NSF — NSF/ANSI/CAN 61 and 372 for drinking water parts'],
}.items():
    MORE[k + '.dc.html']['sources_add'] = s
