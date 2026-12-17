# Depth pass 10 (Dec 17, 2026). Each addition answers something searchers of the page's keyword look for
# and the page did not yet cover (checked against the top results; see docs/DEPTH-TARGETS.md).
# Product statements come from manufacturer documents or are attributed to the named source.
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, OL, TB, CO, Q = Z.H, Z.P, Z.UL, Z.OL, Z.TB, Z.CO, Z.Q

C17 = 'checked Dec 17, 2026'
NOTE17 = CO('info', 'About the prices:', 'ranges are figures published by the sources named in each row (' + C17 + '), not quotes we collected. Use them to sanity-check two or three itemized local quotes.')

MORE = {
 'sep-risers-lids.dc.html': dict(blocks=[
   H('What risers cost'),
   TB(['Item', 'Published figure', 'Source'], [
      ['Riser installed', '$200 – $400', 'Angi'],
      ['Professional installation, parts and labor', '$300 – $400 on average', 'FreshWater Systems'],
      ['20 × 12-inch kit with lid, riser, adapter ring and safety lid', 'About $120', 'FreshWater Systems']]),
   P('Angi notes two risers cost roughly double and concrete risers cost more to install than plastic. Adding the riser during a scheduled pump-out can save money, because the lid is already dug up.'),
   NOTE17,
   H('What a riser kit includes'),
   UL('An adapter ring fastened and sealed to the tank opening.', 'Riser sections stacked to grade — a 24-inch diameter is typical, with 16- and 30-inch also sold (InspectAPedia).',
      'A lid that fastens down with screws or a lock.', 'Optionally, a safety screen or pan inside the riser — one maker rates its screen for up to 1,000 pounds.'),
   H('Lid safety rules'),
   UL('Code language such as Clackamas County, Oregon’s requires riser lids to be secure for child safety and watertight.',
      'Premier Tech notes some areas require an additional safety lid or screen under the main lid.',
      'A watertight lid also keeps rain and surface water out of the tank, which would otherwise overload the drain field.'),
   P('Before risers, lids were often buried 2 to 3 feet deep, partly so no one could open them. A riser brings the lid to the surface, so the screws and any inner safety screen do that job instead.'),
  ], faq_add=[
   Q('How much does a septic tank riser cost?', 'About $200 to $400 installed per riser, according to Angi (' + C17 + ').'),
   Q('Do septic riser lids have to be locked?', 'Many codes require riser lids to be secured against children and watertight; some areas also require an inner safety lid or screen.'),
   Q('Can a riser be added during pumping?', 'Yes, and it is often cheaper then, because the tank lid is already exposed.')],
  sources_add=['Angi — What is a septic tank riser (cost)', 'FreshWater Systems — What is a septic tank riser kit', 'InspectAPedia — Septic tank risers (sizes, code language)',
               'Premier Tech — How to install a Polylok riser (safety lids)', 'RC Worst — Septic tank risers']),

 'sep-perc-tests.dc.html': dict(blocks=[
   H('How the result is calculated'),
   P('The rate is the minutes it takes water in the test hole to drop one inch. University of Nebraska–Lincoln Extension gives the arithmetic: if the water drops 2 inches in 30 minutes, the rate is 30 ÷ 2 = 15 minutes per inch (mpi). The field rate is the average of the last readings from all test holes.'),
   UL('Wikipedia’s summary of common practice uses five holes — one at each corner of the proposed field and one in the middle.',
      'HomeAdvisor notes required hole spacing varies from one every 50 feet to one per lot.',
      'Fixr notes deeper or wider holes that need a backhoe can add $200 or more.'),
   H('What counts as a pass'),
   P('There is no single national number — your state or county code decides. Published examples show how widely they vary:'),
   TB(['Source', 'Range described as acceptable'], [
      ['Angi', '5 – 60 minutes per inch for traditional systems'],
      ['Bob Vila', '10 – 60 minutes per inch for a leach field'],
      ['HomeServe', '1 – 30 minutes per inch'],
      ['Fixr', 'Under 1 or over 60 mpi is not ideal; 30 – 60 may need hydraulic analysis']]),
   P('Soil that drains too fast can let effluent reach groundwater before it is treated; soil that drains too slowly lets it pool at the surface. Connecticut’s code, for example, treats soil slower than 30 minutes per inch or faster than 1 minute per inch as an “area of special concern”, and a Waterbury, CT form marks such sites as needing a licensed engineer’s plan. Granby, CT notes at least two perc tests are required there: one in the primary area and one in the reserve area.'),
   H('If the test fails'),
   UL('Ask whether another part of the lot tests better — Angi notes a failed test can mean re-digging elsewhere.',
      'Slow soils may qualify for a mound, sand filter or other engineered system.',
      'Who may run the test varies: HomeAdvisor notes some places require a licensed professional while others let the homeowner do it.'),
  ], faq_add=[
   Q('How is a perc test rate calculated?', 'Minutes elapsed divided by inches of drop — for example, 2 inches in 30 minutes is 15 minutes per inch (University of Nebraska Extension).'),
   Q('What is a good perc test result?', 'It depends on your local code; published examples range from 1 – 30 to 10 – 60 minutes per inch.'),
   Q('How many holes does a perc test need?', 'Your code decides. A common pattern is five — one at each corner of the field and one in the center.')],
  sources_add=['University of Nebraska–Lincoln Extension — G1472, Septic system perc testing', 'Angi — Perc test for septic; perc test cost',
               'Bob Vila — What is a perc test', 'HomeServe — What is a percolation test', 'Fixr — Perc test cost', 'HomeAdvisor — Perc test cost',
               'Connecticut DPH — Regulations outline (areas of special concern)', 'City of Waterbury, CT — Technical standards form', 'Town of Granby, CT — What is a perc test']),

 'brand-kinetico.dc.html': dict(blocks=[
   H('Product lines, from Kinetico’s documents'),
   TB(['Line', 'What Kinetico documents'], [
      ['Premier XP (e.g. S150 XP, S250 XP, Q850 OD XP)', 'Non-electric, twin-tank; one tank always in service; regenerates on demand; Platinum 10 Year Limited Warranty; most models WQA-certified to NSF/ANSI 44 (the brochure lists a few that are not)'],
      ['Signature Series', 'Non-electric twin-tank softener that meters water use and regenerates on demand']]),
   P('Kinetico’s residential warranty says it can be transferred to a later owner if the system stays where it was first installed — useful when buying a house that already has one. ConsumerAffairs notes the company was founded in 1970 and sells through local dealers rather than with posted prices.'),
   H('What quotes look like'),
   P('Because prices come from local dealers, published figures vary widely, and several come from competing sellers. Treat them as context, not a quote:'),
   TB(['Source', 'Figure', 'Note'], [
      ['BestCompany', '$500 – $5,000+ installed', 'Entry, mid-range and high-end tiers'],
      ['Mid-Atlantic Water (a competing seller)', 'Callers report $5,000 – $7,000 for twin-tank models', 'Also reports Premier XP at 10 years and Signature at 5 years of warranty'],
      ['SoftPro (a competing seller)', '$5,000 – $7,000 before installation on one page; $2,000 – $6,500 installed on another', 'Even one seller’s figures disagree']]),
   NOTE17,
   H('Before you sign'),
   UL('Ask for the exact model, capacity and the hardness and iron numbers it was sized from.',
      'Ask for the NSF/ANSI 44 certification and efficiency rating for that model — it lets you compare salt and water use with any other softener.',
      'Get the warranty for your exact model in writing; terms differ between lines.',
      'If the sale happens in your home, the FTC’s Cooling-Off Rule gives you three business days to cancel most sales of $25 or more.'),
  ], faq_add=[
   Q('Does a Kinetico water softener need electricity?', 'No. Kinetico documents its Premier XP and Signature softeners as non-electric, powered by moving water.'),
   Q('How much does a Kinetico water softener cost?', 'Prices come from local dealers; published figures range from about $500 to $7,000 depending on model and source (' + C17 + '). Get a written, itemized quote.'),
   Q('How long is the Kinetico warranty?', 'Kinetico’s Premier XP brochure lists a Platinum 10 Year Limited Warranty; other lines differ. Get the terms for your exact model in writing.')],
  sources_add=['Kinetico — Premier XP water softeners brochures (S250, Q850)', 'Kinetico — Limited warranty for residential applications', 'TapWaterData — Kinetico product lines (from Kinetico product pages)', 'ConsumerAffairs — Kinetico Water Systems',
               'BestCompany — Kinetico water softener cost, ' + C17, 'Mid-Atlantic Water — Kinetico water softener cost (competing seller), ' + C17,
               'SoftPro — SoftPro vs Culligan vs Kinetico (competing seller), ' + C17, 'US FTC — Cooling-Off Rule']),

 'wq-hard-vs-soft.dc.html': dict(blocks=[
   H('Is hard water bad for your health?'),
   P('Penn State Extension says calcium and magnesium — the minerals that make water hard — have no adverse health effects and are essential nutrients. A reference summary from EBSCO notes the World Health Organization has found no significant negative health effects from hard water. The issues are practical: scale, soap scum and shorter appliance life.'),
   H('How much sodium softened water adds'),
   P('A study in the Archives of Internal Medicine (1997) measured softened well water: sodium averaged 278 mg/L, ranging from 46 to 1,219 mg/L, and 17% of homes were above 400 mg/L — about 2.5 times the local city water. The authors concluded the extra sodium is unlikely to be a health risk for most people, but may matter for those on severely sodium-restricted diets.'),
   UL('Minnesota’s Department of Health advises anyone with a history of high blood pressure to talk to a doctor about drinking softened water.',
      'Common fixes: leave the kitchen cold tap on unsoftened water, use potassium chloride instead of salt, or add an RO filter at the drinking tap.'),
   H('Softening is a choice, not a requirement'),
   P('Minnesota’s Department of Health points out there is no requirement to soften water. It also warns that very soft water can be more corrosive to pipes, which can raise lead and copper in drinking water — one reason not to soften the water lines you drink from unless you need to.'),
   H('Hardness scales differ'),
   TB(['Source', 'Soft', 'Next step up'], [
      ['USGS', '0 – 60 mg/L', 'Moderately hard 61 – 120 mg/L'],
      ['Penn State Extension', 'Under 1 gpg (under 17 mg/L)', 'Slightly hard 1 – 3.5 gpg (17 – 60 mg/L)']]),
   P('So “soft” in one chart can be “slightly hard” in another. Use the number from your test, not the label.'),
  ], faq_add=[
   Q('Is hard water bad for you?', 'Not for most people. Penn State Extension notes calcium and magnesium are essential nutrients with no adverse health effects; the problems are scale and soap scum.'),
   Q('How much sodium does a water softener add?', 'It depends on hardness. One study of softened well water found an average of 278 mg/L, though the authors judged it unlikely to harm most people.'),
   Q('Do I have to soften my water?', 'No. Minnesota’s health department notes softening is a personal choice.')],
  sources_add=['USGS — Hard water and soft water FAQ; water hardness categories', 'Penn State Extension — Water softening',
               'Archives of Internal Medicine (1997) — Sodium concentration of water from softeners', 'Minnesota Department of Health — Home water softening FAQ',
               'EBSCO Research Starters — Hard water']),

 'filt-pitcher-filters.dc.html': dict(blocks=[
   H('Replacement intervals, from Brita’s own FAQ'),
   TB(['Brita filter', 'Replace every'], [
      ['Standard (white)', '40 gallons, about 2 months'], ['Elite (blue)', '120 gallons, about 6 months'],
      ['Stream (gray)', '40 gallons, about 2 months'], ['Faucet systems (SAFF-100, FF-100)', '100 gallons, about 4 months']]),
   P('Brita adds that hard water may mean changing filters more often, and that only drinkable water should go through the pitcher.'),
   H('Lead: only some cartridges are certified'),
   UL('Brita’s Elite filter (model OB06) is certified to NSF/ANSI 53 for lead by NSF, and its label lists WQA certification to NSF/ANSI 42, 53 and 401 and IAPMO R&T certification to 53.',
      'Michigan’s health department notes standard pitcher filters are not certified to remove lead.',
      'Michigan notes EPA also recommends NSF/ANSI 42 certification for particulate reduction (Class I) in a lead filter.',
      'Discard the first three pitchers after inserting a new filter, as Michigan’s Brita instructions say.'),
   H('Cost per gallon (our arithmetic)'),
   P('H-E-B listed a 2-pack of Brita Elite filters at $35.77, or $17.89 per filter (' + C17 + '). At 120 gallons, that is about 15 cents per gallon. Compare any pitcher the same way: cartridge price ÷ rated gallons. A cheaper cartridge rated for far fewer gallons can cost more per gallon.'),
  ], faq_add=[
   Q('How often should I change a Brita filter?', 'Brita says every 40 gallons (about 2 months) for Standard and Stream filters and every 120 gallons (about 6 months) for Elite.'),
   Q('Do Brita filters remove lead?', 'Only the Elite filter is certified for lead (NSF/ANSI 53). Michigan’s health department notes standard filters are not.'),
   Q('Why throw away the first pitchers of water?', 'To rinse loose carbon fines from a new filter; Brita’s instructions say to discard the first three pitchers.')],
  sources_add=['Brita — Pitcher FAQs (replacement intervals); Elite filter product page', 'Brita Elite OB06 packaging (certification statement)',
               'Michigan Department of Health and Human Services — How to use your Brita pitcher filter certified to reduce lead', 'H-E-B — Brita Elite filters 2-pack listing, ' + C17]),

 'bg-well-water-filtration.dc.html': dict(blocks=[
   H('What “well water filters” usually cover — and what they miss'),
   P('InspectandTest points out that most products sold as “well water filters” target sediment, staining and taste — and do not treat bacteria, the most important thing to test for. University of Georgia Extension likewise lists bacteria among the things activated carbon does not remove. If your test shows coliform, plan for disinfection separately.'),
   H('Test before you buy, and again later'),
   UL('Test for hardness, iron, manganese, pH, hydrogen sulfide, TDS and bacteria at minimum; bacteria needs a state-certified lab.',
      'Retest every year and after any change in taste, color or smell — well water can shift with the seasons and the water table.',
      'Very high iron or difficult chemistry can call for an oxidation stage ahead of the filter; a specialist should match it to the numbers.'),
   H('Upkeep by stage'),
   TB(['Stage', 'Routine care'], [
      ['Sediment filter', 'Change cartridges or flush the spin-down as pressure drops'],
      ['Iron / sulfur filter', 'Automatic backwash; replace or regenerate media per the maker'],
      ['Softener', 'Keep salt topped up; check for salt bridges'],
      ['UV', 'Replace the lamp and clean the quartz sleeve on the maker’s schedule (often yearly)'],
      ['Drinking-water RO', 'Change prefilters on schedule; membrane every few years'],
      ['Whole system', 'Retest the water after installation and yearly']]),
   H('Questions to ask before buying'),
   UL('Which contaminants is each stage certified for, and to which standard?',
      'Is every stage rated for your peak flow — the gallons per minute when several taps run?',
      'Does your well pump deliver the backwash rate the iron filter or softener needs?',
      'Where will backwash and regeneration water drain, and is that allowed with your septic system?',
      'Who services it locally, and what does a year of filters, salt and lamps cost?'),
  ], faq_add=[
   Q('Will a whole-house well filter remove bacteria?', 'Usually not. Most well filters target sediment, iron and taste; bacteria need a fixed well, disinfection and a Class A UV system.'),
   Q('How often should I test well water after installing filtration?', 'Right after installation and then every year, or sooner after any change in taste, color or smell.')],
  sources_add=['InspectandTest — Best well water filter guide (what listings cover)', 'UGA Extension — Bulletin 1542, Activated carbon filtration', 'Crystal Quest — Well water filtration (oxidation for difficult chemistry)']),
}
