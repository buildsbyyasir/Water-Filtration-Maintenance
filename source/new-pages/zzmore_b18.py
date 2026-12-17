# Depth pass 18 (Dec 17, 2026). Each addition answers something searchers of the page's keyword look for
# and the page did not yet cover (checked against the top results; see docs/DEPTH-TARGETS.md).
# Product statements come from maker documents, certifier listings or official records.
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, OL, TB, CO, Q = Z.H, Z.P, Z.UL, Z.OL, Z.TB, Z.CO, Z.Q

MORE = {
 'filt-gravity.dc.html': dict(blocks=[
   H('The Berkey stop-sale orders'),
   P('Gravity filters made headlines when EPA acted against Berkey. In May 2023 EPA issued a Stop Sale, Use, or Removal Order to Berkey International under the federal pesticide law (FIFRA), and earlier orders to some dealers, because Black Berkey filter elements contain silver and EPA treated them as unregistered pesticide devices. EPA’s orders quoted label claims such as virus and bacteria removal percentages.'),
   UL('Berkey challenged the order in court; a federal appeals court found Berkey had not shown it was likely to win that challenge.',
      'The dispute is about pesticide registration, not a finding about how well the filters remove contaminants.',
      'One practical result has been limited availability of replacement elements.'),
   P('Whatever brand you consider, the safer test is the same: find the exact element model on an NSF, WQA or IAPMO listing for the contaminants you care about.'),
   H('What gravity filters can and cannot do for germs'),
   UL('CDC lists filters with an absolute pore size of 0.3 micron or smaller, ultrafiltration, nanofiltration or reverse osmosis as removing bacteria.',
      'For Cryptosporidium, CDC points to an absolute 1-micron pore size or NSF/ANSI 53 or 58 “cyst reduction” certification.',
      'Viruses are much smaller; CDC’s guidance for water that may contain them is disinfection, and boiling is the most reliable way to kill germs.'),
  ], faq_add=[
   Q('Why did EPA stop Berkey filter sales?', 'EPA said the silver in Black Berkey elements made them pesticide devices that needed registration under FIFRA. The orders were about registration, not a test of filtration performance.'),
   Q('Can a gravity filter make creek or lake water safe?', 'Only if the element is certified for the germs involved. CDC says boiling is the most reliable way to kill germs; otherwise disinfect after filtering.')],
  sources_add=['US EPA Region 8 — Stop Sale, Use, or Removal Orders, Berkey International and dealers (FIFRA, 2022–2023)', 'US Court of Appeals for the First Circuit — Berkey International v. EPA (via FindLaw)',
               'CDC — About choosing home water filters']),

 'filt-faucet-mount.dc.html': dict(blocks=[
   H('What a real data sheet tells you'),
   P('PUR’s performance data sheet for its RF9999 (PUR PLUS) and RF3375 faucet filters shows the details worth checking on any brand:'),
   TB(['Line on the data sheet', 'PUR faucet filters'], [
      ['Standards tested', 'NSF/ANSI 42, 53 and 401'], ['Certified by', 'NSF International and WQA (both listed on PUR documents)'],
      ['Capacity', '100 gallons; PUR also says change about every 3 months'], ['Working pressure', '20 – 100 psi'],
      ['Water temperature', 'Do not use water above 100 °F — it can damage the filter']]),
   P('PUR’s owner’s manual notes the filter-change light runs on a non-replaceable battery that eventually stops, while the filter keeps working — so track gallons or dates yourself. PUR also states its filters do not filter microbes.'),
   H('Lead: what to look for'),
   UL('EPA advises choosing a filter certified to NSF/ANSI 53 for lead reduction and NSF/ANSI 42 for particulate reduction (Class I).',
      'NSF’s listings mark some products as meeting Michigan’s EGLE “Filter First” program, which uses that same pair of certifications.',
      'Use the filtered setting for drinking and cooking only; switch to unfiltered for dishes so the cartridge lasts.'),
  ], faq_add=[
   Q('How long does a faucet water filter last?', 'PUR rates its faucet filters at 100 gallons or about 3 months; Brita lists 100 gallons or about 4 months for its faucet filters. Check your model’s data sheet.'),
   Q('Can I run hot water through a faucet filter?', 'No. PUR says water above 100 °F can damage the filter; switch to unfiltered for hot water.')],
  sources_add=['PUR — Faucet mount performance data sheet (RF9999, RF3375)', 'PUR — Faucet filtration system owner’s manual', 'US EPA — How to identify filters certified to reduce lead (June 2024)',
               'NSF — Certified product listings (Michigan Filter First note)']),

 'filt-inline.dc.html': dict(blocks=[
   H('Check your water pressure first'),
   P('Every inline filter drops some pressure, and refrigerators need a minimum to make ice and dispense properly. Published requirements:'),
   TB(['Maker', 'Pressure required at the refrigerator'], [
      ['GE Appliances', '20 – 120 psi without a filter; 40 – 120 psi on models with a water filter'],
      ['Whirlpool', '30 – 120 psi for most models with water and ice'],
      ['KitchenAid (some models)', '35 – 120 psi']]),
   UL('Whirlpool’s quick test: with the fridge filter removed, if one cup dispenses in 8 seconds or less, pressure meets the minimum.',
      'Low pressure shows up as slow dispensing, small or hollow ice cubes, or little ice.',
      'A clogged filter — inline or internal — is a common cause; replace it before calling for service.',
      'If the fridge is fed from an RO system, Whirlpool says the fridge’s own filter can cut pressure further and suggests removing it.'),
   H('Doubling up filters'),
   P('Putting an inline filter ahead of a fridge that already has its own filter adds a second pressure drop and a second cartridge to replace. Most owners use one or the other; follow the refrigerator manual, which may require its own filter or a bypass plug if the internal filter is removed.'),
  ], faq_add=[
   Q('Why did my ice maker slow down after adding an inline filter?', 'The extra filter may have dropped pressure below the fridge’s minimum. Check pressure and the filter, and avoid stacking two filters.'),
   Q('What water pressure does a refrigerator need?', 'GE lists 40 – 120 psi for models with a filter; Whirlpool lists 30 – 120 psi for most models.')],
  sources_add=['GE Appliances — Required PSI water pressure for appliances', 'Whirlpool — Ensuring correct water pressure; refrigerator use and care guides', 'KitchenAid — Ensuring correct water pressure']),

 'wq-alkaline.dc.html': dict(blocks=[
   H('What “normal” pH means for tap water'),
   P('EPA’s secondary (non-enforceable) standard recommends drinking water pH of 6.5 to 8.5 for taste and to limit pipe problems. Massachusetts’ health department adds that utilities sometimes raise pH somewhat, up to about 9, to reduce lead and other metals leaching from pipes.'),
   H('When pH is too high'),
   P('Massachusetts’ guidance describes what significantly elevated pH does:'),
   UL('The water can feel slippery and taste alkaline (bitter).', 'Soaps and detergents lather poorly.', 'Deposits form in pipes and on clothing.',
      'At very high values, it can irritate eyes, skin and mucous membranes; the state recommends pH 11 as an upper do-not-use, do-not-drink level.'),
   P('Most alkaline drinking products sit well below that, but if a home system raises pH far above the 6.5 – 8.5 range, expect scale and taste changes.'),
   H('Low pH matters more for most homes'),
   P('Acidic water below about 6.5 is the more common household problem: it can corrode copper and leach lead from plumbing. If your test shows low pH, the fix is an acid neutralizer or corrosion control — and a lead and copper test — not an alkaline drinking-water gadget.'),
  ], faq_add=[
   Q('What pH should drinking water be?', 'EPA recommends 6.5 to 8.5 as a non-enforceable guideline for taste and corrosion control.'),
   Q('Can water be too alkaline?', 'Yes. High pH can taste bitter, feel slippery, cause scale and, at very high levels, irritate skin and eyes.')],
  sources_add=['US EPA — Secondary drinking water standards: guidance for nuisance chemicals', 'Massachusetts Department of Public Health — Recommended pH action level']),

 'home-sewer-backup.dc.html': dict(blocks=[
   H('Is it covered by insurance?'),
   UL('Minnesota’s Commerce Department states that neither flood insurance nor a typical homeowners policy covers damage from sewer backups or sump pumps that cannot keep up with heavy rain.',
      'Most insurers sell a separate water or sewer backup endorsement that adds this coverage, usually with its own limit.',
      'Insurers note the endorsement still does not cover flooding from outside, or damage from wear and tear and poor maintenance.',
      'Read your policy now; after a backup is too late to add coverage.'),
   H('Backwater valves'),
   P('A backwater valve on the main sewer line has a flap that closes when sewage tries to flow back toward the house, as during heavy rain when city sewers surcharge. Retrofitting one means excavating or opening the main line to cut in the valve, so it is plumber work; ask your city whether a permit is needed and how the valve should be checked so debris does not keep the flap from closing.'),
   H('Septic or city sewer: who to call'),
   TB(['Sign', 'Likely source', 'Call'], [
      ['Only one fixture backs up', 'Branch drain clog', 'Plumber'],
      ['Lowest drains back up when others are used', 'Main line or septic', 'Plumber or septic service'],
      ['Neighbors have backups too', 'City sewer main', 'City or sewer utility first'],
      ['Septic alarm or wet spots over the field', 'Septic tank or drain field', 'Septic service']]),
  ], faq_add=[
   Q('Does homeowners insurance cover sewer backup?', 'Usually not without a sewer or water backup endorsement. Minnesota’s Commerce Department notes neither flood insurance nor a typical homeowners policy covers it.'),
   Q('What is a backwater valve?', 'A valve on the main sewer line that closes to stop sewage from flowing back into the house when the city sewer is overloaded.')],
  sources_add=['Minnesota Department of Commerce — Sewer backup policy', 'Amica — Water backup coverage', 'Insurance.com — What is water backup coverage', 'HomeServe — Backwater valve installation']),

 'brand-brita-vs-pur.dc.html': dict(blocks=[
   H('Who certified what'),
   TB(['Product', 'Certifier named on the maker’s documents', 'Notes'], [
      ['Brita Elite pitcher filter', 'NSF (NSF/ANSI 53 lead); WQA and IAPMO R&T also listed on packaging', 'On Pennsylvania DEP’s list of devices certified for PFOA/PFOS (Nov 2025)'],
      ['PUR PLUS pitcher filter (PPF951K)', 'IAPMO R&T to NSF/ANSI 42, 53 and 401', 'PUR data sheet'],
      ['PUR faucet filters (RF9999, RF3375)', 'NSF International and WQA to NSF/ANSI 42, 53 and 401', 'Working pressure 20 – 100 psi']]),
   P('Neither is certified to filter microbes: PUR states its filters do not filter microbes, and Brita says to filter only drinkable water. PUR’s marketing compares its filters with Brita’s standard pitcher filter (model OB03), not the Elite — read comparison claims for which models they mean.'),
   H('Compare cost per gallon yourself'),
   OL('Find the rated gallons on each data sheet (for example, 40 for standard pitcher filters, 120 for Brita Elite, 100 for faucet filters).',
      'Divide the price you pay for one cartridge by its rated gallons.',
      'Multiply by how many gallons you drink and cook with in a year.',
      'Only compare cartridges certified for the same contaminants.'),
  ], faq_add=[
   Q('Is PUR or Brita certified for more contaminants?', 'It depends on the model. Compare the specific cartridge’s performance data sheet and certifier listing rather than brand-level claims.'),
   Q('Do Brita or PUR filters remove bacteria?', 'No. PUR states its filters do not filter microbes, and Brita says to use only drinkable water.')],
  sources_add=['PUR — Pitcher filter performance data sheet (PPF951K, PPF900Z)', 'PUR — Faucet mount performance data sheet (RF9999, RF3375)', 'Brita Elite OB06 packaging and product page', 'Brita — Pitcher FAQs (filter only potable water)',
               'Pennsylvania DEP — Point-of-use devices certified for reduction of PFAS (Nov 2025)']),
}
