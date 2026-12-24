# Dec 24, 2026: further sections for the 21 pages of gap28 (gaps found on ranking pages), hub and guide links.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gap25_a import H, P, U, O, T, N, Q, L
MORE = {}


def m(page, blocks, *faq):
    MORE[page + '.dc.html'] = {'blocks': blocks, 'faq_add': Q(*faq), 'sources_add': []}


m('home-dishwasher-not-draining', [
 H('GE, Samsung, Whirlpool and Bosch: what is different'),
 U('GE: many models have a fine filter at the back or bottom that you lift out, and older ones a self-cleaning screen. GE allows either an air gap or a high loop and asks for the loop to be fixed under the counter.', 'Samsung: a round filter in the floor of the tub, turned to the left. Blinking lights together with standing water point to a drain message.', 'Whirlpool, KitchenAid, Maytag: twist-out filter on newer models. Whirlpool names the filter, the sump, the hose, the disposal connection and the pump, in that order.', 'Bosch: filter in two parts, then a small cover over the pump. Take the cover off with a spoon, look for glass, and press it back until it clicks.'),
 H('How to take the drain hose off'),
 P('You may need this to replace a hose or to move the machine. Power and water off. Take off the kick plate, find the pump at the bottom and squeeze the clamp on the hose. Keep a shallow pan ready. The other end sits on the disposal or on a branch of the sink pipe, held by a screw clamp. Take the length and both end sizes to the store. Lead the new hose the same way, with the same high point.')],
 ('How do I clean a dishwasher drain?', 'Take out the filter, clear the opening below it with a spoon and a cloth, and pour in a pot of hot tap water. Then run a short cycle and check that it drains.'))

m('home-dishwasher-not-starting', [
 H('Samsung: the Normal or Heavy light blinks'),
 P('On Samsung models without a number display, the cycle lights are the display. A steady light shows the chosen cycle. One light or several lights that blink show a fault: water supply, drain, heater or leak. Which light stands for which fault changes with the model line. So write down every light that blinks, then open the manual at “information codes”.'),
 O('Take a photo of the blinking lights.', 'Check the supply valve and the drain hose, because these two faults are the most common and you can fix them.', 'Look into the base for water.', 'Breaker off for five minutes, then on.', 'Same lights again? Call with the photo and the model number.'),
 H('GE has no power, Whirlpool Start button does nothing'),
 P('GE: some models can be put to sleep or locked with the buttons on the top edge of the door. Hold the lock button for three seconds. If the panel is dark, go to the breaker and the GFCI outlet. A burnt connection under the kick plate is a known weak point on any brand after ten years, so let someone look at it with the power off.'),
 P('Whirlpool: a blinking Start or Resume light means the door was opened in the middle of a cycle. Press Start once and shut the door within about four seconds. If you press after closing, nothing happens. Newer models also stop when Start is pressed twice.'),
 H('How a dishwasher works, in one minute'),
 P('The drain pump runs first and empties old water. The inlet valve lets in one to two gallons. A pump pushes this same water round and round through the arms while a heater warms it. The soap door opens in the main wash. The machine drains, fills again for a rinse, drains, and dries. It never fills like a washing machine. When you know the order, you know the part: silence at the first step means power or door, silence at the second means water.'),
 H('Noises and what they mean'),
 T(['Noise', 'Usual reason'], ['Knock in a steady beat', 'Arm hits a dish'], ['Grinding', 'Glass or a seed in the pump'], ['Bang at the end of each fill', 'Water hammer in the pipe'], ['Rattle at the bottom front', 'Loose kick plate'], ['Hum with no end', 'Drain pump runs because of water in the base'])],
 ('Why did my dishwasher stop in the middle of a cycle?', 'A power cut, an open door or a code. Look at the display, press Start once and close the door. If it stops at the same point again, note the minute and call.'))

m('home-dishwasher-not-cleaning', [
 H('How to fix a soap dispenser that stays shut'),
 O('Run a short cycle with an empty lower rack. If the door opens now, a dish was in the way.', 'Machine off. Close the soap door and press the latch by hand. It should spring open.', 'Clean the latch, the hinge and the rubber edge with warm water and a toothbrush.', 'If the spring is weak or the latch does not catch, order a dispenser for your model number. iFixit advises changing the whole dispenser and not the small parts inside it.', 'The change means opening the inner door with the power off. The seal of the new part must lie flat, or the door will leak.'),
 P('For a few days you can put the pod straight into the bottom of the tub. It dissolves in the prewash and part of its strength is lost, but the dishes get cleaner than with a shut cup.'),
 H('It washes but does not rinse well'),
 P('A soapy taste or streaks mean that the last rinse was weak. Too much detergent, soft water with a full dose, or dirty water that did not leave the tub between the phases are the reasons. Halve the dose for a week. Then check the drain: a cup of old water under the rinse makes every glass dull. Fill the rinse aid as well. It does not clean, it lets the water slide off, and with it the minerals.'),
 H('GE, Samsung and Bosch: small differences'),
 U('GE: some models have several small jets for bottles and a third arm for forks. Clear those holes too.', 'Samsung: the middle arm hangs under the upper rack and comes off with a nut. Samsung names 120 to 149°F for the water and 20 to 120 psi for the pressure.', 'Bosch: some models have a softener with a salt box in the floor. Use only dishwasher salt, never table salt.')],
 ('Why is my dishwasher not rinsing properly?', 'Too much detergent, an empty rinse aid cup or old water left in the tub. Use less detergent and check that it drains fully.'),
 ('How often should I run vinegar through the dishwasher?', 'Once a month is plenty. Vinegar is an acid, and daily use wears rubber parts.'))

m('home-dishwasher-leaking', [
 H('Suds came out: clean it up the right way'),
 O('Cancel the cycle and open the door.', 'Take out as much foam as you can with a cup or a wet/dry vacuum.', 'Pour a cup of white vinegar and a gallon of cold water into the tub. Both make foam collapse.', 'Drain. Repeat until no foam is left.', 'Run a rinse with an empty machine before you use it again.'),
 P('Then look for the source: hand soap in the cup, a bowl that was soaked in dish soap, a rinse aid cap left open or a dose that is too large for soft water.'),
 H('How to change the door seal'),
 O('Order the seal by the model number. Compare its shape with the old one before you begin.', 'Breaker off. Pull the old seal out of its groove by hand, from one lower end.', 'Clean the groove with warm soapy water. Dry it.', 'Lay the new seal in warm water for ten minutes so that it becomes soft.', 'Find its middle and press it in at the middle of the top. Then go down both sides in small steps. Do not stretch it.', 'Close the door for some hours, then run a rinse and look.'),
 P('Many models also have a separate strip along the bottom of the door. It is cheap and forgotten. If the leak is at the bottom and the main seal looks good, look at this strip.'),
 H('Door latch and hinges'),
 P('A seal needs pressure. If you can move the closed door in and out by hand, the latch is worn or its plate in the frame has shifted. The plate sits on two screws: loosen them, push it a little inward and tighten. A door that drops open with a bang has a broken spring or cord. It then sits crooked, and one lower corner leaks.'),
 H('What about a leak that shows up in the basement?'),
 P('Water follows the hole where the pipes go through the floor. If you see drops in the basement below the kitchen, look at that hole during a cycle. Wet copper pipe means supply. Wet drain hose means drain. Dry pipes and a wet floor edge mean the door. This view from below is often the quickest, and nobody has to move the machine.'),
 H('Leak after a new installation'),
 T(['Where', 'Likely mistake'], ['Elbow at the front left', 'No sealant on the pipe thread, or too much force'], ['Drain hose', 'Clamp behind the ridge is missing'], ['Door', 'Machine twisted because one foot hangs in the air'], ['Air gap', 'Plug in the new disposal not removed'], ['Top of the door', 'Screws through the counter pull the frame up'])],
 ('Can I replace a dishwasher door gasket myself?', 'Yes. On most models it presses into a groove with no tools. Allow half an hour, and let the new seal take its shape before the first cycle.'))

m('home-washer-not-draining', [
 H('LG, Samsung, Whirlpool: where the filter is'),
 T(['Brand', 'Where to look', 'Note'],
   ['LG front load', 'Small door at the bottom left', 'Thin drain tube beside the filter'],
   ['Samsung front load', 'Small door at the bottom, left or right', 'Tube with a cap'],
   ['Samsung and LG top load', 'Some have a filter at the back of the pump or none', 'Check the manual'],
   ['Whirlpool, Maytag front load', 'Behind the lower front panel, three screws', 'No door on many models'],
   ['Whirlpool top load', 'No filter for the owner', 'Look at the hose and the lid lock'],
   ['GE front load', 'Small door at the bottom right', 'Older models: behind the panel']),
 H('Change a drain pump: the short version'),
 O('Unplug, water off, drain it fully.', 'Order by the full model number and compare the new pump with the old one before you take it apart.', 'Reach the pump from the front panel, from the back or from below. Lay the machine on its back only if the manual allows it, and with a helper.', 'Take a photo of the wires and hoses.', 'Pull the plug, open the clamps, take out the screws. A cup of water comes with it.', 'New pump in, clamps on, plug in. Test with a rinse before you close the panel.'),
 P('LG and Samsung pumps often look the same from outside and differ in the motor or the plug. This is why the number counts and not the picture.'),
 H('It will not spin either'),
 P('A washer does not spin while water is inside. So “won’t drain and won’t spin” is one fault, the drain. If it drains well and still does not spin, look at the balance of the load, the lid lock and, on belt machines, the belt. And if it hums at the end and the drum turns freely by hand, it is a drive problem for a technician.'),
 H('How to use the washer until the part comes'),
 P('You can wash a small load and drain it by hand with the tube, but it is hard work: each fill has to come out twice or three times. A laundromat for one week is the better plan. Leave the lid or door open so that the drum dries.')],
 ('Why does my washer drain slowly?', 'Lint in the filter, a hose with a flat bend or a standpipe that is closing up. Clean the filter, then do the bucket test.'))

m('home-washer-drain-hose', [
 H('Draining a washer in a basement'),
 P('In many basements, the sewer pipe leaves the house high on the wall. The hose may go up to that height if it stays within the limit of the washer, and it must end in a trapped standpipe there. If the drain is higher than the limit, the washer empties into a laundry sink or a basin with its own pump. Never let the washer push water straight into a closed pipe without an air space.'),
 H('How to unclog the standpipe'),
 O('Pull the hose out and look in with a flashlight.', 'Pour in a bucket of hot tap water with dish soap. Slow or fast?', 'Feed a 1/4-inch hand auger down, 15 to 25 feet. Turn it at every stop.', 'Pull it out with a rag. Expect gray felt: lint and soap.', 'Flush with two buckets of hot tap water. Then run the washer and watch the top of the pipe.'),
 P('Do not use lye here. If it does not clear the pipe, the next wash throws it back at you. If the auger comes out clean and the pipe is still slow, the problem is farther down or the vent is closed.'),
 H('What a correct drain looks like')],
 ('Can I use a 1 1/2-inch pipe for a washing machine drain?', 'New work needs 2 inches under the IRC. Old 1 1/2-inch pipes often overflow with modern washers, because the pump sends more water than the pipe can take.'))
MORE['home-washer-drain-hose.dc.html']['blocks'] = MORE['home-washer-drain-hose.dc.html']['blocks'][:-1] + [
 H('Samsung and LG drain hoses'),
 P('Samsung hoses come with a plastic guide that forms the hook. LG has an elbow bracket: clip the hose into it and tie it to the pipe. Keep these parts when you move house. A hose without its guide jumps out in the first strong drain, and the whole wash lands on the floor.'),
 H('Five-point check after any change'),
 U('Hose end no deeper than 4.5 inches.', 'Hose tied with a strap to the pipe or a valve.', 'Air space around the hose.', 'High point above the water level in the drum.', 'One full drain cycle watched from start to end.')]

m('home-washer-leaking', [
 H('Is it the washer, the wall or the heater next to it?'),
 P('Laundry rooms often hold a water heater, a softener and a furnace as well, and all of them can put water on the same floor. Before you blame the washer, look at three things: the drain pan and the relief pipe of the water heater, the drain line of the softener after its nightly cleaning, and the condensate tube of the furnace or air conditioner in summer. Water that appears overnight, while the washer stands still, usually comes from one of these or from a supply hose. Lay a dry towel under each one before you go to bed. In the morning you know.'),
 H('LG, Samsung and Whirlpool: where they usually leak'),
 U('LG front load: door seal at the bottom, filter cap, and the thin drain tube if its cap is loose.', 'Samsung front load: seal, filter cap, hose from the soap drawer to the drum.', 'Top loaders without an agitator (LG, Samsung, Whirlpool): too much foam, an overfilled drum with blankets, the drain hose.', 'Whirlpool top load with agitator: tub seal after many years, pump below the drum.'),
 P('This is a guide for where to look first. It is not a statistic, and your machine may differ.'),
 H('When the washer overflows'),
 O('Do not open a front loader. Pull the plug.', 'Close both water valves.', 'Drain it by the small tube or the hose.', 'Ask one question: did water keep coming in, or did it not go out? With the plug out and the valves open for a moment, listen at the back. If it runs, the inlet valve is stuck.', 'If it does not run, the level sensor or its hose let it fill too high.'),
 P('An overflow at the wall pipe is not a washer fault. There the drain is clogged. People often call the wrong trade for this.'),
 H('Change the hoses the right way'),
 O('Both valves off, a bucket below.', 'Turn the old hoses off with pliers. If a valve thread is green or white, clean it with a brush.', 'Check that each new hose has its rubber washer.', 'Screw on by hand, then a quarter turn with pliers. No tape on hose thread.', 'Open the valves slowly. Wipe each joint dry and feel it again after ten minutes and after one day.'),
 H('Level it and stop the shaking'),
 P('Put a level on the top, left to right and front to back. Turn the feet until all four stand firmly and lock the nuts. Push down on each corner: nothing may rock. A washer on a weak wood floor walks and pulls at its hoses. A sheet of 3/4-inch plywood across the joists below the machine helps more than rubber pads.'),
 H('Old leak or new leak?'),
 T(['Sign', 'Age'], ['Clear water, floor hard', 'Hours or days'], ['White crust at a fitting', 'Months'], ['Green crust on brass or copper', 'Months'], ['Soft floor, dark edge, musty smell', 'Long. Open the floor'], ['Rust at the feet of the washer', 'Long'])],
 ('What should I do when the washing machine overflows?', 'Pull the plug, close both valves and drain it by hand. Then find out whether water kept coming in or did not go out.'))

m('home-washer-smells', [
 H('Top loader or front loader: who smells and why'),
 P('Front loaders have a tight door seal and use little water, so they stay damp. Top loaders dry better, but the rim under the lid and the tub ring collect the same gray film. In a top loader with an agitator, lift off the softener cup and look inside the post. In HE top loaders, the plate at the bottom can hide lint and coins. Both kinds need the hot monthly wash.'),
 H('Well water and the washer'),
 P('Sulfur bacteria are not a health problem in themselves, but they are a reason to test. Ask the lab for total coliform bacteria, sulfate and hydrogen sulfide. The gas has to be measured on site or fixed in the bottle, because it escapes on the way. Shock chlorination of the well can take the smell away for weeks or months. If it comes back, a treatment system in front of the house is the answer: aeration, oxidation with a filter, or carbon for small amounts.'),
 T(['Hydrogen sulfide in water', 'What people use'], ['Trace, only a smell', 'Activated carbon, changed often'], ['Moderate', 'Aeration or an oxidizing filter'], ['Strong, with iron', 'Chlorine or peroxide feed, then a filter']),
 P('The sizes depend on your lab numbers. Do not buy from a smell alone.'),
 H('Hot water heater test'),
 O('Fill a glass from the hot tap and one from the cold.', 'Only hot smells? Flush the heater. A plumber can also disinfect the tank with chlorine.', 'The smell returns within weeks: have the anode rod changed. Aluminum-zinc or a powered anode is the usual choice.', 'Never take the anode out and leave the hole plugged. The tank would rust.'),
 H('Smells after vacation'),
 P('Two things happen when a house stands empty. The trap of the standpipe dries, and water in the washer hose goes bad. On the first day home, pour a quart of water into the standpipe and the floor drain. Then run an empty hot cycle before the first load.'),
 H('Hose from the drawer and the hidden sump'),
 P('If the drum, seal and filter are clean and the smell is still there, one hidden place is left: the fat rubber hose between tub and pump. Hair, soap and small socks sit there for years. A technician can take it off in half an hour. Ask for exactly that and not for a general service.'),
 H('How long until it is gone?'),
 P('A drain smell stops the same day. A drum smell needs one to three hot cleaning cycles, over a week. A smell from well water does not change until the water is treated. If you see no difference after a week, you have cleaned the wrong place. Do the three-sniff test again.')],
 ('Is it safe to wash clothes in water that smells like rotten eggs?', 'For light odor, yes. It can stain white clothes and it stays in towels. Have a private well tested, because the same conditions can let other bacteria in.'))

m('home-washer-not-filling', [
 H('Well, softener or filter in front of the washer'),
 P('If every tap in the house got weaker over the last weeks, do not start at the washer. Put the softener on bypass and look at the sediment filter. If the flow comes back, change the cartridge. On a well, watch the pressure gauge while the washer fills: it should fall slowly and climb again when the pump starts. A needle that drops at once and jumps back shows a tank that has lost its air.'),
 H('Speed Queen, Samsung, GE, Whirlpool, LG'),
 U('Speed Queen: it fills to a set level and starts only with the lid shut. Low water in an Eco cycle is by design; choose Normal or Heavy for more.', 'Samsung: 4C, 4E or nF. If hot and cold hoses are swapped, some models show 4C2 or CE.', 'GE: some models stop when a fill takes longer than 20 to 40 minutes, and GE names clogged screens and low pressure as reasons.', 'Whirlpool: both supplies must be open. The lid lock light tells you whether it is ready.', 'LG: IE. LG machines also spray water onto the load from jets at the door. If only the jets are weak, clean the screens.'),
 H('Want more water in the drum?'),
 P('Many people search for this because an HE machine looks dry inside. Choose Deep Water, Bulky or Heavy, or the extra rinse. Do not trick the sensor with buckets of water: the machine then stops with a level code, and more water makes it wash less well, because the clothes no longer rub against each other.'),
 H('Winter: no water in a cold garage or cabin')],
 ('Why does my washer take so long to fill?', 'Clogged screens, a half-open valve or low pressure. Time one gallon from each hose: more than a minute is too slow.'))
MORE['home-washer-not-filling.dc.html']['blocks'] += [
 P('Water in the hoses, the inlet valve or the pump freezes first. The machine hums and nothing moves. GE says to let it thaw and then it should start. Warm the room, not the hose with a flame. Before you use it, open the wall valves slowly and look for a split hose or a cracked valve. For the next winter, close the valves, drain the hoses and run the drain for a few seconds.')]

m('home-disposal-not-working', [
 H('GE, InSinkErator, Moen, Waste King: small differences'),
 T(['Brand', 'Reset', 'Freeing a jam'],
   ['InSinkErator', 'Red button, underside', '1/4-inch hex from below'],
   ['GE', 'Red button, underside or side', 'Hex on many models, else from above'],
   ['Moen', 'Button on the underside', 'Hex or a tool from above, by model'],
   ['Waste King', 'Button on the underside or side', 'Often no socket: wooden handle from above'],
   ['KitchenAid', 'Red button, underside', '1/4-inch hex from below']),
 P('A GE unit that does not turn on: reset, then the plug, then the wall switch. On battery-start or cover-start models, check the cover and its magnet first.'),
 H('Is it the wall switch?'),
 P('Switches for disposals carry a hard start many times a day and wear out. Signs are a switch that feels soft, crackles, gets warm or works only at the second try. Test: plug a lamp into the outlet under the sink and flip the switch ten times. If the lamp flickers or stays off, the switch or its wires need work. With the breaker off and proven dead, it is a small job for an electrician.'),
 H('Runs, but grinds badly'),
 U('Food goes round and does not get smaller: the lugs are stuck in one position. Turn the plate by hand from below and push each lug with a wooden spoon, power off. They must swing.', 'Loud and rough: a piece of metal, or a worn bearing.', 'Water splashes back: the rubber guard is torn. It lifts out on many models and costs little.', 'Slow: not enough water, or a pipe that is closing.'),
 H('What to put in, what to keep out'),
 P('Most calls start with food and not with a defect. Small soft scraps are fine. Bones, pits, shells, celery, corn husks, coffee grounds, pasta, rice and grease are not. Cut large pieces first. Feed while it runs, not before. And let the children know that spoons do not belong on that side of the sink.'),
 H('When a pro makes sense'),
 P('Call an electrician when the lamp test fails or the breaker trips. Call a plumber when the unit leaks or the drain is blocked. For a dead motor, call nobody for a repair: ask for the price of a new unit, installed. Have the size in HP, the brand and a photo of the pipes ready, and you get a price on the phone.'),
 H('Before you call: a card with six answers'),
 O('Sound: silent, hum, rattle.', 'Reset button: in or out, stays or not.', 'Lamp test of the outlet: on or off.', 'Shaft: turns or stuck.', 'Underside: dry or wet.', 'Age and model number.'),
 P('With these six answers, a good company can tell you on the phone whether it is a visit or a replacement.')],
 ('Why won’t my garbage disposal turn on at all?', 'No power reaches the motor. Press the reset button, check the plug, the GFCI outlet and the breaker, and test the outlet with a lamp.'))

m('home-disposal-leaking', [
 H('Bolts, ring or putty: which one is it?'),
 T(['Test', 'Result', 'Fix'],
   ['Push the unit from the side', 'It swings', 'Tighten the mounting bolts'],
   ['Turn the flange in the sink with two fingers', 'It moves', 'Putty is broken. Seal again'],
   ['Look at the sink from above', 'Gap or rust line under the lip', 'Seal again'],
   ['Look at the lower ring', 'One tab is not locked', 'Turn it until all three lock']),
 H('The unit is new and it leaks'),
 P('A new disposal leaks at the top far more often than inside. The flange was turned after it was pressed in, the bolts were tightened one by one and not evenly, or the snap ring sits crooked. Take it down and do the seal again with fresh putty. If the body leaks in the first weeks, do not open it: take the receipt back to the store.'),
 H('Rust and pinholes'),
 P('Inside, a galvanized chamber rusts from food acids and salt. Outside you see an orange trail or a wet dot on the side of the housing. Epoxy and tape hold for days at best, because the wall behind the hole is as thin as the hole itself. A chamber of stainless steel resists this much longer, which is why it matters when you choose the next one.'),
 H('Stop the water tonight'),
 O('Unplug the unit.', 'Put the stopper in and leave a note on the sink.', 'Do not run the dishwasher if it drains through the disposal.', 'Put a bucket below and a towel around it.', 'Wash dishes in the other bowl with little water. If both bowls share the trap, look below while it drains.'),
 H('How to avoid the next leak'),
 U('Check the three bolts once a year.', 'Do not hang bottles or bags on the drain pipe.', 'No drain cleaner: it attacks rubber.', 'No boiling water into the unit.', 'Free jams quickly. A humming motor shakes the whole mount.', 'Rinse with plenty of cold water after salty or sour food.')],
 ('Is a leaking garbage disposal dangerous?', 'It can be, when water reaches the motor or the outlet. Unplug it with dry hands or turn the breaker off, and leave it off until it is repaired or replaced.'),
 ('How long does it take to replace a leaking disposal?', 'About two hours for a careful owner with the same type of mount, and less for a plumber.'))

m('home-disposal-install', [
 H('Replace InSinkErator with InSinkErator: the short way'),
 P('Many InSinkErator units share the same three-bolt mount. If the old flange is dry and firm, you can leave it in place: twist the old unit off, move the cord to the new one if it has none, knock out the dishwasher plug if needed, and twist the new one on. That takes half an hour. Compare the drain height first, because a stronger model is taller.'),
 H('Connect the cord'),
 O('Unit on the floor, bottom up. Take off the small cover plate.', 'Push the strain relief clamp into the hole and lead the cord through it.', 'Join the wires with nuts of the right size: white to white, black to black, green to the green screw.', 'Pull at each wire. None may come out.', 'Tighten the clamp, push the wires in and close the plate.'),
 P('Do this only with a grounded cord made for the unit and a grounded outlet. If you find aluminum wire, a cable without ground or two circuits in one box, stop there and call an electrician.'),
 H('Tight cabinet: tricks that help'),
 U('Take the cabinet doors off. Four screws, ten minutes, a better back.', 'A car jack or a stack of books under the unit does the lifting.', 'Put the mounting ring on the flange first and check that it turns freely.', 'A little dish soap on the rubber makes the ring turn easier.', 'Turn the outlet to the wall drain before you lock the ring, not after.'),
 H('Final test')],
 ('Can I install a garbage disposal on a single sink?', 'Yes. The outlet goes straight to the trap. Leave room for the trap below the outlet and in front of the wall pipe.'))
MORE['home-disposal-install.dc.html']['blocks'] += [
 T(['Test', 'Right result'],
   ['Fill the bowl, wait 10 minutes', 'Dry paper under the flange'],
   ['Pull the stopper', 'Dry paper at the elbow, tee and trap'],
   ['Run it with cold water for one minute', 'Smooth sound, no knock'],
   ['Run a drain cycle on the dishwasher', 'Water leaves, nothing comes up in the sink'],
   ['Look again the next day', 'Dry']),
 P('Write the date and the model number on the unit with a marker. It helps with the warranty and with the next jam.')]

m('home-disposal-clogged', [
 H('Jam, clog or both?'),
 P('A jam stops the motor. A clog stops the water. They need different tools, so test first: with little water in the bowl, switch on for one second. A clear run means the machine is fine and you look at the pipes. A hum means a jam: switch off at once and use the hex wrench. Both together happen after a big party, when peels fill the chamber. Free the jam first.'),
 H('Potato peels, rice and coffee grounds'),
 P('These three cause clogs that feel like wet clay. A plunger moves them a little and they settle again. Take the trap off, push the mass out with a brush or a bent wire, and flush the wall pipe with a garden hose adapter or an auger. Warm water with dish soap helps to loosen the rest. For peels in the chamber, use tongs and a wet/dry vacuum with the power off.'),
 H('How to take off the splash guard'),
 P('On many InSinkErator models with the quick mount, the guard comes out from above with a pull, or from below when you lower the unit. On others it is part of the ring. Clean both sides. If it is hard or torn, change it: it also keeps spoons out.'),
 H('Kitchen sink clogged on a septic system'),
 P('If the kitchen is slow and the other drains are fine, it is your trap or the kitchen line. If the lowest drain in the house is slow too, think of the tank. Ground food makes the sludge layer grow faster, so homes with a disposal need pumping more often. Do not pour in enzyme products as a cure for a full tank.'),
 T(['Drains that are slow', 'Think of'], ['Kitchen only', 'Trap, kitchen branch'], ['Kitchen and laundry', 'Shared branch or main line'], ['Everything on the lowest floor', 'Main line or septic tank'], ['Everything, after heavy rain', 'Drain field or city sewer']),
 H('When to call a drain service'),
 U('Three tries with plunger and auger, and nothing moved.', 'Water comes back up in a tub or a floor drain.', 'Chemical cleaner is already in the pipe.', 'The auger comes back with roots, or with mud.', 'You rent. Tell the landlord first, in writing.'),
 P('Ask for a price for the kitchen line with the trap included, and whether a camera look is extra. A sink line is a small job for a drum machine.'),
 H('A cleaning routine that prevents the next one'),
 O('Every use: cold water before, during and 15 seconds after.', 'Every week: fill the bowl with hot soapy water, pull the stopper and run the unit.', 'Every month: scrub the guard, run ice and cold water.', 'Every year: open and brush the trap, look at the slope of the pipe.')],
 ('Can I use a snake in a garbage disposal?', 'Not through the unit. Take the trap off and feed the snake into the wall pipe.'),
 ('Does ice clean a garbage disposal?', 'It knocks loose slime off the parts and does no harm. It does not clear a drain.'))

m('home-fridge-dispenser', [
 H('Frigidaire: ice dispenser does not work'),
 P('When ice is in the bin but does not fall, the water side has nothing to do with it. Ice stood too long and froze into one block, the bin is not pushed in fully, or the motor that turns the spiral has failed.'),
 O('Take the bin out. Break up the block in the sink or let it melt. Dry the bin.', 'Look into the chute from below. Melt ice there with a warm wet cloth.', 'Push the bin back until it clicks onto the motor.', 'Test cubes, then crushed ice.', 'No sound at all: lock, door switch or motor. A sound but no ice: the coupling between motor and spiral is worn.'),
 P('Empty the bin once a week if you use little ice. That prevents most of these faults.'),
 H('LG and GE: what their support pages say'),
 P('LG lists a slow or empty dispenser after a filter change, trapped air with gurgling, a frozen line in French door models, a flap that ice holds open and a frozen tank. GE asks first whether the filter works, then for the bypass plug, then for the frozen tank. GE’s advice for a frozen tank is to set the fresh food side warmer and wait 24 hours.'),
 H('Change the inlet valve'),
 O('Unplug the fridge and close the water valve. Hold the line over a bucket.', 'Take off the lower rear cover.', 'Photograph the tubes and plugs. Mark which is ice and which is water.', 'Unscrew the supply line and pull the plastic tubes out of their push fittings while you press the ring.', 'New valve by model number, tubes in to the stop, plugs on.', 'Open the water and look for drips before the cover goes on.', 'Run two gallons and throw away the first ice.'),
 H('What to tell the repair service'),
 U('Ice yes or no, water yes or no.', 'Flow with and without the filter, in seconds for 3/4 cup.', 'Freezer and fridge temperature.', 'Date of the last filter and its number.', 'Sound when you press the paddle.'),
 P('With these facts, a technician can bring the right valve on the first visit. Ask for the visit fee and whether it counts toward the repair. We found no traceable published price for this job, so we print none.'),
 H('Is a dispenser worth repairing?'),
 P('InterNACHI gives refrigerators 9 to 13 years. A filter, a tube or a valve is worth it at nearly any age, because the fridge itself still cools. A control board for the dispenser on an old fridge is not. A filter pitcher or a small faucet filter then gives you the same cold water for much less, as long as you change the cartridge on time.')],
 ('Why does my Frigidaire make ice but not dispense it?', 'The ice has frozen together or the bin is not locked onto the motor. Empty the bin, melt the block, dry it and push it in until it clicks.'))

m('home-ice-maker', [
 H('Frigidaire and Frigidaire Gallery'),
 O('Look for the ice maker switch or the Ice On button on the panel. It is easy to press by mistake.', 'Take the bin out. If the cubes have frozen together, the arm feels a full bin and stops.', 'Look at the fill tube at the back for ice.', 'Seat the filter again until it clicks.', 'Hold the reset button on the ice maker, if there is one, or unplug the fridge for five minutes.', 'Water works and ice does not: the freezer is too warm, the tube is frozen or the ice half of the valve has failed.'),
 P('Gallery models with an ice maker in the fridge compartment lose cold when the ice box door does not seal. Look for frost around it.'),
 H('GE: ice maker troubleshooting'),
 P('Older GE units have a metal feeler arm and a switch, newer ones a slide switch with a green light. A light that is on shows power. Slide it off for 30 seconds and on. Watch the arms: they should make a full turn. GE makes first ice slowly after a restart, so give it a day.'),
 H('LG and Samsung in French door models'),
 P('Here the ice maker sits in an insulated box in the upper left door or compartment. Warm kitchen air that gets into this box freezes as frost and blocks the fan or the tube. Signs are frost on the outside of the box, a wet bin and water below it. Defrosting helps for a time. For a lasting repair, the gaps are sealed and sometimes the box is changed. Ask whether your model is part of an extended warranty before you pay.'),
 H('Freezer does not reach 0°F'),
 T(['Reading', 'Do'], ['0 to 5°F', 'Cold is right. Look at the water side'], ['6 to 10°F', 'Clean the coils, check the seal, lower the setting, wait a day'], ['Above 10°F', 'Cooling problem. Protect the food first, then call']),
 H('Water in the bin or a solid block'),
 P('The mold overfills when it still holds cubes that did not drop, when the unit leans to one side, or when the inlet valve lets water through all the time. Level the fridge first. Then empty the mold, start a cycle and measure what comes in: the water should fill the cups and not run over the edge.'),
 H('Clean it twice a year'),
 O('Switch it off and take out the bin.', 'Wash the bin with warm water and a little baking soda. Dry it fully, or the new ice will stick.', 'Wipe the arm and the mold with a soft cloth. No steel wool: the coating lets the cubes slide out.', 'New filter if it is six months old. Run two gallons.', 'Switch on and throw away the first two batches.')],
 ('Why does my Frigidaire have water but no ice?', 'The ice maker is off, the bin arm is up, the freezer is too warm or the fill tube has frozen. The ice half of the inlet valve can also fail alone.'))

m('home-fridge-leaking', [
 H('Garage or cabin fridge'),
 P('In a cold garage the compressor hardly runs, so nothing dries the pan and frost melts at odd times. In a hot, damp garage the walls sweat. Both put water on the floor without a broken part. Look in the manual for the lowest and highest room temperature. Many kitchen models are built for about 55 to 110°F.'),
 H('Samsung, Frigidaire, Whirlpool: where to look first'),
 U('Samsung French door: water under the drawers and frost behind the back panel point to a frozen drain. Some models have needed a longer clip on the heater to keep the drain open; a parts dealer can check your model number.', 'Frigidaire bottom freezer: water or a sheet of ice in the freezer drawer means the drain in the freezer is closed.', 'Whirlpool: it names the clogged drain tube, a machine that is not level and the water line. Whirlpool also says to unplug the fridge and close the water before you look at the line.', 'Any brand with a tank for the dispenser: a hairline crack in the tank after a freeze leaks behind the drawers. Dry it, press the dispenser and look again.'),
 H('Test it like a technician: the color trick'),
 O('Dry the inside and the floor.', 'Put a few drops of food color in a cup of warm water and pour it into the drain hole.', 'Color in the pan below: the drain is open.', 'Color inside the fridge: it is blocked.', 'No color anywhere: the tube is frozen lower down.'),
 H('Top freezer, side by side, French door: where the drain is'),
 T(['Type', 'Drain hole', 'Where the water shows'],
   ['Top freezer', 'Freezer floor, back', 'Under the crisper drawers'],
   ['Bottom freezer, French door', 'Behind the freezer back panel', 'Ice on the freezer floor, water in front'],
   ['Side by side', 'Bottom of the freezer side, back', 'Ice at the freezer floor, puddle in front'],
   ['Mini fridge, manual defrost', 'Small tray under the ice box', 'Inside, when you defrost']),
 H('After the leak: dry the floor properly'),
 P('Leave the fridge pulled out for a day, with a fan on the floor. Press the floor in front of and under the fridge. Laminate that rises at the joints will not go back. Look at the wall behind for a brown line. If the ceiling below has a stain, open it and let it dry before you paint. Take photos with a date before you clean up.'),
 H('If you rent')],
 ('Can a clogged defrost drain damage the refrigerator?', 'Yes, over time. Ice can grow around the fan and the coil, the fridge gets warm, and water ruins the floor. Clear it when you see the first puddle.'))
MORE['home-fridge-leaking.dc.html']['blocks'] += [
 P('Tell the landlord the same day, in writing, with a photo. If the fridge belongs to the apartment, do not take panels off yourself. Close the water valve, dry the floor and put a tray in place. A floor that rots because nobody was told can become your bill.')]

m('well-emergency-service', [
 H('What the crew does in the first hour'),
 O('Reads the gauge and measures the volts at the pressure switch.', 'Looks at the contacts of the switch. Burnt contacts are a quick repair.', 'Measures the current of the pump while it runs, and the ohms of the motor with the power off.', 'On a three-wire pump, tests the capacitor and the relay in the control box.', 'Checks the water level in the well if air came out of the taps.', 'Only then decides whether the pump has to come out.'),
 P('Stay with them and ask for the numbers. An honest crew likes to show them. If someone wants to pull the pump without a single measurement, ask for a second opinion, unless it is a clear case, such as smoke or a cut cable.'),
 H('Temporary water'),
 U('A neighbor with a separate well: a drinking water hose from faucet to faucet, with the pump off and the main valve to the well closed. Use a white hose made for drinking water. Ask your contractor first.', 'A water hauler can fill a clean storage tank or a cistern. The well itself is not a tank to fill, and pouring water in can bring germs.', 'A rental generator only with a transfer switch. Never plug it into a wall outlet: it can kill a line worker.', 'Livestock: count about 10 to 20 gallons a day for a horse or a cow in warm weather, more for milking cows.'),
 H('Heat, frost and lightning'),
 T(['Weather', 'What fails', 'What to do'],
   ['Hard frost', 'Pipe to the pressure switch or the pipe in the pit', 'Warm it with a hair dryer or a lamp, never with a flame'],
   ['Thunderstorm', 'Motor, control box, switch', 'Breaker once, then call. Ask your insurer about lightning'],
   ['Drought', 'Water level below the pump', 'Rest the well, save water, ask about lowering the pump'],
   ['Flood', 'Dirty water in the well', 'Leave the power off. Disinfect and test']),
 H('Avoid the next emergency')],
 ('Who do I call when my well stops working?', 'A licensed well pump contractor. A general plumber can help with the switch, the tank and the pipes in the house, but most do not pull pumps.'))
MORE['well-emergency-service.dc.html']['blocks'] += [
 U('Have the well and the pressure tank checked once a year.', 'Write pump size, depth, date and the phone number of the contractor on the tank.', 'Store three days of drinking water.', 'Think about a hand pump or a tank if you have animals or live far out.', 'A pump that starts more and more often is telling you something months before it dies.')]

m('home-pipe-straps', [
 H('Which size of strap?'),
 P('Straps are sold by the nominal size of the pipe, and that is where people go wrong. Copper tube of 1/2 inch is 5/8 inch wide outside. PVC and steel pipe of 1/2 inch is 0.84 inch wide. A strap for 1/2-inch copper does not fit 1/2-inch PVC.'),
 T(['Nominal size', 'Copper, PEX, CPVC (outside)', 'PVC, ABS, steel (outside)'],
   ['1/2 inch', '0.625 inch', '0.840 inch'], ['3/4 inch', '0.875 inch', '1.050 inches'], ['1 inch', '1.125 inches', '1.315 inches'], ['1 1/2 inch', '1.625 inches', '1.900 inches'], ['2 inch', '2.125 inches', '2.375 inches']),
 H('Quiet a pipe that knocks or ticks'),
 U('Knock when a valve closes: add straps near the end of the line and check the pressure. If it goes on, you need a hammer arrestor.', 'Ticking after hot water runs: the pipe rubs in a tight hole or strap. Widen the hole or put felt or a plastic clip in.', 'Hum: a loose strap or a worn washer in a valve.', 'Rattle in the wall: from an open end, push foam pipe insulation around the pipe.'),
 H('Straps outside and in the crawl space'),
 P('Use stainless steel or plastic outdoors and in damp crawl spaces. Galvanized steel rusts at its cut edges. For pipe on a roof or on the ground, use blocks made for it. Keep insulation continuous: the hanger goes around the insulation with a small metal shield between, not under it. Otherwise you get a cold spot that drips in summer and freezes in winter.'),
 H('Sealants that look alike'),
 T(['Product', 'Job', 'Not for'],
   ['PTFE tape', 'Tapered metal and plastic threads', 'Compression, flare, hose thread'],
   ['Pipe dope', 'Tapered threads, larger sizes', 'Plastic, unless the label says so'],
   ['Plumber’s putty', 'Sink strainers, faucet bases', 'Threads, pressure, stone'],
   ['Silicone', 'Edges of sinks, tubs, showers', 'Threads, pressure pipes'],
   ['PVC cement', 'Glue joints in PVC', 'Threads, other plastics'],
   ['Anaerobic thread sealant', 'Metal threads for good', 'Plastic; hard to take apart']),
 P('“Pipe sealant” in a store can mean any of these six. Read what the label names: thread, gasket or gap. A paste that seals a gap does not hold pressure.'),
 H('Can a leak in a pipe be sealed from outside?'),
 P('Epoxy putty and silicone tape can hold a pinhole for some days, on a dry pipe without pressure at the time of repair. They are a bridge to the real repair. A leaking solder joint, a split or a rust spot needs a new piece of pipe.'),
 H('Mistakes that inspectors mark')],
 ('What size strap do I need for 1/2-inch copper pipe?', 'One marked 1/2 inch for copper (CTS). The tube is 5/8 inch wide outside. Straps marked 1/2 inch for iron or PVC pipe are too big.'))
MORE['home-pipe-straps.dc.html']['blocks'] += [
 U('Steel strap on copper.', 'PEX pulled as tight as a guitar string.', 'Drain pipe hung with perforated tape.', 'No support beside a heavy valve or a water filter.', 'A pipe that rests on a duct or on another pipe.', 'No steel plate where a pipe runs close to the face of a stud.')]

m('home-shower-installation', [
 H('Install an acrylic stall at an old drain'),
 O('Measure the old opening in three places. Walls are never square.', 'Compare the drain place of the new pan with the old one. A difference of half an inch matters.', 'Set the pan dry and check the level on all sides. Mark its height on the studs.', 'Spread a bed of mortar if the maker asks for it. A hollow pan cracks and creaks.', 'Set the pan, connect the drain and screw the flange to the studs in holes you drilled first.', 'Flood test.', 'Set the wall panels from the back to the sides, with the glue the maker names.', 'Cut the valve hole with a hole saw, slowly, from the front side.', 'Seal the outside joints. Leave the small gap at the bottom inside open if the manual says so. It lets water out.'),
 H('Water pressure and heater: are they enough?'),
 P('Two heads and a hand shower use 5 to 7 gallons a minute. Our arithmetic: a 50-gallon tank gives about 35 usable gallons, which is six or seven minutes at that flow with some cold water mixed in. One head at 2 gallons a minute gives you about 20 to 25 minutes. Look at the heater before you buy a rain head and body sprays. On a well, look at the pump flow too.'),
 H('Safer and easier to use'),
 U('Put a board between the studs for grab bars now, 33 to 36 inches above the floor. Later it means opening the wall.', 'Place the valve where you can reach it from outside without getting wet.', 'A hand shower on a bar suits children and tall people.', 'Choose small tiles on the floor. The many joints give grip.', 'A bench and a flat entry help everyone, not only older people.', 'Fan: it should carry the steam outdoors, not into the attic.'),
 H('Slow drain or no hot water in the new shower'),
 T(['Problem', 'Look at'], ['Water stands at your feet', 'Test plug or grout left in the drain, no vent'], ['Only lukewarm', 'Limit stop of the valve set too low'], ['Hot and cold reversed', 'Lines crossed; some cartridges can be turned 180 degrees'], ['Weak flow', 'Dirt in the cartridge or the head after the work'], ['Knock', 'Loose pipe in the wall, high pressure']),
 H('How long does it take?'),
 P('A new head: minutes. A stall at the old drain: a weekend for two people, plus drying time. A tiled shower: one to three weeks, because mortar, waterproofing and grout need their hours. Plan another place to wash. The week without a shower is what most people forget.')],
 ('What is the difference between a shower remodel and a replacement?', 'A replacement puts a new unit in the same place. A remodel changes the size, the drain or the walls. The drain is what makes the price jump.'))

m('home-pool-water', [
 H('What calcium hardness is, and what it is not'),
 P('Calcium hardness counts only the calcium, given as calcium carbonate in parts per million. Total hardness on a tap water report also includes magnesium. The two numbers are not the same. For a rough start, take about 70 percent of the total as calcium, then test the pool itself. One grain per gallon equals 17.1 ppm, so tap water of 10 grains is already about 171 ppm in total.'),
 T(['Tap water', 'ppm', 'For a new pool fill'], ['Soft, 3 grains', '51', 'Add calcium for plaster'], ['Medium, 7 grains', '120', 'Add some for plaster'], ['Hard, 15 grains', '257', 'Leave it'], ['Very hard, 25 grains', '428', 'Watch pH, or mix with softer water']),
 H('Which numbers belong together'),
 T(['Test', 'Range', 'How often'], ['Free chlorine', '2 to 4 ppm', 'Two or three times a week'], ['pH', '7.4 to 7.6', 'Two or three times a week'], ['Total alkalinity', '80 to 120 ppm', 'Weekly'], ['Calcium hardness', '200 to 400 ppm', 'Monthly'], ['Cyanuric acid', '30 to 50 ppm for most pools', 'Monthly']),
 P('Set alkalinity first, then pH, then calcium. pH is the lever for scale: at a pH of 8 even a normal calcium level leaves crust.'),
 H('Remove white scale from tile'),
 O('Try a soft brush and white vinegar on a small spot.', 'For thicker crust, use a pumice stone, wet, only on hard tile. It scratches glass tile and vinyl.', 'Use a scale remover made for pools if that is not enough. Follow the label.', 'Then bring pH and calcium into range, or it is back in a month.'),
 H('How long should the pump run?'),
 P('Long enough to move the whole pool once a day. Our arithmetic: 15,000 gallons at 40 gallons a minute take a little over six hours. A dirty filter lowers the flow, so the same six hours move less water. That is one more reason to look at the gauge each week.'),
 H('Season calendar'),
 U('Spring: new clean reading, check rings and gauge, test calcium.', 'Summer: gauge weekly, tests as in the table.', 'Before a storm: lower the water a little and store loose things. Do not empty the pool.', 'Fall: clean the filter fully before you close, drain the tank and store the cartridge dry.', 'Winter: cover pump ready where it freezes.')],
 ('Is pool filter cleaner necessary?', 'For cartridges and DE grids, once or twice a year, because water alone does not remove sunscreen and oil. For daily dirt, a hose is enough.'))

m('home-laundry-sink', [
 H('Faucet, hose thread and backflow'),
 P('Most laundry faucets have a hose thread, and that makes them a risk for your drinking water. If a hose hangs in a bucket of bleach water and the street pressure drops, the bucket can be sucked into the house pipes. Buy a faucet with a built-in vacuum breaker, or screw one on. It costs a few dollars. Never leave a hose end lying in the bowl. For the same reason the spout must end above the rim of the sink, with clear air between.'),
 H('Keep it clean'),
 U('Rinse after paint or mud until the water is clear.', 'Empty the strainer into the bin, not down the drain.', 'For stains in a plastic tub, use baking soda and a soft cloth. Scouring powder makes it rough.', 'Pour in a quart of water if the sink is not used for a month, so that the trap stays full.'),
 H('Where should it stand?'),
 P('Beside the washer, with the drain between the two, is the shortest way for all pipes. Leave 30 inches of free space in front. Keep the faucet away from the electric panel: the code wants a clear space of 30 by 36 inches in front of a panel, and a sink must not stand in it. In a garage, think about frost: both supply lines need a drain valve inside.'),
 H('Laundry sink for a clothes washer: what to check first'),
 O('Bowl of at least 15 gallons if the washer drains into it.', 'Hose end above the rim, tied down.', 'Strainer that you can lift out.', 'Drain of 2 inches in new work.', 'No mixer spray hose that hangs in the water.'),
 H('Repair small leaks'),
 T(['Drip at', 'Fix'], ['Faucet spout', 'New washer or cartridge'], ['Faucet base', 'New gasket below, nuts snug'], ['Strainer', 'Take out, clean, new putty or washer'], ['Trap nut', 'New slip washer, hand-tight'], ['Crack in a plastic tub', 'Replace it. Glue does not hold in flexible plastic']),
 H('Old concrete or slate tubs'),
 P('Homes from before about 1960 often have a double tub of concrete, slate or soapstone. It can weigh several hundred pounds. Small cracks take hydraulic cement on the inside. To take one out, it is broken up in place, with eye protection, gloves and a dust mask for silica dust. Old pipes at such tubs can be lead or galvanized steel. Plan to replace them back to a sound pipe.')],
 ('Can I connect a utility sink to the washing machine box?', 'You can take hot and cold water from there with tees and extra shutoff valves. The drain needs its own trap and must meet the local rule for shared drains.'))

HUB_LINKS = {'hub-maintenance.dc.html': ('Yard, storm & runoff', L(('Pool filter & calcium hardness', 'home-pool-water')))}
HUB_CLUSTERS = {'hub-maintenance.dc.html': dict(h='Kitchen & laundry appliances', note='', links=L(
 ('Dishwasher not draining', 'home-dishwasher-not-draining'), ('Dishwasher won’t start or fill', 'home-dishwasher-not-starting'), ('Dishwasher not cleaning', 'home-dishwasher-not-cleaning'), ('Dishwasher leaking', 'home-dishwasher-leaking'),
 ('Washing machine not draining', 'home-washer-not-draining'), ('Washer drain hose & standpipe', 'home-washer-drain-hose'), ('Washing machine leaking', 'home-washer-leaking'), ('Washer smells like rotten eggs', 'home-washer-smells'), ('Washer not filling', 'home-washer-not-filling'),
 ('Garbage disposal not working', 'home-disposal-not-working'), ('Garbage disposal leaking', 'home-disposal-leaking'), ('Install a garbage disposal', 'home-disposal-install'), ('Unclog a garbage disposal', 'home-disposal-clogged'),
 ('Fridge water dispenser', 'home-fridge-dispenser'), ('Ice maker not working', 'home-ice-maker'), ('Refrigerator leaking', 'home-fridge-leaking'),
 ('Laundry & utility sinks', 'home-laundry-sink'), ('Install a shower', 'home-shower-installation'), ('Pipe straps & thread sealant', 'home-pipe-straps')))}
GUIDE_LINKS = {
 'home-washer-hoses.dc.html': L(('Washer not filling with water', 'home-washer-not-filling'), ('Washing machine leaking', 'home-washer-leaking')),
 'home-fridge-water-line.dc.html': L(('Refrigerator water dispenser', 'home-fridge-dispenser'), ('Ice maker not working', 'home-ice-maker'), ('Refrigerator leaking water', 'home-fridge-leaking')),
 'home-unclog-sink.dc.html': L(('Unclog a garbage disposal', 'home-disposal-clogged')),
 'home-floor-drain.dc.html': L(('Washer drain hose and standpipe', 'home-washer-drain-hose')),
 'home-leaking-sink.dc.html': L(('Garbage disposal leaking', 'home-disposal-leaking')),
 'home-leaking-shower.dc.html': L(('Install a shower', 'home-shower-installation')),
 'home-basement-toilet-pumps.dc.html': L(('Laundry sinks and sink pumps', 'home-laundry-sink')),
 'home-water-hammer.dc.html': L(('Pipe straps and spacing', 'home-pipe-straps')),
 'home-pvc-fittings.dc.html': L(('Pipe straps and thread sealant', 'home-pipe-straps')),
 'sep-disposal-softener.dc.html': L(('Install or replace a disposal', 'home-disposal-install')),
 'filt-refrigerator-filters.dc.html': L(('Refrigerator water dispenser not working', 'home-fridge-dispenser'), ('Refrigerator leaking water', 'home-fridge-leaking')),
 'filt-fridge-brands.dc.html': L(('Ice maker not working', 'home-ice-maker'), ('Refrigerator water dispenser not working', 'home-fridge-dispenser')),
 'prob-rotten-egg-odor.dc.html': L(('Washer smells like rotten eggs', 'home-washer-smells')),
 'home-sewer-smell.dc.html': L(('Washer smells like sewage', 'home-washer-smells')),
 'wq-signs-hard-water.dc.html': L(('Dishwasher not cleaning dishes', 'home-dishwasher-not-cleaning')),
 'prob-hard-water-deposits.dc.html': L(('Dishwasher film and spots', 'home-dishwasher-not-cleaning')),
 'filt-sand-filters.dc.html': L(('Clean a pool filter', 'home-pool-water')),
 'well-pump-restart.dc.html': L(('Emergency well pump service', 'well-emergency-service')),
 'well-pump-repair.dc.html': L(('Emergency well pump service', 'well-emergency-service')),
 'prob-well-pump-problems.dc.html': L(('Emergency well pump service', 'well-emergency-service')),
}
