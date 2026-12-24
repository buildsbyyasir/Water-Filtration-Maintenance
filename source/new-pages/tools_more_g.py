# Dec 24, 2026: deeper guides for the calculator and hub pages, part 7.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tools_more_a import S, F

MORE = {
 'SystemBuilder.dc.html': dict(guide=[
  S('The first day with a new system', items=['Open the water slowly, one stage after the other, with the next one still in bypass.', 'Flush the carbon until the water runs clear. The first gallons are gray.', 'Let the iron filter and the softener run one full cycle before you use the water.', 'Turn on the UV lamp and wait as long as the manual says. Then disinfect the pipes behind it.', 'Look for drops at each joint after an hour and again the next morning.', 'Write the start date, settings and pressures on a card beside the train.']),
  S('Who looks after it?', 'Count the dates of all stages: cartridge, salt, media, sleeve, lamp. A train of five can ask for fifteen small jobs a year. If nobody at home will do that, build a shorter train, or make a service contract with a fixed yearly price and a list of the parts that are included.')]),
 'tool-hardness-converter.dc.html': dict(guide=[
  S('Do it in your head', 'From ppm to grains: divide by 17, or take 6 percent of the number. 200 ppm is about 12 grains. From grains to ppm: times 17, so 10 grains are about 170. From German degrees to ppm: times 18. From French degrees to ppm: add a zero. These shortcuts are exact enough for a dishwasher, a washer and a first talk with a dealer. For the final setting of a softener, use the converter.'),
  S('Write it where you need it', 'Put a sticker with your hardness on the softener, inside the dishwasher door and on the box of the coffee machine. Add the unit and the date. The next time a manual asks, you have the answer in a second, and whoever repairs the machine will thank you.')]),
 'TroubleAssistant.dc.html': dict(guide=[
  S('Test one thing at a time', 'If you change the filter, open the bypass and clean the screen in one go, and the water is fine again, you still do not know what it was. Next month you begin at zero. Do one step, open the tap, look, write it down, and take the next step. It feels slow, and it saves the second visit.'),
  S('When the problem comes and goes', 'Note the hour, the weather, and who used water. A fault each morning points to water that stood in the pipe. A fault after rain points to the well. A fault while the neighbor waters the lawn points to the street. A fault only with the washer running points to flow. A week of notes often says more than an hour with tools.')]),
 'tool-compare.dc.html': dict(guide=[
  S('Read the data sheet in two minutes', items=['Is your exact model number on it?', 'Which standard and which substance? Each claim is listed by name.', 'What was in the water before, and what after?', 'For how many gallons does it hold?', 'At which flow, pressure and temperature was it tested?', 'Who signed the certificate, and is the model in that listing today?']),
  S('The cheapest good answer', 'If only chlorine taste bothers you, a certified carbon filter at one tap is enough, whatever the advertisement for the whole-house system says. If the test shows lead, spend the money on the right claim and not on more stages. Buy the filter that solves your one problem and is easy to look after. A filter you will not change is the most expensive one.')]),
 'ROAnalyzer.dc.html': dict(guide=[
  S('Cold water, warm water', 'A membrane is rated at 77°F. At 50°F it makes only about 60 percent as much water, because cold water is thicker. So a unit in a cold basement fills its tank slowly in winter, and nothing is broken. The TDS hardly changes. Compare January with January and July with July, or note the temperature next to each reading.'),
  S('Replace all, or only one part?', 'Prefilters go by date, because they protect the membrane from chlorine. The membrane goes by its number: change it when rejection falls well below the value of its first year, or under 80 percent. The last carbon filter goes once a year for taste. The tank stays for as long as it holds air.')]),
 'tool-drain-field.dc.html': dict(guide=[
  S('Change one number and watch', 'Run the calculator with your flow and then with one bedroom more. Then keep the flow and choose the next slower soil. You will see that the soil changes the area far more than the bedroom does. That is why the soil test comes before the house plan, and why saving 20 gallons a day helps an old field but does not shrink a new one: the code counts bedrooms.')]),
 'tool-filter-interval.dc.html': dict(guide=[
  S('Two filters in a row', 'Many kitchens have a sediment cartridge before the carbon. The first one fills with dirt, and the second one with chlorine and chemicals. So they have different clocks. Change the sediment cartridge when the flow drops, and the carbon when the gallons are used up. If both come from a set, change both at the earlier date, because the set price is usually lower than two single orders.')]),
 'TankDrawdown.dc.html': dict(guide=[
  S('Numbers to write on the tank', 'Take a marker and write on the side: tank volume, switch setting, air pressure with date, and gallons from stop to start. Measure the last one once: let the pump stop, pull its breaker, and draw water into buckets until the gauge reaches the cut-in pressure. Next year repeat it. If the gallons have halved, the tank is losing its air, long before the pump starts to click.')]),
 'tool-well-testing.dc.html': dict(guide=[
  S('Send it to the right lab', 'Use a lab that your state has certified for the test you order. The certificate is given for each substance and not for the whole lab. The list is on the website of the state health or environment department, and our state pages link to it. A lab that also sells filters has a reason to find something. Pay the lab, and keep the two apart.')]),
 'tool-septic-pumping.dc.html': dict(guide=[
  S('Set the next date today', 'While the truck is still in the driveway, ask for the next year and enter it in your phone, one month early. Add the phone number. Change the date if somebody moves in or out, or if you buy a garbage disposal. A date that moves with your life is better than a rule from a leaflet.')]),
 'tool-lifecycle.dc.html': dict(guide=[
  S('Put gallons on the same scale', 'A cartridge for $60 with 1,000 gallons costs 6 cents per gallon. One for $25 with 200 gallons costs 12.5 cents. The cheaper cartridge is twice as expensive. Do this sum before anything else, because in most homes the cartridges cost more over five years than the housing. Prices here are round numbers for the sum. Use yours.')]),
 'tool-septic-planner.dc.html': dict(guide=[
  S('Two dates that people miss', 'The effluent filter and the alarm battery. The filter sits in the outlet of the tank, clogs without a sound, and then the house drains slow down on a holiday. The alarm is quiet when it works and quiet when it is dead. Press the test button twice a year, and have the filter rinsed at each inspection.')]),
 'tool-hardness-map.dc.html': dict(guide=[
  S('Why the map is patchy', 'The points come from studies, and studies go where there is a question. One county has two hundred wells on the map, the next has three. An empty place does not mean soft water. It means that nobody published a measurement there. If your area is empty, look at the rock: limestone and chalk give hard water, granite and sand usually give soft water.')]),
 'tool-tco.dc.html': dict(guide=[
  S('Count the trips as well', 'A gallon weighs 8.34 pounds. A family with three gallons a day carries more than 9,000 pounds of water a year from the car to the kitchen. That does not show on any receipt. Nor do the shelf space, the returned bottles and the days on which the last bottle is empty. Write a number next to it, even a rough one, and the choice gets easier. Our arithmetic.')]),
 'tool-maint-planner.dc.html': dict(guide=[
  S('What to do if you are behind', 'Do not try to catch up on everything in one weekend. Begin with what protects people: UV lamp, backflow, gas and hot water safety. Then what protects the house: washer hoses, sump pump, main valve. Then the filters. Flushing the heater comes last. If it was never flushed in ten years, ask a plumber first.')]),
 'tool-water-usage.dc.html': dict(guide=[
  S('A goal you can reach', 'Take your number and try to lower it by a tenth in three months. Fix the toilet first, then the shower head, then the habit. Look at the meter each Sunday. At 300 gallons a day a tenth is 30, or almost 11,000 gallons a year. Our arithmetic.')]),
 'tool-storage.dc.html': dict(guide=[
  S('Let the controls do the work', 'A slow well should fill the tank in small portions: pump a few minutes, rest, pump again. A timer or a pump protector does that. A float switch in the tank stops the filling. A second one, near the bottom, stops the booster pump before it runs dry. Ask the installer to show you all three on the first day.')]),
 'tool-risk.dc.html': dict(guide=[
  S('Keep the answer with the house', 'Save the list with the date. Add the lab results when they come. If you move, leave a copy. The next family will not have to guess whether the pipe was changed or when the well was last tested, and you would have liked to find such a paper yourself.')]),
 'tool-well-cost.dc.html': dict(guide=[
  S('Keep money back for the unknown', 'Nobody sees the rock before the bit is in it. Set aside about a fifth on top of the estimate, and agree with the driller on a depth at which he stops and calls you. Then a dry layer is a phone call and not a shock.')]),
 'SoftenerCalc.dc.html': dict(guide=[
  S('One more check', 'Look up the service flow of the model on its data sheet, with the pressure drop next to it. If your peak flow is higher, hard water can slip through on a busy morning, although the grains are enough.')]),
 'tool-iron-filter.dc.html': dict(guide=[
  S('One more check', 'Fill a bucket at the well tank for one minute while no other tap is open. That is the flow you really have for the backwash. If it is less than the calculator asks for, choose a smaller tank or a lighter media.')]),
 'ReportAnalyzer.dc.html': dict(guide=[
  S('Keep the original', 'Take a photo of the whole page, with lab name, date and method. A list of numbers without the unit is of no use two years later.')]),
}

HUBS = {
 'hub-treatment.dc.html': dict(guide=[
  S('Test again: the step most people skip', 'A treatment system is a promise until you measure. Take a bottle before and a bottle after it, on the same day, about a month after the start. Compare the line that made you buy it. If it did not fall as promised, call the dealer while the warranty is fresh. After that, repeat the test each year, always from the same two taps. Write the results on a card at the device.'),
  S('Small homes, rentals, cabins', 'Not every home has a basement. In an apartment, a faucet or countertop filter goes with you when you move. In a cabin, choose devices that survive frost or can be drained. In a rental house, ask the owner in writing before you cut a pipe, and agree on who pays for salt and cartridges.')]),
 'hub-problems.dc.html': dict(guide=[
  S('What changed?', 'Most water problems have a date. Something was repaired, replaced, switched off, or it rained for a week. Before you look at pipes, look at the calendar: new water heater, new filter, work in the street, a dry month, guests, a power cut. If you find the change, you usually have the cause. If nothing changed and it came slowly, think of wear: scale, rust, a tired pump, a full septic tank.'),
  S('City or well: different first calls', 'With city water, call the utility first when color, smell or pressure changes in the whole house. The visit to the meter is usually free. With a well, you are the utility. Start with the breaker and the gauge, then call a well company.')]),
 'hub-costs.dc.html': dict(guide=[
  S('Where our numbers come from', 'Each price on our cost pages names its source and the day we looked at it. Most are published national ranges. They are not offers, and we do not know the prices in your town. If a page has no number, we did not find one that we could stand behind. For your own budget, take the range as a start and three local quotes as the answer.'),
  S('After the job: four papers to keep', items=['Invoice with model and serial numbers.', 'Permit and inspection card.', 'Warranty, with the date and the conditions.', 'Photos of pipes and wires before the wall was closed.'])]),
 'hub-septic.dc.html': dict(guide=[
  S('Who sets the rules?', 'The county or the state health department. They decide on tank size, distances, soil tests and who may work on a system. EPA gives general advice and does not issue permits for homes. So a rule from a website in another state may be wrong for you. Our state pages link to the office in charge.'),
  S('Three signs of a healthy system', 'Drains run fast. The grass over the field looks like the grass beside it. At the last visit, sludge and scum together took up less than a quarter of the liquid depth. If all three are true, leave it alone, save water, and keep to the next date.')]),
 'hub-water-quality.dc.html': dict(guide=[
  S('One rule for every scary headline', 'Ask three things: which substance, how much of it, and compared with what? A headline that says “found in tap water” gives only the first answer. Labs today can find a few parts per trillion. Look for the number, look for the limit, and see whether it is about your utility. Then decide.')]),
 'hub-maintenance.dc.html': dict(guide=[
  S('Before you sell or rent out', 'A folder with dates, receipts and test results answers half of the questions of a buyer or tenant. Add three photos: main water valve, breaker panel, and the lids of the septic tank. It takes an hour, and it shows that the house was cared for.')]),
 'hub-water-filtration.dc.html': dict(guide=[
  S('One sentence to remember', 'First the test, then the place, then the certificate, then the price. In this order you buy once.')]),
}

WELL = [
  S('Land, trees and new buildings', 'Think of the well before every project. A new driveway can send salty water toward it. A garage may bring fuel close to it. Roots can crack an old casing. A deck over the well makes the next pump change expensive, because the crane has to reach it from above. Leave a free circle around the casing and a way for a truck.'),
  S('When the water level falls', 'In a dry year the pump may take in air, and the taps spit. Use less at once, spread it over the day, and turn off the lawn. Ask a well company to measure the level. Sometimes lowering the pump is enough. Many states have a map with monitoring wells, where you can see how the groundwater in your area is doing.'),
]
GUIDE = [
  S('How stains tell you which metal it is', t=(['Color', 'Metal', 'Where you see it first'], ['Orange to red-brown', 'Iron', 'Toilet tank, tub, white laundry'], ['Dark brown to black', 'Manganese', 'Dishwasher, faucet screens, inside of pipes'], ['Orange slime', 'Iron bacteria', 'Toilet tank, well casing'], ['Blue-green', 'Copper, not iron', 'Below a dripping faucet']))]
