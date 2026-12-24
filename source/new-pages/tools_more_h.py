# Dec 24, 2026: one more question per calculator and hub page.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tools_more_a import F, S


def Q(*pairs): return dict(guide=[], faq=F(*pairs))


MORE = {
 'tool-drain-field.dc.html': Q(('Can I park on a drain field?', 'No. The weight presses the soil together and can crush the pipes. Air no longer reaches the trenches, and the field ages faster. Keep cars, trailers, pools and heaps of firewood off it, in winter as well.')),
 'tool-filter-interval.dc.html': Q(('Can I run a filter longer if the water still tastes good?', 'Taste only tells you about chlorine. A carbon filter can still taste fine when it no longer holds lead or other substances. Go by gallons and months on the data sheet, whichever comes first.')),
 'tool-septic-pumping.dc.html': Q(('What time of year is best for pumping?', 'Late spring to fall is easiest, because the ground is dry and the lids are not frozen. Do not wait for a season if the drains are slow.')),
 'tool-well-testing.dc.html': Q(('Which month is best for a yearly well test?', 'Late spring or after a wet period, since rain and melting snow carry germs and nitrate down. Then keep to the same month each year.')),
 'TankDrawdown.dc.html': Q(('Should the tank air be set with water in the tank?', 'No. Turn off the pump, drain the tank fully, and then measure. With water inside, the gauge shows the water pressure and not the air charge.')),
 'tool-well-pump.dc.html': Q(('Can I replace a submersible pump myself?', 'It means pulling heavy pipe and wire out of a deep hole, 240 volts, and keeping the well clean. Most states want or advise a licensed contractor.')),
 'tool-septic-planner.dc.html': Q(('Should I tell guests about the septic system?', 'Yes, a small note in the bathroom is enough: only toilet paper goes in here. It saves the pump and the filter from wipes.')),
 'tool-salt.dc.html': Q(('Does soft water need less detergent?', 'Yes. Start with half of the usual amount and see whether the laundry is clean. Too much soap in soft water is hard to rinse out.')),
 'tool-lifecycle.dc.html': Q(('Should I count my own work as a cost?', 'If you would otherwise pay someone, yes. Put in the price of one visit a year, and see whether the order changes.')),
 'SystemBuilder.dc.html': Q(('Can one tank do everything?', 'Combined units exist and save space. They share one valve and one bed, so check the claim for each substance and the flow.')),
 'tool-hardness-converter.dc.html': Q(('How do I convert grains to mmol/L?', 'Multiply grains by 0.171. Ten grains are 1.7 mmol/L. In the other direction, multiply mmol/L by 5.84.')),
 'tool-well-yield.dc.html': Q(('Does yield change over the years?', 'Yes. Dry years, new wells nearby and minerals on the screen can lower it. Test again when the pump starts to spit air.')),
 'tool-head-loss.dc.html': Q(('Does water temperature matter for friction?', 'A little. Warm water flows more easily. For pipes in a house you can leave it out, because the error is small.')),
 'tool-water-usage.dc.html': Q(('Is 100 gallons per person a lot?', 'It is above the 82 gallons a day that EPA names as the average at home. Lawn, leaks and old toilets are the usual reasons.')),
 'TroubleAssistant.dc.html': Q(('Is it safe to use the water while I look?', 'For washing usually yes. Do not drink it if color, smell or taste changed suddenly, until you know the reason.')),
 'tool-anode-rod.dc.html': Q(('Do heat pump water heaters have an anode rod?', 'Yes, if they have a steel tank with glass lining. The manual shows where it sits.')),
 'tool-booster-pump.dc.html': Q(('How long does a booster pump last?', 'It depends on starts, heat and clean water. An inlet screen and a small tank help it most.')),
 'tool-risk.dc.html': Q(('Is this tool useful for renters?', 'Yes. Ask the owner for test results, and test the kitchen tap for lead if the house is old.')),
 'tool-compare.dc.html': Q(('How many filters should I compare?', 'Two or three of the same kind. With more, the table gets long and the choice gets no better.')),
 'tool-hardness-map.dc.html': Q(('How old are the measurements?', 'That differs from point to point. Prefer values from the last ten years, and look at the date.')),
 'tool-septic-size.dc.html': Q(('Does the tank size include the pump chamber?', 'No. The pump chamber is counted separately, and the county sets its size.')),
 'tool-uv-sizing.dc.html': Q(('Can I look at the lamp to check it?', 'No. UV light burns the eyes. Trust the display and the date.')),
 'ROAnalyzer.dc.html': Q(('Is 50 ppm good for RO water?', 'It depends on the feed. From 500 ppm it is 90 percent rejection. From 100 it is only half.')),
 'tool-storage.dc.html': Q(('Where should the tank stand?', 'On firm, level ground, in the shade, near the house and above flood level.')),
 'tool-tco.dc.html': Q(('Does a filter save plastic?', 'Yes. Three gallons a day are about 23 bottles of 16.9 ounces that you do not buy.')),
 'tool-maint-planner.dc.html': Q(('Does the plan replace the manual?', 'No. If the manual of your device gives another date, follow the manual.')),
}
MORE['ReportAnalyzer.dc.html'] = Q(('Can I send the lab a sample from the refrigerator?', 'Take it from the kitchen tap. The filter in the refrigerator changes the result.'))
HUBS = {
 'hub-maintenance.dc.html': Q(('What is the most important water maintenance job?', 'Knowing your main valve and keeping it easy to turn. In a burst pipe, every minute with open water counts more than any filter you changed in time. Show it to everyone at home.')),
 'hub-water-quality.dc.html': Q(('Which is worse, hard water or water with nitrate?', 'Nitrate, if it is above the limit, because it can harm babies within a short time. Hard water costs you soap and heating elements, and EPA has no health limit for it.')),
 'hub-costs.dc.html': Q(('When is the cheapest time to call a plumber?', 'On a normal weekday, for a job you planned. Nights, weekends and holidays usually carry a surcharge. Ask for the hourly rate and the visit fee on the phone.')),
 'hub-problems.dc.html': Q(('Should I call a plumber or a water treatment company?', 'A plumber for leaks, drains, valves and heaters. A treatment company for stains, taste and hardness, with a lab report in your hand.')),
 'hub-water-filtration.dc.html': Q(('Where do I put a whole-house filter?', 'After the main valve and, with a well, after the pressure tank. Leave the outdoor faucets before it, so that the garden does not use up the cartridge.')),
 'hub-treatment.dc.html': Q(('Can I put a treatment system outdoors?', 'Only in a warm climate or in a heated shed. Frost breaks tanks and valves, and sun harms plastic.')),
 'hub-septic.dc.html': Q(('Do I need to add bacteria?', 'No. Normal waste brings enough of them.')),
}
WELL = []
WELL_FAQ = F(('Do I need a permit to repair my well?', 'For a new pump often not, for a new or deeper well nearly always. The rule differs by state, so ask the well program before the work starts.'))
GUIDE = []
GUIDE_FAQ = F(('Can I drink water with iron in it?', 'In the usual amounts it is a matter of taste and stains. People with hemochromatosis should ask their doctor. Manganese is the one to test when there is a baby in the house.'),
              ('Does boiling remove iron and manganese?', 'It turns some of it into rust that settles. For daily use that is no solution.'))

# Gaps on the pages that rank for these searches (checked Dec 24, 2026): fixture units, and age of the fixtures.
MORE['tool-septic-size.dc.html']['guide'] += [
  S('Fixture units: the second count that can make your tank bigger', 'Bedrooms are only half of the rule in some counties. They also add up “fixture units”, a number for each sink, toilet, tub and washer. The larger result wins. Maricopa County, Arizona, publishes this chart:',
    t=(['Bedrooms', 'Fixture units', 'Smallest tank', 'Design flow a day'], ['3', '21 or less', '1,000 gallons', '450 gallons'], ['3', 'More than 21', '1,250 gallons', '600 gallons'], ['4', '28 or less', '1,250 gallons', '600 gallons'], ['4', 'More than 28', '1,500 gallons', '750 gallons'], ['5', '35 or less', '1,500 gallons', '750 gallons'], ['5', 'More than 35', '2,000 gallons', '900 gallons']),
    note=('Count the fixtures before you apply.', 'A third bathroom or a second kitchen can lift you into the next line, even when the number of bedrooms stays the same. Ask your county for its own list of fixture units.', 'warn')),
  S('The same house in three places', 'A house with four bedrooms does not get the same tank everywhere. These are published minimums, checked on Dec 24, 2026.',
    t=(['Place', '3 bedrooms', '4 bedrooms', 'What else counts'], ['Ventura County, California', '1,000 gallons', '1,200 gallons', 'Fixture units, if they ask for more'], ['Maricopa County, Arizona', '1,000 or 1,250 gallons', '1,250 or 1,500 gallons', 'Fixture units'], ['Nebraska', '1,000 gallons', '1,250 gallons', '250 gallons more for a whirlpool bath'])),
]
MORE['tool-septic-size.dc.html']['sources'] = ['Maricopa County — Residential Sizing Charts for Trench, Chamber or Pit Disposal', 'Ventura County Environmental Health — Septic Tank Criteria, Single Family Dwellings', 'University of Nebraska–Lincoln — Septic Tank Design']
MORE['tool-water-usage.dc.html']['guide'] += [
  S('How old are your fixtures? It changes the answer', 'The same habits use very different amounts of water in an old and in a new bathroom. Penn State Extension lists the usual flows by age, with 5 flushes and 5 minutes of shower per person. The gallons per day are our arithmetic from its figures.',
    t=(['Fixture and age', 'Flow', 'Gallons per person a day'], ['Toilet before 1950', '7 gallons a flush', '35'], ['Toilet 1950 to 1980', '5 gallons a flush', '25'], ['Toilet 1980 to 1994', '3.5 to 4.5 gallons a flush', '18 to 23'], ['Toilet after 1994', '1.6 gallons a flush', '8'], ['Shower head before 1980', '4.3 GPM', '22'], ['Shower head 1980 to 1994', '3 GPM', '15'], ['Shower head after 1994', '2.5 GPM', '13'], ['Low-flow shower head', '2 GPM', '10']),
    note=('One old toilet costs more than any habit.', 'Four people with a toilet from the 1970s flush about 100 gallons a day. With a 1.6-gallon toilet it is 32.', 'info')),
  S('Why every website gives a different average', 'EPA names 82 gallons per person a day at home. Penn State Extension uses 62 as the average of its state. The Saving Water Partnership near Seattle reports 40 to 60 for single-family homes. All three can be right. Hot, dry places water their lawns, old houses have old toilets, and some figures include leaks and gardens. Compare yourself with your own region, and use a winter bill, because it shows the indoor part.'),
]
MORE['tool-water-usage.dc.html']['sources'] = ['Penn State Extension — Water Conservation: How Much Water and Money Can You Save?', 'Saving Water Partnership — Understanding Household Water Use']
