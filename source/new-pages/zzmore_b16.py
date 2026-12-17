# Depth pass 16 (Dec 17, 2026). Each addition answers something searchers of the page's keyword look for
# and the page did not yet cover (checked against the top results; see docs/DEPTH-TARGETS.md).
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, OL, TB, CO, Q = Z.H, Z.P, Z.UL, Z.OL, Z.TB, Z.CO, Z.Q

C17 = 'checked Dec 17, 2026'
NOTE17 = CO('info', 'About the prices:', 'ranges are figures published by the sources named (' + C17 + '), not quotes we collected. Site, soil and permits change the price; get two or three itemized quotes.')

MORE = {
 'filt-tankless-ro.dc.html': dict(blocks=[
   H('What two real spec sheets show'),
   TB(['Line on the maker’s sheet', 'Pentair T600RO', 'Culligan Aquasential Tankless RO'], [
      ['Daily production (tested)', '396.4 gallons per day', '715 gallons per day'],
      ['Recovery rating', '57.5%', '58.4%'],
      ['Certification', 'NSF/ANSI 58 (by NSF)', 'NSF/ANSI 58 for TDS (by WQA)'],
      ['Power', 'Outlet required', '120 V, 1 amp'],
      ['Other', 'Feed pressure 10 – 60 psi; prefilters 12 months, membrane 24 months', 'Operating temperature 40 – 100 °F']]),
   P('Note the Pentair unit is sold as a “600” model but its spec sheet lists about 396 gallons per day as tested. Read the performance data sheet, not the box.'),
   H('Recovery vs efficiency rating'),
   P('Tank systems report an efficiency rating; tankless systems report a recovery rating, because there is no tank in the test. EPA’s WaterSense specification treats a tankless system’s recovery rating as its efficiency rating. EPA also noted that the current NSF/ANSI 58 test does not count the automatic flushing many tankless units do, and that a revision to the standard is pending — so real drain water can be higher than the rating suggests.'),
   P('Our arithmetic: at 57.5% recovery, about 0.74 gallons go to the drain for every gallon produced, before any flushing — well inside WaterSense’s 2.3-gallon line.'),
   CO('warn', 'Same warning as tank RO.', 'Tankless data sheets warn against using the system on water that is microbiologically unsafe or of unknown quality without disinfection before or after it.'),
  ], faq_add=[
   Q('Is a 600 GPD tankless RO really 600 gallons a day?', 'Not always. One maker’s “600” model lists about 396 gallons per day on its spec sheet. Check the performance data sheet.'),
   Q('Does tankless RO need electricity?', 'Usually yes — published units need a standard outlet to run the booster pump and controls.')],
  sources_add=['Pentair — QuickConnect T600RO tankless RO specification sheet', 'Culligan — Aquasential Tankless RO performance data sheet',
               'US EPA WaterSense — Point-of-use RO specification and response to public comments (Nov 2024)']),

 'prob-hard-water-deposits.dc.html': dict(blocks=[
   H('What hard water does to fixtures and heaters'),
   P('The most-cited lab study is Battelle’s, funded by the water treatment industry’s research foundation. It ran water heaters, faucets and low-flow showerheads on hard and softened water under accelerated conditions. Treat it as industry-funded, but its findings line up with what plumbers see:'),
   UL('Low-flow showerheads and faucets on unsoftened water clogged in under seven days of accelerated testing; those on softened water finished without problems.',
      'Gas storage and tankless water heaters on softened water kept their efficiency, while those on hard water lost efficiency as scale built up.',
      'Electric storage water heaters showed no difference in electricity use between hard and softened water.'),
   H('A cleaning routine that works'),
   TB(['How often', 'What to do'], [
      ['Daily', 'Squeegee or wipe glass doors and faucets after use — no water left to evaporate means no spots'],
      ['Monthly', 'Soak showerheads and aerators in white vinegar; descale the coffee maker and kettle per their manuals'],
      ['As the manual directs', 'Flush the water heater; descale tankless heaters on the maker’s schedule'],
      ['Yearly', 'Retest hardness; check softener settings if you have one']]),
   P('On natural stone, some metal finishes and grout, check the maker’s care instructions before using vinegar or any acidic cleaner.'),
  ], faq_add=[
   Q('Does hard water hurt water heaters?', 'Scale reduces efficiency in gas and tankless heaters, according to an industry-funded Battelle study; electric storage heaters showed no change in electricity use in that test.'),
   Q('How do I stop hard water spots on glass?', 'Dry or squeegee the glass after each use, and clean with a mild acidic cleaner where the surface allows.')],
  sources_add=['Water Quality Association — Softened water benefits studies (Battelle)', 'Contractor magazine — Battelle finds water softeners aid energy efficiency, appliance life']),

 'sep-alternative-systems.dc.html': dict(blocks=[
   H('What alternative systems cost to install'),
   TB(['System', 'Average range', 'Average'], [
      ['Chamber', '$5,000 – $12,000', '$8,500'], ['Sand filter', '$7,000 – $18,000', '$12,500'], ['Drip', '$8,000 – $18,000', '$13,000'],
      ['Evapotranspiration', '$10,000 – $15,000', '$12,500'], ['Mound', '$10,000 – $20,000', '$15,000'], ['Aerobic treatment unit', '$10,000 – $20,000', '—']]),
   P('Figures from HomeAdvisor and Angi (' + C17 + '). Angi notes some states allow a chamber system’s leach field to be up to 50% smaller than a conventional one, which can make it fit a small lot.'),
   NOTE17,
   H('Maintenance contracts: Texas as an example'),
   UL('Texas’s environmental agency (TCEQ) says systems using secondary treatment or drip irrigation must be inspected by a maintenance company once every four months, or maintained by the homeowner where allowed.',
      'For the first two years after installation, an aerobic system must be covered by a maintenance contract; after that, some homeowners may maintain their own system.',
      'Some counties are stricter — Fort Bend County, for example, prohibits homeowners from doing this maintenance unless they are certified providers.',
      'The provider tests the system and sends reports to the permitting authority.'),
   P('Other states have their own rules. Ask your county what your permit requires before you buy a home with an alternative system.'),
  ], faq_add=[
   Q('How much does an aerobic septic system cost?', 'Published ranges are about $10,000 to $20,000 installed (' + C17 + ').'),
   Q('Do aerobic septic systems need a maintenance contract?', 'Often yes. In Texas, for example, they must be inspected every four months and covered by a contract for at least the first two years.')],
  sources_add=['HomeAdvisor — Septic system cost by type', 'Angi — Types of septic systems; chamber septic system',
               'Texas Commission on Environmental Quality — Advice for an owner of an on-site sewage facility; maintenance of OSSFs', 'Fort Bend County, TX — Maintenance contracts']),

 'cost-septic.dc.html': dict(blocks=[
   H('Installation cost by system type'),
   TB(['System type', 'Average range', 'Source'], [
      ['New system, typical range', '$3,615 – $12,408; average about $8,000', 'HomeAdvisor (member-reported projects)'],
      ['Conventional (anaerobic)', '$3,000 – $8,000', 'Angi'],
      ['Chamber', '$5,000 – $12,000', 'HomeAdvisor'],
      ['Sand filter', '$7,000 – $18,000', 'HomeAdvisor'],
      ['Drip', '$8,000 – $18,000', 'HomeAdvisor'],
      ['Mound', '$10,000 – $20,000', 'HomeAdvisor'],
      ['Aerobic treatment unit', '$10,000 – $20,000', 'Angi']]),
   P('HomeAdvisor notes labor usually makes up 50% to 70% of a septic installation, so installing the tank often costs more than the tank itself.'),
   NOTE17,
   H('Costs that come before the system'),
   UL('Soil or perc testing — required in most places before a design is approved.', 'Design and engineering, especially for mound, sand filter or aerobic systems.',
      'Permits and inspections.', 'Clearing, access for equipment and restoring the yard afterward.'),
   H('Replacing a failed drain field'),
   TB(['Item', 'Published figure', 'Source'], [
      ['Drain or leach field replacement', '$3,000 – $15,000', 'HomeGuide'],
      ['Drain field repair or rejuvenation', '$1,000 – $5,000', 'HomeGuide'],
      ['Septic tank and drain field together', 'About $6,000 on average; $2,000 – $20,000', 'Angi (via Bob Vila)'],
      ['Septic repairs, typical range', '$631 – $3,026', 'HomeAdvisor (member-reported)'],
      ['Common parts: baffle / pump repair / filter', '$300 – $900 / $250 – $400 / $200 – $300', 'HomeAdvisor']]),
   P('HomeGuide says size, slope, soil type, location and access drive the price; the drain field is usually the most expensive part because it may need a new soil test, design and permit.'),
   H('Help paying for repairs'),
   UL('USDA’s Section 504 Home Repair program offers loans of up to $40,000 to low- and very-low-income rural homeowners to repair their homes, including removing health and safety hazards such as a failed septic system.',
      'Grants of up to $10,000 (lifetime) are limited to very-low-income homeowners age 62 or older and must remove health and safety hazards; loans and grants can be combined up to $50,000.',
      'USDA lists the loan terms as 20 years at a fixed 1% interest rate; funding depends on availability in your area.',
      'Many states run septic repair loan programs, often through their clean water revolving funds; EPA keeps a list of funding sources by state.'),
   H('Ongoing costs to budget'),
   UL('Pumping every three to five years for a typical household (EPA).', 'Inspections — yearly for systems with pumps or mechanical parts (EPA).',
      'Maintenance contracts where required for aerobic and other advanced systems.', 'Electricity for pumps and aerators, and occasional parts such as floats and alarms.'),
  ], faq_add=[
   Q('How much does a new septic system cost?', 'HomeAdvisor reports a typical $3,615 to $12,408; mound and aerobic systems run about $10,000 to $20,000 (' + C17 + ').'),
   Q('How much does it cost to replace a drain field?', 'HomeGuide reports $3,000 to $15,000 for a full replacement and $1,000 to $5,000 for repair or rejuvenation (' + C17 + ').'),
   Q('Is there financial help for septic repair?', 'USDA Section 504 offers rural home repair loans up to $40,000 and, for very-low-income homeowners 62 or older, grants up to $10,000. Many states have septic loan programs too.'),
   Q('Why do mound and aerobic systems cost more?', 'They need extra parts — pump tanks, sand, aerators, controls — plus engineering and often ongoing maintenance contracts.')],
  sources_add=['HomeAdvisor — How much does a septic system cost', 'Angi — Types of septic systems (cost by type)', 'US EPA — How to care for your septic system', 'HomeGuide — Drain or leach field replacement cost', 'Angi via Bob Vila — Cost to replace a septic tank and drain field', 'HomeAdvisor — Septic tank repair cost', 'USDA Rural Development — Single family housing repair loans and grants (Section 504)', 'US EPA — Funding sources for septic systems']),
}

# cost-septic is placed as a canvas page; this pass-through lets MORE apply to it.
REWRITE = {'cost-septic.dc.html': dict(blocks=[Z.ORIG()])}
