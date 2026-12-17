# Depth pass 14 (Dec 17, 2026). Each addition answers something searchers of the page's keyword look for
# and the page did not yet cover (checked against the top results; see docs/DEPTH-TARGETS.md).
# Product statements come from maker documents, certifier listings or are attributed to the named source.
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, OL, TB, CO, Q = Z.H, Z.P, Z.UL, Z.OL, Z.TB, Z.CO, Z.Q

C17 = 'checked Dec 17, 2026'
NOTE17 = CO('info', 'About the prices:', 'ranges are figures published by the sources named in each row (' + C17 + '), not quotes we collected. Tank prices usually exclude excavation and installation.')

MORE = {
 'sep-tank-sizes.dc.html': dict(blocks=[
   H('Tank materials and what they cost'),
   TB(['Material', 'Tank only (This Old House)', 'What to know'], [
      ['Plastic (polyethylene)', '$500 – $2,500', 'Lightest and usually cheapest; Angi notes it comes in more shapes, including low-profile models; small cracks can be patched'],
      ['Concrete', '$700 – $2,000', 'Heavy and durable; Angi notes cracks are hard to repair'],
      ['Fiberglass', '$1,200 – $2,000', 'Does not rust; HomeServe notes it can be damaged during installation or if it shifts or floats']]),
   P('This Old House puts a 1,000-gallon tank for a three-bedroom home at up to about $1,500 before installation; HomeAdvisor’s figure, cited by Bob Vila, is $600 to $1,000. Excavation, the drain field and permits are extra and usually cost far more than the tank.'),
   NOTE17,
   UL('Light tanks can float out of the ground in a high water table if they are pumped empty at the wrong time; installers anchor or ballast them where needed, so ask before pumping in a wet season.',
      'Your local rules may require two compartments or a specific material — check before ordering a tank.'),
   H('Gallons pumped do not always equal tank size'),
   P('A pumping invoice shows what was removed that day, which may be less than the tank’s liquid capacity if it was not emptied fully. Use the permit or an inspector’s measurement as the reliable source.'),
  ], faq_add=[
   Q('How much does a 1,000-gallon septic tank cost?', 'Roughly $600 to $1,500 for the tank alone, depending on material and source (' + C17 + '); installation and the drain field cost more.'),
   Q('Is a plastic or concrete septic tank better?', 'Concrete is heavier and durable but harder to repair; plastic is lighter and cheaper but can float in wet soil if not anchored. Local rules may limit your choice.')],
  sources_add=['This Old House — Septic tank installation cost (tank material and size)', 'Angi — Concrete vs plastic septic tank; concrete septic tank price',
               'HomeAdvisor via Bob Vila — Septic tank cost', 'HomeServe — Guide to septic tank materials']),

 'filt-softener-installation.dc.html': dict(blocks=[
   H('Drain line rules from maker manuals'),
   P('Most installation problems start at the drain. These are the requirements makers publish; your own manual and local code take priority:'),
   TB(['Requirement', 'What manuals say'], [
      ['Air gap', 'GE manuals call for a 1-1/2 inch air gap between the end of the drain hose and the drain, to stop sewer water flowing back into the softener'],
      ['Direct connection', 'Canature’s manual: never connect directly into a waste drain; keep a physical air gap of at least 1.5 inches'],
      ['Length and height', 'Fleck and SoftPro publications list a 30-foot maximum length and an 8-foot maximum rise; other models differ'],
      ['Hose size', 'Canature recommends moving up to 3/4-inch hose on longer runs'],
      ['Flexible hose', 'GE notes flexible drain hose is not allowed in all localities; a rigid drain may be required']]),
   P('GE adds that the softener will not work if water cannot leave the drain hose during regeneration — a kinked, frozen or too-high drain causes hard water and an overfilled brine tank.'),
   H('Who should do the work'),
   P('Some maker manuals require a licensed plumber for installation, and many towns require a permit for new water treatment equipment. Cutting into the main line, soldering, and bonding around a softener on metal pipe that carries the electrical ground are steps many homeowners hand to a plumber.'),
   H('After installation'),
   UL('Check every joint and the drain during the first regeneration.', 'Test the softened water with a hardness strip the next day.',
      'Note the date, the hardness setting and the salt setting for future service.', 'Re-test the raw water if the softener runs out of capacity sooner than expected.'),
  ], faq_add=[
   Q('How big an air gap does a water softener drain need?', 'Maker manuals such as GE’s call for at least 1-1/2 inches between the hose end and the drain; follow your manual and local code.'),
   Q('How far can a water softener drain line run?', 'Several brands list about 30 feet in length and 8 feet of rise as limits; check your own manual, as models differ.')],
  sources_add=['GE GXSF30V and GXSH40V water softener installation manuals (air gap, drain hose)', 'Canature WS665 water softener manual (drain connection)',
               'SoftPro — Brand-specific drain line requirements (Fleck and SoftPro limits; competing seller)']),

 'brand-brita.dc.html': dict(blocks=[
   H('Brita Elite and PFAS'),
   P('Pennsylvania’s Department of Environmental Protection keeps a list of point-of-use devices certified to NSF/ANSI 53 for PFOA and PFOS, last updated November 2025, and Brita Elite replacement filters are on it. Check the Elite performance data sheet for the exact PFAS claims and capacity, and confirm the listing before relying on it.'),
   H('Watch for counterfeit Brita filters'),
   P('In 2019, U.S. Customs and Border Protection seized more than 5,200 counterfeit refrigerator filters at the Los Angeles/Long Beach seaport; the agency said they infringed Brita, GE, PUR and NSF trademarks. Buy replacement cartridges from Brita or established retailers, and check that the model number and certification appear on the certifier’s own listing.'),
   H('Recycling used filters'),
   UL('Brita sponsors a free recycling program run by TerraCycle for filters, pitchers, dispensers and bottles.',
      'In the U.S., TerraCycle’s help center says the program is currently full; you can join a waitlist on the program page.',
      'In Canada, Brita ended its drop-off program at London Drugs stores on January 18, 2026; other TerraCycle drop-off points and a mail-in waitlist remain.',
      'Filters cannot go in curbside recycling because they contain carbon and resin, not just plastic.'),
   P('Brita says one filter replaces about 300 standard 16.9 oz plastic bottles — a maker’s figure, not one we checked.'),
  ], faq_add=[
   Q('Does the Brita Elite filter reduce PFAS?', 'Brita Elite filters appear on Pennsylvania DEP’s list of devices certified to NSF/ANSI 53 for PFOA and PFOS (updated November 2025). Check the performance data sheet for exact claims.'),
   Q('Can I recycle Brita filters?', 'Yes, through Brita’s free TerraCycle program, though the U.S. program has had a waitlist. They cannot go in curbside recycling.')],
  sources_add=['Pennsylvania DEP — Point-of-use devices certified for reduction of PFAS (Nov 2025)', 'US Customs and Border Protection — Over 5,200 fake refrigerator water filters seized (Sept 2019)',
               'TerraCycle — Brita free recycling program; help center', 'RecycleNation — How to recycle Brita and PUR cartridges (July 2026)']),

 'brand-clearly-filtered.dc.html': dict(blocks=[
   H('Where its certification stands (December 2026)'),
   P('Clearly Filtered’s help center gives this picture, which we checked on Dec 17, 2026:'),
   UL('Its pitcher filter is certified by NSF International to NSF/ANSI 42 (chlorine taste and odor) and NSF/ANSI 372 (lead-free materials). NSF’s own listing for the pitcher replacement filter shows the 372 certification.',
      'An older help article says the company was moving its 42 and 372 certifications from WQA to NSF and pursuing NSF certification to NSF/ANSI 53 and 401.',
      'Its claims for lead, PFAS, fluoride and hundreds of other contaminants come from lab testing that follows NSF/ANSI methods, not from certification for those claims.'),
   P('If certification for NSF/ANSI 53 or 401 is granted later, it will appear on the certifier’s listing with each contaminant named. Until then, treat the broader claims as maker-reported test results.'),
   H('Cost per gallon (our arithmetic)'),
   P('The filter is rated for 100 gallons. Divide the replacement price you pay by 100 to get cost per gallon, and compare it with other pitchers the same way: replacement price ÷ rated gallons.'),
   H('Before relying on it for a specific contaminant'),
   UL('Find the contaminant on a certifier’s listing (NSF, WQA or IAPMO R&T) for the exact model.', 'If it is not certified, read the lab report: influent level, number of gallons tested and the result at the end of the rated life.',
      'Test your own water so you know what you need to reduce.'),
  ], faq_add=[
   Q('Is Clearly Filtered NSF certified?', 'Its help center says the pitcher filter is certified by NSF to NSF/ANSI 42 and 372. Claims for lead, PFAS and other contaminants rest on lab testing, not certification, as of Dec 17, 2026.'),
   Q('Is Clearly Filtered certified for lead?', 'Not as of our Dec 17, 2026 check. The company reports lab test results for lead and says it is pursuing NSF/ANSI 53 certification.')],
  sources_add=['Clearly Filtered help center — What certifications does this pitcher hold? (checked Dec 17, 2026)', 'Clearly Filtered help center — Are Clearly Filtered products certified?',
               'NSF — Product and service listings, Clearly Filtered']),

 'bg-reverse-osmosis.dc.html': dict(blocks=[
   H('Reading a real performance data sheet'),
   P('Performance data sheets show why marketing numbers and real output differ. One three-stage system’s data sheet (model AQ-RO-3, posted with its retail listing) lists:'),
   TB(['Line on the data sheet', 'Figure'], [
      ['Membrane production', '35 gallons per day'],
      ['System production', '13.32 gallons per day'],
      ['Efficiency rating', '17.91%'],
      ['Drain (reject) flow', '3 – 5 times product flow'],
      ['Supply pressure limits', '40 – 100 psi'],
      ['Storage tank', '3.2 gallons total; about 2.2 gallons usable at 50 psi']]),
   P('The membrane rating is what the membrane can do alone; system production is what the assembled unit delivers under test conditions. Efficiency rating is the share of incoming water that becomes drinking water. Compare like with like across systems.'),
   CO('warn', 'RO is not a disinfection system.', 'RO data sheets warn not to use the system on water that is microbiologically unsafe or of unknown quality without disinfection before or after it. On a well, deal with bacteria first.'),
   H('What NSF/ANSI 58 does and does not prove'),
   UL('Every certified RO system must pass the TDS reduction test; claims such as lead, arsenic, nitrate, fluoride, PFOA/PFOS or cysts are optional and listed one by one.',
      'NSF says a PFAS claim requires the filter to bring PFAS below 20 parts per trillion in testing.',
      'The listing names the exact model; a different faucet or housing may not be covered.'),
   H('Water efficiency'),
   P('EPA’s WaterSense specification for point-of-use RO (November 2024) labels systems that send 2.3 gallons or less to the drain per gallon produced. The data sheet above, at 3 to 5 times product flow, would not qualify.'),
  ], faq_add=[
   Q('Why does my RO system make less water than the box says?', 'Boxes often show the membrane rating. The system rating on the performance data sheet is lower, and cold water or low pressure reduce it further.'),
   Q('Does reverse osmosis kill bacteria?', 'RO is not sold as a disinfection system. Data sheets warn against using it on microbiologically unsafe water without disinfection.')],
  sources_add=['AQ-RO-3 three-stage RO performance data sheet (retail listing)', 'NSF — NSF/ANSI 58 reverse osmosis drinking water treatment systems',
               'NSF — PFOA and PFOS in drinking water (20 ppt claim requirement)', 'US EPA WaterSense — Point-of-use RO specification (Nov 2024)']),

 'filt-under-sink-carbon.dc.html': dict(blocks=[
   H('PFAS claims: what to look for on a carbon filter'),
   UL('PFOA and PFOS reduction claims for carbon and anion-exchange filters are certified under NSF/ANSI 53; for RO, under NSF/ANSI 58.',
      'Older packaging may say “NSF P473.” That protocol was folded into NSF/ANSI 53 and 58, and products were moved to those standards.',
      'NSF says a filter must reduce PFAS to below 20 parts per trillion in testing to make a PFAS reduction claim.',
      'NSF/ANSI 53 now also has a “total PFAS” claim covering more compounds; check which claim your listing shows.'),
   P('Pennsylvania’s Department of Environmental Protection publishes a list of point-of-use devices certified to NSF/ANSI 53 for PFOA and PFOS, which is a useful starting point; always confirm the model on the certifier’s own listing.'),
   H('Capacity versus time limit'),
   P('Certified capacity is measured in gallons at a stated flow. Most makers also give a time limit, because carbon can grow bacteria and lose effectiveness even with little use. Replace at whichever comes first.'),
   H('Pressure drop and flow'),
   UL('A fine carbon block that reduces lead or cysts slows flow more than a simple taste-and-odor filter.',
      'The data sheet lists the rated service flow; compare it with how fast you like to fill a pot.',
      'If flow drops sharply before the rated gallons, high sediment is often the cause — a sediment prefilter can help.'),
  ], faq_add=[
   Q('Do under-sink carbon filters remove PFAS?', 'Some are certified to NSF/ANSI 53 for PFOA and PFOS. Check the certifier’s listing for the exact model and claim.'),
   Q('What is NSF P473?', 'An older NSF protocol for PFOA and PFOS. Its requirements were moved into NSF/ANSI 53 and 58, which now carry those claims.')],
  sources_add=['NSF — PFOA/PFOS reduction claims requirements added to NSF standards', 'NSF — PFOA and PFOS in drinking water', 'NSF — Microfilter first NSF/ANSI 53 total PFAS certification',
               'Pennsylvania DEP — Point-of-use devices certified for reduction of PFAS (Nov 2025)']),
}
