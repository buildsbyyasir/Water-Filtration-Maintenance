# Depth pass 17 (Dec 17, 2026). Each addition answers something searchers of the page's keyword look for
# and the page did not yet cover (checked against the top results; see docs/DEPTH-TARGETS.md).
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, OL, TB, CO, Q = Z.H, Z.P, Z.UL, Z.OL, Z.TB, Z.CO, Z.Q

C17 = 'checked Dec 17, 2026'
NOTE17 = CO('info', 'About the prices:', 'figures are published by the sources named (' + C17 + '), not quotes we collected. Local dealer prices vary widely.')

MORE = {
 'sep-additives.dc.html': dict(blocks=[
   H('One state banned most additives outright'),
   P('Washington State is the clearest example of how regulators view additives. In 1993 its legislature found that most additives do not have a positive effect on septic systems and can contaminate groundwater aquifers. State rules that followed:'),
   UL('Since July 1, 1994, no one may use, sell or distribute a chemical septic additive in Washington — chemical meaning those containing acids, bases or other chemicals the health department deems unsafe.',
      'Since January 1, 1996, any other additive must have its ingredients approved by the Department of Health before it can be used, sold or distributed there.',
      'Approval means the product was reviewed for harm to public health or water quality — not that it improves how a septic system works.'),
   P('Other states and counties have their own rules. A product being legal to sell where you live is not evidence that it helps.'),
   H('Money better spent'),
   TB(['Instead of', 'Spend it on'], [
      ['Monthly additive packets', 'Pumping when the measured sludge and scum call for it'],
      ['“Shock” treatments after a backup', 'An inspection to find the cause — full tank, clogged filter, failing field'],
      ['Drain-opener chemicals', 'A drain snake, or a plumber for the main line'],
      ['Products claiming to restore a drain field', 'A professional evaluation of the field and water use']]),
  ], faq_add=[
   Q('Are septic additives illegal?', 'In Washington State, chemical additives are banned and other additives need state approval. Rules elsewhere vary; check with your health department.'),
   Q('Do I need to add bacteria to my septic tank?', 'No. Household waste supplies the bacteria a tank needs; EPA does not recommend relying on additives.')],
  sources_add=['Washington State Legislature — RCW 70A.105.060 and Substitute House Bill 1667 (1993)', 'Washington Administrative Code — Chapter 246-273 WAC, on-site sewage system additives',
               'Washington State Department of Health — Septic system additives report']),

 'filt-softener-bypass.dc.html': dict(blocks=[
   H('Your softener bypasses itself every night'),
   P('Many softeners switch to an automatic bypass while they regenerate. GE’s manuals, for example, describe a factory-set recharge at 2:00 AM lasting about two hours, during which hard water is available to the home. Kenmore manuals describe the same during the brining, rinse and backwash stages.'),
   UL('Avoid using hot water during regeneration — the water heater would refill with hard water, as GE and Kenmore manuals warn.',
      'If someone in the house showers early, move the regeneration time earlier, as Kenmore suggests.',
      'Run manual regenerations when little or no water will be used.'),
   H('Manual bypass: when it makes sense'),
   UL('Outdoor watering through a softened hose bib — bypass saves salt; better still, have outdoor taps plumbed before the softener, as many manuals recommend.',
      'Leaks, maintenance, and adding resin cleaner.',
      'An overflowing brine tank — bypass isolates the softener while you get help.'),
   P('Culligan advises using bypass only as needed, not as a long-term setting, and running a cold tap for a few minutes after returning to service to flush hard water from the lines before using hot water or appliances.'),
   H('Protect the softener from hot water'),
   P('One installation manual warns that a very short pipe run between the softener and the water heater can let hot water back up into the softener; it suggests relocating the equipment or, as a last resort, adding a check valve.'),
  ], faq_add=[
   Q('Why is my water hard early in the morning?', 'Your softener may be regenerating. Many models bypass to hard water for about two hours during the night; move the regeneration time if needed.'),
   Q('Can I leave my softener in bypass?', 'Only temporarily. Long-term bypass sends hard water through the house; return to service and flush the lines afterward.')],
  sources_add=['GE Appliances — Water bypass during recharge/regeneration; GXSF30V manual', 'Kenmore 625 series softener manuals (automatic bypass)', 'Culligan — Water softener bypass: what it is and how it works',
               'Water softener installation manual (hot-water backup and check valve note)']),

 'sep-system-diagram.dc.html': dict(blocks=[
   H('What codes say about tank layout'),
   P('Tank details in a diagram come from code. Two published examples:'),
   TB(['Requirement', 'International Private Sewage Disposal Code (2024)', 'Washington (WAC 246-272C-0220)'], [
      ['Compartments', 'At least two', 'At least two (one tank or two tanks in series)'],
      ['First (inlet) compartment', 'At least two-thirds of total capacity and at least 500 gallons', 'Between one-half and two-thirds of required volume'],
      ['Second compartment', 'At least 250 gallons, no more than one-third', 'The remaining volume'],
      ['Inlet', '—', 'Tee or baffle at least 8 inches below the liquid level; inlet pipe at least 2 inches higher than the outlet']]),
   P('The inlet sits higher than the outlet so wastewater flows through, and the baffles keep floating scum and settled sludge in the tank. Your state or county code may differ; the permit drawing for your property shows what was built.'),
   H('Distances shown on a site plan'),
   P('Site plans also show required separation distances. North Dakota’s extension guide, for example, lists a septic tank at least 100 feet from a well less than 100 feet deep and 50 feet from a deeper well. Every state sets its own distances — use your state or county rules, not a diagram from elsewhere.'),
   H('Find your own diagram'),
   UL('The permit and as-built drawing from your county or health department.', 'Previous pumping and inspection reports, which often sketch the tank location.', 'The cleanout outside the house, which points toward the tank.'),
  ], faq_add=[
   Q('Why does a septic tank have two compartments?', 'The first holds most solids; the second gives extra settling before effluent leaves. Many codes now require two compartments.'),
   Q('Where can I get a diagram of my own septic system?', 'Ask your county or health department for the permit and as-built drawing; pumping reports may also show the tank location.')],
  sources_add=['International Code Council — Code Corner: 2024 IPSDC Chapter 8, Tanks', 'Washington Administrative Code — WAC 246-272C-0220, Additional requirements for septic tanks',
               'NDSU Extension — Septic system siting and separation distances', 'Penn State Extension — Septic system basics']),

 'soft-rent-vs-buy.dc.html': dict(blocks=[
   H('What buying costs'),
   TB(['Item', 'Published figure', 'Source'], [
      ['Water softener, installed', '$200 – $6,000; national average $1,500', 'Angi (2026 data)'],
      ['Single-tank ion exchange', '$500 – $1,700', 'Angi'],
      ['Twin-tank ion exchange', '$1,000 – $5,000', 'Angi'],
      ['Repairs if you own it', '$150 – $900 typical; up to about $2,000', 'Angi']]),
   NOTE17,
   H('Rent vs buy over time (our arithmetic)'),
   TB(['Monthly rent', '5 years of rent', '10 years of rent'], [
      ['$20', '$1,200', '$2,400'], ['$35', '$2,100', '$4,200'], ['$50', '$3,000', '$6,000']]),
   P('Compare those totals with the installed price you are quoted plus salt and occasional repairs. Renting usually wins only if you expect to move within a few years or want service and repairs bundled in.'),
   H('Before you sign a rental'),
   UL('If you rent your home, get the landlord’s permission first — Angi notes some landlords do not allow it.',
      'Ask whether salt delivery, service visits, installation and removal are included.',
      'Look for a minimum term, early-cancellation fee and price-increase clause.',
      'If the contract is signed in your home, the FTC’s Cooling-Off Rule generally gives you three business days to cancel sales of $25 or more.'),
  ], faq_add=[
   Q('Is it cheaper to rent or buy a water softener?', 'Over the long term, buying usually costs less. At $35 a month, five years of rent is $2,100, compared with Angi’s $1,500 national average installed price.'),
   Q('Can I rent a water softener if I rent my home?', 'Usually only with the landlord’s permission.')],
  sources_add=['Angi — Water softener installation cost (2026 data)', 'Angi — Plumber warns against renting water softeners', 'US FTC — Cooling-Off Rule']),

 'soft-shower.dc.html': dict(blocks=[
   H('What NSF/ANSI 177 certification actually tests'),
   UL('It covers free available chlorine reduction, plus material safety, structural integrity and minimum flow.',
      'Maker data sheets state the requirement: at least 50% reduction of free available chlorine from test water at 2 mg/L, through the rated capacity.',
      'One certified maker’s data sheet notes its system was not evaluated for chlorine reduction in the presence of chloramines — important if your utility uses chloramine.',
      'Rated capacities on NSF’s listing range from a few hundred gallons to tens of thousands, so compare cartridge life, not just price.'),
   P('NSF notes there are no federal regulations governing residential shower filters, which is why independent certification matters.'),
   H('Hard water and eczema: what a trial found'),
   P('The Softened Water Eczema Trial (SWET), published in PLoS Medicine in 2011, installed ion-exchange softeners in the homes of 336 children with moderate or severe eczema in hard-water areas of England. Doctors who did not know which homes had softeners found no additional benefit compared with usual eczema care. Parents in the softener group did report improvement, which researchers said was likely because they knew they had the softener.'),
   P('That does not mean softened water feels no different — many people prefer it — but it is not a proven eczema treatment. Talk with a doctor about skin conditions.'),
  ], faq_add=[
   Q('Do shower filters help eczema?', 'There is no good evidence. A randomized trial of whole-house water softeners for children with eczema found no added benefit over usual care.'),
   Q('Does an NSF/ANSI 177 filter remove chloramine?', 'The standard tests free chlorine. Some certified makers state their filters were not evaluated against chloramines.')],
  sources_add=['NSF — NSF/ANSI 177 shower filter certification; certified product listings', 'Plumbing & Mechanical — NSF/ANSI 177: a level playing field for shower filter claims',
               'WaterChef SF-7C and Brondell FSH25 performance data sheets', 'Thomas KS et al. — A randomised controlled trial of ion-exchange water softeners for eczema in children, PLoS Med 2011']),

 'wq-signs-hard-water.dc.html': dict(blocks=[
   H('Where hard water is common'),
   UL('In USGS stream data, the softest waters were in parts of New England, the South Atlantic–Gulf states, the Pacific Northwest and Hawaii.',
      'The hardest stream waters — above 1,000 mg/L — were measured in Texas, New Mexico, Kansas, Arizona and southern California.',
      'In a USGS study of about 2,100 domestic wells, hard water was most common in the east-central and western United States, reflecting carbonate aquifers.'),
   P('Regional patterns are a hint, not an answer. Two neighbors on different wells, or a city that blends sources, can have very different hardness — test your own tap.'),
   H('Why soap and hard water fight'),
   P('USGS explains that calcium and magnesium in hard water react with soap, so it lathers less and leaves a residue — the film on skin, glass and tile. That is why “more soap, less lather” is one of the most reliable signs.'),
   H('Signs that point to something else'),
   TB(['What you see', 'More likely cause', 'Test for'], [
      ['Orange or brown stains', 'Iron', 'Iron'], ['Black stains', 'Manganese', 'Manganese'], ['Blue-green stains', 'Corrosive water and copper pipes', 'pH and copper'],
      ['Rotten-egg smell', 'Hydrogen sulfide or water heater anode reaction', 'Hydrogen sulfide'], ['Cloudy water that clears from the bottom up', 'Air bubbles', 'No test needed']]),
  ], faq_add=[
   Q('Which parts of the US have the hardest water?', 'USGS data show the hardest stream water in Texas, New Mexico, Kansas, Arizona and southern California, and hard well water is common in the east-central and western US.'),
   Q('Are blue-green stains a sign of hard water?', 'No. They usually point to corrosive water dissolving copper pipes; test pH and copper.')],
  sources_add=['USGS — Water hardness and alkalinity (NASQAN stream data)', 'USGS — Quality of water from domestic wells in the United States (hardness map)', 'USGS — Hard water and soft water FAQ']),
}
