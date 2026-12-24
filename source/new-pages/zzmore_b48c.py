# Dec 24, 2026: pages that Google crawled but did not index, made deeper (part 3).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gap25_a import D, H, P, U, O, T, N, Q
MORE = {}


def more(page, blocks, faq=(), src=(), drop=(), fix=()):
    m = MORE.setdefault(page + '.dc.html', {'blocks': [], 'faq_add': [], 'sources_add': [], 'faq_drop': [], 'fix': []})
    for k, v in (('blocks', blocks), ('faq_add', faq), ('sources_add', src), ('faq_drop', drop), ('fix', fix)):
        m[k] += list(v)


more('filt-tankless-heater', [
  H('The full list: what else makers limit'),
  P('Hardness gets the attention, but manuals list more. ⟦Low pH and chloride eat the heat exchanger from the inside, and no descaling brings the metal back.⟧ These are the limits in the Rinnai V75i manual, as one well documented model:'),
  T(['In your water report', 'Limit for that model', 'What goes wrong above it'], ['Hardness', '200 mg/L', 'Scale, overheating'], ['pH', '6.5 to 8.5', 'Low: pinholes. High: scale'], ['Total dissolved solids', '500 mg/L', 'Corrosion, scale'], ['Chloride', '250 mg/L', 'Pitting of steel'], ['Iron', '0.3 mg/L', 'Sludge, clogged screen'], ['Manganese', '0.05 mg/L', 'Black film'], ['Aluminum', '0.2 mg/L', 'Deposits'], ['Copper', '1.0 mg/L', 'Sign of corrosion upstream'], ['Zinc', '5 mg/L', 'Deposits']),
  P('Other makers differ. A Bosch manual names 100 mg/L of hardness for one electric model, half of the Rinnai figure. A Noritz combi boiler names 180 mg/L and 150 mg/L of chloride. Print the page from your own manual and lay the lab report next to it.'),
  H('How much scale could form in a year?'),
  P('Take 15 grains of hardness and 50 gallons of hot water a day. That is 750 grains a day, or 39 pounds of minerals that pass through the heater in a year. Only a part of it sticks, but even one percent is six ounces of stone in passages as thin as a drinking straw. Our arithmetic.'),
  T(['Hardness', 'Minerals through the heater in a year', 'Descaling, a common plan'], ['4 grains', '10 pounds', 'Every 1 to 2 years'], ['7 grains', '18 pounds', 'Each year'], ['12 grains', '31 pounds', 'Every 6 months, or soften'], ['20 grains', '52 pounds', 'Soften first']),
  H('Which filter for which heater?'),
  T(['Your home', 'In front of the heater', 'Size'], ['City water, 3 grains', 'Inlet screen of the heater is enough', '—'], ['City water, old iron mains', '20 micron sediment', '10 × 4.5 inch or larger'], ['Well with silt', 'Spin-down, then 5 to 20 micron', '1 inch'], ['Well with iron', 'Iron filter, then softener', 'By lab result'], ['12 grains and more', 'Softener for the hot side or the house', 'By people and hardness']),
  N('Do not starve the heater.', 'A clean filter should take only 1 to 3 psi at the heater’s full flow. If the hot side is weak and the cold side is strong, look at the cartridge first.', 'warn'),
  H('Softened water: is there too much of a good thing?'),
  P('A few makers warn against water that is both very soft and acidic, because it dissolves metal. A normal ion exchange softener does not change the pH. If your well water has a pH of 6, though, the softener will not fix that. Raise the pH first with a calcite tank, soften after it, and the heater gets water it can live with.'),
  H('A care calendar'),
  O('Each month: look at the filter bowl and the gauge.', 'Every 3 to 6 months: change the cartridge.', 'Every 6 months: clean the small inlet screen in the heater. Water and power off.', 'Each year: descale, or let a plumber do it, and write the date on the case.', 'Each year: test the hardness after the softener. It should read 0 to 1 grain.', 'Each fall: look at the vent, the drain and the frost protection.'),
  H('Costs of protecting and of not protecting'),
  P('Set three numbers next to each other: the price of the cartridges for a year, the price of one descaling visit, and the price of a heat exchanger with labor. Ask the plumber for the last two before you buy the heater. In most hard water homes the third is so much larger that the first two look small. If the answer is “we do not repair that brand”, you have learned something too.'),
  H('Error code after a new filter? Check these'),
  U('Water is only half open at the filter or service valves.', 'Air is still in the line. Run the cold tap first, then the hot.', 'The new cartridge is much finer than the old one.', 'The O-ring rolled and lets dirt pass.', 'Hot and cold lines are swapped at a mixing faucet that was changed on the same day.'),
 ], Q(('How often should I change the filter on a tankless water heater?', 'A sediment cartridge every 3 to 6 months, sooner if pressure drops. The heater’s own inlet screen needs cleaning about twice a year.'),
      ('What water hardness is too high for a tankless water heater?', 'It depends on the manual. Limits run from about 4 to 12 grains. Above that you risk scale and the warranty.'),
      ('Can I put a whole house filter before a tankless water heater?', 'Yes, and it helps against grit in taps and valves too. It has to be large enough for the peak flow of the home.')),
 ['Rinnai V-series installation manual — water quality limits', 'Bosch electric tankless manual — water quality limits'])

more('sep-small-tanks', [
  H('How often must a small tank be pumped?'),
  P('Ohio State University Extension publishes a table by tank size and people, for year-round homes without a garbage disposal. ⟦With four people, a 500-gallon tank needs pumping about every year, a 1,000-gallon tank every two and a half.⟧'),
  T(['Tank', 'One person', 'Two', 'Three', 'Four', 'Six'], ['About 500 gallons', '5.8 years', '2.6 years', '1.5 years', '1.0 year', '0.4 year'], ['About 750 gallons', '9.1 years', '4.2 years', '2.6 years', '1.8 years', '1.0 year'], ['About 1,000 gallons', '12.4 years', '5.9 years', '3.7 years', '2.6 years', '1.5 years'], ['About 1,500 gallons', '18.9 years', '9.1 years', '5.9 years', '4.2 years', '2.6 years']),
  P('These are estimates to plan with. A measurement of sludge and scum by a pumper is always better, and many counties set their own shortest interval.'),
  H('What the small tank costs you over time'),
  P('Say pumping costs $450 where you live and four people live in the house. A 500-gallon tank needs ten visits in ten years, $4,500. A 1,000-gallon tank needs about four, $1,800. The larger tank would have to cost $2,700 more before the small one wins. Put your own price into the same sum. Our arithmetic.'),
  H('Weight and size: will it fit?'),
  T(['Tank', 'Liquid volume', 'Weight of the water when full'], ['300 gallons', '40 cubic feet', '2,500 pounds'], ['500 gallons', '67 cubic feet', '4,200 pounds'], ['750 gallons', '100 cubic feet', '6,300 pounds'], ['1,000 gallons', '134 cubic feet', '8,300 pounds']),
  P('Our arithmetic. Concrete adds several tons, so a crane truck has to come close. Plastic tanks can be carried by a small machine, but an empty one floats. In wet ground it needs straps and anchors, and after pumping it should be filled with water again.'),
  H('Plastic, fiberglass or concrete for a small tank?'),
  T(['Material', 'Good', 'Watch out'], ['Polyethylene', 'Light, no rust, easy to place', 'Backfill has to follow the maker’s steps, can float or bend'], ['Fiberglass', 'Light and stiff', 'Rocks in the backfill can crack it'], ['Concrete', 'Heavy, stays down, takes soil loads', 'Needs a crane, acid gas eats weak concrete']),
  N('A water tank is not a septic tank.', 'Tanks for drinking water or farm sprays have no baffles and are not built for burial. Inspectors reject them.', 'warn'),
  H('Work out the flow for your case'),
  P('Codes count bedrooms because owners change. For your own planning, count people. Homes use about 50 to 70 gallons a day for each person, less with new toilets and washers.'),
  T(['Who lives there', 'Gallons a day', 'Days of rest in 500 gallons', 'In 1,000 gallons'], ['One person', '60', '8', '17'], ['Two people', '120', '4', '8'], ['Four people', '240', '2', '4'], ['Weekend with ten guests', '600', 'Less than 1', '1 to 2']),
  P('Codes want at least one to two days of rest with sludge already in the tank. The last line shows why cabins with small tanks fail after a party and not in a quiet month.'),
  H('Cabin used only in summer'),
  U('Pump it before a long break only if it is due. An empty tank can float.', 'Bacteria come back by themselves after a pause. No starter powder is needed.', 'Leave snow and mulch on the lid and the pipe against frost.', 'Spread guests and laundry over several days.', 'Keep wipes, grease and paint out. A small tank forgives nothing.'),
  H('Small tank, old house: should you replace it?'),
  O('Find the size. The pumping receipt or the county file shows it.', 'Ask the pumper about baffles, cracks and water level.', 'Ask the county whether an addition or sale would trigger a larger one.', 'If the field is still healthy, compare a second tank in series with a new large one.', 'If wet spots show in the yard, solve the field first.'),
 ], Q(('How big is a 500-gallon septic tank?', 'It holds 67 cubic feet of liquid, about the volume of a large refrigerator box six feet long. The outside is larger because of walls and air space.'),
      ('How long does a 500-gallon septic tank take to fill?', 'It fills with water within days or weeks and then stays full, which is normal. Sludge takes about one year with four people and almost six with one.'),
      ('Is a 750-gallon tank enough for two people?', 'For the flow, yes, with pumping about every four years. The county decides by bedrooms, so ask before you buy.')),
 ['Ohio State University Extension AEX-740 — Septic system maintenance, pumping table (Mancl)'])

more('prob-low-water-pressure', [
  H('What is low, normal and too high?'),
  T(['At an outdoor faucet, nothing running', 'What it means', 'What to do'], ['Under 30 psi', 'Too low for upstairs showers', 'Call the utility or well company'], ['30 to 45 psi', 'Weak with two taps open', 'Look for losses, think of a booster'], ['45 to 65 psi', 'Comfortable', 'If a tap is weak, it is the tap'], ['65 to 80 psi', 'Strong', 'Fine for most homes'], ['Over 80 psi', 'Too high', 'Regulator. Leaks and hammer follow otherwise']),
  P('⟦A gauge for about the price of a pizza ends most of the guessing.⟧ Read it twice: with everything closed, and with a tub running. If the first number is good and the second one collapses, something is narrow and not weak.'),
  H('How much a thin pipe takes away'),
  P('Loss in 100 feet of copper pipe, by the usual engineering formula. Look at the half-inch column at 8 gallons a minute, and you see why two showers on one thin line do not work.'),
  T(['Flow', '1/2 inch', '3/4 inch', '1 inch'], ['4 gpm', '12 psi', '2 psi', 'Under 1 psi'], ['6 gpm', '26 psi', '4 psi', '1 psi'], ['8 gpm', '44 psi', '7 psi', '2 psi'], ['10 gpm', '66 psi', '11 psi', '3 psi'], ['15 gpm', 'Not usable', '24 psi', '6 psi']),
  P('Our arithmetic with the Hazen-Williams formula for new pipe. Old steel is far worse, since rust makes it both narrow and rough.'),
  H('City water: the regulator test'),
  O('Find the bell-shaped valve near the main shut-off.', 'Read the pressure at an outdoor faucet that is after it.', 'Ask the utility for the pressure in the street. They usually know it.', 'Street 80 and house 35? The regulator is set low or worn.', 'House pressure that creeps up at night points to a worn one as well.', 'Many last 7 to 12 years. Ask the plumber to write the date on the new one.'),
  H('Well water: three readings'),
  T(['Reading', 'Healthy', 'If not'], ['Pump starts and stops', '30 and 50, or 40 and 60 psi', 'Switch needs a professional'], ['Time from start to stop, no tap open', 'At least one to two minutes', 'Short: tank has lost its air'], ['Pressure with one tub running', 'Moves between the two numbers', 'Falls below start: pump or well is weak']),
  N('Lower and lower over a dry summer?', 'The water level in the well may have dropped. Use less at a time and call a well company before the pump runs dry.', 'warn'),
  H('Will a booster pump help?'),
  P('A booster adds pressure if enough water arrives. If a 5-gallon bucket at the main takes more than a minute, there is not enough to boost. Then the cure is a larger service line, a storage tank with a pump, or work on the well. Some utilities forbid pumps that suck directly on the street line, so ask first.'),
 ], Q(('Why is my water pressure low in the whole house?', 'On city water look at the main valve, the regulator and the filter first. On a well look at the gauge, the pressure tank and the switch. Ask a neighbor before you call anyone.'),
      ('What PSI is too low for a house?', 'Under about 30 psi at the outdoor faucet with nothing running. Many codes ask for at least 15 to 20 psi at the fixture itself.')))

more('filt-hard-water-treatment', [
  H('Size and salt: what a softener needs in your home'),
  P('People × 75 gallons × grains gives the hardness to take out each day. ⟦Four people at 15 grains need 4,500 grains a day, about ten 40-pound bags of salt a year.⟧ Our arithmetic with 4,000 grains for each pound of salt.'),
  T(['Home', 'Grains a day', 'A week', 'Softener size', 'Salt in a year'], ['Two people, 10 grains', '1,500', '10,500', '24,000 grains', '140 pounds'], ['Four people, 10 grains', '3,000', '21,000', '32,000 grains', '270 pounds'], ['Four people, 15 grains', '4,500', '31,500', '48,000 grains', '410 pounds'], ['Six people, 20 grains', '9,000', '63,000', '80,000 grains or twin', '820 pounds']),
  P('The size on the box is reached only with a wasteful amount of salt. That is why the softener size in the table is larger than the weekly need. Add 4 grains to your hardness for each 1 mg/L of iron.'),
  H('Which way for which home? Seven common cases'),
  T(['Your case', 'Start with'], ['Renter, spots on glasses', 'Rinse aid, citric acid, squeegee'], ['Renter with dry skin', 'Small shower softener, if the landlord agrees'], ['Own house, 5 grains', 'Yearly heater flush. Wait and see'], ['Own house, 12 grains, tankless heater', 'Softener'], ['Own house, city that bans salt softeners', 'Salt-free unit with a DVGW or IAPMO test, RO in the kitchen'], ['Well with iron and 20 grains', 'Lab test, iron filter, softener'], ['Only the coffee tastes flat', 'Small RO or a softening pitcher']),
  N('Test before and after.', 'Strips for hardness cost little and end every argument with a salesperson. The number after a softener is 0 to 1 grain. After a salt-free unit it does not change.', 'ok'),
  H('Three ways people waste money on hard water'),
  O('They buy a carbon filter “for scale”. It takes out chlorine, and the scale stays.', 'They set the softener higher “to be safe”. Each extra 5 grains costs bags of salt and water.', 'They soften the garden. Plants dislike the sodium, and it doubles the salt bill in July.'),
  H('Where does hardness come from?'),
  P('Rain is soft. As it sinks through limestone, chalk or dolomite, it dissolves calcium and magnesium. So wells in limestone country are often hard, while water from granite mountains and big reservoirs is usually softer. City water changes with the source, and a utility can switch from river to well in summer. If your spots come and go with the season, that may be why.'),
 ], Q(('How do I treat hard water in the whole house?', 'With an ion exchange softener on the main line, sized by people and grains. It is the only common system that takes the minerals out at every tap.'),
      ('Does boiling water remove hardness?', 'Only the temporary part, which settles as scale in the pot. The rest stays, so it is no treatment for a home.')))

more('well-shock-chlorination', [
  H('How much water stands in your well?'),
  P('Every chlorine table starts with this number. Take the well depth, subtract the depth to the water, and multiply the feet of water by the figure for your casing.'),
  T(['Casing inside', 'Gallons in each foot', 'With 100 feet of water'], ['4 inches', '0.65', '65 gallons'], ['5 inches', '1.02', '102 gallons'], ['6 inches', '1.47', '147 gallons'], ['8 inches', '2.61', '261 gallons'], ['24 inches, bored', '23.5', '2,350 gallons'], ['36 inches, dug', '52.9', '5,290 gallons']),
  H('What one state publishes'),
  P('Maine’s drinking water program prints this list for a 6-inch drilled well and plain 6 percent bleach. It is a good picture of the scale: ⟦quarts and not gallons.⟧ Your own health department’s sheet comes first, since it knows local rock, pH and arsenic.'),
  T(['Depth of the well', 'Plain 6 percent bleach', 'If the label says 8.5 percent'], ['50 feet', '1 quart', '2/3 quart'], ['100 feet', '1-1/2 quarts', '1 quart'], ['150 feet', '2 quarts', '1-1/3 quarts'], ['200 feet', '2-1/2 quarts', '1-2/3 quarts'], ['300 feet', '3-1/2 quarts', '2-1/3 quarts']),
  N('More is not better.', 'Maine says that extra bleach only adds flushing time. Strong doses also raise the pH, which makes chlorine weaker, and they attack pump parts.', 'warn'),
  H('Why the guides name different numbers'),
  T(['Source', 'Strength', 'Time in the pipes'], ['Nebraska, Texas A&M', '200 parts per million', 'Overnight'], ['Iowa State', '50 to 200 ppm', 'As the sheet says'], ['Tompkins County, New York', '100 or 250 ppm', '10 hours or 4 hours'], ['Maine', 'By the table above', '12 hours at least, 24 better'], ['Alberta', 'By a table', '8 to 48 hours']),
  P('Strength and time balance each other, so half the chlorine needs more hours. What none of them allows is a short soak with a weak dose, or guessing without the volume.'),
  H('High pH, scale and slime: why it sometimes fails'),
  P('At pH 8.5 only about a tenth of the chlorine is in its strong form. Scale and iron slime cover germs like a roof. If a deep well with high pH fails twice, more bleach is not the answer. A contractor can brush the casing, lower the pH of the solution with a product made for wells, and pump out the loosened dirt before the chlorine goes in.'),
 ], Q(('How much bleach do I need to shock a well?', 'It depends on the diameter and the feet of water. Maine lists 1-1/2 quarts of 6 percent bleach for a 100-foot, 6-inch well. Use the sheet of your own health department.'),
      ('Can I shower during shock chlorination?', 'No. Strong chlorine hurts skin, eyes and lungs. Wait until the water is flushed and a test strip shows no strong chlorine.')),
 ['Maine CDC Drinking Water Program — Shock chlorination of wells (dosage table), checked Dec 24, 2026', 'University of Georgia Extension — well volume per foot of casing'],
 fix=[('follow official instructions; we do not publish dosing.', 'follow your health department’s sheet. The amounts further down are quoted from official sources.')])

more('wq-types-of-water', [
  H('Fresh, brackish and salt water'),
  P('Geologists sort water by dissolved salt. The U.S. Geological Survey draws the line for fresh water at 1,000 parts per million. ⟦Many people taste the salt well before that.⟧'),
  T(['Type', 'Dissolved solids', 'Where'], ['Fresh', 'Under 1,000 ppm', 'Rivers, most wells, city water'], ['Slightly saline', '1,000 to 3,000 ppm', 'Some western and coastal wells'], ['Moderately saline', '3,000 to 10,000 ppm', 'Deep aquifers, river mouths'], ['Highly saline', '10,000 to 35,000 ppm', 'Bays, deep brines'], ['Sea water', 'About 35,000 ppm', 'Ocean']),
  H('How the number changes the taste'),
  P('The World Health Organization collected taste ratings for total dissolved solids. It is a scale for flavor and not for safety: a clear glass at 200 can hold arsenic, and one at 700 can be harmless.'),
  T(['TDS', 'Taste rating'], ['Under 300 mg/L', 'Excellent'], ['300 to 600 mg/L', 'Good'], ['600 to 900 mg/L', 'Fair'], ['900 to 1,200 mg/L', 'Poor'], ['Over 1,200 mg/L', 'Unacceptable to most people']),
  H('What the law asks of each bottle'),
  T(['Word on the label', 'What must be true', 'May minerals be added?'], ['Spring', 'Comes to the surface by itself, or through a hole into the same spring', 'No'], ['Artesian', 'Well into a confined layer, where water rises above the layer', 'No'], ['Mineral', 'At least 250 ppm from a protected underground source', 'No'], ['Purified', 'Distilled, deionized, reverse osmosis or similar', 'Some brands do, for taste. Read the back'], ['Sparkling', 'Same carbon dioxide as at the source', 'No'], ['Alkaline, raw, structured', 'No federal definition', 'Anything goes, so ask']),
  P('Mineral water under 500 ppm has to say “low mineral content”, and over 1,500 “high mineral content”. Club soda, seltzer and tonic are soft drinks by law and do not fall under the bottled water rules.'),
  N('Raw water.', 'Untreated spring water from a jug or roadside pipe can carry Giardia, E. coli and other germs. “Natural” is no test result.', 'warn'),
  H('Water in and around your house'),
  T(['Name', 'What it is', 'Use it for'], ['Potable water', 'Safe to drink by the rules', 'Everything'], ['Graywater', 'From showers, sinks, washers, without toilets', 'Some gardens, where the state allows it'], ['Blackwater', 'From toilets, often kitchen sinks too', 'Sewer or septic only'], ['Reclaimed water', 'Cleaned wastewater, purple pipes', 'Lawns, golf courses, never the tap'], ['Condensate', 'Drip from air conditioners', 'Plants, not drinking'], ['Stormwater', 'Runoff from roofs and streets', 'Soak into the ground']),
  H('Alkaline, hydrogen, oxygen water: what is known?'),
  P('Your stomach is strongly acidic and turns alkaline water sour within minutes. The body holds the pH of the blood in a narrow range, whatever you drink. Small studies exist for special cases, but no health agency tells healthy people to buy it. Oxygen water has a simple problem: lungs take in oxygen, and stomachs hardly do. Hydrogen water is under study and not proven. If you like the taste, drink it. Do not pay for a cure.'),
  H('Which water for a home test or an appliance?'),
  T(['Task', 'Best water', 'Why'], ['Steam iron, humidifier', 'Distilled or RO', 'No white dust, no scale'], ['CPAP', 'Distilled, as most manuals say', 'No minerals in the chamber'], ['Car battery', 'Distilled or deionized', 'Minerals harm the plates'], ['Coffee', 'Some minerals, about 3 to 5 grains', 'Flavor needs calcium and magnesium'], ['Aquarium', 'Depends on the fish', 'Chlorine and chloramine must go'], ['House plants', 'Rain, RO or tap, not softened', 'Sodium builds up in the pot']),
  H('Price: what the name costs'),
  P('A utility that charges $15 for 1,000 gallons sells a gallon for a cent and a half. Water at $1.50 a gallon from the store costs 100 times that. A family that drinks two gallons a day pays about $11 a year from the tap and $1,095 from the store. Our arithmetic with round prices. For many homes, a certified filter for the one thing the test found is the middle way.'),
  H('How to choose in three steps'),
  O('Read your water report, or test the well.', 'Name what bothers you: a contaminant, the taste, or scale.', 'Pick the type or the filter that changes exactly that, and look for the certified claim.'),
 ], Q(('How many types of water are there?', 'There is no fixed number. By source there are about seven, by treatment about six, and by minerals another five. Shops sell mostly spring, purified, mineral, sparkling and alkaline water.'),
      ('What is the difference between spring water and mineral water?', 'Mineral water must have at least 250 parts per million of dissolved minerals from a protected underground source. Spring water has no minimum.'),
      ('Is alkaline water better than regular water?', 'For healthy people there is no solid proof. The stomach neutralizes it. Choose it for taste if you like it.')),
 ['U.S. Geological Survey — Saline water and salinity classes', 'World Health Organization — Total dissolved solids in drinking-water (taste ratings)', '21 CFR 165.110 — Bottled water definitions', 'Texas Commission on Environmental Quality — Bottled water labels'])

more('sep-types-of-systems', [
  H('All types with price, strong point and weak point'),
  P('Strong and weak points follow EPA’s descriptions. Prices are national ranges from Angi, checked on December 24, 2026. ⟦The soil test usually leaves you two or three choices, not nine.⟧'),
  T(['Type', 'Installed, about', 'Strong point', 'Weak point'], ['Conventional', '$3,000 – $8,000', 'Simple, long record', 'Large area, good soil'], ['Chamber', '$5,000 – $12,000', 'No gravel to haul, copes with changing flow', 'Still needs fair soil'], ['Drip', '$8,000 – $18,000', 'No mound, shallow', 'Large dose tank, power, upkeep'], ['Aerobic unit', '$10,000 – $20,000', 'Small lots, cleaner water', 'Care for its whole life'], ['Mound', '$10,000 – $20,000', 'Shallow soil, high groundwater', 'Space, looks, pump'], ['Sand filter', '$7,000 – $18,000', 'Strong nutrient treatment', 'Price'], ['Evapotranspiration', '$10,000 – $15,000', 'Nothing reaches groundwater', 'Only dry, warm climates'], ['Wetland', '$5,000 – $12,000', 'Natural treatment', 'Plants must stay wet']),
  H('How one state matches soil and system'),
  P('Texas prints a table that other owners can learn from. It sorts soil from class Ia, coarse gravel, to class IV, heavy clay, and says which system may be used after an ordinary septic tank.'),
  T(['System after a septic tank', 'Coarse class Ia', 'Class Ib to III', 'Clay, class IV', 'Fractured rock'], ['Absorption field', 'No', 'Yes', 'No', 'No'], ['Leaching chamber', 'No', 'Yes', 'No', 'No'], ['Low-pressure dosing', 'No', 'Yes', 'Yes', 'No'], ['Drip', 'No', 'Yes', 'Yes', 'No'], ['Mound', 'Yes', 'Yes', 'Yes', 'Yes'], ['Lined evapotranspiration', 'Yes', 'Yes', 'Yes', 'Yes']),
  P('Most of them need at least 2 feet of soil above groundwater. Two lessons travel to every state: gravel is as bad as clay, because water races through it untreated, and the mound is the type that fits almost anywhere. Your own state’s table is the one that counts.'),
  H('What the power bill adds'),
  P('An aerobic unit with a 100-watt air pump that never stops uses 876 kilowatt-hours a year. At 17 cents that is about $149. A mound pump that runs 15 minutes a day at 750 watts uses 68 kilowatt-hours, about $12. Our arithmetic. Over 20 years the first number is close to $3,000, before any repair or service contract.'),
  N('Never switch the air pump off to save power.', 'Without air the bacteria die within days, the unit smells, and untreated water goes to the spray heads or field.', 'warn'),
 ], Q(('What are the three main types of septic systems?', 'Most homes have a conventional system, a chamber system or a mound. Aerobic units are the fourth common type, mostly on small lots or poor soil.'),
      ('Which septic system is best for clay soil?', 'Often a mound, drip or low-pressure dosing system, sometimes after an aerobic unit. The soil test and the state’s table decide.')),
 ['Texas Commission on Environmental Quality — Table of on-site sewage systems by soil class, checked Dec 24, 2026'])

# more for the pages of part 1
more('filt-purification-tablets', [
  H('Tablets, drops, filter, UV pen or boiling?'),
  T(['Way', 'Time for a liter', 'Weak against', 'Weight in the bag'], ['Chlorine dioxide tablets', '30 minutes to 4 hours', 'Crypto in cold water', 'Almost none'], ['Chlorine tablets', '30 minutes', 'Crypto, dirty water', 'Almost none'], ['Squeeze filter', 'About a minute', 'Viruses', '3 ounces'], ['Filter labeled as purifier', 'A few minutes', 'Frost, clogging', '11 to 17 ounces'], ['UV pen', 'About 90 seconds', 'Cloudy water, empty battery', '4 to 5 ounces'], ['Boiling', 'One minute, three above 6,500 feet', 'Fuel, chemicals', 'Stove and gas']),
  P('For U.S. mountains many hikers carry a filter and keep ten tablets as the spare. For countries with weak sewage systems, viruses matter, so tablets or a purifier belong in the main plan.'),
  H('What a liter costs'),
  P('A gear test by Outdoor Life in 2026 put chlorine tablets at about 12 cents a liter and chlorine dioxide at about 50 cents, with a shelf life of five and four years. So a box for a family’s emergency shelf costs little, but it has an end date. Write it on the outside and use old packs on the next camping trip.'),
 ])
more('filt-fluoride', [
  H('Check it at home: what a test can tell you'),
  T(['Test', 'Good for', 'Limits'], ['Certified lab', 'Decision and yearly check', 'Takes a week or two'], ['Color test with liquid', 'Rough check of a filter', 'Aluminum and chlorine disturb it'], ['Test strips', 'Yes or no at high levels', 'Too coarse around 0.7 mg/L'], ['TDS meter', 'Is the RO membrane still good?', 'Does not see fluoride itself']),
  P('With reverse osmosis, measure TDS before and after when it is new. If it read 300 and 20 then, the membrane held back 93 percent. When the second number has doubled or tripled, it is time for a new membrane and a fresh fluoride test.'),
  H('Should you remove it at all?'),
  P('Most city water in the U.S. has around 0.7 mg/L, the level the Public Health Service recommends for teeth. Some families want it lower, for instance for powdered formula, and CDC tells parents who worry about faint white spots that they can mix formula with low-fluoride water some of the time. Above 2 mg/L the reason is no longer a matter of taste. If you take fluoride out, tell your dentist, because children may then need it from another source.'),
 ])
more('brand-grundfos-recirc', [
  H('Common size letters, decoded'),
  T(['In the name', 'Means'], ['UP', 'Circulator with fixed speed'], ['UPS', 'Three speeds, chosen with a switch'], ['ALPHA', 'Adjusts itself, saves power'], ['COMFORT', 'Small pump made for hot tap water'], ['B or SU, SS', 'Bronze or stainless housing, for drinking water'], ['F, U, SF', 'Flange, union or sweat connection'], ['LC, TLC', 'Line cord, timer with line cord']),
  P('Cast iron versions are for closed heating loops. In drinking water they rust and turn the water brown, so look for bronze or stainless steel and for the lead-free mark. The manual of the exact model is on the maker’s website under its product number.'),
  N('Hot pipe, moving pump, live wire.', 'Switch off the breaker, close both valves and let the pipe cool before anyone opens a union. Wiring in a box belongs to an electrician where the code says so.', 'warn'),
  H('No hot water at the far tap? Find the cause'),
  T(['What you see', 'Likely cause'], ['Pump hums, pipe stays cold', 'Air in the pump, stuck check valve, closed valve'], ['Pump silent', 'Timer off by some hours, plug, stuck rotor'], ['Warm water from the cold tap', 'Crossover valve does not close'], ['One bathroom hot, one cold', 'Two loops without balance valves'], ['Hot water runs out sooner', 'Pump runs too long and cools the tank']),
 ])
more('filt-micron-ratings', [
  H('Classes on the certificate'),
  P('NSF/ANSI 42 sorts particle claims into classes, so you can compare brands without trusting the front of the box. Class I means 0.5 to 1 micron, class II 1 to 5, class III 5 to 15, class IV 15 to 30, class V 30 to 50, and class VI everything larger. To earn a class, the filter has to hold back at least 85 percent of the particles in that range.'),
  H('Mesh and micron: the short conversion'),
  T(['Mesh', 'Microns'], ['40', '400'], ['60', '250'], ['100', '150'], ['200', '75'], ['325', '45']),
  P('Mesh counts the threads per inch, so a higher number is finer. Micron measures the hole, so a lower number is finer. Mixing up the two is the most common mistake when people order a screen.'),
  N('A micron number says nothing about germs in the pipe behind it.', 'Even a certified cyst filter needs a change on time. Old cartridges are wet, warm and full of food for bacteria.', 'warn'),
 ])
more('filt-spin-down', [
  H('Where in the line?'),
  O('On a well: after the pressure tank and before everything else.', 'On city water: after the main valve and the meter.', 'Before the pressure tank only if the maker allows it, since a blocked screen there can damage the pump.', 'In a place you walk past, with a bucket or drain under the valve.', 'With a shut-off on both sides and, better still, a bypass.'),
  N('A blocked filter between pump and switch is dangerous.', 'The pump keeps pushing while the switch sees no pressure. Keep screens on the house side of the tank, and let a well contractor judge any exception.', 'danger'),
  H('What it is made of'),
  T(['Part', 'Common choice', 'Why it matters'], ['Bowl', 'Clear plastic', 'You see the sand, but it dislikes sun, frost and solvents'], ['Head', 'Lead-free brass or plastic', 'Brass takes pipe strain better'], ['Screen', 'Stainless steel or polyester', 'Steel for brushing, polyester for low pH'], ['Rating', '100 to 150 psi', 'Pressure spikes count too']),
 ])
more('filt-3-stage', [
  H('What a set of cartridges costs in a year'),
  P('Work it out before you fall in love with a system. Say sediment is $10 every three months, carbon $30 every six, and the special third cartridge $80 once a year. That is $40 + $60 + $80 = $180 a year, or $1,800 in ten years, often more than the housings cost. Our arithmetic with round prices. A brand with its own cartridge shape can double that, and you cannot switch.'),
  H('Three stages or a tank with backwash?'),
  T(['Question', 'Three cartridges', 'Backwashing tank'], ['First cost', 'Low', 'High'], ['Work', 'Change every few months', 'Media after 5 to 10 years'], ['Flow', 'Falls as they fill', 'Stays even'], ['Drain and power', 'None', 'Both'], ['Fits', 'One to two baths, light dirt', 'Large homes, iron, much chlorine']),
 ])
more('home-pvc-fittings', [
  H('Glue it right the first time'),
  O('Cut square and take off the burr inside and outside.', 'Push the pipe in dry. It should go one third to two thirds of the way.', 'Mark the position with a pencil line across both parts.', 'Primer on both, then cement on both while it is still wet.', 'Push together with a quarter turn and hold for 30 seconds.', 'Wipe off the extra bead. No bead means too little cement.'),
  P('Use a primer that the inspector can see, often purple, where the code asks for it. The fumes are strong and catch fire easily, so open a window and keep flames away.'),
  N('Never test PVC with compressed air.', 'It breaks into sharp pieces. Pipe makers allow water tests only.', 'danger'),
 ])
more('wq-drink-softened-water', [
  H('Babies, blood pressure, pregnancy'),
  T(['Who', 'Good choice'], ['Healthy adults', 'Softened water is fine for most'], ['Baby formula', 'Unsoftened cold water that passed a test, or as the doctor says'], ['High blood pressure', 'Count the sodium above and ask the doctor'], ['Pregnancy', 'Usually fine. The larger question is lead in old pipes'], ['Low-salt diet of 1,500 mg', 'Count it, or use an unsoftened tap']),
 ])

more('filt-3-stage', [
  H('What three stages cannot do'),
  P('No set of ordinary cartridges softens water, and none of them kills germs. Salt, nitrate and most fluoride pass through as well. If your report names one of these, keep the three stages as a prefilter and add the right system behind them: a softener, reverse osmosis at the sink, or UV.'),
 ])
more('brand-ge-whole-house', [
  H('Put the filter in the right place'),
  U('City water: after the main valve and the regulator, before the water heater.', 'Well: after the pressure tank, never between pump and switch.', 'Before the softener, so that sand does not reach its valve.', 'On the cold line only, away from frost and sun.', 'With a shut-off on both sides, even if the head has a bypass.', 'Take the garden faucet off before the filter. Lawns use up cartridges for nothing.'),
  P('Write the date on the canister with a marker at each change. Three months pass quickly, and a cartridge that stays in for a year can lower the pressure in the whole house or let old dirt loose. A reminder in your phone is worth more than a drawer full of spare cartridges.'),
 ])
more('well-check-valve', [
  H('How long does a check valve last?'),
  P('There is no fixed number. Sand, iron and short pump cycles wear the seat, and a healthy pressure tank protects it by keeping starts few. That is why a contractor who finds a worn valve should also test the tank before leaving.'),
 ])
more('filt-hard-water-treatment', [
  H('Septic system and salt-free diet'),
  P('With a septic system, choose a softener that counts gallons and does not run on a timer, and ask the county about brine. If someone in the house has to count sodium, leave the kitchen cold tap unsoftened or add reverse osmosis there. Both are easy during installation and costly later.'),
 ])
more('wq-types-of-water', [
  P('If you test only one thing, let the source decide. City water: read the yearly report first. Private well: coliform and nitrate each year. Old pipes: lead at the kitchen tap.'),
 ])

from b48_charts import place
place(MORE)
