# Deep-content batch 18, Dec 15, 2026. These pages were already long; added sections and hidden slots.
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, OL, TB, CO, CARDS, DIY, CTA, M, SLOT, Q, L, ORIG = Z.H, Z.P, Z.UL, Z.OL, Z.TB, Z.CO, Z.CARDS, Z.DIY, Z.CTA, Z.M, Z.SLOT, Z.Q, Z.L, Z.ORIG

REWRITE = {
 'wq-legionella.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'legionella-growth-zones-home-plumbing', 'Where Legionella can grow in home plumbing: lukewarm water heater, dead legs, unused fixtures, showerheads, hot tubs', 'House plumbing sketch with risk zones highlighted and temperature bands. Mobile.'),
   H('Higher-risk situations'),
   UL('Homes left vacant, or rarely used bathrooms.', 'Water heaters set low to save energy.', 'People who are older, smoke, or have weakened immune systems.'),
   SLOT('image', 'flushing-unused-shower-after-vacancy', 'Running an unused shower to flush stagnant water after a home has been empty', 'Real-looking photo: shower running in clean bathroom, door open for ventilation. No people.'),
  ],
  guides_add=[L('Water heater maintenance', 'home-wh-maintenance.dc.html')]),

 'wq-radium.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'radium-removal-softener-and-ro', 'Radium removal options: ion-exchange softener removes radium with hardness; RO at the tap; disposal of regeneration water', 'Two system sketches with radium ions captured; note on brine discharge. Mobile stacked.'),
   SLOT('image', 'deep-sandstone-aquifer-well-drilling', 'Well drilling into deep sandstone, a geology linked to naturally occurring radium', 'Real-looking photo: drill cuttings of reddish sandstone near rig. No people faces.'),
  ]),

 'wq-chromium.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'chromium-3-vs-chromium-6', 'Chromium-3 vs chromium-6: forms in water, sources, and which treatments reduce each', 'Two-column comparison with ion icons, sources (natural vs industrial), treatment checkmarks (RO, ion exchange). Mobile.'),
   SLOT('image', 'industrial-site-near-groundwater-monitoring-well', 'Groundwater monitoring well near an industrial site', 'Real-looking photo: small flush-mount monitoring well cover in grass by fence. No company names.'),
  ]),

 'wq-pesticides.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'pesticide-paths-to-private-wells', 'How pesticides reach private wells: application, runoff, infiltration through sandy soils, spills near wellhead, back-siphoning when mixing', 'Landscape section with arrows and a wellhead; inset of hose with backflow preventer. Mobile.'),
   SLOT('image', 'farm-sprayer-near-rural-well', 'Agricultural sprayer in a field with a rural home and well in the background', 'Real-looking photo: tractor with boom sprayer, distant farmhouse. No people faces.'),
  ]),

 'wq-fuel-solvents.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'fuel-and-solvent-plume-to-well', 'Fuel and solvent contamination plume: leaking tank or spill, plume moving with groundwater toward a private well', 'Cross-section with underground tank, plume gradient, water table, well. Mobile.'),
   SLOT('image', 'gas-station-near-residential-area', 'Gas station near a residential neighborhood with homes on private wells', 'Real-looking photo: generic fuel station, houses beyond. No brand names.'),
  ]),

 'wq-sodium.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'softener-sodium-added-by-hardness', 'Sodium added by a water softener rises with hardness: more grains per gallon removed means more sodium added', 'Simple bar graphic using the page’s stated factor; hardness levels on x-axis as variables. Mobile.'),
   SLOT('image', 'potassium-chloride-softener-pellets-bag', 'Bag of potassium chloride water softener pellets as a sodium-free alternative', 'Real-looking photo: white pellets spilling from unbranded bag. No logos.'),
  ]),

 'wq-heavy-metals.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'heavy-metals-treatment-matrix', 'Heavy metals treatment matrix: lead, mercury, cadmium, barium, selenium, chromium vs RO, ion exchange, carbon block with certified claims', 'Grid with check marks only where typical; note “confirm certification”. Mobile stacked.'),
   SLOT('image', 'lab-icp-metals-analysis-samples', 'Water samples in a laboratory rack ready for metals analysis', 'Real-looking photo: rack of small acidified sample tubes. No lab name.'),
  ]),

 'wq-copper.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'copper-pipe-corrosion-low-ph', 'Copper pipe corrosion: low pH and aggressive water dissolve copper, causing pinholes and blue-green stains', 'Pipe cross-section with pitting, ion arrows into water, sink stain inset. Mobile.'),
   SLOT('image', 'pinhole-leak-copper-pipe-corrosion', 'Pinhole leak on a corroded copper water pipe with green deposits', 'Real-looking close-up: copper pipe with green crust and wet spot. No brand.'),
  ],
  guides_add=[L('Acid neutralizer', 'filt-acid-neutralizer.dc.html')]),

 'wq-uranium.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'uranium-in-granite-bedrock-wells', 'Uranium in private wells: granite and other bedrock release uranium into groundwater; anion exchange or RO treatment', 'Cross-section with granite bedrock, fractures, well; treatment icons at house. Mobile.'),
   SLOT('image', 'granite-bedrock-outcrop', 'Granite bedrock outcrop, a geology linked to natural uranium in groundwater', 'Real-looking landscape photo: pink-gray granite boulders. No people.'),
  ]),

 'wq-pfas-limits.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'pfas-parts-per-trillion-scale', 'Parts per trillion explained: how small 4 ppt is compared with ppm and ppb', 'Scale graphic stepping ppm → ppb → ppt with relatable analogy labels (generic). Mobile.'),
   SLOT('image', 'pfas-sample-bottles-no-teflon', 'PFAS water sample bottles from a lab kit on a clean counter', 'Real-looking photo: polypropylene bottles and nitrile gloves. No lab name.'),
  ]),

 'wq-trihalomethanes.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'disinfection-byproduct-formation', 'Disinfection byproduct formation: chlorine reacts with natural organic matter to form TTHM and HAA5', 'Reaction graphic: leaf/organic matter + chlorine → byproducts; utility plant to tap. Mobile.'),
   SLOT('image', 'water-treatment-plant-chlorine-contact-basin', 'Municipal water treatment plant basins', 'Real-looking photo: concrete treatment basins outdoors. No signage.'),
  ]),

 'soft-best-water-softener.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'choosing-a-water-softener-four-steps', 'Choosing a water softener in four steps: hardness and use, type, certification, long-term cost', 'Four numbered cards with icons. Mobile vertical.'),
   SLOT('image', 'water-softener-sizing-hardness-test-and-calculator', 'Hardness test strip, notepad and calculator for sizing a water softener', 'Real-looking photo: strip, notes with “gpg” and calculator on counter. No brand.'),
  ],
  guides_add=[L('Water softener benefits', 'soft-benefits.dc.html'), L('How a softener works', 'tr-ion-exchange-softening.dc.html')]),
}
