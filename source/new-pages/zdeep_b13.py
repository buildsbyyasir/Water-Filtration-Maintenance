# Deep-content batch 13, Dec 15, 2026. Original documented content kept (ORIG) plus new sections.
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, OL, TB, CO, CARDS, DIY, CTA, M, SLOT, Q, L, ORIG = Z.H, Z.P, Z.UL, Z.OL, Z.TB, Z.CO, Z.CARDS, Z.DIY, Z.CTA, Z.M, Z.SLOT, Z.Q, Z.L, Z.ORIG

REWRITE = {
 'well-records-lookup.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'how-to-read-a-well-log', 'How to read a well log: total depth, casing depth, geology layers, static water level, yield test result, pump setting', 'Annotated generic well log form beside a borehole column showing each value. No real state form. Mobile.'),
   H('What each entry tells you'),
   TB(['Entry', 'Why it matters'], [['Total depth', 'Pump setting and replacement planning'], ['Casing depth', 'How well surface water is sealed out'], ['Static water level', 'Pump sizing; compare over time'],
                                   ['Yield (GPM) and test length', 'Whether the well can meet household demand'], ['Geology', 'Clues to water chemistry (e.g., limestone hardness)']]),
   SLOT('image', 'well-log-paper-record-on-desk', 'Printed well completion report on a desk next to a pressure gauge', 'Real-looking photo: generic form (unreadable text) with gauge and pen. No state names.'),
  ],
  guides_add=[L('Private well anatomy', 'well-anatomy.dc.html'), L('Well yield', 'tool-well-yield.dc.html')]),

 'well-drop-pipe.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'well-drop-pipe-wiring-torque-arrestor', 'Well drop pipe assembly: pitless adapter, drop pipe, safety rope, wire taped to pipe, torque arrestor, check valves, submersible pump', 'Vertical well section with labeled components and taped wire spacing. Mobile.'),
   H('Pipe materials'),
   TB(['Material', 'Notes'], [['Polyethylene (poly) coil', 'Flexible, common for shallower settings'], ['PVC (threaded or spline)', 'Rigid; rated by pressure and depth'], ['Galvanized steel', 'Strong; can corrode over time']]),
   CO('warn', 'Pulling a pump is contractor work:', 'the assembly is heavy, wiring is live, and dropping it can cost far more than the repair.'),
   SLOT('image', 'well-drop-pipe-coil-and-pump-on-ground', 'Black polyethylene well drop pipe coiled on the ground next to a pulled submersible pump', 'Real-looking photo: coil of poly pipe with taped wire, stainless pump on tarp. No logos, no faces.'),
  ],
  guides_add=[L('Well pump repair', 'well-pump-repair.dc.html')]),

 'home-basement-toilet-pumps.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'macerating-toilet-vs-sewage-ejector-basin', 'Macerating toilet system vs sewage ejector basin for a basement bathroom', 'Two basement sketches: macerator behind toilet with small discharge pipe; floor basin with ejector pump and vent. Mobile stacked.'),
   H('Macerating unit or ejector basin?'),
   TB(['', 'Macerating system', 'Ejector basin'], [['Floor breaking', 'Usually none', 'Basin set in floor'], ['Fixtures served', 'Toilet plus a few small fixtures', 'Full bathroom, laundry'],
                                                  ['Noise', 'Audible when running', 'Quieter (in basin)'], ['Venting', 'Per maker and code', 'Vent required']]),
   SLOT('image', 'upflush-toilet-basement-bathroom', 'Upflush toilet with macerating unit behind it in a basement bathroom', 'Real-looking photo: toilet with box behind, small discharge pipe up the wall. No brand.'),
  ],
  guides_add=[L('Sewage ejector pumps', 'home-sewage-pumps.dc.html')]),

 'prob-yellow-water.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'yellow-water-tannins-vs-iron-glass-test', 'Yellow water glass test: tannins stay evenly tinted; iron particles settle and turn orange over time', 'Two glasses at 0 and 24 hours showing even tint vs settled orange sediment. Mobile.'),
   SLOT('image', 'yellow-tinted-well-water-in-glass', 'Glass of pale yellow tannin-tinted well water on a windowsill', 'Real-looking photo: evenly tea-tinted water in clear glass, daylight. No brand.'),
  ],
  guides_add=[L('Tannins in water', 'wq-tannins.dc.html')]),

 'well-sand-point-shallow.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'sand-point-driven-well-cross-section', 'Sand point driven well: drive point screen in sandy aquifer, drive pipe, pitcher or jet pump, shallow water table', 'Cross-section showing sandy layer, water table, screen point, pipe, surface pump. Mobile.'),
   H('Shallow well risks'),
   UL('Closer to surface contamination such as septic systems, fertilizer and runoff.', 'Water level can drop in dry seasons.', 'Test for bacteria and nitrate regularly.', 'Check state rules — some do not allow driven wells for drinking water.'),
   SLOT('image', 'hand-pitcher-pump-on-shallow-well', 'Cast iron pitcher pump on a shallow driven well in a yard', 'Real-looking photo: old-style hand pump on pipe in garden. No people.'),
  ],
  guides_add=[L('Submersible vs jet pumps', 'well-submersible-vs-jet.dc.html')]),

 'brand-bosch-filter.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'refrigerator-filter-flush-after-install', 'After installing a refrigerator filter: flush water through the dispenser to clear air and carbon fines, then reset the indicator', 'Sequence graphic: install → dispense into pitcher → discard → reset. No brand. Mobile.'),
   SLOT('image', 'water-dispenser-filling-pitcher-after-filter-change', 'Refrigerator water dispenser filling a pitcher to flush a new filter', 'Real-looking photo: stainless fridge door dispenser, pitcher filling. No brand.'),
  ],
  tools=[L('Filter change interval', 'tool-filter-interval.dc.html')]),

 'brand-multipure.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'solid-carbon-block-filter-structure', 'Solid carbon block filter structure: outer prefilter wrap, compressed carbon block, inner core, flow from outside to center', 'Cutaway cylinder with radial flow arrows. No brand. Mobile.'),
   SLOT('image', 'countertop-stainless-carbon-block-filter', 'Countertop stainless steel carbon block water filter connected to a kitchen faucet', 'Real-looking photo: steel canister on counter with diverter hose. No brand.'),
  ],
  guides_add=[L('Activated carbon filtration', 'tr-activated-carbon.dc.html')]),

 'brand-apec.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'five-stage-ro-system-stages-explained', 'Five-stage reverse osmosis system: sediment, carbon, carbon block, RO membrane, post carbon, with tank and faucet', 'Under-sink schematic with numbered stages and what each removes. No brand. Mobile.'),
   SLOT('image', 'five-stage-ro-system-white-housings', 'Five-stage reverse osmosis system with white filter housings and a storage tank under a sink', 'Real-looking photo: RO unit in cabinet with tubing. No brand.'),
  ],
  guides_add=[L('RO membrane and tank replacement', 'filt-ro-membranes-tanks.dc.html')]),

 'brand-brita-vs-pur.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'pitcher-filter-comparison-method', 'How to compare pitcher filters: certified claims, gallons per cartridge, replacement interval, cost per gallon', 'Comparison card template with four criteria and placeholders A/B (no real numbers beyond page). Mobile.'),
   SLOT('image', 'two-water-filter-pitchers-side-by-side', 'Two water filter pitchers side by side on a kitchen counter', 'Real-looking photo: two generic pitchers, one filled. No brand.'),
  ],
  tools=[L('Filter lifecycle cost', 'tool-lifecycle.dc.html')]),

 'wq-tannins.dc.html': dict(
  title='Tannins in Water: Signs, Testing and Treatment',
  desc='Tannins in well water: what causes the tea-colored tint, how to tell tannins from iron, testing, anion exchange and other treatment options, and effects on UV.',
  blocks=[ORIG(),
   H('Where tannins come from'),
   P('Tannins are natural organic matter from decaying leaves and vegetation. They are most common in shallow wells, swampy or peaty areas and coastal regions, and levels can change with rainfall and season.'),
   SLOT('diagram', 'tannin-removal-anion-exchange-system', 'Tannin removal with anion exchange resin: tea-colored water in, tannins held by resin, salt brine regeneration', 'Tank cutaway with resin, colored to clear water arrows, brine tank. Mobile.'),
   H('Testing'),
   UL('Ask a lab for tannin (or color/organic carbon) along with iron, manganese and hardness.', 'Hardness and iron affect which tannin system works.', 'Retest after treatment.'),
   SLOT('image', 'tea-colored-tannin-water-bathtub', 'Bathtub filled with tea-colored water from tannins in well water', 'Real-looking photo: white tub with light brown water. No brand.'),
  ],
  guides_add=[L('Yellow water', 'prob-yellow-water.dc.html'), L('UV disinfection', 'tr-uv-disinfection.dc.html')]),

 'well-air-in-lines.dc.html': dict(
  title='Air in Water Lines on a Well: Causes and Fixes',
  desc='Why air spurts from faucets on a well: drawdown near the pump, drop pipe leaks, failed check valves, gases like methane, treatment equipment, and what to do.',
  blocks=[ORIG(),
   TB(['Clue', 'Points toward'], [['Air after heavy use', 'Water level drawn down near pump'], ['Air after the pump sits idle', 'Leaking check valve or drop pipe'], ['Air only from hot taps', 'Water heater gas buildup'],
                                 ['Constant fizzing, milky water', 'Dissolved gases — test for methane'], ['Air after a new filter', 'Trapped air in housing; bleed it']]),
   SLOT('diagram', 'air-in-well-water-lines-causes', 'Air in well water lines causes: low water level near pump intake, drop pipe leak, failed check valve, dissolved gas', 'Well cross-section with numbered causes at each point. Mobile.'),
   CO('danger', 'Methane in water:', 'if water fizzes or a test shows methane, gas can build up in enclosed spaces. Vent the wellhead and contact your health department or a well contractor.'),
   SLOT('image', 'faucet-sputtering-air-and-water', 'Kitchen faucet sputtering a mix of air and water', 'Real-looking photo: irregular spray from faucet with splashes. No brand.'),
  ],
  guides_add=[L('Well drop pipe and wiring', 'well-drop-pipe.dc.html')]),

 'soft-regeneration.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'softener-capacity-reserve-and-regeneration', 'Water softener capacity and reserve: gallons used count down until reserve is reached, triggering regeneration', 'Bar chart over days showing remaining capacity, reserve line, regeneration reset. Use variables. Mobile.'),
   H('Worked example (our arithmetic)'),
   P('A 32,000-grain softener with water at 16 gpg can treat about 2,000 gallons between regenerations (32,000 ÷ 16). A household using 250 gallons a day would regenerate roughly every 8 days, a little sooner once the reserve is set aside.'),
   SLOT('image', 'softener-control-head-programming-buttons', 'Programming hardness and capacity on a water softener control head', 'Real-looking close-up: LCD showing settings menu, finger on button. No brand.'),
  ],
  tools=[L('Water softener sizing calculator', 'SoftenerCalc.dc.html')]),

 'filt-ro-aquarium.dc.html': dict(
  title='RO and RODI Water for Aquariums: Setup and Tips',
  desc='RO and RODI water for aquariums: why reef and some freshwater keepers use it, how RODI works, TDS checks, remineralizing, storing water, and waste water use.',
  blocks=[ORIG(),
   SLOT('diagram', 'rodi-system-stages-for-aquarium', 'RODI system for aquariums: sediment, carbon, RO membrane, DI resin, TDS meters before and after', 'Inline schematic with TDS meter icons reading in/out values as variables. Mobile.'),
   H('RO vs RODI vs tap for tanks'),
   TB(['Water', 'Typical use'], [['Dechlorinated tap', 'Many freshwater community tanks'], ['RO', 'Soft-water species, reducing nitrate or phosphate'], ['RODI', 'Reef and marine tanks needing near-zero TDS']]),
   SLOT('image', 'rodi-unit-filling-aquarium-water-container', 'RODI filter unit filling a container with water for an aquarium', 'Real-looking photo: wall-mounted RODI with clear housings, hose to bucket, aquarium in background. No brand.'),
  ],
  guides_add=[L('Deionization', 'tr-deionization.dc.html')]),

 'filt-microplastics.dc.html': dict(
  title='Water Filters for Microplastics: Certified Claims',
  desc='Do water filters remove microplastics? NSF/ANSI 401 and 53 claims, particle sizes, carbon block vs RO, how to verify a product, and limits of current testing.',
  blocks=[ORIG(),
   SLOT('diagram', 'microplastic-particle-size-vs-filter-pore', 'Microplastic particle sizes compared with filter pore sizes: carbon block, ultrafiltration, reverse osmosis', 'Log-scale bar from millimeters to nanometers with filter ranges. Mobile.'),
   H('Which filter types can help'),
   UL('Carbon block filters with a certified microplastics claim.', 'Reverse osmosis systems.', 'Ultrafiltration membranes.', 'Always confirm the exact model’s listing.'),
   SLOT('image', 'carbon-block-cartridge-cutaway-fine-pores', 'Cut carbon block filter cartridge showing dense filter material', 'Real-looking close-up of sliced carbon block. No brand.'),
  ],
  guides_add=[L('Activated carbon filtration', 'tr-activated-carbon.dc.html')]),

 'tr-uv-disinfection.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'uv-water-disinfection-system-cutaway', 'UV water disinfection system: stainless chamber, UV lamp inside quartz sleeve, ballast, sensor, prefilter upstream', 'Cutaway of UV chamber with flow spiral around sleeve, prefilter upstream, ballast box. Mobile.'),
   H('Maintenance'),
   TB(['Task', 'When'], [['Replace lamp', 'Per maker, often yearly'], ['Clean quartz sleeve', 'At lamp change or when fouled'], ['Change prefilter', 'Per schedule'], ['Disinfect plumbing after service', 'Per maker or health guidance']]),
   SLOT('image', 'whole-house-uv-system-on-well-line', 'Whole-house UV disinfection system with prefilters on a well water line', 'Real-looking photo: steel UV chamber on wall with ballast and filter housings. No brand.'),
  ],
  tools=[L('UV sizing calculator', 'tool-uv-sizing.dc.html')]),
}
