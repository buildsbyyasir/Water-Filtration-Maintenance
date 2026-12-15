# Deep-content batch 8, Dec 15, 2026. Original documented content kept (ORIG) plus new sections.
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, OL, TB, CO, CARDS, DIY, CTA, M, SLOT, Q, L, ORIG = Z.H, Z.P, Z.UL, Z.OL, Z.TB, Z.CO, Z.CARDS, Z.DIY, Z.CTA, Z.M, Z.SLOT, Z.Q, Z.L, Z.ORIG

REWRITE = {
 'home-gas-water-heaters.dc.html': dict(
  title='Gas Water Heaters: Sizes, Venting Types, Upkeep',
  desc='Gas water heaters explained: 40 and 50 gallon sizes, first-hour rating, atmospheric vs power vent vs direct vent, UEF, flushing, anode checks and safety.',
  blocks=[ORIG(),
   H('Venting types'),
   TB(['Type', 'How it vents', 'Notes'], [['Atmospheric', 'Natural draft up a chimney or B-vent', 'No electricity needed; needs proper draft'],
                                         ['Power vent', 'Fan pushes exhaust through PVC or metal pipe', 'Needs an outlet; flexible venting route'],
                                         ['Direct vent', 'Sealed combustion; air in and exhaust out through the wall', 'Good for tight homes'],
                                         ['Condensing', 'Extracts more heat; plastic venting, condensate drain', 'Higher efficiency']]),
   SLOT('diagram', 'gas-water-heater-parts-and-venting', 'Gas water heater parts: gas valve, burner, flue baffle, dip tube, anode rod, T&P valve, draft hood and vent', 'Labeled cutaway of a tank-type gas heater with venting options inset (atmospheric, power, direct). Mobile.'),
   H('Yearly upkeep'),
   UL('Flush sediment as the maker directs.', 'Check the anode rod every few years.', 'Test the T&P valve per the manual, or have a plumber do it.', 'Keep the area around the burner clear of storage and flammables.'),
   CO('danger', 'Smell gas?', 'Leave the house, do not use switches or phones inside, and call your gas utility or 911 from outside.'),
   SLOT('image', 'gas-water-heater-with-vent-pipe-basement', 'Tank-type gas water heater with metal vent pipe and gas shutoff valve in a basement', 'Real-looking photo: 50-gallon gas heater, draft hood and vent pipe, yellow gas line with valve. No brand.'),
  ],
  faq_add=[Q('What size gas water heater do I need?', 'Match the first-hour rating to your household’s peak-hour hot water demand.')],
  tools=[L('Anode rod check', 'tool-anode-rod.dc.html')],
  guides_add=[L('Water heater maintenance', 'home-wh-maintenance.dc.html'), L('Water heater replacement cost', 'cost-water-heater-replacement.dc.html')]),

 'home-sewage-pumps.dc.html': dict(
  title='Sewage Ejector, Effluent and Grinder Pumps Explained',
  desc='Sewage ejector vs effluent vs grinder pumps: what each handles, where they are used, basins and venting, check valves, alarms, and signs a pump is failing.',
  blocks=[ORIG(),
   H('Which pump does what'),
   TB(['Pump', 'Handles', 'Typical use'], [['Effluent pump', 'Liquid with small solids', 'Septic pump tanks, gray water'], ['Sewage ejector', 'Raw sewage with solids (often up to 2")', 'Basement bathrooms to gravity sewer'],
                                          ['Grinder pump', 'Raw sewage, ground into slurry', 'Pressure sewers, long or high lifts']]),
   SLOT('diagram', 'sewage-ejector-basin-cross-section', 'Sewage ejector basin cross-section: sealed lid, vent pipe, inlet from basement fixtures, pump with float, check valve, discharge to main drain', 'Cross-section basin with labeled parts, high-water alarm float. Mobile.'),
   H('Signs a pump is failing'),
   UL('Alarm sounding often.', 'Pump runs constantly or cycles rapidly.', 'Odors near the basin (check the lid seal and vent).', 'Slow draining or backups in basement fixtures.', 'Unusual noise or tripped breaker.'),
   Z.SEPTIC_SAFETY,
   SLOT('image', 'sealed-sewage-ejector-basin-basement', 'Sealed sewage ejector basin with vent and discharge pipes in a basement floor', 'Real-looking photo: round sealed lid flush with concrete floor, two PVC pipes rising, check valve. No logos.'),
  ],
  guides_add=[L('Sump pumps', 'home-sump-pumps.dc.html')]),

 'soft-rent-vs-buy.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'water-softener-rent-vs-buy-break-even', 'Water softener rent vs buy break-even: cumulative rental cost line crossing the purchase price line over years', 'Simple line chart: rental cumulative cost rising monthly, purchase flat line with maintenance step-ups; crossing point labeled “break-even”. Use variables, not real prices. Mobile.'),
   H('Renting makes sense when'),
   UL('You expect to move within a few years.', 'Your lease does not allow permanent plumbing changes.', 'You want service included and have confirmed what it covers.'),
   H('Buying makes sense when'),
   UL('You will stay long enough to pass break-even.', 'You are comfortable with basic upkeep like adding salt.', 'You want to choose the model and installer.'),
   SLOT('image', 'water-softener-rental-unit-installed-garage', 'Water softener and brine tank installed in a garage', 'Real-looking photo: softener in garage next to water heater. No brand marks.'),
  ]),

 'brand-canopy.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'showerhead-filter-cartridge-cutaway', 'Filtered showerhead cartridge cutaway with carbon, copper-zinc and calcium sulfite media layers', 'Cutaway of a showerhead body with cartridge, labeled media layers and flow arrows. No brand. Mobile.'),
   H('Is a filtered showerhead right for you?'),
   UL('Check your utility’s report for chlorine or chloramine.', 'Factor in cartridge cost and replacement frequency.', 'Remember shower filters do not soften hard water.'),
   SLOT('image', 'filtered-showerhead-installed-tiled-shower', 'Filtered showerhead installed in a modern tiled shower', 'Real-looking photo: round showerhead with integrated filter body, water off. No brand marks.'),
  ],
  guides_add=[L('Shower water filters', 'filt-shower-filters.dc.html'), L('Shower water softeners', 'soft-shower.dc.html')]),

 'home-sewer-backup.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'sewer-backup-causes-house-to-main', 'Sewer backup causes: grease, roots, collapsed lateral, city main surcharge, and where backflow valves help', 'Section from house to street main with numbered causes and a backwater valve location. Mobile vertical.'),
   H('First hour checklist'),
   OL('Stop using water and flushing toilets.', 'Keep people and pets away from the affected area.', 'If water is near outlets or appliances, have power shut off safely first.', 'Call your city sewer department if neighbors are affected, or a plumber if only your home is.', 'Photograph damage for insurance.'),
   SLOT('image', 'basement-floor-drain-sewer-backup-cleanup', 'Basement floor drain after a sewer backup with cleanup supplies nearby', 'Real-looking photo: wet basement floor near drain, boots, gloves, bucket. No people faces.'),
  ],
  guides_add=[L('Plumbing cleanouts', 'home-cleanouts.dc.html')]),

 'brand-pur.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'pur-pitcher-vs-faucet-filter-capacity', 'Pitcher filter vs faucet-mount filter: gallons per cartridge and replacement interval compared', 'Two product silhouettes with capacity bars using values stated on the page (40 gal / 100 gal). Mobile stacked.'),
   H('Pitcher or faucet filter?'),
   UL('Pitcher: no installation, works with any faucet, slower.', 'Faucet mount: filtered water on demand, needs a compatible faucet.', 'Both: check the exact cartridge’s certified claims.'),
   SLOT('image', 'faucet-filter-cartridge-replacement-hands', 'Replacing the cartridge in a faucet-mount water filter', 'Real-looking photo: hands removing cartridge from a faucet filter housing. No brand.'),
  ],
  guides_add=[L('Faucet-mount filters', 'filt-faucet-mount.dc.html'), L('Water filter pitchers', 'filt-pitcher-filters.dc.html')]),

 'wq-distilled-di-ro.dc.html': dict(
  title='Distilled vs Deionized vs Reverse Osmosis Water',
  desc='Distilled, deionized and reverse osmosis water compared: how each is made, what each removes, typical uses, and which to use for appliances or drinking.',
  blocks=[ORIG(),
   H('Side by side'),
   TB(['', 'Distilled', 'Deionized (DI)', 'Reverse osmosis'], [['How made', 'Boiled, vapor condensed', 'Ion-exchange resin', 'Pressure through a membrane'],
                                                            ['Removes minerals', 'Most', 'Ions very thoroughly', 'Most'], ['Removes microbes', 'Many', 'No', 'Most (membrane), not a guarantee'],
                                                            ['Removes organics', 'Some (volatile ones can carry over)', 'Little', 'Many'], ['Common uses', 'CPAP, irons, labs', 'Labs, aquariums, car washing', 'Drinking water, coffee']]),
   SLOT('diagram', 'distillation-vs-deionization-vs-reverse-osmosis', 'How distillation, deionization and reverse osmosis purify water: boiling and condensing, ion-exchange resin, membrane under pressure', 'Three mini process diagrams side by side (mobile stacked) with what is removed. Labels.'),
   H('Which should I use?'),
   UL('Follow appliance manuals — many CPAP machines specify distilled water.', 'For drinking, RO with a certified system is most common at home.', 'DI water alone is not treated for microbes.'),
   SLOT('image', 'distilled-water-jug-and-ro-faucet', 'Gallon jug of distilled water next to a kitchen RO faucet', 'Real-looking photo: generic jug and slim RO faucet at sink. No brand.'),
  ],
  guides_add=[L('Distillation', 'tr-distillation.dc.html'), L('Deionization', 'tr-deionization.dc.html'), L('Reverse osmosis', 'tr-reverse-osmosis.dc.html')]),

 'tr-iron-sulfur-removal.dc.html': dict(
  title='Iron and Sulfur Removal for Well Water: Options',
  desc='Iron filter options for well water: air injection, catalytic media, chlorination with filtration, softeners for low iron, testing, sizing, upkeep.',
  blocks=[ORIG(),
   H('Iron types'),
   TB(['Type', 'What you see', 'Typical treatment'], [['Ferrous (clear-water) iron', 'Water clear at tap, turns orange on standing', 'Oxidize then filter; low levels via softener'],
                                                     ['Ferric (red-water) iron', 'Rusty water from the tap', 'Filtration'], ['Iron bacteria', 'Slime, orange gunk in toilet tank', 'Shock chlorination, chlorine injection'],
                                                     ['Hydrogen sulfide', 'Rotten-egg smell', 'Aeration, oxidation, catalytic carbon']]),
   SLOT('diagram', 'air-injection-iron-filter-how-it-works', 'Air-injection iron filter: air pocket at top oxidizes iron and sulfur, media bed filters particles, backwash to drain', 'Cutaway tank with air head, media bed, distributor; service and backwash arrows. Mobile.'),
   H('Test first'),
   UL('Iron and manganese (mg/L).', 'Hydrogen sulfide (field test soon after sampling).', 'pH and hardness.', 'Iron bacteria if you see slime.'),
   SLOT('image', 'iron-stains-toilet-tank-well-water', 'Orange iron staining inside a toilet tank from well water', 'Real-looking photo: open toilet tank with rust-orange stains and sediment. No brand.'),
  ],
  tools=[L('Iron filter sizing', 'tool-iron-filter.dc.html')],
  guides_add=[L('Testing for iron', 'wq-test-iron.dc.html'), L('Manganese', 'wq-manganese.dc.html')]),

 'home-float-valves.dc.html': dict(
  title='Float Valves for Water Tanks: Types, Install, Repair',
  desc='Float valve types for tanks and troughs, potable ratings, backflow protection and air gaps, installation height, and fixing valves that will not close.',
  blocks=[ORIG(),
   H('Float valve types'),
   TB(['Type', 'Notes'], [['Ball-and-arm', 'Simple, common, needs room for the arm'], ['Vertical float', 'Compact, for narrow tanks'], ['Pilot-operated', 'Large flows, steady level'],
                         ['Electric float switch + solenoid', 'Remote fill, alarms']]),
   SLOT('diagram', 'tank-float-valve-air-gap-backflow', 'Tank float valve with air gap above overflow level to prevent backflow into the supply', 'Side section of tank: supply pipe, float valve, water level, overflow pipe, air gap dimension label. Mobile.'),
   H('Install tips'),
   UL('Set the fill point above the overflow so an air gap remains.', 'Support the supply pipe so the valve stays level.', 'Use a potable-rated valve for drinking-water tanks.'),
   SLOT('image', 'brass-float-valve-in-water-tank', 'Brass float valve with plastic ball float inside a water storage tank', 'Real-looking photo: open tank lid showing float valve and ball. No brand.'),
  ],
  guides_add=[L('Rainwater harvesting', 'filt-rainwater-harvesting.dc.html'), L('Plastic and steel tanks', 'well-poly-tanks.dc.html')]),

 'wq-ccr.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'how-to-read-consumer-confidence-report-table', 'How to read a Consumer Confidence Report table: contaminant, level detected, range, MCL, MCLG, violation, likely source', 'Annotated mock table with generic rows (no real utility) and callouts explaining each column. Mobile horizontal cards.'),
   H('Key terms'),
   TB(['Term', 'Meaning'], [['MCL', 'Maximum Contaminant Level — the enforceable limit'], ['MCLG', 'Goal level with no known health risk (not enforceable)'],
                           ['Action level', 'Level that triggers required steps (lead and copper)'], ['90th percentile', 'How lead and copper results are reported']]),
   SLOT('image', 'reading-water-quality-report-at-kitchen-table', 'Person reading a printed annual water quality report at a kitchen table', 'Real-looking photo: printed report and glass of water on table, hands only. No real utility name visible.'),
  ],
  guides_add=[L('MCL vs SMCL', 'wq-mcl-vs-smcl.dc.html'), L('EPA standards', 'wq-epa-standards.dc.html')]),

 'filt-commercial.dc.html': dict(
  title='Commercial Water Treatment: Restaurants, Offices, Shops',
  desc='Commercial water treatment for foodservice and small businesses: ice machine and coffee filtration, scale control, softening, RO and service.',
  blocks=[ORIG(),
   H('Common applications'),
   TB(['Equipment', 'Typical treatment goal'], [['Ice machines', 'Scale and taste control; sediment'], ['Coffee and espresso', 'Taste, scale, sometimes blended RO'],
                                               ['Steam ovens and combi ovens', 'Scale prevention per equipment maker'], ['Dishwashers', 'Spot-free rinse, scale'], ['Drinking fountains, bottle fillers', 'Lead and taste claims']]),
   SLOT('diagram', 'commercial-kitchen-water-treatment-map', 'Commercial kitchen water treatment map: incoming water, softener or scale control, carbon filters to ice machine, coffee and steam oven', 'Floor-plan style diagram with branch lines to equipment and filter icons. Mobile vertical.'),
   H('Service planning'),
   UL('Keep a log of cartridge changes by equipment.', 'Follow equipment makers’ water specs to protect warranties.', 'Check local health and plumbing rules for backflow prevention.'),
   SLOT('image', 'commercial-ice-machine-water-filter-system', 'Commercial ice machine with a wall-mounted water filtration system behind it', 'Real-looking photo: stainless ice machine, triple filter housing on wall. No brand.'),
  ]),

 'wq-ph.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'water-ph-scale-effects-on-plumbing', 'Water pH scale and effects: low pH corrosion of copper, neutral range, high pH scale and bitter taste', 'Horizontal pH scale with EPA 6.5–8.5 band highlighted; icons for corroded pipe (low) and scale (high). Mobile.'),
   H('Acid neutralizer basics'),
   P('An acid neutralizer is a tank of calcite (and sometimes magnesium oxide) that dissolves slowly to raise pH. Water hardness usually rises a bit, and media needs topping up. Sizing depends on flow and how low the pH is.'),
   SLOT('image', 'blue-green-copper-stains-low-ph-water', 'Blue-green stains in a sink from corrosive low-pH water on copper plumbing', 'Real-looking photo: white sink with blue-green staining under faucet. No brand.'),
  ],
  guides_add=[L('Alkalinity and LSI', 'wq-alkalinity-lsi.dc.html'), L('Copper', 'wq-copper.dc.html')]),

 'home-small-water-heaters.dc.html': dict(
  title='Small, Point-of-Use and Mobile Home Water Heaters',
  desc='Small water heaters for sinks, tiny homes, mobile homes and RVs: point-of-use tank and tankless types, sizing, HUD-code rules, and installation.',
  blocks=[ORIG(),
   H('Types'),
   TB(['Type', 'Size', 'Good for'], [['Point-of-use mini tank', 'A few gallons', 'Sinks far from the main heater'], ['Point-of-use tankless electric', 'No tank', 'Hand sinks, quick hot water'],
                                    ['Mobile home water heater', 'Per HUD-approved models', 'Manufactured homes'], ['RV water heater', 'Small tank or on-demand', 'RVs and campers']]),
   SLOT('diagram', 'point-of-use-water-heater-under-sink', 'Point-of-use water heater under a sink: cold supply, mini tank or tankless unit, hot outlet to faucet, outlet and T&P valve', 'Under-sink sketch with mini tank, supply lines, electrical outlet, T&P discharge line. Mobile.'),
   H('Installation notes'),
   UL('Check the circuit size and breaker the unit needs.', 'Tank units still need a T&P relief valve and discharge line.', 'Mobile homes must use water heaters approved for manufactured homes.'),
   SLOT('image', 'mini-tank-water-heater-under-sink', 'Small point-of-use tank water heater installed under a bathroom sink', 'Real-looking photo: compact white tank heater in vanity cabinet with plumbing. No brand.'),
  ],
  guides_add=[L('Water heater sizes', 'home-wh-sizes.dc.html')]),

 'home-plumbing-vents.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'plumbing-drain-waste-vent-system', 'Drain-waste-vent (DWV) system: fixture traps, vent pipes connecting to vent stack, stack exiting the roof, drains to building sewer', 'House section with fixtures, traps, vent lines (dashed) up to roof, drains (solid) down. Mobile.'),
   H('Air admittance valves'),
   P('An air admittance valve (AAV) is a one-way valve that lets air into a drain when water flows, then closes. Many codes allow them in some situations, but at least one vent usually must still reach outdoors. Check local code before relying on one.'),
   CO('warn', 'Roof work is risky:', 'clearing a roof vent means working at height. Hire a plumber if you are not set up for roof safety.'),
   SLOT('image', 'plumbing-vent-pipe-on-roof', 'PVC plumbing vent pipe sticking through a shingled roof with flashing boot', 'Real-looking photo: vent stack with rubber boot flashing on asphalt shingles. No people.'),
  ]),

 'sep-holding-tanks.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'holding-tank-vs-septic-tank', 'Holding tank vs septic tank: sealed tank pumped by truck only versus septic tank that drains to a field', 'Two cross-sections side by side (mobile stacked); holding tank with high-level alarm float and no outlet; septic tank with outlet to field. Labels.'),
   H('Lowering pumping costs'),
   UL('Use low-flow fixtures and fix leaks.', 'Keep roof and surface water out of the tank.', 'Confirm the alarm works so you schedule pumping before it overflows.'),
   SLOT('image', 'holding-tank-high-level-alarm-panel', 'Holding tank high-level alarm panel mounted on a post near tank lids', 'Real-looking photo: small alarm box with red light on a post beside green lids. No logos.'),
  ],
  guides_add=[L('RV septic', 'sep-rv-septic.dc.html')]),
}
