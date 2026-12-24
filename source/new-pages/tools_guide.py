# Guide + FAQ content for calculator pages (TplCalc), Dec 15, 2026.
# Worked examples use example inputs chosen by us; the arithmetic is ours and follows the formula shown on each page.
# Patched into each tool's META by scripts/content-build/patch_tools.py (idempotent).

def G(h, ps=(), items=()):
    return {"h": h, "ps": list(ps), "items": list(items)}

def Q(q, a):
    return {"q": q, "a": a}

TOOLS = {
 'tool-anode-rod.dc.html': dict(guide=[
   G('What the anode rod does', ['A storage water heater has a sacrificial anode — usually magnesium or aluminum — that corrodes so the steel tank does not. When the anode is mostly gone, the tank starts to corrode from the inside.']),
   G('Signs it is time to check', items=['Rotten-egg smell from hot water only.', 'Rusty or discolored hot water.', 'The heater is past its warranty period and has never had the anode checked.', 'Hard or softened water — both can change how fast anodes wear.']),
   G('Safety first', ['Checking an anode means turning off power or gas, closing the cold supply, relieving pressure and loosening a tight hex plug. If you are not comfortable with that, a plumber can inspect it during a flush.']),
   G('Anode types compared', items=[
     'Magnesium: protects the tank most actively but wears fastest; HomeServe and Thumbtack describe it as the better fit for soft water.',
     'Aluminum: lasts longer and suits hard water, per HomeServe and Angi; Bob Vila notes magnesium corrodes much faster in very soft or low-pH water.',
     'Aluminum/zinc: HomeServe says these are mostly aluminum with a little zinc; Family Handyman recommends them for smelly hot water.',
     'Powered (titanium): a non-sacrificial anode that uses a small electric current and does not wear away, per HomeServe.']),
   G('How often to check', items=[
     'Family Handyman says replacing the anode before it fails, about every five years, can double a water heater’s life.',
     'Angi says magnesium anodes in hard water may need checking as often as every few years.',
     'Softened water can wear anodes faster; Hunker notes it can also feed the rotten-egg odor with a magnesium anode.',
     'Family Handyman notes a few newer plastic-lined tanks have no anode to replace — check your manual.']),
   G('Where to find it', ['The anode usually sits under a hex plug on top of the heater, sometimes under the sheet-metal top or built into the hot-water outlet nipple, per Family Handyman. Your manual shows the location and which replacement types the maker approves.'])],
  faq=[Q('How often should I check a water heater anode rod?', 'Many manufacturers suggest every few years; check your manual and inspect sooner with softened water.'),
       Q('Can I remove the anode to stop the smell?', 'No — that can void the warranty and shorten tank life. Ask about an aluminum/zinc or powered anode instead.'),
       Q('Magnesium or aluminum anode rod — which is better?', 'Magnesium protects more actively and suits soft water; aluminum lasts longer and suits hard water. Follow your heater maker’s approved types.'),
       Q('What is a powered anode rod?', 'A titanium anode that uses a small electric current instead of corroding, so it does not wear away.')]),

 'tool-booster-pump.dc.html': dict(guide=[
   G('Worked example (our arithmetic)', ['Incoming 40 psi, target 60 psi, highest fixture 10 ft above the meter: boost = 60 − 40 + 0.433 × 10 = 24.3 psi. Head = 24.3 × 2.31 ≈ 56 ft. At 10 GPM, water horsepower = 10 × 56 ÷ 3,960 ≈ 0.14 hp before pump and motor efficiency.']),
   G('Before you buy a booster', items=['Check for a clogged filter, failing pressure-reducing valve or partly closed main valve.', 'Ask your utility about pressure in your area and any backflow-prevention rules.', 'On a well, adjust the pressure switch range only within the pump and tank ratings.']),
   G('Pressure limits in the plumbing code', ['The International Plumbing Code sets both ends of the range, and your target should sit between them:'], items=['<b>Maximum:</b> where static pressure in the building is over 80 psi, IPC 604.8 requires a pressure-reducing valve. A booster that pushes static pressure above 80 psi defeats that rule.', '<b>Minimum flow pressure (IPC Table 604.3):</b> 8 psi at most ordinary fixtures, 20 psi at balanced-pressure or thermostatic shower and tub valves, and 25 – 45 psi at flushometer valves.', 'The DOE Building America guide recommends verifying that static service pressure is no more than 60 psi in new homes, to save water and energy.']),
   G('Check whether pressure is really low', items=['Screw a pressure gauge onto an outdoor hose bibb and read it with no water running (static pressure).', 'Open a tub faucet and read it again (flowing pressure).', 'Static pressure fine but a big drop when flowing: look for a restriction — a clogged filter, a failing pressure-reducing valve, a partly closed valve or old galvanized pipe.', 'Low static pressure too: ask the utility, or on a well check the pressure switch setting and tank pre-charge with a professional.'])],
  faq=[Q('How much pressure boost do I need?', 'The difference between target and incoming pressure, plus about 0.433 psi per foot your highest fixture sits above the meter.'),
       Q('Is water horsepower the motor size?', 'No. Divide by pump efficiency, then pick a motor size from the maker’s pump curve.'),
       Q('What is normal home water pressure?', 'Codes cap static pressure at 80 psi; the DOE Building America guide recommends no more than 60 psi. Most fixtures work from 8 psi flowing, showers with pressure-balancing valves from 20 psi.')]),

 'tool-compare.dc.html': dict(guide=[
   G('How to compare fairly', items=['Compare certified claims for the exact model, not the brand.', 'Use the same years of ownership for every option.', 'Price a full year of cartridges or media, not just the first one.', 'Check that rated flow meets your peak flow.']),
   G('What the tool does not judge', ['It does not test or rank products. It adds up the numbers you enter so you can see total cost and flow side by side.']),
   G('Certifications worth checking', ['Look up the exact model on the certifier’s listing. The common NSF/ANSI standards are:'], items=['42: taste, odor, chlorine and particulates.', '53: health-related contaminants such as lead and some VOCs.', '58: reverse osmosis systems.', '401: listed emerging contaminants.', '55: UV disinfection (Class A for microbially unsafe water).']),
   G('Worked example (our arithmetic)', ['System A costs $300 with $80 a year in cartridges: 300 + 80 × 5 = $700 over five years. System B costs $150 with $150 a year: 150 + 150 × 5 = $900. The cheaper unit up front costs $200 more over five years.']),
   G('Questions to ask before buying', items=['Which contaminants is this exact model certified to reduce, and to what standard?', 'What is the rated capacity in gallons and the service flow in gpm?', 'What does a replacement cartridge cost today?', 'Are cartridges still sold for older models?']),
   G('Flow rate for whole-house units', ['A whole-house filter must pass your peak flow. Use our peak flow calculator, then compare it with each unit’s rated service flow; a unit rated too low will drop pressure when several fixtures run.']),
   G('Keep your own comparison sheet', ['Write each model, its certified contaminants, rated capacity, service flow and today’s cartridge price in one row. Comparing rows side by side shows trade-offs the box front does not.'])],
  faq=[Q('What is a 5-year total cost of ownership?', 'Purchase price plus five years of cartridges and other recurring costs.'),
       Q('Why does flow rate matter?', 'A unit rated below your peak flow can drop pressure when several fixtures run at once.'),
       Q('Is a certified filter the same as a tested filter?', 'No. “Tested to” a standard is a claim; “certified to” means the certifier lists that exact model for those contaminants.'),
       Q('Why compare service flow?', 'An undersized whole-house filter cuts pressure at peak use.')]),

 'tool-drain-field.dc.html': dict(guide=[
   G('Worked example (our arithmetic)', ['If design flow is 450 gallons per day and the soil’s application rate is 0.6 gal/day/ft², absorption area = 450 ÷ 0.6 = 750 ft². With 3-ft-wide trenches, trench length = 750 ÷ 3 = 250 ft. These inputs are examples — your state code and soil evaluation set the real values.']),
   G('What decides the real size', items=['A licensed soil evaluator’s perc test or soil profile.', 'Your state or county design flow per bedroom.', 'Required reserve area and setbacks.', 'Whether an alternative system is needed.']),
   G('One state’s loading rates', ['Washington’s rule (WAC 246-272A) has allowed maximum loading rates of 1.0 gal/ft²/day for medium sand, 0.8 for fine sand and 0.6 for very fine sand in some installations. Finer soils such as loams and clays are rated lower. Use your own state’s table — rates differ between codes.']),
   G('Where the design flow comes from', ['Many designs start from about 150 gallons per day per bedroom, as used in University of Wisconsin research on loading rates. Your state may use a different number.']),
   G('How a working field is tested', ['Point-of-sale inspectors often run a hydraulic load test. Marin County’s guideline adds about 150 gallons over 20–30 minutes to a gravity system and watches the levels; NAWT says the test fits fields in continuous use for at least 30 days.']),
   G('When the size is not the problem', items=['Leaks and running toilets can overload a correctly sized field.', 'HomeGuide lists repair or rejuvenation at $1,000–$5,000, checked Dec 17, 2026.', 'HomeServe notes clogged lines can sometimes be cleared by jetting.'])],
  faq=[Q('Can I size my own drain field?', 'This gives a planning estimate only; permits require a design approved by your health department.'),
       Q('Why is my soil’s application rate important?', 'Slow-draining soil needs more area to absorb the same daily flow.'),
       Q('Why does clay need a bigger drain field?', 'Effluent soaks into clay slowly, so codes assign it a lower loading rate and require more area.'),
       Q('What is a hydraulic load test?', 'Adding a measured volume of water and watching whether the field accepts it without backing up or surfacing.')]),

 'tool-filter-interval.dc.html': dict(guide=[
   G('Worked example (our arithmetic)', ['A cartridge rated 300 gallons for 3 people using about 1 gallon each per day lasts 300 ÷ 3 = 100 days by capacity. If the maker also says 6 months maximum (about 182 days), replace at the smaller number: 100 days.']),
   G('Replace sooner if', items=['Flow drops noticeably.', 'Taste or odor returns.', 'The housing sat unused for weeks.', 'Your water has high sediment.']),
   G('Why an old filter is a problem', ['NSF, the standards body that certifies water filters, warns that filters left in too long lose their benefit and can become hosts for bacteria and other microorganisms. Slower flow from the tap is one clue; otherwise a full filter is hard to notice, so follow the maker’s schedule rather than waiting for a change in taste.']),
   G('Published intervals, for reference', items=['Brita Standard pitcher filter: 40 gallons, about 2 months (Brita FAQ).', 'Brita Elite pitcher filter: 120 gallons, about 6 months (Brita FAQ).', 'Brita faucet filters: 100 gallons, about 4 months (Brita FAQ).', 'Everything else: the gallons and months printed on your cartridge or in its manual. Enter those numbers in the calculator above.']),
   G('Before you buy a filter', ['NSF suggests checking how many gallons a cartridge is rated for and what replacements cost before you choose a system. A cheap housing with short-lived cartridges can cost more each year than a pricier one with long-life cartridges.'])],
  faq=[Q('Should I change filters by time or gallons?', 'Whichever comes first, as the manufacturer states.'),
       Q('Does a filter keep working after its rated capacity?', 'It may still pass water, but certified reduction claims only apply up to the rated capacity.'),
       Q('Can bacteria grow in an old water filter?', 'Yes. NSF warns that filters not changed on schedule can host bacteria and other microorganisms.'),
       Q('How do I know my filter is used up?', 'Slower flow is one clue, and some systems have indicator lights. The safest guide is the gallon and time rating from the maker.')]),

 'tool-hardness-converter.dc.html': dict(guide=[
   G('Quick conversions', items=['1 grain per gallon (gpg) ≈ 17.1 mg/L as calcium carbonate.', 'mg/L and ppm are treated as equal for drinking water.', 'Example (our arithmetic): 171 mg/L ÷ 17.1 = 10 gpg.']),
   G('Which scale to use', ['Softener makers size equipment in grains per gallon. Lab reports and utility reports usually use mg/L. The USGS and WQA scales on this page label the same numbers slightly differently, so compare like with like.']),
   G('More conversions', items=['1 mg/L as CaCO₃ ≈ 0.058 grains per gallon.', '1 mg/L ≈ 0.1 French degrees (°f) and ≈ 0.07 Clark (English) degrees.', '1 mmol/L of hardness = 100 mg/L as CaCO₃ (our arithmetic from the molar mass of calcium carbonate).', 'Iron adjustment for softener settings: softener makers such as GE, Rheem and Morton say to add about 5 gpg for every 1 ppm of clear-water iron.']),
   G('Classification tables differ', ['USGS calls 61 – 120 mg/L moderately hard and over 180 mg/L very hard; the Water Quality Association table used by some extension services adds a “slightly hard” band from about 17 to 60 mg/L; Vermont’s health department calls water hard from 151 mg/L. Always compare a number with the same table.'])],
  faq=[Q('How do I convert mg/L to grains per gallon?', 'Divide mg/L by about 17.1.'),
       Q('What hardness needs a softener?', 'Many owners consider treatment above about 7 gpg (120 mg/L), where scale problems become common.'),
       Q('How do I account for iron when setting a softener?', 'Softener makers commonly say to add about 5 gpg to the hardness setting for each 1 ppm of clear-water iron; check your manual.')]),

 'tool-hardness-map.dc.html': dict(guide=[
   G('Using local data well', items=['On city water, read your utility’s Consumer Confidence Report for your service area.', 'On a private well, only a test of your own water tells you its hardness.', 'Regional maps show patterns, not your house.']),
   G('Next step', ['Once you have a number, convert units with our hardness converter and size a softener with the sizing calculator.']),
   G('How to read a utility’s hardness number', items=['Look for “hardness” or “total hardness” in the water quality report; it may be listed under secondary or unregulated substances.', 'Check the unit: mg/L (or ppm) as calcium carbonate, or grains per gallon.', 'Note the range, not just the average — utilities blending several sources can vary through the year.', 'If the report lists only calcium and magnesium, ask the utility for total hardness.']),
   G('Why maps can be out of date', ['The USGS’s well-known national hardness map is based on mean hardness at river monitoring stations in the 1975 water year. It shows broad patterns — the hardest waters it recorded were in streams in Texas, New Mexico, Kansas, Arizona and southern California — but it is not a measure of today’s tap water anywhere.']),
   G('The USGS hardness classes', ['Most US maps and reports use the US Geological Survey scale, in mg/L as calcium carbonate:'], items=['Soft: 0–60 mg/L.', 'Moderately hard: 61–120 mg/L.', 'Hard: 121–180 mg/L.', 'Very hard: more than 180 mg/L.']),
   G('Turning a map color into grains', ['One grain per gallon equals about 17.1 mg/L, so the “very hard” line of 180 mg/L is about 10.5 grains per gallon (Soquel Creek Water District’s USGS table). Some water-treatment tables split “soft” further at 17.1 mg/L (1 grain), so the same number can carry a different label.'])],
  faq=[Q('Can a map tell me my exact water hardness?', 'No. Use your utility report or test your own water.'),
       Q('Where can I find my water hardness?', 'In your utility’s annual water quality report, by asking the utility, or by testing your own well water.'),
       Q('What counts as hard water?', 'On the USGS scale, 121–180 mg/L as calcium carbonate is hard and above 180 mg/L is very hard.')]),

 'tool-head-loss.dc.html': dict(guide=[
   G('Worked example (our arithmetic)', ['Lifting water 20 ft costs 0.433 × 20 ≈ 8.7 psi of static pressure before any friction loss. Long runs, small pipe and many fittings add friction on top.']),
   G('Reducing pressure loss', items=['Use larger pipe for long runs.', 'Reduce fittings where possible.', 'Replace old galvanized pipe that has narrowed with scale.', 'Check filters and valves for restrictions.']),
   G('Typical C values', ['Design references list these Hazen-Williams roughness values; lower C means more friction:'], items=['PVC and CPVC: 150 (some references use 140).', 'Polyethylene: 140.', 'Copper: 130–140.', 'Galvanized iron: 120.', 'Cast iron, 20 years old: about 89–100.']),
   G('Why old pipe matters', ['C falls as pipe ages and scales. Bentley’s WaterCAD reference shows new cast iron at 130 but about 75–90 after 30 years — the same flow loses far more pressure in old, rough pipe.']),
   G('Why C matters so much (our arithmetic)', ['In the Hazen-Williams formula, head loss scales with C to the power of −1.852. Pipe at C = 100 loses about (150 ÷ 100)^1.852 ≈ 2.1 times as much pressure as smooth pipe at C = 150, at the same flow.']),
   G('Old galvanized pipe', ['Plumbers commonly quote 20–50 years of life for galvanized steel supply pipe. As it scales inside, both C and the open diameter shrink, so the loss grows faster than C alone suggests.'])],
  faq=[Q('How much pressure do I lose per foot of height?', 'About 0.433 psi per foot of vertical rise.'),
       Q('What is the C factor?', 'A Hazen-Williams roughness value; smoother pipe has a higher C and less friction.'),
       Q('What C factor should I use for PEX?', 'Use the value in the pipe maker’s data; many references use about 140–150 for smooth plastic pipe.'),
       Q('Why is pressure low in an old house?', 'Scale inside old galvanized pipe raises friction and narrows the bore; both increase head loss.')]),

 'tool-iron-filter.dc.html': dict(guide=[
   G('Worked example (our arithmetic)', ['A 10-inch tank has a bed area of π × (10 ÷ 12)² ÷ 4 ≈ 0.55 ft². If the media maker lists a service rate of 5 gpm/ft², the tank serves about 0.55 × 5 ≈ 2.7 gpm — check that against your peak flow. Use the media’s published rates, not these round numbers.']),
   G('Why backwash flow matters', ['Backwashing filters need a strong flow to lift and clean the bed. If your well cannot supply the required backwash rate, the filter will foul — a common reason iron filters fail.']),
   G('Published figures for one common media (Birm)', ['Clack’s data sheet for Birm lists a service flow of 3.5 – 5 gpm per square foot, a backwash rate of 10 – 12 gpm per square foot, a bed depth of 30 – 36 inches and freeboard of at least 50% of bed depth. One distributor’s sizing table for a 10 × 54 inch tank with 1.5 ft³ of Birm shows a recommended service flow of about 1.9 gpm and a backwash flow of 4.5 gpm at 40 °F. Notice that backwash flow is more than twice the service flow — size from the backwash number your well can actually deliver.']),
   G('Which method fits your test result', ['Extension guides give rough ranges for combined iron and manganese:'], items=['Water softener: dissolved iron under 5 mg/L, pH above 6.7 and hardness 3 – 20 gpg (Penn State).', 'Phosphate feed: up to 3 mg/L combined; it keeps iron dissolved rather than removing it (Virginia Extension).', 'Oxidizing filter: up to about 15 mg/L combined (Virginia Extension; Connecticut DPH).', 'Oxidation followed by filtration: the most effective option above 10 mg/L combined (Penn State).'])],
  faq=[Q('What size iron filter do I need?', 'One whose bed area meets your peak flow at the media’s service rate, with backwash flow your well can supply.'),
       Q('Do I need a lab test first?', 'Yes — iron, manganese, hydrogen sulfide and pH all change which media works.'),
       Q('How much backwash flow does an iron filter need?', 'It depends on the media and tank size. For Birm, Clack lists 10 – 12 gpm per square foot of bed area — often more than twice the service flow.')]),

 'tool-lifecycle.dc.html': dict(guide=[
   G('Worked example (our arithmetic)', ['A $200 system with $50 installation and two $60 cartridge sets a year costs 250 + (120 × 5) = $850 over five years. Divide by the gallons you treat to get cost per gallon.']),
   G('Costs people forget', items=['Membranes, UV lamps and specialty media.', 'Water and salt used by softeners and RO.', 'Electricity for UV or tankless RO.', 'Professional service visits.']),
   G('Per-gallon cost (our arithmetic)', ['Divide total ownership cost by gallons treated. $850 over five years for a drinking-water filter making 2 gallons a day: 2 × 365 × 5 = 3,650 gallons, so $850 ÷ 3,650 ≈ $0.23 per gallon. A whole-house system treating far more water usually has a much lower per-gallon cost.']),
   G('Use real replacement prices', items=['Look up the current cartridge price from the maker or a retailer, and note the date.', 'Use the rated capacity in gallons, not just the months on the box.', 'If you have heavy sediment or iron, expect shorter life than rated.']),
   G('Count the drain water for RO (our arithmetic)', ['A point-of-use RO system at 20% efficiency making 2 gallons a day sends about 2,920 gallons a year to drain. At a combined water and sewer rate of $10 per 1,000 gallons, that adds about $29 a year — include it in the yearly cost.']),
   G('Install extras that change the total', items=['A bypass valve for servicing a whole-house unit.', 'Pressure gauges before and after the housing.', 'A dedicated faucet or drain saddle for RO.']),
   G('Five-year view in one line', ['Total = purchase + installation + (cartridges per year × price × years) + any extra water or power. Fill in each part with a dated price so you can redo the sum when prices change.']),
   G('Check your inputs', items=['Use the cartridge price from a dated receipt or listing.', 'Use rated gallons, not just months.', 'Rerun the numbers whenever cartridge prices change.'])],
  faq=[Q('Why look at lifecycle cost instead of price?', 'Cheap systems with expensive cartridges can cost more over time.'),
       Q('How do I compare filters with different cartridge lives?', 'Convert everything to cost per year or per gallon over the same number of years.'),
       Q('Should RO drain water count in lifecycle cost?', 'Yes, if you pay for water and sewer; it is usually tens of dollars a year for point-of-use units.')]),

 'tool-maint-planner.dc.html': dict(guide=[
   G('How to use the plan', items=['Tick each system you have.', 'Add the tasks to your calendar with the intervals shown.', 'Write down dates and readings — records make troubleshooting easier.']),
   G('About the intervals', ['Green items follow federal guidance (for example CDC well testing and EPA septic inspection). Blue items follow common manufacturer practice — your manual wins where it differs.']),
   G('Sourced intervals', items=['Well water: test yearly for coliform and nitrate (CDC, extension services).', 'After well disinfection: retest at least 7–10 days later (Kentucky guidance).', 'Septic: inspect about every 3 years; pump typically every 3–5 years (EPA).', 'Pressure tank: check precharge — 2 psi below cut-in, tank empty (Amtrol, Pentair).', 'UV: replace the lamp yearly (most maker manuals).']),
   G('Keep a simple log', ['For each task write the date, the reading (pressure, hardness, sludge depth) and what you changed. Trends show problems earlier than a single reading.']),
   G('What the yearly well checkup covers', items=['Flow test with water level before and during pumping (NGWA).', 'Pump motor: amp load, grounding, line voltage.', 'Pressure tank and pressure switch contact.', 'Cap, casing and sanitary condition.', 'Water test: coliform, nitrate and local concerns.']),
   G('Other dated items', items=['Sump pump backup battery: Angi says even good ones last up to about five years.', 'Sewer scope: before buying an older home, and when drains keep backing up.', 'Water heater: drain and check the anode as the maker directs.'])],
  faq=[Q('What maintenance does a home on a well and septic need?', 'At minimum yearly well water testing and septic inspection about every three years, plus your equipment makers’ schedules.'),
       Q('How often should a septic tank be pumped?', 'EPA says typically every 3–5 years, with inspection about every 3; measured sludge depth decides.'),
       Q('How long does a sump pump backup battery last?', 'Angi says even a high-quality backup battery is meant to last up to about five years.')]),

 'tool-peak-flow.dc.html': dict(guide=[
   G('Worked example (our arithmetic)', ['If a shower (2.5 gpm), kitchen faucet (1.5 gpm) and washing machine (3 gpm) can run together, peak flow = 2.5 + 1.5 + 3 = 7 gpm. Use the flow ratings on your own fixtures.']),
   G('Where peak flow is used', items=['Sizing whole-house filters, softeners and UV units.', 'Choosing pipe size.', 'Checking whether a well pump can keep up.']),
   G('A rule of thumb from the trade', ['The Driller describes a common rule for single-family homes: system capacity in gpm about equal to the number of fixtures served. Use it as a cross-check against your fixture-by-fixture total.']),
   G('Rated flows to enter', items=['Showerhead: up to 2.5 gpm (2.0 gpm WaterSense).', 'Kitchen faucet: up to 2.2 gpm.', 'Bathroom faucet: up to 2.2 gpm (1.5 gpm WaterSense).', 'Washer and outdoor taps: check the appliance manual or measure with a bucket.']),
   G('Matching the pump and tank', ['Pentair’s WellMate sheet sizes a pressure tank from pump flow: pump gpm × minimum run time ÷ drawdown multiplier. Our arithmetic: at 10 gpm and a one-minute run, you need about 10 gallons of drawdown.']),
   G('Matching a filter', items=['Check the rated service flow on the filter’s data sheet.', 'Pick a unit rated at or above your peak flow.', 'An undersized filter shows up as a pressure drop when two showers run.'])],
  faq=[Q('Should I add every fixture in the house?', 'No — only the ones that realistically run at the same time.'),
       Q('What is a normal peak flow for a house?', 'It depends on fixtures that run together; one trade rule sets it near one gpm per fixture.'),
       Q('Why does peak flow matter for a water filter?', 'A filter rated below your peak flow will cut pressure when several fixtures run.')]),

 'tool-risk.dc.html': dict(guide=[
   G('How the priorities are set', ['Known lead sources come first, then the age of your plumbing, then the source of your water. Each item shows why it was added so you can decide what to test.']),
   G('After you test', items=['Use a certified lab for results you will act on.', 'Read results with our report analyzer.', 'Retest after any treatment is installed.']),
   G('Tests most often recommended for private wells', items=['Coliform bacteria and nitrate every year (CDC, University of Nebraska–Lincoln).', 'Arsenic, especially in known high-arsenic areas — New Jersey recommends it for all Piedmont-region wells.', 'Lead when pipes or fixtures may contain it.', 'After flooding, well work or a change in taste, color or smell.']),
   G('Why nitrate deserves attention', ['Oregon State University Extension reports that about 1 in 5 households using private wells have nitrate above the level allowed in public supplies. Nitrate has no taste or smell, so only a test shows it.']),
   G('What NGWA asks well owners to test', ['NGWA’s annual inspection list includes a water test for coliform bacteria, nitrate, PFAS where relevant, and anything else of local concern. It also advises testing whenever taste, odor or appearance changes.']),
   G('Nuisance versus health', ['Hardness, iron and some odors are mainly nuisances; a St. Lawrence County public health sheet notes hard water has no known adverse health effects. Bacteria, nitrate, arsenic and lead are health concerns. The tool ranks health items first for that reason.'])],
  faq=[Q('Is this a diagnosis of my water?', 'No. It is a list of testing priorities; only a lab test shows what is in your water.'),
       Q('How often should well water be tested?', 'At least yearly for coliform bacteria and nitrate, plus other contaminants common in your area.'),
       Q('Is hard water a health risk?', 'Public health sources describe hardness as a nuisance with no known adverse health effects; test for health contaminants separately.')]),

 'tool-salt.dc.html': dict(guide=[
   G('Worked example (our arithmetic)', ['A 32,000-grain softener holds about 32,000 ÷ 32,000 = 1 ft³ of resin. At a salt dose of 6 lb per ft³, each regeneration uses about 6 lb of salt. Lower doses save salt but give less capacity per regeneration.']),
   G('Cutting salt use', items=['Use a demand-initiated (metered) valve.', 'Set hardness to a recent test, adding iron compensation only if your dealer recommends it.', 'Fix leaks and running toilets.', 'Bypass outdoor taps.']),
   G('Why a lower salt dose is more efficient', ['Using the calculator’s resin figures: at 6 lb per ft³, a cubic foot regains about 20,000 grains, or about 3,333 grains per pound of salt. At 15 lb per ft³ it regains about 30,000 grains, only 2,000 grains per pound (our arithmetic). NSF/ANSI 44 counts a softener as efficiency-rated only if it delivers at least 3,350 grains per pound of salt, so efficient softeners regenerate more often with smaller doses.']),
   G('Signs your softener uses too much salt', items=['More than one 40-lb bag a month for an ordinary household — the Nine Mile Creek Watershed District in Minnesota suggests that may be a sign to upgrade.', 'A timer-based valve that regenerates on a schedule whatever you use; the University of Minnesota Water Resources Center recommends demand-initiated valves.', 'A hardness setting higher than your latest test.', 'A softener on water your utility already softens — check your water quality report first.']),
   G('Potassium chloride instead of salt', ['The Minnesota Department of Health lists potassium chloride as an alternative to sodium chloride for people who want less sodium in softened water. It usually costs more per bag; follow your valve manual for the settings to use with it.'])],
  faq=[Q('How much salt does a water softener use per month?', 'It depends on hardness, water use and the salt dose setting — this calculator estimates it from your numbers.'),
       Q('Is one bag of salt a month normal?', 'For many households it is near the upper end. A Minnesota watershed district suggests more than one 40-lb bag a month may mean an upgrade or a settings check is due.'),
       Q('Can I use potassium chloride in my softener?', 'Yes, in most softeners. It avoids adding sodium but costs more; check the manual for the dose setting.')]),

 'tool-septic-planner.dc.html': dict(guide=[
   G('Building your schedule', items=['Enter the dates of your last inspection and pumping.', 'Add components like pumps, alarms or effluent filters.', 'Save the dates in your calendar and keep service reports.']),
   G('Why inspection is separate from pumping', ['EPA recommends inspection at least every three years. The inspector measures sludge and scum, and that measurement — not the calendar — decides when to pump.']),
   G('Systems with pumps or alarms need more', ['EPA says alternative systems with electrical float switches, pumps or other mechanical parts should generally be inspected once a year, and that a service contract is important for them. Some states go further: Washington requires gravity systems to be inspected at least every three years and all other system types at least once a year. Check your county’s rules and enter the shorter interval.']),
   G('Cut the load between visits', items=['Fix running toilets and dripping faucets — every gallon used ends up in the tank.', 'EPA notes toilets are 25 to 30 percent of household water use; older toilets use 3.5 to 5 gallons a flush, high-efficiency ones 1.6 gallons or less.', 'Spread laundry through the week instead of doing many loads in one day.', 'Keep wipes, grease and chemicals out of drains.', 'Keep cars, sheds and roof runoff off the drain field.']),
   G('Records worth keeping', items=['Each pumping date with measured sludge and scum depths.', 'Inspection reports and any repairs.', 'Pump, float and alarm service for alternative systems.', 'The permit and as-built drawing showing where the tank and field are. Buyers and inspectors ask for these.'])],
  faq=[Q('How often should a septic system be inspected?', 'EPA recommends at least every three years; alternative systems with pumps, float switches or mechanical parts generally once a year.'),
       Q('How often should a septic tank be pumped?', 'EPA says household tanks are typically pumped every three to five years, but the measured sludge and scum level should decide.'),
       Q('What is the best way to make a septic system last?', 'Regular inspection and pumping, using less water, keeping harmful waste out of drains and protecting the drain field.')]),

 'tool-septic-pumping.dc.html': dict(guide=[
   G('Worked example (our arithmetic)', ['A 1,000-gallon tank with 4 people has an occupancy ratio of 4 ÷ (1,000 ÷ 1,000) = 4, which falls in the 2–3 year planning band. With a garbage disposal, the band shortens to 1–2 years.']),
   G('What really sets the schedule', items=['Measured sludge and scum depth at inspection.', 'Water use and leaks.', 'What goes down the drains.', 'System type and local rules.']),
   G('Cross-check with a university table', ['New Mexico State University Extension publishes estimated pumping intervals for year-round homes. For a 1,000-gallon tank it lists 12 years for 1 person, 6 for 2, 4 for 3, 3 for 4 and 2 for 5. For a 1,500-gallon tank: 19, 9, 6, 4 and 3 years. NMSU adds that a garbage disposal means pumping more often. If this calculator and the table disagree for your home, use the shorter interval until a pumper has measured your tank.']),
   G('Turn the estimate into a measured schedule', items=['At the next pumping, ask the company to record scum and sludge depth and the gallons removed.', 'Keep every receipt — Oregon State University Extension recommends pumping records to set the next interval.', 'If the tank was far from full, stretch the next interval; if it was near full, shorten it.', 'Remember that pumping is not an inspection; baffles, filter and drain field need checking too.']),
   G('Timing the visit', items=['Avoid pumping while the yard is flooded or waterlogged — EPA warns silt can enter the tank and a nearly empty tank can float in saturated soil.', 'Many people schedule before winter so frozen ground does not get in the way of an emergency call.'])],
  faq=[Q('How often should a 1,000-gallon septic tank be pumped?', 'EPA says typically every three to five years; heavy use can need it sooner. Inspection decides.'),
       Q('How often does a family of four need to pump a 1,000-gallon tank?', 'NMSU Extension estimates about every 3 years for year-round use, sooner with a garbage disposal.'),
       Q('Can I pump my septic tank after a flood?', 'Wait until the soil dries. EPA warns that pumping in saturated soil can let silt in and float the tank.')]),

 'tool-septic-size.dc.html': dict(guide=[
   G('How sizing works', ['Codes start from bedrooms because they predict how many people a home can hold. The calculator multiplies bedrooms by a flow per bedroom, then applies detention time and compares the result with the code minimum.']),
   G('Check with your health department', items=['Minimum tank sizes vary by state and county.', 'Some areas require two-compartment tanks or effluent filters.', 'Additions that add bedrooms can require a larger tank.']),
   G('One state’s table: Minnesota', ['Minnesota’s septic rule (7080.1930) sets minimum liquid capacities by bedrooms:'], items=['3 bedrooms or fewer: 1,000 gallons.', '4 or 5 bedrooms: 1,500 gallons.', '6 or 7 bedrooms: 2,000 gallons.', '8 or 9 bedrooms: 2,500 gallons; above nine, add 250 gallons per extra bedroom.', 'A garbage disposal, or a pump sending sewage from the house to the tank, raises the minimum by at least 50%.']),
   G('Why the tank size also sets the pumping schedule', ['Ohio State University Extension publishes estimated pumping intervals by tank size and household. A 1,000-gallon tank serving two people may go about 5.9 years between pumpings, but the same tank serving six people about 1.5 years. Larger tanks stretch the interval — one more reason to size up when the code allows.']),
   G('Tank size and how often you pump', ['Ohio State University Extension (AEX-740) estimates that a 1,000-gallon tank needs pumping about every 5.9 years for 2 people, 2.6 years for 4 and 1.5 years for 6. A larger tank stretches the interval for the same household.']),
   G('Before you add a bedroom', items=['Ask the health department whether the addition triggers a tank or drain field review.', 'Have the existing tank inspected and measured.', 'Get the as-built drawing so the designer knows what is in the ground.'])],
  faq=[Q('What size septic tank do I need for 3 bedrooms?', 'Many states set about 1,000 gallons as the minimum for three bedrooms, but your local code decides.'),
       Q('Does a garbage disposal change septic tank size?', 'Often. Minnesota, for example, requires at least 50% more capacity when a garbage disposal is installed.'),
       Q('Does a bigger septic tank mean less pumping?', 'Yes, for the same household. Ohio State’s table shows how tank size and people change the interval.')]),

 'tool-storage.dc.html': dict(guide=[
   G('Worked example (our arithmetic)', ['A well recovering 2 gpm supplies 2 × 60 × 2 = 240 gallons over a 2-hour peak. If the household uses 400 gallons in that window, the shortfall is 160 gallons; add a 100-gallon reserve for 260 gallons of storage.']),
   G('Storage system basics', items=['Use a tank rated for potable water (NSF/ANSI 61).', 'Add a booster pump and pressure tank after storage.', 'Screen vents and overflows; keep hatches sealed.']),
   G('Count the well’s own storage (our arithmetic)', ['A 6-inch well holds about 1.4–1.5 gallons per foot. The Driller works through a case: static level 30 ft and pumping level 70 ft leave 40 ft × 1.4 = 56 gallons available. Subtract that from the tank size you need.']),
   G('Daily supply versus peak', ['A 1 gpm well supplies 1,440 gallons in 24 hours (our arithmetic). Most low-yield problems are about peak hours, not the daily total — which is why storage, not a bigger pump, is usually the fix.']),
   G('Days of storage (our arithmetic)', ['EPA WaterSense cites about 82 gallons per person per day at home. For 4 people that is about 328 gallons a day, so a 500-gallon tank covers roughly a day and a half if the well stopped.']),
   G('Keep stored water safe', items=['Use a covered tank made for drinking water.', 'Screen vents and overflows against insects and animals.', 'Test the water after any tank or well work.', 'Clean and disinfect the tank as its maker directs.'])],
  faq=[Q('How big a storage tank does a low-yield well need?', 'Enough to cover the gap between peak use and what the well supplies in that time, plus a reserve.'),
       Q('Does a slow well always need a storage tank?', 'Not always. If water stored in the casing covers your peak use, a tank may not be needed.'),
       Q('How much storage does a family need?', 'Start from daily use — about 82 gallons per person per EPA WaterSense — and the peak hours your well cannot meet.')]),

 'tool-tco.dc.html': dict(guide=[
   G('Worked example (our arithmetic)', ['Two people drinking 1 gallon each per day use 2 × 1 × 365 = 730 gallons a year. A pitcher filter rated 40 gallons would need 730 ÷ 40 = 18.25, rounded up to 19 filters a year.']),
   G('What to include', items=['Bottled water price per gallon you actually pay.', 'Filter or cartridge price and rated gallons.', 'Any install cost for under-sink systems.']),
   G('Break-even (our arithmetic)', ['If bottled water costs $X per gallon and a filter costs $Y per gallon including cartridges, the filter saves (X − Y) per gallon. Divide the filter’s purchase price by that saving to get gallons to break even. Enter prices you actually pay — they vary widely by store and size.']),
   G('What each option is checked against', items=['Bottled water is regulated by the FDA as a food.', 'Public tap water is regulated by EPA standards.', 'A filter’s claims are only as good as its NSF/ANSI certification for the contaminants you care about.']),
   G('A household example (our arithmetic)', ['If a household drinks 1 gallon a day, that is 365 gallons a year. Multiply by what you actually pay per gallon of bottled water, then compare with the filter’s purchase price plus a year of cartridges.']),
   G('Costs that are easy to miss', items=['Trips to buy and return bottles.', 'Storage space and plastic waste.', 'Delivery fees and cooler rental.', 'Cartridge changes skipped, which make a filter less effective.']),
   G('When bottled water still makes sense', items=['Short-term while a well is being treated or retested.', 'After a boil-water notice or flood, until testing clears the supply.', 'When a filter is not certified for the contaminant you are worried about.'])],
  faq=[Q('Is a water filter cheaper than bottled water?', 'Usually over time, but enter your own prices — the tool shows the break-even.'),
       Q('Does bottled water have to meet the same standards as tap water?', 'It is regulated by FDA rather than EPA; check the brand’s quality report if you rely on it.'),
       Q('How do I find my break-even?', 'Divide the filter’s price by the saving per gallon, using prices you actually pay.')]),

 'tool-uv-sizing.dc.html': dict(guide=[
   G('Sizing in two checks', items=['Choose a unit rated at or above your peak flow at the Class A dose.', 'Make sure water meets the maker’s pretreatment limits (iron, manganese, hardness, turbidity, UVT).']),
   G('Why pretreatment matters', ['UV light must reach every microbe. Particles, iron and scale on the quartz sleeve shield microbes and cut the dose, so the system can pass unsafe water while appearing to run normally.']),
   G('Typical pretreatment limits from maker manuals', ['Several residential UV manuals (VIQUA and others) list the same water limits for their rated dose. Test for each before you size:'], items=['Iron: below 0.3 mg/L.', 'Manganese: below 0.05 mg/L.', 'Hardness: below 7 grains per gallon (120 mg/L); above that, the manuals say to soften.', 'Turbidity: below 1 NTU.', 'Tannins: below 0.1 mg/L.', 'UV transmittance (UVT): above 75% for most models; some makers require 85%.']),
   G('Upkeep that keeps the dose', items=['Replace the lamp every year — manuals rate lamps for about 9,000 hours, and output fades before the lamp goes dark.', 'Clean the quartz sleeve when you change the lamp, more often on hard water.', 'Change the sediment prefilter on schedule.', 'Disinfect the plumbing after installing UV, and test for bacteria afterward.'])],
  faq=[Q('What size UV system do I need?', 'One rated for your peak flow at an NSF/ANSI 55 Class A dose, with water pretreated to the maker’s limits.'),
       Q('Does UV work with hard water?', 'Most manuals say hardness should be under 7 grains per gallon; above that, soften the water first so scale does not coat the sleeve.'),
       Q('How often should a UV lamp be replaced?', 'Every year, per most maker manuals, even if it still lights.')]),

 'tool-water-usage.dc.html': dict(guide=[
   G('Worked example (our arithmetic)', ['Two 8-minute showers a day at 2.0 gpm use 2 × 8 × 2.0 = 32 gallons a day, or about 32 × 30.4 ≈ 973 gallons a month.']),
   G('Where the number is used', items=['Softener sizing and salt estimates.', 'Septic pumping planning.', 'Well and storage sizing.', 'Spotting leaks when your bill jumps.']),
   G('National benchmarks', ['EPA WaterSense says the average American family uses more than 300 gallons a day at home, about 70% of it indoors, and that each American uses about 82 gallons a day at home (citing USGS). Compare your total with these only as a sanity check.']),
   G('Fixture flow limits you can enter', items=['Showerheads: federal maximum 2.5 gpm; WaterSense-labeled 2.0 gpm or less.', 'Faucets: federal maximum 2.2 gpm; WaterSense bathroom faucets 1.5 gpm or less.', 'Toilets: 1.6 gallons per flush standard; WaterSense 1.28 or less.', 'Check the marking on your own fixtures — older ones can use more.']),
   G('From gallons to a bill (our arithmetic)', ['Multiply yearly gallons by your combined water and sewer rate. 300 gallons a day is about 109,500 gallons a year; at a rate of $10 per 1,000 gallons, that is about $1,095. Use the rate printed on your own bill.']),
   G('On a septic system', ['Many drain field designs start from about 150 gallons per day per bedroom, as used in University of Wisconsin loading research. If your daily total runs well above your design flow, the field is working harder than planned.'])],
  faq=[Q('How much water does a household use per day?', 'It varies widely with people, fixtures and habits — enter your own uses for a realistic number.'),
       Q('How much water does one person use per day?', 'EPA WaterSense cites about 82 gallons per person per day at home.'),
       Q('Why does water use matter for a septic system?', 'Every gallon used goes through the tank and drain field; steady overuse shortens drain field life.')]),

 'tool-well-cost.dc.html': dict(guide=[
   G('How to use the estimate', items=['Get per-foot rates and fixed prices from written quotes.', 'Enter the depth range the driller expects.', 'Add pump, tank, permit and water test lines.', 'Compare quotes on the same items.']),
   G('Why totals vary', ['Depth, geology, casing length and pump size drive most of the cost. A dry or low-yield hole can change the plan, so ask each driller how they handle it.']),
   G('Published per-foot figures to sanity-check quotes (checked Dec 17, 2026)', items=['Angi: residential wells about $25 – $65 per foot; average total about $5,500, ranging from about $1,800 to $24,500.', 'HomeGuide: $15 – $25 per foot for drilling alone, $25 – $61 per foot for a complete installation; average total $3,750 – $15,300.', 'HomeAdvisor: casing alone for a 100-ft well about $3,550 with 4-inch PVC or $6,120 with 6-inch steel.'], ),
   G('Questions to ask every driller', items=['Is the per-foot price for drilling only, or does it include casing, grout and the well cap?', 'What do you charge if you hit rock, and at what depth do you expect it?', 'What happens and what do I pay if the hole is dry or low-yield?', 'Who pulls the permit and files the well log with the state?', 'Is a water test included at the end?']),
   G('After the well is drilled: yearly upkeep', ['NGWA recommends a yearly checkup by a licensed or certified contractor: a flow test with water levels, pump motor checks, pressure tank and switch, and a water test for bacteria, nitrate and local concerns. Budget for it alongside the drilling price.']),
   G('Put these in the written contract', items=['NGWA lists liability insurance and a statement that work meets local and state rules.', 'A per-foot price and the depth at which the driller must call you.', 'What you pay if the hole is dry or low-yield.', 'Who files the well log with the state.'])],
  faq=[Q('Does this calculator know well prices in my area?', 'No — it adds up the rates you enter. Use local written quotes or our sourced well drilling cost guide.'),
       Q('How much does it cost per foot to drill a well?', 'Angi lists about $25 to $65 per foot for residential wells (checked Dec 17, 2026); HomeGuide lists $15 to $25 per foot for drilling alone.'),
       Q('What should a well drilling contract include?', 'Insurance, code compliance, per-foot price, a depth limit, dry-hole terms and who files the well log.')]),

 'tool-well-pump.dc.html': dict(guide=[
   G('Worked example (our arithmetic)', ['Pumping water level 100 ft + 10 ft rise to the tank + 15 ft friction + 50 psi × 2.31 (115.5 ft) gives total dynamic head ≈ 240.5 ft. At 10 GPM, water horsepower = 10 × 240.5 ÷ 3,960 ≈ 0.61 hp before efficiency.']),
   G('From horsepower to a real pump', items=['Pick a pump whose curve delivers your GPM at your TDH.', 'Do not exceed your well’s sustainable yield.', 'Match the pressure tank drawdown to minimum run time.']),
   G('How much flow do you need?', ['The Water Systems Council’s simple rule is to count every fixture and faucet in the house; the count is roughly the gallons per minute the pump should supply at peak. A second method uses the water a household draws in a seven-minute peak, such as showers and a washing machine at once. Both give similar results.']),
   G('When the well cannot keep up', items=['Never install a pump that can deliver more than the well’s sustainable yield; it can pull the water level down to the pump.', 'If peak demand is higher than the yield, size the pump to the well and add storage — a larger pressure tank or a storage tank with a booster pump.', 'New York’s health department uses about 110 gallons per day per bedroom to estimate daily household use (our arithmetic: about 330 gallons a day for three bedrooms).'])],
  faq=[Q('What horsepower well pump do I need?', 'Calculate total dynamic head and required flow, then read the maker’s pump curve.'),
       Q('What is total dynamic head?', 'Lift from the pumping water level, plus elevation, friction and pressure head.'),
       Q('How many GPM does a house need from a well?', 'A common rule is about 1 gallon per minute for each fixture and faucet in the house, but never more than the well can sustain.')]),

 'tool-well-testing.dc.html': dict(guide=[
   G('The baseline every year', ['CDC recommends testing private wells every year for total coliform bacteria, nitrate, total dissolved solids and pH. The planner adds tests based on your answers and shows the reason for each.']),
   G('Make results count', items=['Use a state-certified lab.', 'Follow the lab’s bottle and timing instructions.', 'Keep results to compare year to year.', 'Check your state page for local programs and free tests.']),
   G('When to test right away', ['EPA says to test immediately — not wait for the yearly test — when:'], items=[
     'There are known groundwater or drinking water problems in your area.',
     'Conditions near the well change: flooding, land disturbance, new construction or industrial activity.',
     'Any part of the well system is replaced or repaired.',
     'The water changes in taste, odor or color.']),
   G('Test more often if', items=['Small children, older adults, or pregnant or nursing people live in the home (EPA).', 'Someone in the home has an unexplained illness, or neighbors find a contaminant (WellCare).', 'A chemical or fuel spill happens near the well (WellCare).']),
   G('Collecting a sample the right way', ['Always follow the lab’s own instructions first — bottles, holding times and preservatives differ by test. The general steps from the Water Systems Council’s WellCare program:'], items=[
     'Use the cold-water tap the lab asks for, often the kitchen sink.',
     'Remove the aerator if the test calls for it.',
     'Disinfect the faucet tip and wait a few minutes.',
     'Run the water about 5 minutes, or until the well pump starts, so the sample comes from the well and not the pipes.',
     'Lower the flow and fill the bottle without touching the inside of the bottle or cap.',
     'Seal it and get it to the lab within the time the lab gives you.']),
   G('Where to get the test', items=['Only use laboratories certified for drinking water testing (EPA).', 'Your local health department may offer free private well testing (EPA).', 'Some states run their own programs — for example, Iowa’s Private Well Grants Program offers free testing for a set list of contaminants. Your state page lists what is available near you.']),
   G('If a result comes back high', items=['Positive for coliform bacteria: do not drink the water untreated, contact your health department, and retest after the well is disinfected and the cause is fixed.', 'Nitrate above EPA’s limit of 10 mg/L (as nitrogen): do not use the water for infant formula and talk to your health department about next steps.', 'Anything above a health limit: retest with a certified lab before buying treatment, then choose equipment certified for that contaminant.'])],
  faq=[Q('What should I test my well water for?', 'At least yearly coliform bacteria, nitrate, TDS and pH, plus local concerns like arsenic, uranium or radon.'),
       Q('When should I test my well water right away?', 'After flooding, nearby construction or land disturbance, any well repair, or a change in taste, odor or color (EPA).'),
       Q('Can I use a home test kit instead of a lab?', 'EPA advises using laboratories certified for drinking water testing; home kits can screen, but a certified lab result is what to act on.'),
       Q('How do I take a well water sample?', 'Use the lab’s bottle, disinfect the faucet, run the water about 5 minutes, and fill the bottle without touching the inside.')]),

 'tool-well-yield.dc.html': dict(guide=[
   G('Worked example (our arithmetic)', ['Static level 50 ft and pumping level 90 ft give 40 ft of drawdown. Pumping 8 gpm, specific capacity = 8 ÷ 40 = 0.2 gpm per foot. If the level recovers 30 ft in your test window, recovery = 30 ÷ 40 = 75%.']),
   G('Reading the result', items=['Low specific capacity or slow recovery suggests storage may help.', 'Compare with your well log’s original yield test.', 'A contractor’s yield test is the reliable measurement.']),
   G('What yield a household needs', ['New York State’s Department of Health fact sheet uses about 110 gallons per bedroom per day for a household with moderate use, and says a well that reliably yields 5 gpm should meet peak and daily needs for most homes. Lower-yield wells can still work with added storage.']),
   G('Water stored in the casing', ['The same fact sheet says a typical 6-inch well holds about 1.5 gallons per foot of casing. Our arithmetic: 60 ft of water above the pump × 1.5 = about 90 gallons on hand before the well itself must supply more.']),
   G('How yield is checked at a yearly service', ['NGWA’s annual inspection list starts with a flow test to find system output, with the water level checked before and during pumping. Ask your contractor for those numbers so you can compare them year to year.']),
   G('Signs yield may be dropping', items=['Pressure falls during long showers or irrigation.', 'Air or sputtering at taps after heavy use.', 'The pump runs longer to refill the tank.', 'Cloudy or sandy water after long pumping.'])],
  faq=[Q('What is a good well recovery rate?', 'It depends on your household demand; compare recovery with peak use or add storage.'),
       Q('Is a 2 gpm well enough for a house?', 'Over a day it supplies a lot (2 × 1,440 = 2,880 gallons by our arithmetic), but peak demand may need storage. New York’s guidance treats 5 gpm as enough for most homes without it.'),
       Q('Can well yield change over time?', 'Yes. Drought, nearby wells and screen clogging can change it; a yearly flow test shows the trend.')]),
}
