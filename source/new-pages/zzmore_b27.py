# Depth pass 27 (Dec 17, 2026) — 19 cost pages + 11 water-quality/product pages.
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, OL, TB, CO, Q = Z.H, Z.P, Z.UL, Z.OL, Z.TB, Z.CO, Z.Q

C17 = 'checked Dec 17, 2026'
PRICE = CO('info', 'About the prices:', 'national figures published by the cost-data sites named (' + C17 + '), not quotes we collected. Access, depth, local labor rates and permits change the total.')
USDA504 = TB(['USDA Section 504 (July 2026 program summary)', 'Terms'], [
   ['Repair loan', 'Up to $40,000 outstanding; 1% fixed; 20-year term; very-low-income owners in eligible rural areas'],
   ['Repair grant', 'Up to $10,000 lifetime; owner must be 62 or older; must remove a health or safety hazard'],
   ['Combined', 'Loans and grants can be combined; grant repaid if the home is sold within 3 years']])
SEPTIC_SAFETY = CO('warn', 'Safety:', 'never open, enter or lean into a septic tank. Sewer gases can kill within minutes.')

MORE = {
 # ============ COST PAGES ============
 'cost-sewer-camera.dc.html': dict(blocks=[
   H('Some cities require a sewer inspection before sale'),
   P('A camera inspection is sometimes a legal step, not an option. In parts of the East Bay in California, a regional ordinance run by EBMUD requires a Compliance Certificate showing the private sewer lateral is leak-free when certain triggers apply, including sale.'),
   TB(['Program', 'Rule (from the agency)'], [
      ['EBMUD regional PSL ordinance', 'Certificate needed on triggers such as sale; buyer and seller negotiate who pays'],
      ['Oro Loma Sanitary District', 'From August 1, 2026, a valid certificate is required before transfer of title'],
      ['Morgan Hill, CA', 'Applies to properties more than 15 years old'],
      ['Emeryville, CA', 'Exemption possible if the lateral was fully replaced in the past 10 years'],
      ['Pinole, CA', 'A certificate is good for 10 years unless conditions change']]),
   P('EBMUD’s published fee guide shows a $270 Compliance Certificate fee that covers observing one lateral’s verification test (' + C17 + '). Repairs, if the test fails, are separate.'),
   H('Make the recording useful'),
   UL('Ask for the video file and a written report with footage distances to each defect.', 'Ask the operator to locate and mark the line at any defect, so a repair quote is precise.', 'Keep the recording — it helps price a repair and shows a later buyer the line’s condition.'),
   PRICE,
  ], faq_add=[
   Q('Is a sewer camera inspection required when selling a house?', 'In some places, yes. Several East Bay, California cities require a leak-free lateral certificate on sale under EBMUD’s ordinance.'),
   Q('What should a sewer camera report include?', 'The video file, footage distances to defects, and locate marks at problem spots.')],
  sources_add=['EBMUD — Private sewer lateral program and fee guide', 'Oro Loma Sanitary District — Private sewer lateral inspection program', 'City of Morgan Hill — Utility inspection at property sale', 'City of Emeryville — Sewer lateral permit', 'City of Pinole — Sanitary sewer lateral']),

 'cost-hydro-jetting.dc.html': dict(blocks=[
   H('When jetting is the wrong tool'),
   P('Angi notes some very old or weak pipes cannot tolerate jetting pressure, which is why a camera inspection should come first. Plumbing contractors describe the same pattern by material:'),
   TB(['Pipe', 'Typical guidance'], [
      ['PVC, ABS', 'Generally suitable at standard pressures'],
      ['Cast iron, sound', 'Usually suitable; jetting removes interior scale'],
      ['Cast iron, corroded thin', 'Inspect first; may be a replacement job'],
      ['Clay with separated joints', 'Inspect first; pressure can worsen damage'],
      ['Orangeburg (1940s–1970s homes)', 'Usually a replacement conversation, not jetting']]),
   P('These are industry rules of thumb from contractors, not a standard. The decision should rest on what the camera shows.'),
   H('A red flag in quotes'),
   UL('A contractor who insists on jetting an old clay, cast iron or Orangeburg line without camera evidence.', 'A price with no mention of nozzle type, footage cleaned or a follow-up camera pass.', 'A recurring-service contract for roots without discussing a permanent repair.'),
   H('Worked example (our arithmetic)'),
   P('If roots return yearly and each jetting visit costs $475 (Angi’s 2026 average), ten years of jetting is about $4,750 — useful to compare against a one-time lining or replacement quote.'),
   PRICE,
  ], faq_add=[
   Q('Can hydro jetting damage old pipes?', 'Yes. Angi says very old or weak pipes may not tolerate the pressure; a camera inspection should come first.'),
   Q('Is jetting safe for cast iron?', 'Sound cast iron usually is, per contractors; thin, corroded cast iron should be inspected first and may need replacement.')],
  sources_add=['Angi — What is hydro jetting and when do you need it?', 'Angi — Hydro jetting cost']),

 'cost-well-inspection.dc.html': dict(blocks=[
   H('Published prices by package'),
   TB(['Service', 'HomeGuide range (' + C17 + ')'], [
      ['Well inspection', '$250–$550'], ['Well water testing', '$100–$350'], ['Inspection plus water testing', '$350–$900'],
      ['Well and septic, same visit', '$400–$650'], ['Home and well inspection', '$400–$830']]),
   P('Thumbtack reports a national average of $125 for a water-testing add-on to a home inspection.'),
   H('What mortgage programs ask for'),
   P('HUD guidance says that where there are no adequate local or state standards for private wells, water must be tested for lead and acute contaminants including nitrate, nitrite and total and fecal coliform, judged against EPA MCLs. Iowa’s State Hygienic Laboratory summarizes FHA/VA testing as total coliform plus E. coli, lead, nitrate and nitrite. Your lender and state may add more.'),
   H('Keep the cost down'),
   UL('Book well and septic inspections together.', 'Order the lender’s required panel first; add arsenic, uranium or PFAS only where they occur locally.', 'Use a state-certified lab so results are accepted.'),
   PRICE,
  ], faq_add=[
   Q('What tests does an FHA loan require for a private well?', 'Typically total coliform/E. coli, nitrate, nitrite and lead, unless local or state rules require more.'),
   Q('How much does a well inspection with water testing cost?', 'HomeGuide lists $350–$900 (checked Dec 17, 2026).')],
  sources_add=['HomeGuide — Well inspection cost', 'Thumbtack — Well inspection cost', 'HUD — Mortgagee guidance on private well water testing', 'University of Iowa State Hygienic Laboratory — Homebuyer’s guide to private well water']),

 'cost-pressure-tank.dc.html': dict(blocks=[
   H('Published prices by tank type'),
   TB(['Item', 'Published range', 'Source (' + C17 + ')'], [
      ['Replacement, normal range', '$300–$700', 'Angi'],
      ['Replacement, tank plus labor', '$800–$1,500; about $1,000 average', 'HomeGuide'],
      ['Diaphragm tank', '$200–$2,500', 'Angi'], ['Bladder tank', '$150–$1,500', 'Angi'],
      ['Capacity', '$10–$15 per gallon', 'Angi'], ['Labor', '$125–$200', 'Angi']]),
   P('The two sites measure different things — Angi’s normal range leans on smaller tanks, HomeGuide’s on a tank plus professional installation — which is why the totals differ.'),
   H('Worked example (our arithmetic)'),
   P('A 32-gallon tank at Angi’s $10–$15 per gallon is about $320–$480 for the tank, plus $125–$200 labor: roughly $445–$680 before fittings, gauge or a new tank tee.'),
   H('How long tanks last — sources disagree'),
   TB(['Source', 'Lifespan'], [['University of Maryland Extension', 'Bladder tanks: about 5–7 years on average'], ['HomeAdvisor', 'About 7–10 years'], ['Angi', 'About 15 years average; cheap tanks may last 5, larger high-quality tanks up to 30']]),
   PRICE,
  ], faq_add=[
   Q('How much does it cost to replace a well pressure tank?', 'Angi lists $300–$700 normally; HomeGuide lists $800–$1,500 for tank plus installation (checked Dec 17, 2026).'),
   Q('How long does a well pressure tank last?', 'Estimates range from 5–7 years (University of Maryland Extension) to about 15 years (Angi).')],
  sources_add=['Angi — Well pressure tank replacement cost', 'HomeGuide — Cost to replace a well pressure tank', 'University of Maryland Extension — Troubleshooting bladder pressure tanks', 'HomeAdvisor — Well pump install or replace']),

 'cost-slab-leak.dc.html': dict(blocks=[
   H('What insurance usually pays — and does not'),
   TB(['Cost', 'Typical homeowners policy treatment'], [
      ['Tearing out and restoring the slab to reach a sudden leak', 'Often covered when the cause is a covered peril'],
      ['Water damage to floors, walls and belongings from a sudden leak', 'Often covered'],
      ['Repairing or replacing the leaking pipe itself', 'Usually not covered'],
      ['Gradual leaks, corrosion, wear and tear', 'Usually not covered']]),
   P('Angi says most policies cover only “sudden and unexpected” damage, and that damage from wear, maintenance issues or negligence may be excluded. Policygenius and Country Financial describe the same split: access and resulting damage may be paid, the pipe repair is not. Your policy wording decides.'),
   H('Home warranties work the other way'),
   P('ConsumerAffairs notes home warranties may cover worn-out pipes but often exclude access work and water damage — the opposite gap from insurance.'),
   H('Before you file'),
   UL('Photograph damage and keep the leak-detection report.', 'Compare the claim amount with your deductible (Angi’s advice).', 'Ask the adjuster specifically about tear-out and access coverage.'),
   PRICE,
  ], faq_add=[
   Q('Does homeowners insurance cover a slab leak?', 'Often the tear-out and resulting water damage from a sudden leak, but usually not the pipe repair itself.'),
   Q('Does a home warranty cover slab leaks?', 'It may cover the worn pipe but often excludes access work and water damage.')],
  sources_add=['Angi — Does homeowners insurance cover slab leak repair?', 'Policygenius — Broken pipes under a slab and home insurance', 'Country Financial — Plumbing damage and home insurance', 'ConsumerAffairs — Do home warranties cover slab leaks?']),

 'cost-repipe.dc.html': dict(blocks=[
   H('Published whole-house figures'),
   TB(['Measure', 'Published figure', 'Source (' + C17 + ')'], [
      ['Average whole-house repipe', 'About $7,500; normal range $1,500–$15,000', 'Angi (2026 data)'],
      ['Per square foot', 'About $4.50', 'HomeAdvisor'],
      ['Duration', '3–5 days; about 4 days for a 2,200 sq ft home', 'Thumbtack']]),
   H('Worked example (our arithmetic)'),
   P('An 1,800 sq ft home at HomeAdvisor’s $4.50 per square foot works out to 1,800 × 4.50 = $8,100. Drywall repair is often extra — Angi lists about $50–$75 per square foot for large drywall holes and $45–$90 for ceiling repair.'),
   H('Material life claims'),
   P('Bob Vila, citing manufacturer and industry figures, lists PEX at 80–100 years and CPVC at 50–70 years. Those are expectations, not guarantees, and depend on water chemistry and installation.'),
   UL('Ask whether the quote includes wall patching and painting or only the plumbing.', 'Confirm permits and inspections are included.', 'Ask whether the main shutoff and water heater connections are replaced too.'),
   PRICE,
  ], faq_add=[
   Q('How much does it cost to repipe a house?', 'Angi lists about $7,500 on average, typically $1,500–$15,000 (2026 data, checked Dec 17, 2026).'),
   Q('How long does a repipe take?', 'Thumbtack reports 3–5 days, about 4 days for a 2,200 sq ft home.')],
  sources_add=['Angi — Cost to repipe a house (2026 data)', 'HomeAdvisor — Install new plumbing pipes', 'Thumbtack — Pipe installation cost', 'Bob Vila — Cost to repipe a house']),

 'cost-septic-inspection.dc.html': dict(blocks=[
   H('States that tie inspection to a sale'),
   TB(['State', 'Rule'], [
      ['Massachusetts (Title 5)', 'Inspection within 2 years before sale; if weather prevents it, up to 6 months after with written notice to the buyer; some family transfers exempt'],
      ['Arizona', 'A qualified inspector inspects within 6 months before transfer and the report goes to the buyer (per an EPA webinar case study)'],
      ['Delaware', 'Tank pumped by a Class F hauler and system checked by a Class H inspector before closing'],
      ['Iowa', 'Inspection by a certified inspector before the transfer; some transfers are exempt (Iowa Code § 455B.172)'],
      ['New Mexico', 'System evaluated before the transfer; the report goes to the buyer and to NMED (20.7.3.902 NMAC)'],
      ['Washington', 'From February 1, 2027: inspection by a third party when the property changes hands (WAC 246-272A-0270)']]),
   P('Massachusetts also offers a state income tax credit for certain Title 5 repair or replacement costs at a principal residence, and some regions run low-interest septic loan programs — Cape Cod’s Aquifund is one.'),
   H('Combine visits to save'),
   P('HomeGuide lists $400–$650 for a well and septic inspection done in the same visit (' + C17 + ').'),
   H('What a real inspection includes'),
   UL('Locating and uncovering the tank, measuring sludge and scum.', 'Checking baffles, effluent filter and pump chamber if present.', 'A hydraulic load test or field evaluation where required.', 'A written report and plot plan.'),
   SEPTIC_SAFETY,
  ], faq_add=[
   Q('When is a Title 5 inspection required in Massachusetts?', 'Within 2 years before a sale, or up to 6 months after if weather prevents it, with written notice to the buyer.'),
   Q('Can I combine well and septic inspections?', 'Yes; HomeGuide lists $400–$650 for both in one visit (checked Dec 17, 2026).')],
  sources_add=['Mass.gov — Buying or selling property with a septic system (Title 5)', 'US EPA — Property transfer inspections for septic systems (webinar)', 'Town of Mashpee — Septic system inspection FAQs', 'HomeGuide — Well inspection cost']),

 'cost-reverse-osmosis.dc.html': dict(blocks=[
   H('The water you pay for but do not drink'),
   P('In November 2024 EPA published a WaterSense specification for point-of-use RO systems. Labeled systems must have an efficiency rating of at least 30%, reduce TDS by at least 75%, and verify other claims under NSF/ANSI 58.'),
   TB(['Efficiency', 'Drain water per 2 gal of drinking water a day (our arithmetic)', 'Per year'], [
      ['20%', '8 gal', 'about 2,920 gal'], ['30% (WaterSense minimum)', 'about 4.7 gal', 'about 1,700 gal'], ['50%', '2 gal', '730 gal']]),
   P('Formula: drain water = product × (1 − efficiency) ÷ efficiency. On a well, that water costs pumping and septic capacity; on city water and sewer, it shows up on both bills.'),
   H('Ongoing costs worth asking about'),
   UL('Pre- and post-filter prices and intervals.', 'Membrane price and expected life.', 'Permeate pump or booster pump, if needed, and their electricity.', 'Whether the system is WaterSense labeled or certified to NSF/ANSI 58.'),
   PRICE,
  ], faq_add=[
   Q('How much water does an RO system waste?', 'It depends on efficiency. At 30% efficiency, making 2 gallons a day sends about 4.7 gallons to drain by our arithmetic.'),
   Q('Is there an efficiency label for RO systems?', 'Yes. EPA’s WaterSense specification (November 2024) requires at least 30% efficiency.')],
  sources_add=['US EPA — WaterSense specification for point-of-use reverse osmosis systems (Nov 2024)', 'NSF — Update on WaterSense specification for POU RO systems (2025)']),

 'cost-drain-field.dc.html': dict(blocks=[
   H('More published figures'),
   TB(['Work', 'Published range', 'Source (' + C17 + ')'], [
      ['Full drain field replacement', '$3,000–$15,000; about $7,900 average', 'HomeGuide'],
      ['Repair or rejuvenation', '$1,000–$5,000', 'HomeGuide'],
      ['Move the leach field', '$5,500–$21,500', 'HomeGuide'],
      ['Permits for replacement', '$450–$2,000', 'Angi'],
      ['By field type', 'Anaerobic about $5,000; aerobic about $7,000; evapotranspiration about $8,000', 'Angi']]),
   H('Help paying in rural areas'),
   USDA504,
   P('USDA says grants must be used to remove health and safety hazards. Ask your local Rural Development office whether your septic repair qualifies.'),
   H('Before paying for replacement'),
   UL('Ask the professional what failed: soil biomat, crushed pipe, distribution box or hydraulic overload.', 'Ask whether resting the field, water reduction or a partial repair is realistic.', 'Get the permit fee and soil-test cost in writing.'),
   SEPTIC_SAFETY,
  ], faq_add=[
   Q('How much does drain field replacement cost?', 'HomeGuide lists $3,000–$15,000, about $7,900 on average (checked Dec 17, 2026).'),
   Q('Is there financial help for a failed septic system?', 'USDA Section 504 offers 1% repair loans up to $40,000 and grants up to $10,000 for eligible owners 62 and older.')],
  sources_add=['HomeGuide — Drain or leach field replacement cost', 'Angi — Cost to replace a septic tank and drain field', 'USDA Rural Development — Section 504 program summary (July 2026)']),

 'cost-sump-pump.dc.html': dict(blocks=[
   H('Pedestal versus submersible'),
   TB(['Feature', 'Pedestal', 'Submersible', 'Source (' + C17 + ')'], [
      ['Flow', 'Up to 35 gpm', 'Up to 60 gpm', 'This Old House'],
      ['Life span', 'Up to 30 years', '5–15 years', 'This Old House'],
      ['Unit cost', '$80–$800', '$90–$1,000', 'This Old House (Fixr/Angi data)'],
      ['Repair cost', '$100–$500', '$200–$1,000', 'HomeAdvisor'],
      ['Replacement cost', '$400–$600', '$800–$2,000', 'HomeAdvisor']]),
   P('Installing a new sump basin runs about $500–$1,200 in labor alone, before cutting concrete, per This Old House. Angi lists straight pump replacement at $310–$755.'),
   H('Replace on age, not just failure'),
   P('HomeAdvisor suggests replacing any pump more than 10 years old; ConsumerAffairs puts typical life at 7–10 years with maintenance. Pedestal pumps tend to last longer because the motor stays out of the water.'),
   UL('Test the pump each spring by filling the pit with a bucket of water.', 'Clean the intake screen and check the float moves freely.', 'Consider a battery or water-powered backup if outages coincide with storms.'),
   PRICE,
  ], faq_add=[
   Q('How long does a sump pump last?', 'This Old House lists up to 30 years for pedestal pumps and 5–15 years for submersibles; ConsumerAffairs says 7–10 years typical.'),
   Q('How much does sump pump replacement cost?', 'Angi lists $310–$755; HomeAdvisor lists $400–$600 for pedestal and $800–$2,000 for submersible (checked Dec 17, 2026).')],
  sources_add=['This Old House — Sump pump cost', 'HomeAdvisor — Sump pump repair cost', 'HomeAdvisor — Sump pump replacement cost', 'Angi — How to hire a sump pump repair pro', 'ConsumerAffairs — Cost to replace a sump pump']),

 'cost-alternative-septic.dc.html': dict(blocks=[
   H('Running costs are part of the price'),
   TB(['Item', 'What sources report'], [
      ['Maintenance contract', 'Fort Bend County, TX: new ATUs include a 2-year contract; after that owners renew yearly with a certified provider who visits every 4 months'],
      ['Operation and maintenance', 'Suffolk County, NY estimates about $300 a year for its advanced systems'],
      ['Electricity', 'Depends on the aerator; ThePricer cites a 71 W rating for one common residential model (HIBLOW HP-80)']]),
   H('Electricity worked example (our arithmetic)'),
   P('A 71-watt aerator running all year uses 71 × 8,760 hours ≈ 622 kWh. At an electricity price of $0.17 per kWh, that is about $106 a year. A larger compressor or higher rate raises it — use your own unit’s wattage and your utility rate.'),
   H('Help paying'),
   USDA504,
   P('Ask the designer for a 20-year cost estimate that includes installation, contract renewals, electricity, pumping and parts — the lowest install bid is not always the lowest total.'),
   SEPTIC_SAFETY,
  ], faq_add=[
   Q('How much does it cost to run an aerobic septic system?', 'Suffolk County, NY estimates about $300 a year for O&M; electricity depends on the aerator’s wattage and your rate.'),
   Q('Is an aerobic system maintenance contract required?', 'In many places, yes. Fort Bend County, TX requires renewal after the initial two-year contract.')],
  sources_add=['Fort Bend County, TX — Aerobic maintenance information', 'Suffolk County, NY — What homeowners should know about I/A OWTS', 'ThePricer — Aerobic and anaerobic septic system costs (citing HIBLOW)', 'USDA Rural Development — Section 504 program summary (July 2026)']),

 'cost-septic-pumping.dc.html': dict(blocks=[
   H('Per-gallon pricing'),
   TB(['Source (' + C17 + ')', 'Per gallon'], [['This Old House', '$0.23–$0.40'], ['HomeGuide', '$0.30–$0.70']]),
   P('Our arithmetic: a 1,000-gallon tank at HomeGuide’s range is $300–$700; at This Old House’s range, $230–$400. HomeAdvisor gives size extremes: a 600-gallon tank from about $250, a 2,000-gallon tank $700 or more.'),
   H('Line items that change the bill'),
   TB(['Item', 'Published range'], [['Jet cleaning a neglected tank', '$200–$300 extra (HomeGuide)'], ['Digging to buried lids', 'Varies with depth — risers end this charge'], ['Disposal fees', 'Set by the treatment plant and passed through']]),
   H('Make each visit count'),
   UL('Ask for sludge and scum depths in writing.', 'Have the effluent filter cleaned and baffles checked.', 'Note the gallons removed — it should match your tank size.'),
   SEPTIC_SAFETY,
   PRICE,
  ], faq_add=[
   Q('How much does septic pumping cost per gallon?', 'This Old House lists $0.23–$0.40 and HomeGuide $0.30–$0.70 per gallon (checked Dec 17, 2026).'),
   Q('Why would a pumper charge extra for jet cleaning?', 'HomeGuide says jetting ($200–$300) is usually needed when a tank has not been cleaned regularly.')],
  sources_add=['This Old House — Cost to pump a septic tank (2026)', 'HomeGuide — Septic tank pumping cost', 'HomeAdvisor — Septic tank pumping cost']),

 'cost-whole-house-water-filter.dc.html': dict(blocks=[
   H('Cartridge life in real manuals'),
   P('Owner’s manuals for several whole-house cartridge systems sold at Home Depot say each filter lasts about 6 months or up to 100,000 gallons, depending on water quality, and suggest replacing when pressure drops about 10–20 psi from the starting reading.'),
   H('Yearly cost worked example (our arithmetic)'),
   TB(['Setup', 'Cartridges per year', 'Yearly cost'], [
      ['Two-stage system, $40 per cartridge, changed every 6 months', '4', '$160'],
      ['Three-stage system, $50 per cartridge, changed every 6 months', '6', '$300'],
      ['Same three-stage system on sediment-heavy well water, every 3 months', '12', '$600']]),
   P('The cartridge prices above are examples for the arithmetic, not quotes. Use the current price of your model’s cartridges.'),
   H('Pay for the claims you need'),
   UL('Chlorine taste and odor: NSF/ANSI 42.', 'Health contaminants such as lead or VOCs: NSF/ANSI 53 for that contaminant.', 'Emerging contaminants such as some PFAS: NSF/ANSI 53 or 58 listings, or 401 for the listed compounds.', 'Check the certified flow rate against your peak flow.'),
   PRICE,
  ], faq_add=[
   Q('How often do whole-house filter cartridges need changing?', 'Several manuals say about every 6 months or 100,000 gallons, sooner if pressure drops 10–20 psi.'),
   Q('Why does sediment shorten cartridge life?', 'Particles load the cartridge faster, so heavy-sediment well water may need changes every few months.')],
  sources_add=['Home Depot product manuals — Whole-house system filter change instructions', 'NSF International — Drinking water treatment unit standards']),

 'cost-well-drilling.dc.html': dict(blocks=[
   H('Drilling-only price per foot (HomeAdvisor)'),
   TB(['Well type or depth', 'Drilling only'], [
      ['Dug or driven shallow well (25–50 ft)', '$10–$15 per foot'], ['Residential drilled well (100–200 ft)', '$15–$25 per foot'],
      ['50 ft', '$750–$1,250'], ['100 ft', '$1,500–$2,500'], ['150 ft', '$2,250–$3,750']]),
   P('HomeAdvisor published these in its 2024 cost guide (' + C17 + '). Drilling alone is only part of a working well — casing, pump, pressure tank, wiring and permits are added on top.'),
   H('Equipment Angi prices separately'),
   TB(['Item', 'Published range (Angi)'], [['Well pump', '$900–$2,500'], ['Pressure tank', 'About $200 (2 gal) to $1,100+ (44 gal)']]),
   P('Our arithmetic: a 150-ft drilled well at $2,250–$3,750 for drilling, plus a $900–$2,500 pump and a $300–$1,100 tank, is roughly $3,450–$7,350 before casing, permits and connection.'),
  ], faq_add=[
   Q('How much does well drilling cost per foot?', 'HomeAdvisor lists $15–$25 per foot for a residential drilled well, drilling only (checked Dec 17, 2026).')],
  sources_add=['HomeAdvisor — Cost to drill a well (2024)', 'Angi — How much does well drilling cost']),

 'cost-tankless-water-heater.dc.html': dict(blocks=[
   H('More published installed prices'),
   TB(['Source (' + C17 + ')', 'Tankless installed'], [
      ['Angi', '$1,400–$3,900 to replace a tankless unit'],
      ['Fixr (2026 data)', '$1,000–$4,000'],
      ['Home Depot (cited by NerdWallet)', 'About $4,300 average for tankless installation']]),
   P('Permits for water heater work typically cost $25–$300, per Angi; gas line or venting upgrades for a tank-to-tankless conversion can add several hundred dollars more, per Thumbtack.'),
   H('Budget for descaling'),
   P('Navien recommends descaling at least once a year, more often with hard water, higher temperature settings or heavy use, and recommends a professional for it. Ask installers what a yearly service visit costs in your area and include it in a 10-year comparison.'),
   CO('info', 'Tax credit:', 'the IRS says the federal 25C credit is not allowed for property placed in service after December 31, 2025. Check state and utility rebates instead.'),
   PRICE,
  ], faq_add=[
   Q('How much does a tankless water heater installation cost?', 'Angi lists $1,400–$3,900; Fixr $1,000–$4,000 (checked Dec 17, 2026).'),
   Q('Is there still a federal tax credit for tankless water heaters?', 'No. The IRS says 25C is not allowed for property placed in service after December 31, 2025.')],
  sources_add=['Angi — Water heater installation cost', 'Fixr — Water heater installation cost (2026)', 'NerdWallet — Water heater cost (citing Home Depot)', 'Thumbtack — Gas water heater replacement cost', 'Navien — How to descale tankless water heaters', 'IRS — Energy credit FAQs']),

 'cost-septic.dc.html': dict(blocks=[
   H('Federal help for rural owners'),
   USDA504,
   H('State help examples'),
   UL('Massachusetts: a state income tax credit for certain Title 5 repair or replacement costs at a principal residence.', 'Cape Cod, MA: the Aquifund program offers low-interest septic loans.', 'Check your state environment or health department for low-interest repair loans.'),
   H('Permits are a real line item'),
   P('Angi lists drain field replacement permits at $450–$2,000 depending on local rules (' + C17 + '). Ask whether the design, soil test and permit are in the quote or billed separately.'),
   SEPTIC_SAFETY,
  ], faq_add=[
   Q('Can I get a grant to fix my septic system?', 'USDA Section 504 offers grants up to $10,000 to eligible very-low-income owners 62 and older in rural areas, plus 1% loans up to $40,000.')],
  sources_add=['USDA Rural Development — Section 504 program summary (July 2026)', 'Town of Mashpee — Septic system inspection FAQs (Title 5 credit, Aquifund)', 'Angi — Cost to replace a septic tank and drain field']),

 'cost-well-pump.dc.html': dict(blocks=[
   H('Repair or replace: published figures'),
   TB(['Item', 'Published range', 'Source (' + C17 + ')'], [
      ['Well pump repair', 'About $950 average; $100–$2,900', 'Angi'],
      ['Labor to pull a pump', '$250–$1,000 depending on depth and pump size', 'Angi'],
      ['Hand pump', '$400–$1,500', 'Angi']]),
   H('Lifespan estimates differ'),
   TB(['Source', 'Estimate'], [['Angi', '15–25 years'], ['American Home Shield', 'About 14 years average'], ['Fixr', 'Submersible 8–15 years; jet 8–10 years']]),
   P('If the pump is near the low end of these ranges and the repair needs the pump pulled, ask for a replace-versus-repair quote on the same visit — the pulling labor is paid either way.'),
  ], faq_add=[
   Q('How much does a well pump repair cost?', 'Angi lists about $950 on average, $100–$2,900 (checked Dec 17, 2026).')],
  sources_add=['Angi — Well pump repair cost', 'Angi — How to pull a well pump', 'American Home Shield — Well pump replacement cost', 'Fixr — Water pump installation price']),

 'cost-water-heater-replacement.dc.html': dict(blocks=[
   H('Add-ons that are often missed'),
   TB(['Add-on', 'Published range', 'Source (' + C17 + ')'], [
      ['Permit', '$25–$300', 'Angi, Bob Vila'],
      ['Expansion tank', '$150–$450; about $325 average', 'Angi'],
      ['Expansion tank on a closed system', '$150–$400 added', 'Fixr'],
      ['Old tank removal', '$100–$500', 'HomeAdvisor'],
      ['Old tank disposal', '$50–$150', 'Fixr']]),
   H('Installed price by type (Fixr, 2026)'),
   TB(['Type', 'Installed'], [['Tank', '$600–$2,500'], ['Tankless', '$1,000–$4,000'], ['Indirect', '$1,200–$4,500'], ['Heat pump / hybrid', '$1,200–$4,600']]),
   P('Angi’s average for a replacement is about $1,346 ($881–$1,826). Differences between sites come from what each counts — unit only, unit plus labor, or code upgrades.'),
  ], faq_add=[
   Q('Do I need a permit to replace a water heater?', 'Often. Angi lists permits at $25–$300; gas or electrical changes usually require one.'),
   Q('How much does an expansion tank add?', 'Angi lists $150–$450, about $325 on average (checked Dec 17, 2026).')],
  sources_add=['Angi — Water heater installation cost', 'Angi — Water heater expansion tank cost', 'Fixr — Water heater installation cost (2026)', 'HomeAdvisor — Water heater replacement cost', 'Bob Vila — Water heater replacement cost']),

 'cost-septic-installation.dc.html': dict(blocks=[
   H('Help paying'),
   USDA504,
   P('In Massachusetts, a Title 5 tax credit and regional loan programs such as Cape Cod’s Aquifund can also apply. Ask your health department what your state offers.'),
  ], faq_add=[
   Q('Are there loans for a new septic system?', 'USDA Section 504 offers 1% loans up to $40,000 to eligible rural owners; some states run their own loan programs.')],
  sources_add=['USDA Rural Development — Section 504 program summary (July 2026)']),

 # ============ WATER QUALITY / PRODUCTS ============
 'wq-read-lab-report.dc.html': dict(blocks=[
   H('Detection terms decoded'),
   TB(['Term', 'Meaning'], [
      ['MDL (method detection limit)', 'Lowest level the method can detect; Illinois EPA: a result above it means 99% confidence the substance is present'],
      ['RL or MRL (reporting limit)', 'Lowest level the lab can report reliably'],
      ['ND (non-detect)', 'Not found above the MDL or reporting limit — not proof of zero'],
      ['< RL', 'Below the reporting limit (Penn State)'],
      ['J flag', 'Detected above the MDL but below the RL; an estimate (Maine DEP)']]),
   P('Rhode Island’s health department reminds owners that the reporting-limit column is not your result and not a health limit.'),
   H('Unit checks'),
   UL('mg/L equals ppm; µg/L equals ppb (Montana State University).', '1 mg/L = 1,000 µg/L — the most common source of misreading.', 'PFAS results are often in ng/L (parts per trillion).'),
  ], faq_add=[
   Q('What does ND mean on a water test?', 'Not detected above the lab’s limit; it does not prove the substance is absent.'),
   Q('What is a J flag?', 'The substance was detected but below the reporting limit, so the number is an estimate.')],
  sources_add=['Illinois EPA — Understanding lab reports', 'Penn State Extension — PFAS test results FAQ', 'Maine DEP — How to read my PFAS lab report', 'Rhode Island Department of Health — Reading your water report', 'Montana State University Well Educated — Understanding your test results']),

 'wq-chromium.dc.html': dict(blocks=[
   H('California’s standard in numbers'),
   TB(['Item', 'California value'], [
      ['Hexavalent chromium MCL', '10 µg/L, effective October 1, 2024'],
      ['Total chromium MCL (state)', '50 µg/L'],
      ['Public health goal (2011)', '0.02 µg/L'],
      ['Detection limit for reporting', '0.1 µg/L']]),
   P('The State Water Board estimates that drinking two liters a day at 10 µg/L for 70 years carries about a 1-in-2,000 cancer risk. Compliance dates are phased by system size; Los Angeles County lists some of its regions with deadlines in 2026 and 2027.'),
   P('The California rule applies to public water systems, not private wells. Outside California, only the federal total chromium limit of 100 µg/L applies.'),
  ], faq_add=[
   Q('Does California’s chromium-6 limit apply to private wells?', 'No. The State Water Board says it applies to public water systems.')],
  sources_add=['California State Water Resources Control Board — Hexavalent chromium MCL', 'California State Water Board — Press release: Cr6 MCL adoption (2024)', 'LA County Public Works — Hexavalent chromium']),

 'wq-pesticides.dc.html': dict(blocks=[
   H('How often pesticides show up in wells'),
   TB(['Study', 'Finding'], [
      ['USGS domestic-well study (Focazio et al., 2006)', 'Atrazine detected in 24% of wells — the most frequent of 28 organic contaminants; simazine and metolachlor about 9%'],
      ['USGS Circular 1225', 'Across 36 agricultural shallow-groundwater studies of more than 1,000 wells, only one exceeded the 3 µg/L atrazine standard'],
      ['Minnesota Dept. of Agriculture', 'Pesticides or breakdown products detected in 76% of private wells tested, 75 different compounds']]),
   P('The pattern: detections are common, levels above federal standards are rare. That is why a low result still matters if your water also has nitrate or bacteria — they share the same pathways.'),
   H('Pathways Texas found'),
   UL('Mixing or loading pesticides near a well.', 'Applying near abandoned or corroded wells.', 'Using more than the label allows.'),
  ], faq_add=[
   Q('How common is atrazine in private wells?', 'A USGS study found it in 24% of domestic wells, though levels above the 3 µg/L standard were rare.')],
  sources_add=['USGS — Focazio et al. (2006), contaminants in domestic wells', 'USGS Circular 1225 — Nutrients and pesticides', 'Minnesota Department of Agriculture — Private well pesticide sampling', 'Texas Groundwater Protection Committee — Pesticides FAQ']),

 'wq-sodium.dc.html': dict(blocks=[
   H('How much of your sodium comes from water'),
   P('A Cambridge, Massachusetts fact sheet notes studies finding 10% or less of daily sodium comes from drinking water; food supplies the rest. Virginia Tech Extension puts the average American intake at about 3,400 mg a day.'),
   TB(['Guideline', 'Source'], [
      ['20 mg/L for people on a restricted-sodium diet', 'EPA guidance (not enforced)'],
      ['30–60 mg/L where taste problems begin', 'EPA drinking water advisory (2003)'],
      ['Bottled water for low-sodium diets above 20 mg/L', 'Wisconsin DHS recommendation']]),
   H('Softener math'),
   P('Kansas State notes 1 grain per gallon equals 17.1 mg/L; use hardness in grains per gallon to estimate the sodium a softener adds. Typical New Hampshire background levels are under 20 mg/L sodium and 30 mg/L chloride, so a sudden rise points to road salt or a softener discharge.'),
  ], faq_add=[
   Q('How much sodium in water is too much for a low-salt diet?', 'EPA guidance is 20 mg/L for people on restricted-sodium diets; ask your doctor.')],
  sources_add=['US EPA — Drinking water advisory on sodium (2003)', 'Virginia Tech Extension — Sodium and chloride in household water', 'Wisconsin DHS — Sodium', 'City of Cambridge — Chlorides environmental fact sheet', 'Kansas State Research and Extension — Sodium in drinking water']),

 'wq-radium.dc.html': dict(blocks=[
   H('A testing sequence states use'),
   OL('Test gross alpha.', 'If gross alpha is 5 pCi/L or more, test radium-226 and radium-228 (Massachusetts).', 'If gross alpha is 15 pCi/L or more, also test uranium.'),
   P('In South Jersey, the state health department treats a gross alpha result above 5 pCi/L as a sign of unsafe radium. In its outreach project, 64% of homes tested had raw water above 5 pCi/L, and 24% of 109 homes were exposed above 5 pCi/L at the tap, often because treatment was missing or failing.'),
   H('Treatment cost estimates from Missouri'),
   TB(['System', 'Missouri DHSS estimate'], [['Whole-house RO', '$1,000–$4,000'], ['Ion-exchange (softening) for radium/uranium', '$500–$3,000']]),
   P('Illinois notes softening adds sodium, which matters for people on low-sodium diets; RO does not.'),
  ], faq_add=[
   Q('When should I test for radium specifically?', 'Massachusetts advises testing radium-226/228 when gross alpha is 5 pCi/L or higher.')],
  sources_add=['Mass.gov — FAQs: radionuclides', 'New Jersey Department of Health — South Jersey gross alpha project', 'Missouri DHSS — Radionuclides in Missouri private wells', 'Illinois DPH — Radium in drinking water']),

 'wq-fuel-solvents.dc.html': dict(blocks=[
   H('2024 federal bans on two solvents'),
   P('In December 2024, EPA finalized rules under the Toxic Substances Control Act banning all uses of TCE (most within a year) and all consumer and many commercial uses of PCE. EPA has since postponed some effective dates for specific exemptions.'),
   P('These rules stop new use; they do not remove TCE or PCE already in groundwater. Drinking-water limits remain 5 µg/L for each, so old spills can still affect wells for years.'),
   H('Signs a well may be at risk'),
   UL('Near a former dry cleaner, machine shop, gas station or industrial site.', 'A neighbor’s well or a state cleanup notice reports solvents.', 'A chemical or sweet odor in the water.'),
   P('Ask your state environmental agency for nearby cleanup sites — many publish maps.'),
  ], faq_add=[
   Q('Is TCE banned?', 'EPA finalized a rule in December 2024 banning all uses of TCE, most within one year; some exemption dates were later postponed.')],
  sources_add=['US EPA — Risk management for trichloroethylene (TCE)', 'US EPA — TCE final rule fact sheet (2024)', 'Federal Register — PCE regulation under TSCA (Dec 18, 2024)']),

 'wq-legionella.dc.html': dict(blocks=[
   H('Temperature numbers from public health agencies'),
   TB(['Guidance', 'Source'], [
      ['Legionella grows best at 77–113°F', 'CDC'],
      ['Store hot water above 140°F; keep circulating hot water above 120°F (buildings)', 'CDC toolkit'],
      ['A 140°F setting often keeps plumbing above 124°F; scald risk above 117°F at the tap', 'EPA'],
      ['Set heaters at or above 120°F; 130–140°F kills more germs but raises scald risk', 'CDC (vacation rentals)']]),
   P('The tension is scalding. EPA and CDC both point to thermostatic mixing valves installed close to faucets and showers, so the heater can run hot while the tap stays safe.'),
   UL('Check state or local codes before raising a heater setting.', 'Flush the water heater on the maker’s schedule.', 'Run seldom-used taps and showers weekly to limit stagnant water.'),
  ], faq_add=[
   Q('What water heater temperature helps limit Legionella?', 'EPA says a 140°F setting often keeps plumbing above 124°F; use mixing valves to prevent scalding.')],
  sources_add=['CDC — Controlling Legionella in potable water systems', 'US EPA — Legionella in home plumbing', 'CDC — Vacation rental owners and Legionella']),

 'wq-heavy-metals.dc.html': dict(blocks=[
   H('Lead rules are changing'),
   P('EPA’s Lead and Copper Rule Improvements lower the lead action level for public water systems from 15 to 10 µg/L, with a compliance date of November 1, 2027. The health goal for lead stays at zero; EPA says no level is without risk.'),
   H('How often metals exceed limits in private wells'),
   P('A USGS study of domestic wells (Focazio et al., 2006) found uranium above the MCL in about 4% of wells, and total mercury and fluoride above their MCLs in under 1%. Nitrate exceeded its MCL in about 8%.'),
   P('Those are national figures; local geology matters more. Ask your state well program which metals are common in your area.'),
  ], faq_add=[
   Q('Is the lead action level changing?', 'Yes. EPA’s LCRI lowers it from 15 to 10 µg/L for public systems, with compliance from November 1, 2027.')],
  sources_add=['Federal Register — Lead and Copper Rule Improvements (Oct 30, 2024)', 'USGS — Focazio et al. (2006), contaminants in domestic wells']),

 'wq-copper.dc.html': dict(blocks=[
   H('What the 2024 lead rule changes for copper'),
   P('EPA’s Lead and Copper Rule Improvements keep the copper action level at 1.3 mg/L while lowering the lead action level to 10 µg/L (compliance from November 1, 2027). The copper health goal is also 1.3 mg/L.'),
   H('Sample like the rule does'),
   P('Compliance samples come from a kitchen or bathroom cold tap after water has stood at least 6 hours. First-draw water usually shows the highest copper, especially with corrosive water.'),
   UL('If copper is high only in first-draw water, flushing before use helps short-term.', 'If it is high after flushing, the water is likely corrosive — test pH and alkalinity.', 'On a well, an acid neutralizer is a common fix for low pH.'),
  ], faq_add=[
   Q('Did the copper action level change in 2024?', 'No. It stays at 1.3 mg/L; the lead action level drops to 10 µg/L.')],
  sources_add=['Federal Register — Lead and Copper Rule Improvements (Oct 30, 2024)', 'US EPA — LCRI tap monitoring fact sheet']),

 'wq-uranium.dc.html': dict(blocks=[
   H('How often and how high'),
   P('A USGS study of domestic wells found uranium above the 30 µg/L MCL in about 4% of wells. Vermont’s Department of Health recommends testing wells for gross alpha and uranium every five years, and treats above 0.020 mg/L (20 µg/L) — a lower state benchmark than the federal MCL.'),
   TB(['Agency', 'Treatment named for uranium'], [
      ['Massachusetts', 'Anion exchange or reverse osmosis; RO most common at one tap'],
      ['Missouri DHSS', 'Whole-house RO $1,000–$4,000; ion exchange $500–$3,000 (estimates)']]),
   P('Uranium and radium often occur together but need different treatment — anion exchange for uranium, cation exchange for radium — so test both before choosing.'),
  ], faq_add=[
   Q('How often should I test my well for uranium?', 'Vermont recommends every five years along with gross alpha.')],
  sources_add=['USGS — Focazio et al. (2006)', 'Vermont Department of Health — Gross alpha, uranium and radium', 'Mass.gov — FAQs: radionuclides', 'Missouri DHSS — Radionuclides in Missouri private wells']),

 'bg-whole-house-filters.dc.html': dict(blocks=[
   H('Numbers to compare in manuals'),
   TB(['Item', 'Example from manuals'], [
      ['Cartridge life', 'About 6 months or up to 100,000 gallons (several Home Depot–sold systems)'],
      ['Change point', 'When pressure drops about 10–20 psi from the start'],
      ['Operating pressure', '20–100 psi on one system'],
      ['Rated service flow', 'Check against your peak flow — one listed 7 gpm']]),
   H('Certification checklist'),
   UL('NSF/ANSI 42 covers aesthetic claims such as chlorine taste and odor.', 'NSF/ANSI 53 covers health claims such as lead or VOC reduction, per contaminant.', 'NSF/ANSI 401 covers listed emerging contaminants.', 'Look up the exact model on the certifier’s site — “tested to” is not “certified to”.'),
   P('We do not rank products. Compare models on certified claims, certified flow, cartridge cost per year and how easy cartridges are to change.'),
  ], faq_add=[
   Q('What certification should a whole-house filter have?', 'NSF/ANSI 42 for taste and odor, and 53 or 401 for the specific health contaminants you need reduced.')],
  sources_add=['Home Depot product manuals — Whole-house system filter change instructions', 'NSF International — Drinking water treatment unit standards']),
}
