# Deep-content batch 11, Dec 15, 2026. Original documented content kept (ORIG) plus new sections.
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, OL, TB, CO, CARDS, DIY, CTA, M, SLOT, Q, L, ORIG = Z.H, Z.P, Z.UL, Z.OL, Z.TB, Z.CO, Z.CARDS, Z.DIY, Z.CTA, Z.M, Z.SLOT, Z.Q, Z.L, Z.ORIG

REWRITE = {
 'well-contractor.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'hiring-a-well-contractor-steps', 'Hiring a well contractor: verify license, get written estimates, confirm permit, review well log, test water after completion', 'Five-step process with icons. Mobile vertical.'),
   H('Compare estimates on the same basis'),
   TB(['Item', 'Ask'], [['Drilling', 'Price per foot and expected depth range'], ['Casing', 'Material, diameter, price per foot'], ['Pump and tank', 'Model, horsepower, tank size'],
                       ['Permits and well log', 'Included?'], ['Water test and disinfection', 'Included?'], ['Dry hole policy', 'What you pay if no adequate water']]),
   SLOT('image', 'water-well-drilling-rig-residential', 'Water well drilling rig set up in a residential yard', 'Real-looking photo: truck-mounted drilling rig with mast raised, pipe rack. No company names, no faces.'),
  ],
  tools=[L('Well cost estimator', 'tool-well-cost.dc.html')],
  guides_add=[L('Well drilling cost', 'cost-well-drilling.dc.html')]),

 'brand-frigidaire-puresource.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'refrigerator-filter-replacement-steps', 'Refrigerator water filter replacement: locate, remove old, remove cap, install new, flush water, reset indicator', 'Six numbered mini-illustrations. No brand. Mobile 2-column.'),
   H('If water is slow after a change'),
   UL('Check the filter is fully seated and locked.', 'Flush longer to clear air.', 'Make sure the supply valve behind the fridge is fully open.', 'Check the supply line for kinks.'),
   SLOT('image', 'fridge-base-grille-filter-replacement', 'Replacing a push-in refrigerator water filter at the base grille', 'Real-looking photo: hand removing filter from lower grille of fridge. No brand.'),
  ],
  tools=[L('Filter change interval', 'tool-filter-interval.dc.html')]),

 'brand-3m-aqua-pure.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'quick-change-sanitary-cartridge-vs-housing', 'Quick-change sanitary cartridge vs traditional housing: twist-off sealed cartridge compared with drop-in cartridge in a sump', 'Two cutaways with steps and mess icons. No brand. Mobile stacked.'),
   H('Before ordering cartridges'),
   UL('Read the exact model number on the head or housing.', 'Match micron rating and claims to your water.', 'Check whether your head takes sanitary quick-change or drop-in cartridges.'),
   SLOT('image', 'under-sink-quick-change-filter-head', 'Under-sink quick-change water filter cartridge on a mounting head', 'Real-looking photo: cylindrical cartridge twisted into wall-mounted head in cabinet. No brand.'),
  ],
  guides_add=[L('Under-sink water filters', 'filt-under-sink-carbon.dc.html'), L('Replacing filter cartridges', 'filt-cartridge-replacement.dc.html')]),

 'wq-lead.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'lead-sources-from-main-to-tap', 'Where lead can enter drinking water: lead service line, lead solder, brass fixtures, from water main to kitchen tap', 'House-to-street section with service line, meter, solder joints, faucet; highlight lead sources. Mobile vertical.'),
   SLOT('image', 'lead-service-line-at-water-meter', 'Dull gray lead service pipe entering a home next to the water meter', 'Real-looking photo: soft gray pipe with bulb-shaped joint at basement meter. No brand.'),
  ]),

 'filt-acid-neutralizer.dc.html': dict(
  title='Acid Neutralizers for Low-pH Well Water: How They Work',
  desc='How acid neutralizers raise low-pH well water with calcite or magnesium oxide, signs you need one, sizing, upflow vs backwashing, media top-ups and hardness.',
  blocks=[ORIG(),
   H('Signs of acidic water'),
   UL('Blue-green stains in sinks and tubs.', 'Pinhole leaks in copper pipes.', 'Metallic or bitter taste.', 'A pH test below the EPA secondary guideline of 6.5.'),
   SLOT('diagram', 'acid-neutralizer-calcite-tank', 'Acid neutralizer tank: low-pH water flows through calcite media, dissolving minerals and raising pH; media level drops over time', 'Tank cutaway with calcite bed, flow arrows, pH meter before (low) and after (near neutral); media top-up note. Mobile.'),
   H('Media types'),
   TB(['Media', 'Notes'], [['Calcite (calcium carbonate)', 'Raises pH gently; won’t overcorrect'], ['Magnesium oxide (Corosex type)', 'Stronger; blended for very low pH; can overcorrect'], ['Blend', 'Tuned to the starting pH']]),
   SLOT('image', 'acid-neutralizer-tank-with-control-valve', 'Acid neutralizer tank with control valve on a well water system', 'Real-looking photo: mineral tank with head and drain line in basement. No brand.'),
  ],
  guides_add=[L('Water pH', 'wq-ph.dc.html'), L('Copper', 'wq-copper.dc.html')]),

 'filt-bath-filters.dc.html': dict(
  title='Bath and Bathtub Filters: What They Remove and Limits',
  desc='Bath and bathtub filters explained: vitamin C and KDF chlorine media, tub-spout attachment, certification limits, cartridge life and alternatives.',
  blocks=[ORIG(),
   H('Types'),
   TB(['Type', 'How it works', 'Notes'], [['Tub-spout filter', 'Screws or clamps on the spout', 'Fits some spouts only'], ['Bath ball or dechlorinating tablets', 'Dropped in the tub', 'Usually vitamin C; dose for tub volume'],
                                         ['Whole-house carbon', 'Treats all water', 'Covers bath and shower together']]),
   SLOT('diagram', 'bath-filter-options-tub-spout-vs-whole-house', 'Bath filter options: tub-spout filter, dechlorination ball, or whole-house carbon filter', 'Bathroom sketch with three options labeled. Mobile.'),
   H('What to check'),
   UL('Your utility uses chlorine or chloramine — vitamin C handles both.', 'Certified claims, if any.', 'Cartridge life in baths per the maker.'),
   SLOT('image', 'bathtub-spout-filter-attached', 'Bathtub spout with an attached water filter unit', 'Real-looking photo: tub spout with cylindrical filter, tub filling. No brand.'),
  ],
  guides_add=[L('Shower water filters', 'filt-shower-filters.dc.html'), L('Chlorine and chloramine', 'wq-chlorine.dc.html')]),

 'well-artesian.dc.html': dict(
  title='Artesian Wells: What They Are and How They Work',
  desc='What an artesian well is, confined aquifers and pressure, flowing vs non-flowing artesian wells, owning one, controlling flow, and water quality testing.',
  blocks=[ORIG(),
   SLOT('diagram', 'artesian-well-confined-aquifer-pressure', 'Artesian well: recharge area at higher elevation, confined aquifer between impermeable layers, potentiometric surface, flowing and non-flowing wells', 'Landscape cross-section: hills recharge, sloping confined aquifer between clay layers, dashed pressure line, two wells (one flowing). Mobile.'),
   H('Artesian vs regular wells'),
   TB(['', 'Artesian well', 'Unconfined (water-table) well'], [['Aquifer', 'Confined between low-permeability layers', 'Open to the surface above'],
                                                              ['Water level', 'Rises above aquifer top; may flow', 'At the water table'], ['Pump needed?', 'Sometimes not, if flowing', 'Yes']]),
   SLOT('image', 'flowing-artesian-well-pipe', 'Flowing artesian well pipe with water spilling out in a rural setting', 'Real-looking photo: pipe from ground with steady water flow into a channel. No people.'),
  ],
  guides_add=[L('Aquifers', 'wq-aquifers.dc.html'), L('Private well anatomy', 'well-anatomy.dc.html')]),

 'sep-permits-diy.dc.html': dict(
  title='Septic Permits and DIY Installation: What Is Allowed',
  desc='Septic permits explained: who issues them, site evaluation and design, homeowner installation rules, inspections, and why most hire licensed installers.',
  blocks=[ORIG(),
   H('Permit process'),
   OL('Site and soil evaluation.', 'System design by an approved designer or engineer.', 'Permit application and fees to the local health department.', 'Installation (licensed installer or permitted homeowner).', 'Inspection before backfill.', 'Final approval and as-built record.'),
   SLOT('diagram', 'septic-permit-process-steps', 'Septic permit process: site evaluation, design, permit, installation, inspection, final approval', 'Six-step timeline with icons. Mobile vertical.'),
   H('Before attempting DIY'),
   UL('Confirm your state and county allow owner installation.', 'Plan for heavy equipment and trench safety.', 'Expect strict inspections — mistakes are costly.'),
   CO('danger', 'Excavation is dangerous:', 'trenches can collapse. Follow OSHA trench guidance or hire a licensed installer.'),
   SLOT('image', 'septic-installation-excavator-site', 'Excavator digging for a new septic system on a residential lot', 'Real-looking photo: mini excavator, open trench, tank on site. No logos, no faces.'),
  ],
  guides_add=[L('Perc test', 'sep-perc-tests.dc.html'), L('Septic installation cost', 'cost-septic-installation.dc.html')]),

 'sep-effluent-filter.dc.html': dict(
  title='Effluent Filters and Two-Compartment Septic Tanks',
  desc='How septic effluent filters and two-compartment tanks protect the drain field, cleaning the filter safely, signs of a clog, alarms, and adding a filter.',
  blocks=[ORIG(),
   SLOT('diagram', 'two-compartment-septic-tank-effluent-filter', 'Two-compartment septic tank with effluent filter at the outlet: first chamber settles most solids, second clarifies, filter screens particles', 'Tank cutaway with dividing wall, transfer port, layers, outlet filter cartridge. Mobile.'),
   H('Cleaning outline'),
   OL('Wear gloves and eye protection; work from outside the tank.', 'Lift the filter cartridge out by its handle.', 'Hose it off over the inlet side of the tank so debris goes back in.', 'Reinstall and secure the lid.'),
   Z.SEPTIC_SAFETY,
   SLOT('image', 'septic-effluent-filter-being-cleaned', 'Septic effluent filter cartridge being hosed off over an open tank', 'Real-looking photo: gloved hands holding a slotted filter above a riser, hose spray. No faces.'),
  ],
  guides_add=[L('Septic tank risers', 'sep-risers-lids.dc.html')]),

 'soft-parts.dc.html': dict(
  title='Water Softener Parts: What Each Does and Common Repairs',
  desc='Water softener parts explained — control valve, resin tank, distributor, brine tank, float and safety valve, injector, bypass — and the common repairs for each.',
  blocks=[ORIG(),
   TB(['Part', 'Job', 'Common issue'], [['Control valve', 'Runs regeneration cycles', 'Worn seals/pistons, motor failure'], ['Resin tank and distributor', 'Holds resin; spreads flow', 'Cracked distributor lets resin into plumbing'],
                                       ['Brine tank', 'Makes brine', 'Salt bridges, mushing'], ['Brine float / safety valve', 'Stops overfilling', 'Sticks, overflow'],
                                       ['Injector (venturi)', 'Draws brine', 'Clogs, no brine draw'], ['Bypass valve', 'Isolates softener', 'Leaking O-rings'], ['Meter / sensor', 'Tracks water use', 'Failed turbine or cable']]),
   SLOT('diagram', 'water-softener-parts-labeled-cutaway', 'Water softener parts labeled: control valve, bypass, resin tank, distributor tube, resin bed, brine tank, brine well, float, injector', 'Labeled cutaway of a single-tank softener with brine tank. Mobile.'),
   H('Ordering parts'),
   UL('Find the control valve brand and model on its label.', 'Match tank size printed on the tank.', 'Buy kits made for that valve.'),
   SLOT('image', 'water-softener-control-valve-parts-kit', 'Water softener control valve seal and spacer kit laid out on a workbench', 'Real-looking photo: piston, seals, spacers and O-rings beside a valve body. No brand.'),
  ],
  guides_add=[L('Water softener problems', 'prob-water-softener-problems.dc.html'), L('Bypass valve', 'filt-softener-bypass.dc.html')]),

 'wq-microbiology.dc.html': dict(
  title='Water Microbiology Basics: Coliform, E. coli, Testing',
  desc='Drinking water microbiology basics: total coliform and E. coli indicators, bacteria vs viruses vs protozoa, lab testing, and positive results.',
  blocks=[ORIG(),
   TB(['Group', 'Examples', 'Notes'], [['Indicator bacteria', 'Total coliform, E. coli', 'Signal a pathway for contamination'], ['Other bacteria', 'Legionella', 'Grows in warm plumbing'],
                                      ['Viruses', 'Norovirus, hepatitis A', 'Very small; disinfection needed'], ['Protozoa', 'Giardia, Cryptosporidium', 'Resistant to chlorine; filtration or UV']]),
   SLOT('diagram', 'microbe-sizes-and-treatment-barriers', 'Microbe sizes compared to filtration barriers: protozoa, bacteria, viruses vs micron filters, ultrafiltration, RO and UV', 'Log-scale size bar with organism icons and treatment ranges. Mobile.'),
   H('Sampling for bacteria'),
   UL('Use a sterile bottle from a certified lab.', 'Remove aerators, disinfect the tap if the lab says so, and run water first.', 'Do not touch the inside of the cap or bottle.', 'Deliver within the lab’s holding time, kept cold.'),
   SLOT('image', 'sterile-bacteria-sample-bottle-at-faucet', 'Filling a sterile bacteria sample bottle at a kitchen faucet', 'Real-looking photo: small sterile bottle under faucet, gloved hand. No lab name.'),
  ],
  guides_add=[L('Cryptosporidium', 'wq-cryptosporidium.dc.html'), L('Legionella', 'wq-legionella.dc.html')]),

 'home-yard-storm-drains.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'yard-drainage-catch-basin-to-outlet', 'Yard drainage: catch basin grate, sump, solid pipe sloping to a pop-up emitter or daylight outlet', 'Side section of yard with catch basin, pipe slope arrow, outlet; inset grate cleaning. Mobile.'),
   H('Common yard drain types'),
   TB(['Type', 'Use'], [['Catch basin', 'Low spots; collects surface water and debris'], ['Channel (trench) drain', 'Driveways, patios'], ['French drain', 'Subsurface water'], ['Downspout extension', 'Moves roof water away from foundation']]),
   SLOT('image', 'yard-catch-basin-grate-cleaning', 'Cleaning leaves from a yard catch basin grate', 'Real-looking photo: square plastic grate lifted, debris basket, lawn. No people faces.'),
  ],
  guides_add=[L('Dry wells', 'home-dry-wells.dc.html'), L('French drains', 'home-french-drain.dc.html')]),

 'filt-pfas.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'pfas-filter-technologies-compared', 'PFAS filter technologies: activated carbon, ion exchange resin and reverse osmosis, with point-of-use and whole-house placement', 'Three technology cards with how they capture PFAS molecules; house sketch showing POU vs POE. Mobile stacked.'),
   H('Checking a PFAS claim'),
   OL('Find the exact model number.', 'Look it up in the NSF, WQA or IAPMO listings.', 'Confirm the listing names PFOA/PFOS reduction (NSF/ANSI 53 or 58) and the rated capacity.', 'Replace cartridges at the certified capacity — PFAS can break through after that.'),
   SLOT('image', 'under-sink-ro-for-pfas-reduction', 'Under-sink reverse osmosis system with labeled filter stages in a kitchen cabinet', 'Real-looking photo: RO system with clear housings and tank. No brand.'),
  ],
  guides_add=[L('PFAS limits', 'wq-pfas-limits.dc.html')]),

 'sep-types-of-systems.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'types-of-septic-systems-overview', 'Types of septic systems overview: conventional gravity, chamber, pressure distribution, mound, aerobic treatment unit, sand filter, drip', 'Grid of seven simplified cross-section icons with labels. Mobile 2-column.'),
   H('Which one fits your lot?'),
   TB(['Site condition', 'Often used'], [['Deep, well-draining soil', 'Conventional or chamber'], ['Shallow soil or high water table', 'Mound or sand filter'], ['Small lot or near water', 'Aerobic treatment unit, advanced treatment'], ['Slopes', 'Drip or pressure distribution']]),
   SLOT('image', 'septic-mound-system-raised-lawn', 'Septic mound system as a raised grassy berm in a back yard', 'Real-looking photo: long grassy mound with inspection pipes. No people.'),
  ],
  guides_add=[L('Alternative systems', 'sep-alternative-systems.dc.html')]),

 'sep-find-tank.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'how-to-find-septic-tank-from-house', 'How to find your septic tank: locate main drain exit in basement, follow line out, probe soil, find lid typically several feet from the foundation', 'Plan view of house with drain exit, dashed line to tank, probe icon. No specific distances invented. Mobile.'),
   H('Clues in the yard'),
   UL('Slight depression or mound.', 'Grass that grows differently.', 'Inspection pipes or riser lids.', 'Snow melting faster over the tank.'),
   CO('warn', 'Probe gently:', 'avoid probing near buried utility lines — call 811 before digging.'),
   SLOT('image', 'probing-soil-to-locate-septic-tank-lid', 'Using a metal soil probe in a lawn to locate a buried septic tank lid', 'Real-looking photo: T-handle probe in grass, flag markers. No faces.'),
  ],
  guides_add=[L('Septic system diagram', 'sep-system-diagram.dc.html')]),
}
