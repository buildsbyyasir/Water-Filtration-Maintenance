# Depth pass 13 (Dec 17, 2026). Each addition answers something searchers of the page's keyword look for
# and the page did not yet cover (checked against the top results; see docs/DEPTH-TARGETS.md).
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, OL, TB, CO, Q = Z.H, Z.P, Z.UL, Z.OL, Z.TB, Z.CO, Z.Q

C17 = 'checked Dec 17, 2026'
NOTE17 = CO('info', 'About the prices:', 'ranges are figures published by the sources named in each row (' + C17 + '), not quotes we collected. Use them to sanity-check local quotes.')

MORE = {
 'filt-rainwater-harvesting.dc.html': dict(blocks=[
   H('One state’s rules, as an example: Colorado'),
   P('Colorado shows how specific state limits can be. Under House Bill 16-1005, in effect since 2016:'),
   UL('A household may use at most two rain barrels with a combined capacity of 110 gallons or less.',
      'Water must come from a residential rooftop and be used outdoors on the same property — lawns, plants and gardens.',
      'Barrels need sealable lids; the state’s Division of Water Resources says no permit is needed within these limits.',
      'Homeowners’ associations cannot ban rain barrels, though they may set reasonable rules on placement and appearance.'),
   P('Other states range from no limits to incentives. Check your state water agency or extension office before buying a large tank.'),
   H('How fast a barrel fills (our arithmetic)'),
   P('Using the 0.623 gallons per square foot per inch rule above, a 1,000 sq ft roof sheds about 623 gallons per inch of rain. Colorado’s 110-gallon limit would fill from that roof in under a fifth of an inch of rain — which is why barrels need an overflow routed away from the foundation.'),
   TB(['Roof area draining to the barrel', 'Rain to fill 55 gallons', 'Rain to fill 110 gallons'], [
      ['250 sq ft (one downspout)', 'About 0.35 inch', 'About 0.7 inch'],
      ['500 sq ft', 'About 0.18 inch', 'About 0.35 inch'],
      ['1,000 sq ft', 'About 0.09 inch', 'About 0.18 inch']]),
   H('Seasonal care'),
   UL('Keep lids sealed and screens intact so mosquitoes cannot breed; empty standing water you will not use.',
      'Clean gutters and the first-flush diverter in spring and fall.',
      'Before freezing weather, drain the barrel, disconnect it from the downspout and store or turn it over.'),
  ], faq_add=[
   Q('Is it legal to collect rainwater in Colorado?', 'Yes, within limits: up to two barrels holding 110 gallons combined, from a residential roof, for outdoor use on the same property.'),
   Q('How much rain fills a rain barrel?', 'From 500 sq ft of roof, about a third of an inch of rain fills two 55-gallon barrels (our arithmetic).')],
  sources_add=['Colorado State University Extension — Rainwater collection in Colorado', 'Colorado Division of Water Resources — Rainwater, storm water and graywater',
               'Colorado General Assembly — HB16-1005 Residential precipitation collection']),

 'brand-everydrop.dc.html': dict(blocks=[
   H('Counterfeit refrigerator filters: what testing found'),
   P('Look-alike filters sold online often copy brand labels and certification marks. The Association of Home Appliance Manufacturers (AHAM), an industry group, had three independent labs test counterfeit refrigerator filters to the same standards genuine filters are certified to:'),
   UL('Only 2 of 18 counterfeit filters removed lead for the full six-month refrigerator life.',
      'In a separate test of 14 filters, 8 failed before half of a typical lifetime.',
      'Seven of eight failed to remove 90% of cysts, despite labels claiming they would.',
      'AHAM reports some counterfeits even added contaminants to the water, and that poorly fitting filters can leak.'),
   P('U.S. Customs and Border Protection reported seizing 67,342 counterfeit replacement filters of various kinds at the Los Angeles/Long Beach seaport from February 2021 to May 2023, including refrigerator filters carrying fake NSF certification marks.'),
   H('How to avoid a fake'),
   UL('Buy from Whirlpool, everydrop or an authorized appliance retailer rather than an unknown marketplace seller.',
      'Match the filter number (Filter 1, 2, 3, 4 …) to your refrigerator model.',
      'Look up the exact model on the NSF listing; a printed logo alone proves nothing.',
      'Be wary of prices far below everyone else’s, misspellings, or packaging that differs from the maker’s photos.'),
   P('Third-party “compatible” filters are a different thing from counterfeits — they do not claim to be everydrop. If you buy one, check its own certification listing for the contaminants you care about.'),
  ], faq_add=[
   Q('Are cheap everydrop filters online real?', 'Not always. AHAM testing found most counterfeit refrigerator filters failed to remove lead for a full six months. Buy from the maker or an authorized retailer and check the NSF listing.'),
   Q('How do I know if my fridge filter is counterfeit?', 'Check the model on the NSF listing, compare packaging with the maker’s photos, and be cautious with unusually low prices from unknown sellers.')],
  sources_add=['AHAM — The hidden dangers of counterfeit water filters; Counterfeit filters', 'US Customs and Border Protection — Nearly 4,000 fraudulent refrigerator water filters seized (May 2023)',
               'GE Appliances — Genuine water filter vs counterfeit filter']),

 'sep-how-it-works.dc.html': dict(blocks=[
   H('How common septic systems are'),
   P('EPA says more than one in five U.S. households depend on individual septic systems or small community cluster systems. In EPA’s earlier overview, New Hampshire and Maine each reported about half of homes on individual systems, and North Carolina about 48%.'),
   H('Not every system is a tank and gravel trenches'),
   P('Where soil, slope, groundwater or lot size rule out a conventional system, designers use alternatives. EPA lists these common types:'),
   TB(['Type', 'How it differs', 'What it means for the owner'], [
      ['Conventional (gravel or stone trench)', 'Tank plus gravity-fed trenches', 'Simplest; needs a large area of suitable soil'],
      ['Chamber system', 'Open-bottom plastic chambers instead of gravel', 'Common where gravel is costly; same care as conventional'],
      ['Mound system', 'A raised sand mound with effluent pumped in', 'Used with shallow soil, high groundwater or shallow bedrock; has a pump'],
      ['Aerobic treatment unit (ATU)', 'Adds air so bacteria treat effluent more fully', 'EPA says regular lifetime maintenance should be expected'],
      ['Drip distribution', 'Effluent pumped through small tubing near the surface', 'Needs electrical power and more maintenance'],
      ['Recirculating sand filter', 'Effluent passes through a sand bed before the soil', 'High level of treatment; pump and controls to maintain'],
      ['Evapotranspiration, constructed wetland', 'Evaporation or plants do part of the work', 'Specialized; suited to particular climates or sites']]),
   P('If your system has a pump, float switch, blower or alarm, EPA says it should generally be inspected once a year, and a service contract is important.'),
   H('How water use affects it'),
   P('Every gallon that goes down a drain goes into the tank and then the field. EPA notes toilets make up 25 to 30 percent of household water use; replacing old 3.5- to 5-gallon toilets with 1.6-gallon models is one of the simplest ways to ease the load.'),
  ], faq_add=[
   Q('How many homes use septic systems?', 'EPA says more than one in five U.S. households rely on individual septic or small cluster systems.'),
   Q('What is a mound septic system?', 'A system that pumps effluent into a raised sand mound, used where soil is shallow or groundwater or bedrock is close to the surface.'),
   Q('Do alternative septic systems need more maintenance?', 'Yes. EPA says systems with pumps, float switches or mechanical parts should generally be inspected once a year.')],
  sources_add=['US EPA — About septic systems', 'US EPA — Types of septic systems', 'US EPA — Septic systems overview (2021 archived page, state figures)',
               'US EPA — How to care for your septic system']),

 'sep-home-buying.dc.html': dict(blocks=[
   H('What a septic inspection costs'),
   TB(['Source', 'Published figure', 'Note'], [
      ['HomeGuide', '$300 – $650 for a home transaction', '$150 – $450 for routine maintenance; national average $290'],
      ['HomeAdvisor', '$200 – $900', 'Average about $550; camera inspections cost more'],
      ['HomeAdvisor (Massachusetts Title 5)', '$400 – $800', 'State-required inspection at sale']]),
   P('Pumping, if needed to see the baffles and levels, is often billed on top. A general home inspection usually gives the septic system only a brief look, so book a separate septic inspection.'),
   NOTE17,
   H('Where inspection at sale is the law: Massachusetts'),
   UL('Title 5 requires a septic inspection within two years before a sale.',
      'If weather prevents it, the inspection may happen up to six months after the sale, provided the seller notifies the buyer in writing.',
      'The buyer must receive a copy of the inspection report.',
      'A failed system typically must be upgraded within two years unless the local Board of Health or MassDEP sets another schedule.',
      'Some transfers, such as between spouses, are exempt.'),
   P('Other states and many counties have their own point-of-sale rules — Iowa, for example, requires inspection at the time of transfer. Ask the county health department early so the inspection, any repairs and who pays are settled before closing.'),
   H('Questions to ask the seller'),
   UL('When was the tank last pumped and inspected? May I see the reports?', 'Has any part been repaired or replaced, and was it permitted?',
      'How many bedrooms is the system permitted for?', 'Are there pumps, alarms or a service contract?', 'Has the system ever backed up or had wet spots over the field?'),
  ], faq_add=[
   Q('How much does a septic inspection cost when buying a house?', 'HomeGuide lists $300 to $650 for a home transaction (' + C17 + '); pumping may be extra.'),
   Q('Is a septic inspection required to sell a house in Massachusetts?', 'Yes. Title 5 requires an inspection within two years before the sale, with limited exceptions.'),
   Q('Does a home inspection include the septic system?', 'Usually only a brief look. Hire a qualified septic inspector for a full evaluation.')],
  sources_add=['HomeGuide — Septic tank inspection cost', 'HomeAdvisor — Septic inspection cost; Title 5 inspection cost',
               'Massachusetts DEP — Buying or selling property with a septic system (Title 5)', 'Town of Wilmington, MA — Failed Title 5 inspection FAQ',
               'Bob Vila — Questions home buyers have about septic systems', 'HomeLight — What does a septic inspection entail (Iowa time of transfer)']),

 'wq-tap-water-safety.dc.html': dict(blocks=[
   H('Lead pipes: what is changing'),
   P('EPA’s Lead and Copper Rule Improvements, finalized in October 2024, require most water systems to replace lead and certain galvanized service lines under their control within 10 years, at an average of about 10 percent a year. Systems must also keep an inventory of service lines and update it each year.'),
   UL('Ask your utility whether your address has a lead, galvanized or “unknown” service line — many publish a searchable map.',
      'Until it is replaced, run cold water for a short time before drinking after water has sat for hours, and use only cold water for cooking and baby formula.',
      'A filter certified to NSF/ANSI 53 for lead is a stopgap; change cartridges on schedule.'),
   H('PFAS: where the federal rules stand'),
   P('EPA set limits in April 2024 for six PFAS, including 4 parts per trillion each for PFOA and PFOS. In May 2026 EPA proposed keeping the PFOA and PFOS limits while letting qualifying systems request until 2031 to comply, and rescinding the limits for PFHxS, PFNA, GenX chemicals and a mixture index. As of early December 2026, those proposals had not been finalized.'),
   UL('Your utility’s Consumer Confidence Report and state data show whether PFAS were detected in your water.',
      'If they were, filters certified to NSF/ANSI 53 or 58 for PFOA and PFOS reduce them.',
      'Private wells are not covered by these rules; test if you live near airports, military bases or industrial sites that used PFAS.'),
   H('When to test even on city water'),
   UL('Older home (lead solder before 1986) or a known lead service line.', 'Pregnancy or infants in the house.', 'A change in taste, color or odor.', 'After plumbing work or a long vacancy.'),
  ], faq_add=[
   Q('Are lead pipes being replaced?', 'Under EPA’s 2024 rule, most water systems must replace lead service lines under their control within 10 years. Ask your utility about your address.'),
   Q('What are the PFAS limits for drinking water?', 'EPA’s 2024 rule set 4 parts per trillion each for PFOA and PFOS. A May 2026 proposal would keep those limits but allow some systems until 2031; it had not been finalized as of early December 2026.')],
  sources_add=['US EPA — Lead and Copper Rule Improvements fact sheets (Oct 2024)', 'US EPA — Proposed PFOA and PFOS compliance extension rule (May 2026)',
               'Federal Register — Extending the compliance deadline for the PFOA and PFOS MCLs (May 20, 2026)', 'Smart Water Magazine — EPA has yet to finalise its rollback of PFAS limits (Dec 2026)']),
}
