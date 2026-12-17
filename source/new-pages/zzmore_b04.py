# Depth pass 4 (Dec 17, 2026). Each addition answers something searchers of the page's keyword look for
# and the page did not yet cover (checked against the top results; see docs/DEPTH-TARGETS.md).
# Facts come from the sources named; our own arithmetic is labeled.
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, OL, TB, CO, Q = Z.H, Z.P, Z.UL, Z.OL, Z.TB, Z.CO, Z.Q

C17 = 'checked Dec 17, 2026'
NOTE17 = CO('info', 'About the prices:', 'ranges are national figures published by the cost-data sites named in each row (' + C17 + '), not quotes we collected. Use them to sanity-check two or three itemized local quotes.')

MORE = {
 'cost-septic-installation.dc.html': dict(blocks=[
   H('What other cost surveys report'),
   P('Each publisher measures something slightly different — some include the drain field and permits, some only the tank and labor. Read the third column before comparing.'),
   TB(['Source', 'Published range', 'What it covers'], [
      ['Fixr', '$4,500 – $9,000 (average $6,100)', 'Installed system; $3,000 for a small gravity system with a 750-gallon plastic tank, up to $22,500 for a large concrete or fiberglass system'],
      ['Angi (2024 data)', '$3,615 – $12,414 (average $8,011)', 'Septic system; extremes $500 to $25,000'],
      ['Modernize (2026)', '$3,000 – $10,000 (average $6,000)', 'Septic tank installation'],
      ['LawnStarter', '$3,138 – $8,518 (average $5,828)', 'Septic tank; extremes $1,013 to $18,163'],
      ['Houzz', '$3,000 – $6,000 (typical $4,300)', 'Standard system; complex systems above $18,000']]),
   P('Labor is the biggest share. Angi and This Old House both put labor at about 50% to 70% of the total, and Angi notes that installing the tank often costs more than the tank itself.'),
   H('Cost by home size'),
   P('Tank size follows the number of bedrooms, so Fixr publishes installed ranges by bedroom count:'),
   TB(['Bedrooms', 'Installed system (Fixr)'], [['2', '$1,500 – $3,000'], ['3', '$3,000 – $7,000'], ['4', '$7,000 – $12,000'], ['5', '$12,000 – $20,000']]),
   H('Cost by system type'),
   P('Soil and site decide which system the health department will approve, and that decides most of the price. Fixr lists these material ranges for a 1,000-gallon system in a 3- or 4-bedroom home — installation is extra:'),
   TB(['System type', 'Materials (Fixr)', 'Typically used when'], [
      ['Gravity / conventional', '$1,500 – $4,000 / $2,000 – $10,000', 'Soil drains well and the field sits below the tank'],
      ['Chamber', '$3,500 – $10,000', 'Plastic chambers replace gravel in the trenches'],
      ['Drip distribution', '$4,000 – $10,000', 'Shallow soil; effluent dosed through tubing'],
      ['Pressure distribution', '$5,000 – $7,000', 'A pump doses the field evenly; slopes or uneven soils'],
      ['Recirculating sand filter', '$6,000 – $10,000', 'Extra treatment before the field'],
      ['Mound', '$10,000 – $20,000', 'High groundwater, shallow bedrock or tight soil'],
      ['Aerobic treatment unit', '$10,000 – $20,000', 'Small lots or poor soils; needs power and service']]),
   H('Line items to expect on the quote'),
   TB(['Item', 'Published range (Fixr)'], [
      ['Perc test', '$600 – $800'], ['Permit', 'Usually no more than $1,000'], ['Contractor design', '$600 – $800'],
      ['Land preparation', '$1,600 – $8,000'], ['Drain field installation', '$3,500 – $11,000'],
      ['Tank riser', '$300 – $400 plastic; $350 – $600 concrete'], ['Pump alarm', '$100 – $500'],
      ['Contractor labor', '$150 – $200 per hour; 16 to 40 hours is typical']]),
   H('Tank cost by material'),
   P('The tank itself is a smaller share than most people expect. Fixr’s material prices for a 1,000-gallon tank:'),
   TB(['Material', '1,000-gallon tank (Fixr)', 'Trade-off'], [
      ['Concrete', '$800 – $1,250', 'Heavy and durable; needs truck access'],
      ['Plastic (polyethylene)', '$830 – $1,400', 'Light; must be installed so it cannot float or deform'],
      ['Fiberglass', '$1,600 – $2,000', 'Corrosion-resistant and light']]),
   H('Replacing an old system instead of building new'),
   TB(['Job', 'Published range', 'Source'], [
      ['Replacing a septic tank', '$3,000 – $10,000', 'HomeAdvisor — less than new because the site is already dug'],
      ['Removing an old tank', '$5,000 – $6,000', 'Fixr'],
      ['Converting a cesspool to a septic system', 'At least $4,000 – $6,000', 'Fixr'],
      ['Converting to an aerobic system', '$5,000 – $10,000', 'Fixr'],
      ['Septic inspection during a home sale', '$300 – $600', 'Fixr']]),
   NOTE17,
   P('Worked example (our arithmetic): at Fixr’s $150 to $200 an hour and 16 to 40 hours, labor alone runs $2,400 to $8,000 — which is why two quotes for the same tank can be thousands apart.'),
   H('How a new system gets approved and installed'),
   OL('Site and soil evaluation — usually a perc test or soil profile by a licensed evaluator.',
      'System design sized to bedrooms and soil, by the installer, a designer or an engineer depending on your state.',
      'Permit from the county or state health department.',
      'Installation of tank, distribution and field by a licensed installer.',
      'Inspection before backfilling, then final approval. Keep the as-built drawing — it shows where everything is.'),
  ], faq_add=[
   Q('How much does it cost to put in a septic tank for a 3-bedroom house?', 'Fixr lists $3,000 to $7,000 installed for a 3-bedroom system (' + C17 + '). Poor soil that needs a mound or aerobic system can cost far more.'),
   Q('How much of a septic installation is labor?', 'About 50% to 70% of the total, according to Angi and This Old House.'),
   Q('How much does a perc test cost?', 'Fixr puts the average perc test at $600 to $800.'),
   Q('Why does a mound system cost so much more?', 'It is built up above ground with imported sand and usually needs a pump chamber. Fixr lists $10,000 to $20,000 for mound materials alone.')],
  sources_add=['Fixr — Septic tank system installation cost (by type, bedrooms, material, add-ons), ' + C17, 'HomeAdvisor — Septic system cost (tank replacement), ' + C17,
               'Angi — Septic system cost (2024 data), ' + C17, 'Modernize — Septic tank installation cost (2026), ' + C17,
               'LawnStarter — Septic tank price, ' + C17, 'Houzz — Septic tank installation cost, ' + C17,
               'This Old House — Septic tank installation cost (labor share)']),

 'bg-well-pumps.dc.html': dict(blocks=[
   H('Other pump types you may hear about'),
   TB(['Type', 'What it is', 'Where it fits'], [
      ['Convertible jet pump', 'A jet pump that can be set up for shallow or deep wells; Lowe’s notes it has two suction ports', 'Wells where water depth may change'],
      ['Centrifugal pump', 'Above-ground pump that moves water with an impeller', 'Very shallow water sources'],
      ['Hand pump', 'Manual pump on the wellhead', 'Off-grid backup during power outages'],
      ['Air-powered pump', 'Uses compressed air; Home Depot notes it can handle very dirty water', 'Pumping silt out of a well, special cases']]),
   P('FreshWater Systems says submersible pumps are the most common residential well pump in the United States, largely because they suit most drilled wells.'),
   H('Two-wire or three-wire submersible?'),
   P('A three-wire submersible has a control box above ground that holds the starting parts, so some failures can be fixed without pulling the pump. A two-wire pump has those parts built into the motor, so there is no control box — but any starting-part failure means pulling the pump. Replace like with like unless your installer explains why to change.'),
   H('Matching the pump to the pressure tank'),
   UL('Angi notes a pressure tank’s total size is about three times its drawdown (the usable water between cut-in and cut-out).',
      'Alberta Agriculture recommends a relief valve whenever the pump can produce more pressure than the tank’s maximum working pressure.',
      'A bigger pump is not better if the well cannot keep up — match pump flow to the well’s tested yield.',
      'Constant-pressure systems often use a smaller tank; follow the drive maker’s minimum tank size.'),
   H('What a pump quote should spell out'),
   UL('Pump brand, model, horsepower and the flow it delivers at your total dynamic head — ask to see it on the pump curve.',
      'Wire size and length from the panel to the pump, and whether a control box is included.',
      'Drop pipe material, check valves, torque arrestor and pitless adapter work.',
      'Whether the well is disinfected after the pump goes in, and a water test afterward — EPA advises testing immediately after any well repair.',
      'Warranty on the pump and on the labor, and who to call if it fails.'),
  ], faq_add=[
   Q('What type of well pump is most common?', 'Submersible pumps, according to FreshWater Systems — they suit most drilled wells.'),
   Q('What is the difference between a 2-wire and 3-wire well pump?', 'A 3-wire pump uses an above-ground control box for its starting parts; a 2-wire pump has them built into the motor.'),
   Q('Do I need a relief valve with my well pump?', 'Yes when the pump can exceed the pressure tank’s maximum working pressure, per Alberta Agriculture guidance. Check your local code as well.')],
  sources_add=['FreshWater Systems — What is a well pump and how does it work', 'Angi — Well pump types; How to install a well pressure tank',
               'Lowe’s — Choose the right type of pump', 'Home Depot — Types of well pumps',
               'Alberta Agriculture — Pressure tanks (relief valves)', 'US EPA — Protect your home’s water (test after well repairs)']),

 'sep-maintenance-guide.dc.html': dict(blocks=[
   H('When the tank needs pumping, in numbers'),
   P('EPA says a service provider should recommend pumping when any of these is true:'),
   UL('The bottom of the scum layer is within 6 inches of the outlet.',
      'The top of the sludge layer is within 12 inches of the outlet.',
      'Scum and sludge together take up more than 25% of the liquid depth.'),
   P('South Carolina’s environmental agency puts it another way: pumping is needed when solids fill one-third to one-half of the tank, and the only way to know is an inspection.'),
   H('Water use: the numbers that matter'),
   TB(['Fact', 'Figure (EPA)'], [
      ['Average indoor water use', 'Up to 70 gallons per person per day'],
      ['One leaky or running toilet', 'Up to 200 gallons a day'],
      ['High-efficiency toilet', '1.6 gallons or less per flush'],
      ['Older toilet', '3.5 to 5 gallon tank']]),
   P('Every gallon you save is a gallon the drain field does not have to absorb. A running toilet alone can send more water to the field than a whole family uses.'),
   H('Things that quietly overload a septic system'),
   UL('Garbage disposals, and RV or boat waste dumped into the system — Washington State’s health department says both fill the tank with solids faster.',
      'A water softener that discharges its regeneration water into the tank. South Carolina advises plumbing it so it does not; rules vary, so ask your health department.',
      'Roof drains, sump pumps and runoff aimed at the drain field. Keep them away.',
      'Medicines down the drain — Washington State recommends a medication take-back program instead.',
      'Concrete, plastic sheeting or trees over the system. Washington State says grass is the best cover.'),
   H('Additives, yeast and “starter” products'),
   P('Washington State’s health department says store-bought additives are not needed to keep a tank working and do not reduce the need for pumping. South Carolina goes further: skip additives, commercial cleansers, yeast and sugar — they are not necessary and some can harm the system.'),
   H('If someone falls into a septic tank'),
   P('Ohio State University Extension warns that tank gases can kill within minutes. Do not go in after them. Call 911, then put a fan at the opening to blow fresh air into the tank. University of Illinois Extension adds that anyone who works around a system should wash hands and change clothes before going indoors.'),
  ], faq_add=[
   Q('How do I know when my septic tank needs pumping?', 'EPA says pump when scum is within 6 inches of the outlet, sludge within 12 inches, or both together exceed 25% of the liquid depth. Only an inspection can tell.'),
   Q('How much water can a leaking toilet send to my septic system?', 'Up to 200 gallons a day, according to EPA.'),
   Q('Can I use yeast to maintain my septic tank?', 'No. South Carolina’s environmental agency says yeast, sugar and additives are not necessary and some can harm the system.')],
  sources_add=['US EPA — How to care for your septic system (pumping triggers, water use)',
               'South Carolina Department of Environmental Services — Septic tank maintenance tips',
               'Washington State Department of Health — Caring for your septic system',
               'Ohio State University Extension — AEX-740 Septic system care and maintenance',
               'University of Illinois Extension — Septic system maintenance']),

 'well-pressure-tanks.dc.html': dict(blocks=[
   H('The parts around the tank'),
   P('Most tanks sit on a tank tee — a short pipe assembly that holds the controls in one place:'),
   UL('Pressure switch: starts and stops the pump.', 'Pressure gauge: shows system pressure.',
      'Pressure relief valve: opens if pressure gets too high.', 'Drain valve: empties the tank for service.',
      'Shut-off valve: isolates the house from the tank.'),
   CO('info', 'Relief valves matter:', 'Alberta Agriculture recommends a relief valve whenever the pump can produce more pressure than the tank’s maximum working pressure.'),
   H('Older galvanized tanks'),
   P('Before pre-charged bladder and diaphragm tanks, many wells used plain steel tanks with no barrier between air and water. Water slowly absorbs the air, the tank waterlogs and the pump short-cycles unless an air-volume control keeps adding air. If you still have one, a pre-charged replacement usually ends the cycle of re-charging it.'),
   H('How big a tank?'),
   UL('Angi notes total tank size is about three times its drawdown. A tank sold as “20 gallons” delivers only a fraction of that per cycle.',
      'Alberta Agriculture says the larger the tank the better, especially when the well or pump has low capacity.',
      'But Penn State Extension notes that bigger pressure tanks alone do not solve a low-yield well — that needs separate storage.'),
   H('How long tanks last'),
   P('Plumbing supplier F.W. Webb says a well pressure tank typically lasts around 15 years, depending on water quality and how often the pump cycles. Short cycling, water at the air valve and a waterlogged sound are the signs to watch.'),
   H('Pressure tank, expansion tank and cistern are not the same'),
   TB(['Tank', 'Job', 'Can it replace the others?'], [
      ['Well pressure tank', 'Stores water under pressure so the pump rests between starts', '—'],
      ['Thermal expansion tank', 'Absorbs expansion from the water heater', 'No — tank makers such as Amtrol state well tanks are not for water-heater or boiler expansion'],
      ['Cistern (atmospheric storage)', 'Holds a large volume at no pressure for low-yield wells', 'No — This Old House notes cisterns do not replace the pressure tank']]),
   CO('info', 'Drinking water contact:', 'choose tanks whose wetted parts are certified to NSF/ANSI 61 for drinking water components.'),
  ], faq_add=[
   Q('How long does a well pressure tank last?', 'Around 15 years is typical, according to plumbing supplier F.W. Webb, depending on water quality and how often the pump cycles.'),
   Q('Can I use a well pressure tank as a water heater expansion tank?', 'No. Tank makers such as Amtrol state well tanks are not for water-heater or boiler expansion.'),
   Q('Will a bigger pressure tank fix a low-yield well?', 'Not by itself. Penn State Extension says larger pressure tanks add only a little storage; low-yield wells need a separate storage tank.')],
  sources_add=['Alberta Agriculture — Pressure tanks', 'Angi — How to install a well pressure tank (drawdown)',
               'Penn State Extension — Using low-yielding wells', 'F.W. Webb — Well tanks (typical life)',
               'Amtrol product specifications (well tanks not for thermal expansion)', 'This Old House — Guide to water storage tanks']),

 'well-pressure-gauge.dc.html': dict(blocks=[
   H('Testing pressure at an outdoor faucet'),
   P('A second gauge is the easiest way to check whether the tank gauge is honest — and it works for city water too. Mr. Rooter recommends a gauge with female hose threads, a rubber gasket and a range up to 300 psi; Angi says one costs about $10 to $15 at a home store.'),
   OL('Pick a time when nobody is using water.', 'Screw the gauge onto the outdoor faucet nearest the tank or the main shut-off.',
      'Open the faucet fully and read the gauge.', 'On a well, watch it through a full pump cycle and compare cut-in and cut-out with the tank gauge.',
      'On city water, take readings at a few times of day; pressure changes with demand.'),
   P('A typical home runs about 50 to 70 psi, according to a plumber quoted by Men’s Journal. On a well, your switch setting (for example 40/60) defines the range instead.'),
   H('Use the gauge to find a hidden leak'),
   P('Grundfos suggests a simple test: with all water use stopped, the pressure should stay steady for an hour. If it drops more than about 3 psi, there may be a leak. On a well, turn the pump off first so it cannot refill the system during the test, and remember that a leaking check valve can also make pressure fall.'),
   H('When pressure is too high'),
   P('Mr. Rooter notes that high pressure can damage pipe connections, water heaters, water softeners and appliances, and makes washing-machine and flex-hose bursts more likely. The International Plumbing Code calls for a pressure-reducing valve when static pressure in a building exceeds 80 psi. A plumber can adjust or replace the valve.'),
  ], faq_add=[
   Q('What is normal home water pressure?', 'About 50 to 70 psi is typical; on a well, your pressure switch setting (such as 40/60) sets the range.'),
   Q('How do I check if my well pressure gauge is accurate?', 'Screw a separate test gauge onto a nearby faucet and compare readings through a full pump cycle.'),
   Q('Can a pressure gauge find a leak?', 'Yes. Stop all water use; if pressure drops more than about 3 psi in an hour, Grundfos suggests a leak may be present.')],
  sources_add=['Mr. Rooter Plumbing — How to test water pressure at home', 'Angi — Test water pressure at the hose bib',
               'Grundfos — How to check water pressure (leak test)', 'Men’s Journal via AOL — Testing water pressure',
               'International Code Council — International Plumbing Code, section 604.8']),

 'well-low-yield-cistern.dc.html': dict(blocks=[
   H('What “low yield” actually means'),
   P('Penn State Extension defines well yield as the highest rate, in gallons per minute, a well can be pumped without drawing the water below the pump intake. It says an adequate system must meet peak demand for at least 2 hours.'),
   P('The catch is timing. Penn State and Virginia Tech note that a well yielding only 1 gpm can still produce 1,440 gallons a day — far more than a family uses — but it cannot keep up when showers, laundry and the dishwasher all run in the morning.'),
   P('Worked example (our arithmetic): a 1 gpm well supplies 120 gallons over a 2-hour peak. If your household uses 300 gallons in that window, storage has to cover the other 180 gallons, plus a margin.'),
   H('How much storage: New York’s table'),
   P('New York’s Department of Health recommends wells produce at least 5 gpm where possible. Below that, it suggests this minimum supplemental storage for typical moderate water use:'),
   TB(['Well yield', '2 bedrooms', '3 bedrooms', '4 bedrooms', '5 bedrooms'], [
      ['5 gpm or more', 'None', 'None', 'None', 'None'],
      ['3 – 5 gpm', '100 gal', '150 gal', '200 gal', '250 gal'],
      ['1 – 3 gpm', '150 gal', '200 gal', '250 gal', '300 gal'],
      ['0.5 – 1 gpm', '200 gal', '250 gal', 'Not listed', 'Not listed'],
      ['Under 0.5 gpm', 'Not recommended for use', '', '', '']]),
   UL('Start with an accurate yield test — New York requires drillers to follow its Appendix 5-B method.',
      'Storage can be a tank, water standing in the well casing, or both. A 6-inch well holds roughly 1.5 gallons per foot of casing.',
      'Shallow or slow-recovering wells may not hold reliable casing storage.',
      'Use more storage, and a well professional, if your household uses more water than typical.'),
   H('Why a bigger pressure tank is not enough'),
   P('Penn State Extension notes that larger pressure tanks add only a little stored water — not enough to fix a low-yield well. A cistern or intermediate storage tank is the usual answer.'),
   H('Keeping stored water safe'),
   UL('Do not oversize the tank. Manitoba’s guidance warns oversizing affects water quality, and Alberta notes the longer water sits, the greater the microbial risk.',
      'Alberta recommends shock chlorinating both the well and the cistern every year when a low-yield well feeds the cistern, and continuous disinfection such as UV to keep the water safe to drink.',
      'Fit a float switch and low-level alarm, as Manitoba suggests, so you know before the tank runs dry.',
      'Test the water after the system is installed and on your usual yearly schedule.'),
  ], faq_add=[
   Q('How much storage does a low-yield well need?', 'New York’s Department of Health suggests 150 to 300 gallons for a 1 to 3 gpm well, depending on bedrooms; wells under 0.5 gpm are not recommended for use.'),
   Q('Can a 1 gpm well supply a house?', 'It can produce 1,440 gallons a day, but not enough at peak times without storage, according to Penn State Extension.'),
   Q('Does a cistern need disinfection?', 'Alberta recommends shock chlorinating the well and cistern yearly and continuous disinfection such as UV when a low-yield well feeds the cistern.')],
  sources_add=['Penn State Extension — Using low-yielding wells', 'Virginia Tech — Water Facts #3, Using low-yielding wells',
               'New York State Department of Health — Fact Sheet #2, Well yield, water demand and storage',
               'Government of Alberta — Maintaining your cistern', 'Manitoba — Cisterns fact sheet']),
}

# The septic installation cost page is a hand-placed page JSON (not in PAGES); a pass-through rewrite
# keeps every original block and lets the MORE blocks above be appended.
REWRITE = {'cost-septic-installation.dc.html': dict(blocks=[Z.ORIG()])}
