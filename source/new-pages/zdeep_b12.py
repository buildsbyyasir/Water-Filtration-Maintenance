# Deep-content batch 12, Dec 15, 2026. Original documented content kept (ORIG) plus new sections.
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, OL, TB, CO, CARDS, DIY, CTA, M, SLOT, Q, L, ORIG = Z.H, Z.P, Z.UL, Z.OL, Z.TB, Z.CO, Z.CARDS, Z.DIY, Z.CTA, Z.M, Z.SLOT, Z.Q, Z.L, Z.ORIG

REWRITE = {
 'home-tankless-water-heaters.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'tankless-water-heater-sizing-flow-and-rise', 'Tankless water heater sizing: add fixture flow rates (GPM) and find temperature rise from incoming water to set point', 'Two-part graphic: fixtures adding up to GPM; thermometer from cold inlet to set point showing rise. Use variables, not invented values. Mobile.'),
   H('Gas vs electric tankless'),
   TB(['', 'Gas', 'Electric'], [['Venting', 'Required (often PVC on condensing units)', 'None'], ['Electrical', 'Small outlet', 'Large dedicated circuits — check panel capacity'],
                               ['Gas line', 'Often needs a larger line', 'Not needed'], ['Whole-house in cold climates', 'More common', 'Can be limited by incoming water temperature']]),
   SLOT('image', 'wall-mounted-tankless-water-heater', 'Wall-mounted tankless water heater with isolation valves for descaling', 'Real-looking photo: white tankless unit on wall, service valves with hose ports below. No brand.'),
  ],
  guides_add=[L('Tankless water heater cost', 'cost-tankless-water-heater.dc.html')]),

 'sep-lifespan.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'septic-component-lifespan-overview', 'Septic component lifespan overview: tank, baffles, filter, pump and controls, drain field — what wears and what extends life', 'System cutaway with each component labeled and a “wear factor” icon; uses only ranges stated on the page. Mobile.'),
   H('What extends system life'),
   UL('Pump and inspect on schedule.', 'Keep water use spread out; fix leaks.', 'Protect the drain field from traffic, roots and roof water.', 'Use an effluent filter and keep it clean.'),
   SLOT('image', 'well-kept-septic-lids-and-lawn', 'Septic riser lids in a well-kept lawn with no trees or traffic over the drain field', 'Real-looking photo: two green lids in neat grass, open space beyond. No people.'),
  ],
  guides_add=[L('Septic tank replacement cost', 'cost-septic-tank-replacement.dc.html')]),

 'brand-ispring.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'six-stage-ro-with-remineralization', 'Multi-stage under-sink RO with remineralization: sediment, two carbon stages, membrane, post carbon, mineral stage', 'Under-sink schematic with numbered housings and flow arrows; no brand. Mobile.'),
   H('Before buying any under-sink RO'),
   UL('Check incoming pressure against the minimum in the manual.', 'Confirm the exact model’s certified claims.', 'Price the full filter set for a year.'),
   SLOT('image', 'multi-stage-ro-system-clear-housings', 'Multi-stage reverse osmosis system with clear filter housings under a sink', 'Real-looking photo: RO system with blue and clear housings, tank. No brand.'),
  ],
  guides_add=[L('Under-sink RO systems', 'filt-under-sink-ro.dc.html')]),

 'brand-puronics.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'dealer-water-treatment-quote-checklist', 'Dealer water treatment quote checklist: water test results, model numbers, sizing, installation scope, warranty, service plan, financing', 'Checklist card with seven items. No brand. Mobile.'),
   H('Get a second opinion on the water test'),
   P('Dealer in-home tests are useful, but for iron, manganese, arsenic or bacteria, a state-certified lab result gives you a neutral baseline to compare quotes against.'),
   SLOT('image', 'in-home-water-test-kitchen-table', 'Water test kit and sample glass on a kitchen table during an in-home consultation', 'Real-looking photo: test tubes, strips, glass of water on table; hands only. No brand.'),
  ],
  guides_add=[L('Find a certified lab', 'wq-find-lab.dc.html')]),

 'prob-brown-water.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'brown-water-source-decision-tree', 'Brown water troubleshooting: city or well, hot only or all taps, sudden or constant, leading to main work, water heater, iron or pipes', 'Decision tree with four branches and likely causes. Mobile vertical.'),
   SLOT('image', 'brown-tinted-tap-water-glass', 'Glass of brown-tinted tap water next to a clear glass for comparison', 'Real-looking photo: two glasses on counter, one rusty brown. No brand.'),
  ],
  guides_add=[L('Iron and sulfur removal', 'tr-iron-sulfur-removal.dc.html')]),

 'prob-cloudy-water.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'cloudy-water-glass-test-air-vs-particles', 'Cloudy water glass test: air bubbles clear from bottom up; particles settle to the bottom or stay suspended', 'Three glasses over time: air clearing upward, sediment settling, persistent haze. Mobile.'),
   SLOT('image', 'cloudy-white-tap-water-in-glass', 'Glass of cloudy white tap water from trapped air bubbles', 'Real-looking photo: milky water in clear glass beside faucet. No brand.'),
  ],
  guides_add=[L('Turbidity', 'wq-turbidity.dc.html')]),

 'filt-brine-tank.dc.html': dict(
  title='Brine Tank Maintenance: Salt Bridges, Mush and Cleaning',
  desc='Brine tank maintenance: salt and water levels, breaking salt bridges, clearing salt mush, cleaning the tank, the float and safety valve, overflows.',
  blocks=[ORIG(),
   SLOT('diagram', 'brine-tank-salt-bridge-vs-mush', 'Brine tank problems: salt bridge crust with empty space below vs salt mush sludge at the bottom, plus normal brine level', 'Three brine tank cutaways side by side (mobile stacked) with brine well, float, salt and water levels. Labels.'),
   H('Cleaning the brine tank'),
   OL('Put the softener in bypass.', 'Scoop out remaining salt and drain or bail the water.', 'Wash the tank with mild soap and water; rinse.', 'Check the brine well, float and safety valve.', 'Add a few gallons of water if your model needs it, refill salt, and run a regeneration.'),
   SLOT('image', 'breaking-salt-bridge-brine-tank-broom-handle', 'Breaking a salt bridge in a water softener brine tank with a broom handle', 'Real-looking photo: wooden handle pushing into crusted salt in open tank. No brand.'),
  ],
  tools=[L('Salt use estimator', 'tool-salt.dc.html')],
  guides_add=[L('Water softener salt', 'filt-softener-salt.dc.html')]),

 'filt-sand-filters.dc.html': dict(
  title='Sand Filters for Water: Slow Sand and Rapid Sand',
  desc='How sand filtration works: slow sand vs rapid sand filters, the biological schmutzdecke layer, household biosand filters, pool and well uses, and limits.',
  blocks=[ORIG(),
   TB(['', 'Slow sand filter', 'Rapid sand filter'], [['Flow rate', 'Very slow', 'Much faster'], ['Main mechanism', 'Biological layer plus straining', 'Physical straining (often after coagulation)'],
                                                     ['Cleaning', 'Scrape top layer occasionally', 'Backwash frequently'], ['Typical use', 'Small systems, household biosand', 'Municipal plants, pools, well sediment']]),
   SLOT('diagram', 'slow-sand-filter-layers-schmutzdecke', 'Slow sand filter layers: supernatant water, biological schmutzdecke layer, fine sand, gravel support, underdrain', 'Tank cutaway with labeled layers and flow arrow down. Mobile.'),
   H('After a sand filter'),
   P('Sand filtration reduces particles and many microbes but is not a guaranteed barrier on its own. For drinking water, follow with disinfection and test regularly.'),
   SLOT('image', 'layers-of-sand-and-gravel-filter-media', 'Layers of fine sand and gravel filter media in a clear column', 'Real-looking photo: clear cylinder with graded gravel and sand layers. No text.'),
  ],
  guides_add=[L('Sediment filtration', 'tr-sediment-filtration.dc.html')]),

 'wq-test-iron.dc.html': dict(
  title='How to Test Iron in Water at Home and by Lab',
  desc='Test for iron in water: home strips and color kits, ferrous vs ferric iron, sampling tips, when to use a certified lab, and what results mean.',
  blocks=[ORIG(),
   SLOT('diagram', 'iron-test-results-to-treatment', 'Iron test result to treatment: low iron softener, moderate oxidizing filter, high or bacterial iron chlorination plus filtration', 'Scale bar of iron mg/L with treatment zones labeled “typical” and note to confirm with dealer/lab; EPA 0.3 mg/L marker. Mobile.'),
   H('Sampling tips'),
   UL('Sample from a cold tap before any treatment equipment.', 'Run water briefly first so you sample well water, not pipe water.', 'Test soon after sampling — iron can settle and change form.', 'Also test manganese, pH and hardness for sizing.'),
   SLOT('image', 'iron-test-strip-orange-water-sample', 'Iron test strip next to a cup of slightly orange well water', 'Real-looking photo: strip with color pads beside cup and chart. No brand.'),
  ],
  tools=[L('Iron filter sizing', 'tool-iron-filter.dc.html')],
  guides_add=[L('Iron and sulfur removal', 'tr-iron-sulfur-removal.dc.html')]),

 'wq-purified-vs-tap.dc.html': dict(
  title='Purified Water vs Tap Water: What Is the Difference?',
  desc='Purified vs tap vs spring vs distilled water: who regulates each, how purified water is made, taste and minerals, cost, and purifying at home.',
  blocks=[ORIG(),
   TB(['Water', 'What it is', 'Regulated by'], [['Tap (public system)', 'Treated source water delivered by pipe', 'EPA (Safe Drinking Water Act)'], ['Purified', 'Treated by RO, distillation or deionization', 'FDA (bottled)'],
                                               ['Spring', 'From an underground spring, minimal processing', 'FDA (bottled)'], ['Distilled', 'Boiled and condensed', 'FDA (bottled)']]),
   SLOT('diagram', 'tap-vs-purified-vs-spring-water-sources', 'Tap, purified, spring and distilled water: source, treatment steps and regulator for each', 'Four-column flow from source to bottle/tap with icons. Mobile stacked.'),
   SLOT('image', 'tap-water-glass-and-bottled-water-comparison', 'Glass of tap water next to a bottle of purified water on a counter', 'Real-looking photo: glass under faucet and unlabeled plastic bottle. No brand.'),
  ],
  tools=[L('Bottled water vs filter cost', 'tool-tco.dc.html')],
  guides_add=[L('Distilled vs DI vs RO', 'wq-distilled-di-ro.dc.html')]),

 'sep-is-tank-full.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'septic-tank-sludge-scum-levels-when-to-pump', 'When to pump a septic tank: sludge and scum layer depths compared with outlet baffle, showing a normal and an overdue tank', 'Two tank cutaways with measured layers; overdue tank with solids near outlet. Mobile stacked.'),
   H('How a pro measures'),
   UL('A sludge judge or similar tube measures the bottom layer.', 'A scum measuring stick checks the top layer against the outlet baffle.', 'Results go on your pumping record so the next interval can be adjusted.'),
   SLOT('image', 'septic-sludge-judge-sample-tube', 'Clear sludge judge tube showing sludge and liquid layers from a septic tank', 'Real-looking photo: clear tube held vertically, dark layer at bottom. No faces.'),
  ],
  tools=[L('Septic pumping interval', 'tool-septic-pumping.dc.html')],
  guides_add=[L('Septic pumping cost', 'cost-septic-pumping.dc.html')]),

 'home-booster-pumps.dc.html': dict(
  title='Water Pressure Booster Pumps for Homes: When and How',
  desc='When a home booster pump makes sense, checking the real cause of low pressure, constant-pressure vs tank systems, sizing and install notes.',
  blocks=[ORIG(),
   TB(['Type', 'How it works', 'Notes'], [['Constant-pressure (variable speed)', 'Speeds up or slows to hold a set pressure', 'Even pressure; needs power'],
                                         ['Booster with small pressure tank', 'Cycles on and off', 'Simpler; pressure varies'], ['Point-of-use booster', 'Boosts one fixture or appliance', 'Tankless heaters, showers, RO']]),
   SLOT('diagram', 'home-water-booster-pump-installation', 'Home booster pump installation after the meter: shutoffs, check valve, booster pump, small pressure tank, bypass line', 'Plumbing schematic with bypass loop, pump, tank, valves; arrow flow to house. Mobile.'),
   H('Sizing basics'),
   P('Choose a pump by the flow your home needs at peak and how many psi of boost you need. Our booster pump calculator helps. Utilities may restrict boosting from the main without a backflow device — check first.'),
   SLOT('image', 'constant-pressure-booster-pump-utility-room', 'Constant-pressure water booster pump installed in a utility room with bypass valves', 'Real-looking photo: compact pump unit on main line with unions and valves. No brand.'),
  ],
  tools=[L('Booster pump calculator', 'tool-booster-pump.dc.html')],
  guides_add=[L('Low water pressure', 'prob-low-water-pressure.dc.html')]),

 'wq-test-chlorine.dc.html': dict(
  title='How to Test Chlorine in Water: Free vs Total',
  desc='Test chlorine in tap water: free vs total chlorine, DPD kits, strips and meters, what results mean, chloramine, and testing after well shock chlorination.',
  blocks=[ORIG(),
   TB(['Measure', 'What it is'], [['Free chlorine', 'Chlorine available to disinfect'], ['Combined chlorine', 'Chlorine bound to ammonia (chloramines)'], ['Total chlorine', 'Free plus combined']]),
   SLOT('diagram', 'free-vs-total-chlorine-explained', 'Free vs combined vs total chlorine: free chlorine plus chloramines equals total chlorine', 'Simple stacked bar: free + combined = total; utility method icons (chlorine vs chloramine). Mobile.'),
   H('After shocking a well'),
   P('After shock chlorination, run water until the chlorine smell fades, then confirm with a chlorine test before sampling for bacteria, as your lab or health department instructs.'),
   SLOT('image', 'dpd-chlorine-test-kit-pink-sample', 'DPD chlorine test kit with a pink water sample in a comparator', 'Real-looking photo: small vial with pink tint and color comparator. No brand.'),
  ],
  guides_add=[L('Chlorine and chloramine', 'wq-chlorine.dc.html'), L('Home water testers', 'wq-home-testers.dc.html')]),

 'soft-service.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'water-softener-maintenance-calendar', 'Water softener maintenance calendar: monthly salt check, periodic brine tank cleaning, resin cleaner for iron, annual settings review', 'Calendar-style grid with icons by frequency. No specific dates. Mobile.'),
   H('Owner tasks'),
   TB(['Task', 'When'], [['Check salt level', 'Monthly'], ['Look for bridges or mush', 'Monthly'], ['Clean brine tank', 'Per manual or when dirty'], ['Resin cleaner (iron water)', 'Per cleaner label'],
                        ['Reset clock after outages', 'As needed'], ['Retest hardness', 'Yearly or if water changes']]),
   SLOT('image', 'checking-water-softener-settings-display', 'Homeowner checking settings on a water softener control display', 'Real-looking photo: finger pressing button on softener head LCD. No brand.'),
  ],
  guides_add=[L('Brine tank maintenance', 'filt-brine-tank.dc.html'), L('Water softener parts', 'soft-parts.dc.html')]),

 'sep-aerators.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'aerobic-treatment-unit-chambers', 'Aerobic treatment unit chambers: pretreatment, aeration chamber with air diffuser, clarifier, optional disinfection, to dispersal', 'Tank cutaway with three chambers, air bubbles, compressor outside, alarm panel. Mobile.'),
   H('Maintenance contract basics'),
   UL('Periodic inspections of the aerator, alarms and effluent quality.', 'Filter and diffuser cleaning.', 'Disinfection tablet refills if your unit uses chlorination.', 'Pumping when sludge builds up.'),
   SLOT('image', 'septic-aerator-compressor-housing-yard', 'Septic aerator compressor housing beside aerobic unit lids in a yard', 'Real-looking photo: small vented compressor box on ground, lids nearby. No logos.'),
  ],
  guides_add=[L('Alternative septic systems', 'sep-alternative-systems.dc.html')]),
}
