# Deep-content batch 14, Dec 15, 2026. Original documented content kept (ORIG) plus new sections.
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, OL, TB, CO, CARDS, DIY, CTA, M, SLOT, Q, L, ORIG = Z.H, Z.P, Z.UL, Z.OL, Z.TB, Z.CO, Z.CARDS, Z.DIY, Z.CTA, Z.M, Z.SLOT, Z.Q, Z.L, Z.ORIG

REWRITE = {
 'home-leaking-pipes.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'water-meter-leak-test', 'Water meter leak test: turn off all water, read the meter and leak indicator, wait, read again; movement means a leak', 'Meter face with leak indicator triangle, two readings over time, flow chart to “inside or service line?”. Mobile.'),
   H('Temporary fixes until the plumber arrives'),
   UL('Shut off the fixture valve or the main.', 'A pipe repair clamp or epoxy putty can slow a small leak on some pipe types.', 'Put a bucket and towels under drips; move valuables.', 'Turn off the water heater if you shut the main for long.'),
   SLOT('image', 'pipe-repair-clamp-on-copper-pipe', 'Pipe repair clamp installed over a pinhole leak on a copper pipe', 'Real-looking photo: stainless clamp on copper pipe in basement. No brand.'),
  ],
  guides_add=[L('Main water line repair', 'home-water-main-line.dc.html'), L('Slab leak cost', 'cost-slab-leak.dc.html')]),

 'home-sewer-bills.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'how-sewer-charges-are-calculated', 'How sewer charges are often calculated: water meter reading, winter average, sewer rate, plus fixed base charge', 'Formula graphic with meter, calendar (winter months), rate symbol and base fee; no specific prices. Mobile.'),
   H('Irrigation meters and credits'),
   P('Some utilities offer a separate irrigation meter or deduct meter so outdoor water is not billed for sewer. Ask your utility whether it offers one, what installation costs and what rules apply.'),
   SLOT('image', 'utility-bill-with-water-and-sewer-lines', 'Utility bill showing separate water and sewer charges on a table with calculator', 'Real-looking photo: generic bill (unreadable figures) with calculator and pen. No utility name.'),
  ]),

 'home-tub-bathroom-drains.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'bathroom-sink-pop-up-stopper-pivot-rod', 'Bathroom sink pop-up stopper assembly: stopper, pivot rod, retaining nut, clevis strap, lift rod', 'Under-sink cutaway with labeled parts and arrow showing where hair collects. Mobile.'),
   H('Prevent hair clogs'),
   UL('Use a drain hair catcher.', 'Clean stoppers monthly.', 'Avoid pouring oils and bath products with heavy oils down the drain.'),
   SLOT('image', 'tub-drain-hair-catcher', 'Tub drain hair catcher installed over a bathtub drain', 'Real-looking photo: silicone or steel hair catcher in tub. No brand.'),
  ],
  guides_add=[L('Drain cleaners compared', 'home-drain-cleaners.dc.html')]),

 'filt-ro-installation.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'ro-installation-connections-under-sink', 'RO installation connections: cold water feed adapter, drain saddle above trap, air-gap faucet, tank valve, faucet line', 'Under-sink diagram showing each connection point numbered. Mobile.'),
   H('Tools and supplies'),
   UL('Drill and bit for the faucet hole (if no spare hole) — porcelain and stone need special bits or a pro.', 'Adjustable wrench, tubing cutter.', 'Towels and a bucket.', 'Teflon tape for threaded fittings where the manual allows.'),
   SLOT('image', 'ro-drain-saddle-on-sink-drain', 'RO drain saddle clamp installed on a kitchen sink drain pipe above the trap', 'Real-looking close-up: saddle clamp with tubing on white PVC tailpiece. No brand.'),
  ],
  guides_add=[L('Under-sink RO systems', 'filt-under-sink-ro.dc.html')]),

 'home-plumbing-diagrams.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'whole-house-plumbing-supply-and-drain-diagram', 'Whole-house plumbing diagram: service line, main shutoff, water heater, hot and cold supply branches, fixture drains, vents and building sewer', 'Two-story house cutaway: blue cold, red hot supply; gray drains; dashed vents; labels. Mobile.'),
   H('Know your shutoffs'),
   TB(['Shutoff', 'Where to look'], [['Main shutoff', 'Where the service line enters, near the meter or pressure tank'], ['Water heater', 'Cold inlet above the heater'],
                                    ['Fixture stops', 'Under sinks and behind toilets'], ['Outdoor', 'Inside the wall behind hose bibs on some homes']]),
   SLOT('image', 'main-water-shutoff-valve-basement', 'Main water shutoff valve on the incoming line in a basement', 'Real-looking photo: ball valve with red/yellow handle on copper line near meter. No brand.'),
  ]),

 'wq-boil-water.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'boil-water-advisory-what-to-use', 'Boil water advisory: uses that need boiled or bottled water vs uses that are usually okay with tap water', 'Two columns of icons (drinking, ice, brushing teeth, formula vs handwashing guidance per notice, bathing caution). Mobile stacked.'),
   H('Flushing after it is lifted'),
   UL('Run cold taps for the time your utility advises.', 'Discard ice and make fresh.', 'Flush fridge water lines and replace the filter if the maker recommends.', 'Run water softeners and filters through their sanitize steps per manuals.'),
   SLOT('image', 'pot-of-water-rolling-boil-stove', 'Pot of water at a rolling boil on a stovetop', 'Real-looking photo: steel pot, vigorous boil, kitchen. No brand.'),
  ]),

 'home-water-main-line.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'water-service-line-ownership-meter-to-house', 'Water service line ownership: utility main and curb stop vs homeowner-owned line from meter or property line to house', 'Street-to-house section with ownership split marked “check your utility”. Mobile.'),
   H('Questions for the contractor'),
   UL('Repair the leak or replace the whole line?', 'Trenchless or open trench, and what restoration is included?', 'Pipe material and size?', 'Permits and utility coordination?'),
   SLOT('image', 'trench-for-new-water-service-line', 'Trench dug across a yard for a new water service line with blue PEX pipe', 'Real-looking photo: narrow trench, blue pipe, soil pile. No people faces.'),
  ],
  guides_add=[L('Leaking pipes', 'home-leaking-pipes.dc.html')]),

 'brand-pelican.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'salt-free-system-what-it-does-and-does-not', 'Salt-free conditioner: reduces scale formation; does not remove hardness minerals, iron or contaminants', 'Two-column check/cross graphic. No brand. Mobile.'),
   H('Questions before buying a salt-free system'),
   UL('What is my hardness, and does the maker state a maximum?', 'Do I also have iron, manganese or chlorine that need pre-treatment?', 'Is there independent scale-reduction test data for this model?', 'What media replacement cost and interval apply?'),
   SLOT('image', 'salt-free-conditioner-tank-outside-wall', 'Salt-free water conditioner tank installed on an exterior wall near the main line', 'Real-looking photo: tall tank on pad outside house with bypass. No brand.'),
  ],
  guides_add=[L('Salt-free vs softener', 'filt-salt-free-vs-softener.dc.html')]),

 'brand-lg-filter.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'refrigerator-filter-indicator-reset', 'Refrigerator filter indicator reset: replace filter, hold filter reset button on display, indicator clears', 'Simple fridge display panel sketch with button highlighted. No brand. Mobile.'),
   H('Genuine vs compatible filters'),
   P('Compatible (third-party) filters may fit, but their certifications are separate from the original. Look up the exact replacement model in the NSF, WQA or IAPMO listings before relying on its claims.'),
   SLOT('image', 'fridge-filter-in-upper-compartment', 'Refrigerator water filter housing in the upper left of the fresh food compartment', 'Real-looking photo: filter cover opened, cartridge visible. No brand.'),
  ],
  tools=[L('Filter change interval', 'tool-filter-interval.dc.html')]),

 'brand-clack-ws1.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'softener-control-valve-piston-and-seals', 'Softener control valve internals: drive motor, piston, spacer stack and seals, injector', 'Exploded diagram of a generic control valve. No brand. Mobile.'),
   H('Common owner checks'),
   UL('Confirm time of day after power outages.', 'Check that the hardness setting matches a recent test.', 'Watch a manual regeneration for brine draw.', 'Look for leaks at the bypass and drain fittings.'),
   SLOT('image', 'softener-control-valve-on-resin-tank', 'Water softener control valve mounted on a resin tank with bypass attached', 'Real-looking photo: black control head on blue tank. No readable brand.'),
  ],
  guides_add=[L('Water softener parts', 'soft-parts.dc.html')]),

 'brand-fleck.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'meter-immediate-vs-meter-delayed-regeneration', 'Meter immediate vs meter delayed regeneration: regenerate as soon as capacity is used vs wait until the set time (often overnight)', 'Two timelines over a day with capacity bar and regeneration markers. Mobile stacked.'),
   H('Programming checklist'),
   UL('Hardness (add iron compensation if your dealer recommends it).', 'Resin capacity of your tank.', 'Regeneration time when water is not in use.', 'Reserve setting.'),
   SLOT('image', 'timer-style-softener-valve-dial', 'Timer-style water softener valve with a 12-day dial and time-of-day gear', 'Real-looking close-up of mechanical-style softener head with dial pins. No readable brand.'),
  ],
  guides_add=[L('Softener regeneration settings', 'soft-regeneration.dc.html')]),

 'brand-pentair-big-blue.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'big-housing-whole-house-filter-sizes', 'Whole-house filter housing sizes: 10 and 20 inch big housings, port sizes, cartridge diameter, pressure release button', 'Two housing silhouettes with dimension labels from the page; cartridge outline. Mobile.'),
   H('Choosing cartridges for big housings'),
   TB(['Need', 'Cartridge type'], [['Sand and silt', 'Spun or pleated sediment'], ['Chlorine taste and odor', 'Carbon (GAC or block)'], ['Iron staining (light)', 'Iron-reduction media cartridge'], ['Two stages', 'Sediment first, then carbon']]),
   SLOT('image', 'blue-whole-house-filter-housings-pair', 'Pair of blue whole-house filter housings installed on a main water line', 'Real-looking photo: two large blue housings with gauges on bracket. No readable brand.'),
  ],
  guides_add=[L('Replacing filter cartridges', 'filt-cartridge-replacement.dc.html')]),

 'wq-arsenic.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'arsenic-iii-vs-v-treatment-path', 'Arsenic III vs arsenic V: oxidation converts III to V, then adsorption media or RO removes it', 'Flow: test speciation → oxidize (if III) → adsorptive media or RO → retest. Mobile vertical.'),
   SLOT('image', 'arsenic-removal-adsorption-media-tank', 'Arsenic removal adsorption media tank on a well water system', 'Real-looking photo: mineral tank with control head beside pressure tank. No brand.'),
  ]),

 'home-wh-maintenance.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'water-heater-flush-and-tankless-descale', 'Water heater maintenance: tank flush via drain valve, and tankless descaling loop with pump, bucket and service valves', 'Two panels: tank with hose from drain valve; tankless with pump circulating vinegar/descaler through service ports. Mobile stacked.'),
   H('Maintenance at a glance'),
   TB(['Heater', 'Task', 'Frequency'], [['Tank', 'Flush sediment', 'Per maker; more often with hard water'], ['Tank', 'Check anode rod', 'Every few years'], ['Tank', 'Test T&P valve', 'Per maker'],
                                       ['Tankless', 'Descale heat exchanger', 'Per maker; more often with hard water'], ['Tankless', 'Clean inlet screen', 'At descale']]),
   SLOT('image', 'tankless-water-heater-descaling-kit', 'Tankless water heater descaling kit with pump, bucket and hoses connected to service valves', 'Real-looking photo: small pump in bucket with hoses to wall unit. No brand.'),
  ],
  tools=[L('Anode rod check', 'tool-anode-rod.dc.html')]),

 'wq-chlorine.dc.html': dict(
  title='Chlorine and Chloramine in Tap Water: What to Know',
  desc='Chlorine vs chloramine in tap water: why utilities use them, EPA limits, taste and smell, effects on fish and dialysis, and how to remove each.',
  blocks=[ORIG(),
   SLOT('diagram', 'chlorine-vs-chloramine-removal-methods', 'Chlorine vs chloramine removal: standard carbon and boiling for chlorine; catalytic carbon, vitamin C or longer contact for chloramine', 'Two-column chart with method icons and check marks. Mobile stacked.'),
   H('How to find out which your utility uses'),
   UL('Read your Consumer Confidence Report.', 'Check the utility’s website or call customer service.', 'A total vs free chlorine test gives a strong hint.'),
   SLOT('image', 'glass-of-tap-water-chlorine-test-strip', 'Glass of tap water with a chlorine test strip beside it', 'Real-looking photo: strip with color pad next to glass and chart. No brand.'),
  ],
  guides_add=[L('How to test chlorine', 'wq-test-chlorine.dc.html'), L('Activated carbon filtration', 'tr-activated-carbon.dc.html')]),
}
