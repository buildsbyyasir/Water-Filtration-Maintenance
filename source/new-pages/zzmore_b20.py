# Depth pass 20 (Dec 17, 2026). Each addition answers something searchers of the page's keyword look for
# and the page did not yet cover (checked against the top results; see docs/DEPTH-TARGETS.md).
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, OL, TB, CO, Q = Z.H, Z.P, Z.UL, Z.OL, Z.TB, Z.CO, Z.Q

MORE = {
 'soft-benefits.dc.html': dict(blocks=[
   H('What the research actually shows'),
   TB(['Claim', 'What was tested', 'Result'], [
      ['Softened water keeps gas water heaters efficient', 'Battelle lab test for the Water Quality Research Foundation (the research arm of the Water Quality Association), 2009; accelerated scaling', 'Gas storage and tankless heaters on softened water kept their rated efficiency; electric storage heaters used no more electricity on hard water, though their elements were expected to wear out sooner'],
      ['Hard water clogs low-flow fixtures', 'Same Battelle program, accelerated test', 'Low-flow showerheads and faucets on unsoftened water clogged in under seven days of accelerated testing'],
      ['Softeners help eczema', 'Softened Water Eczema Trial (SWET): 336 children with moderate or severe eczema in hard-water areas of England, randomised, observer-blind', 'No additional benefit over usual eczema care on the main measure; families still felt it helped']]),
   CO('info', 'Who paid for it:', 'the Battelle work was commissioned by the water treatment industry’s research foundation. It was a controlled lab test, not a survey of real homes, so treat the numbers as best-case.'),
   H('Sodium and diets'),
   P('The Vermont Department of Health notes that EPA recommends no more than 20 mg/L of sodium in drinking water for people restricted to 500 mg of sodium a day. At NDSU’s estimate of about 8 mg/L per grain removed, softening water of just 3 grains per gallon would pass that level (our arithmetic) — so anyone on a strict low-sodium diet should keep an unsoftened or RO tap for drinking and ask their doctor.'),
   H('Is hard water bad for you?'),
   P('No. The Vermont Department of Health says hard water is not a health risk and its calcium and magnesium can add to your mineral intake. The case for a softener is about scale, soap and maintenance, not health.'),
  ], faq_add=[
   Q('Do water softeners save money on water heating?', 'An industry-funded Battelle lab study found gas water heaters on softened water kept their rated efficiency while hard water reduced it. Electric heaters showed no difference in electricity use. Real savings depend on your hardness and fuel.'),
   Q('Does a water softener help eczema?', 'A large randomised trial in children (SWET) found no added benefit over usual eczema care, although many families felt it helped.')],
  sources_add=['Water Quality Association — Softened water benefits studies (Battelle, 2009–2010)', 'Contractor magazine — Battelle finds water softeners aid energy efficiency, appliance life',
               'Thomas KS et al. — A randomised controlled trial of ion-exchange water softeners for the treatment of eczema in children (PLoS Medicine, 2011)',
               'Vermont Department of Health — Hardness in drinking water']),

 'filt-hard-water-treatment.dc.html': dict(blocks=[
   H('How hard is hard? Read your number'),
   TB(['USGS class', 'mg/L as calcium carbonate', 'Grains per gallon (÷ 17.1)'], [
      ['Soft', '0 – 60', 'about 0 – 3.5'], ['Moderately hard', '61 – 120', 'about 3.5 – 7'], ['Hard', '121 – 180', 'about 7 – 10.5'], ['Very hard', 'over 180', 'over about 10.5']]),
   P('Lab reports and utility reports usually give hardness in mg/L (the same as ppm); softener sizing uses grains per gallon. One grain per gallon equals about 17.1 mg/L. Note that some states use different cut-offs — Vermont, for example, calls water hard from 151 mg/L.'),
   H('Do salt-free and magnetic devices work?'),
   P('An Arizona State University study for the WateReuse Research Foundation ran each device for 20 days and measured the scale formed inside a water heater:'),
   UL('Template-assisted crystallization (TAC) cut scale formation by more than 88%.', 'Electromagnetic and electrically induced precipitation devices cut it by roughly half.',
      'Ion exchange and capacitive deionization reduced scale efficiently.', 'Without treatment the deposit was hard calcite that needed acid washing to remove.'),
   P('None of the salt-free devices remove calcium and magnesium, so you still get spots on glass and less soap lather than with a softener. They are a reasonable choice where salt discharge is restricted and scale in heaters is the main concern.'),
   H('A simple decision path'),
   OL('Under about 3.5 gpg: usually no treatment needed.', '3.5 – 7 gpg: treat if scale or spots bother you; a conditioner or softener both work.',
      'Over about 7 gpg: a softener gives the biggest change; add an RO tap if you want low-sodium drinking water.', 'Iron or manganese present: treat those first, or choose equipment rated for them.'),
  ], faq_add=[
   Q('What hardness level needs a water softener?', 'USGS calls water hard above 120 mg/L (about 7 grains per gallon). Many homes choose a softener above that level; below it, treatment is optional.'),
   Q('Do magnetic water softeners work?', 'In an Arizona State University test, electromagnetic devices reduced scale in a water heater by about half — less than template-assisted crystallization or ion exchange — and they do not soften water.')],
  sources_add=['USGS — Hardness of water (classification)', 'Maryland Geological Survey — Hardness (1 gpg = 17.118 mg/L)', 'WateReuse Research Foundation 08-06 — Evaluation of alternatives to domestic ion exchange water softeners (Arizona State University)',
               'Vermont Department of Health — Hardness in drinking water']),

 'wq-home-testers.dc.html': dict(blocks=[
   H('Can a home kit catch lead?'),
   P('Not reliably. A 2021 study in Environmental Science & Technology tested at-home lead-in-water kits: binary test strips detected dissolved lead at levels relevant to drinking water but failed to detect particulate lead — the flakes and particles that often cause high lead results from old solder and fixtures. A negative strip does not rule lead out; use a state-certified lab, and follow the lab’s sampling instructions (usually first-draw water).'),
   H('Using a TDS meter properly'),
   UL('Calibrate with the solution the maker specifies, and check it against a known standard now and then.', 'Test at room temperature or use a meter with temperature compensation.',
      'Rinse the probe with the water you are testing and do not touch the electrodes.', 'Record readings with the date so you can see trends.'),
   P('To check an RO system, measure tap water and RO water the same day. Rejection = (tap TDS − RO TDS) ÷ tap TDS. For example, 300 ppm in and 30 ppm out is 90% rejection (our arithmetic). Compare the result with the percentage in your RO system’s performance data sheet; a steady drop means membranes or filters need attention.'),
   H('Getting good results from strips and drop kits'),
   UL('Check the expiry date; strips lose accuracy as they age and once the bottle is opened.', 'Time the reading exactly as the instructions say, in good daylight.',
      'Test chlorine right away — it fades as the sample sits.', 'For hardness to set a softener, a drop-count titration kit is usually more precise than a strip.'),
  ], faq_add=[
   Q('Do home lead water test strips work?', 'They can detect dissolved lead but, in a 2021 study, failed to detect particulate lead. Use a certified lab for lead.'),
   Q('How do I check if my RO system is working?', 'Compare TDS of tap water and RO water. Rejection is the drop divided by the tap reading; compare it with the system’s performance data sheet.')],
  sources_add=['Challenges of Detecting Lead in Drinking Water Using at-Home Test Kits — Environmental Science & Technology, 2021', 'NSF/ANSI 58 — Reverse osmosis drinking water treatment systems (performance data sheet)']),

 'wq-ph.dc.html': dict(blocks=[
   H('Neutralizer or chemical feed?'),
   TB(['Option', 'How it works', 'Trade-offs'], [
      ['Calcite neutralizing filter', 'Water dissolves calcium carbonate as it passes through', 'Adds hardness; can lower pressure; media is used up and must be topped up'],
      ['Calcite blended with magnesium oxide', 'Stronger media for more acidic water', 'Raises pH faster; too much can overshoot'],
      ['Soda ash injection', 'A feed pump injects sodium carbonate solution', 'No added hardness; handles water as low as pH 4; adds some sodium; pump and tank need upkeep']]),
   P('The Extension drinking water resource notes that neutralizing filters raise hardness and can cause pressure loss, while soda ash injection raises pH to near neutral without hardness problems and can treat water with pH as low as 4. Equipment suppliers commonly say plain calcite suits water from about pH 6.0 to 6.9, with a blend or chemical feed below that — confirm with the maker’s sizing for your flow rate.'),
   CO('warn', 'Chemical feeds:', 'soda ash and especially sodium hydroxide are caustic. Installation and pump setup are jobs for a water treatment professional.'),
   H('Order of treatment'),
   OL('Test pH, alkalinity, hardness, iron and manganese, and lead and copper at the tap.', 'Correct pH first — many iron filters need it near neutral.', 'Then iron or sulfur treatment, then a softener if needed.', 'Retest lead and copper after correction to confirm it worked.'),
  ], faq_add=[
   Q('What is the best way to raise pH in well water?', 'A calcite neutralizing filter is the usual choice for mildly acidic water; soda ash injection is used for more acidic water or where added hardness is a problem.'),
   Q('Does an acid neutralizer make water hard?', 'Yes, somewhat. Calcite adds calcium as it dissolves; soda ash injection does not.')],
  sources_add=['Extension Foundation (drinking-water.extension.org) — Drinking water treatment: pH adjustment', 'Clean Water Store — Choosing a calcite neutralizer for acid well water (supplier guidance)']),

 'wq-ccr.dc.html': dict(blocks=[
   H('What changes in 2027'),
   P('EPA revised the CCR rule in 2024. The changes apply from January 1, 2027, starting with the reports due July 1, 2027, which cover 2026 data.'),
   UL('Systems serving 10,000 or more people must send reports twice a year: the first by July 1, the second by December 31.',
      'Reports must be clearer and more accessible, with help for people with limited English or accessibility needs.',
      'Reports must include information about the system’s efforts to keep lead out of drinking water.'),
   H('How to find yours'),
   UL('Check your water bill or the utility’s website; search for “water quality report” plus your utility name.', 'EPA’s CCR page links to many reports.', 'Renters can ask the landlord or the utility directly.',
      'Private wells have no CCR — test your own water.'),
   H('A quick five-minute read'),
   OL('Find the violations column — any “yes” is the first thing to look at.', 'Compare each detected level with its MCL.', 'Look at lead and copper: the 90th percentile and how many sites were above the action level.',
      'Read the source water section to see where your water comes from.', 'Note anything that matters for your household, such as nitrate with an infant.'),
  ], faq_add=[
   Q('Are Consumer Confidence Reports changing?', 'Yes. From 2027, systems serving 10,000 or more people must deliver them twice a year, and reports must be easier to read and include information on lead.'),
   Q('Where do I find my water quality report?', 'On your bill or your utility’s website; ask the utility if you cannot find it. Private wells have no report.')],
  sources_add=['US EPA — Consumer Confidence Report rule revisions (final rule, May 2024)', 'AWWA — EPA issues revised requirements for Consumer Confidence Reports', 'Massachusetts DEP — EPA 2027 Consumer Confidence Report rule revisions']),

 'tr-iron-sulfur-removal.dc.html': dict(blocks=[
   H('Which method fits your test result'),
   TB(['Method', 'Approximate range from extension guides', 'Source'], [
      ['Water softener', 'Dissolved iron under 5 mg/L, pH above 6.7, hardness 3 – 20 gpg', 'Penn State Extension'],
      ['Phosphate feed (keeps iron dissolved, doesn’t remove it)', 'Up to 3 mg/L combined iron and manganese', 'Virginia Cooperative Extension'],
      ['Oxidizing filter', 'Up to about 15 mg/L combined', 'Virginia Cooperative Extension; Connecticut DPH'],
      ['Oxidation then filtration', 'Most effective above 10 mg/L combined', 'Penn State Extension']]),
   P('Penn State notes that oxidized iron will foul a softener, and Virginia Extension advises against aeration when iron bacteria or organic iron are present, as they clog the filter.'),
   H('Rotten-egg smell: find the source first'),
   TB(['Where you smell it', 'Likely cause'], [
      ['Hot water only', 'The water heater — often its magnesium anode reacting with sulfate'],
      ['Hot and cold, fades after running', 'Sulfur bacteria in the well or plumbing'],
      ['Hot and cold, constant', 'Hydrogen sulfide in the groundwater'],
      ['Only softened water', 'Sulfur bacteria in the softener']]),
   P('The Vermont Department of Health suggests sniffing after being away a few hours, since your sense of smell dulls quickly. For a hot-water-only odor, UGA Extension says replacing the magnesium anode with aluminum or zinc can help; Minnesota notes that removing the anode altogether may shorten the heater’s life. Have a plumber do it.'),
   CO('warn', 'Ventilation:', 'hydrogen sulfide gas is poisonous. Treatment systems should vent it outdoors so it can’t collect in well pits, basements or well houses.'),
  ], faq_add=[
   Q('Why does only my hot water smell like rotten eggs?', 'Usually the water heater: its magnesium anode can turn sulfate into hydrogen sulfide. A plumber can swap it for an aluminum or zinc anode.'),
   Q('Can a water softener remove iron?', 'Penn State says softeners suit dissolved iron under 5 mg/L when pH is above 6.7 and hardness is 3 – 20 gpg; above that, use an iron filter.')],
  sources_add=['Penn State Extension — Iron and manganese in private water systems', 'Virginia Cooperative Extension 442-656 — Iron and manganese in household water', 'Connecticut DPH — Iron and manganese in private well water',
               'Vermont Department of Health — Hydrogen sulfide in drinking water', 'UGA Extension C858-15 — Removal of hydrogen sulfide and sulfate', 'Minnesota Department of Health — Hydrogen sulfide in well water']),
}
