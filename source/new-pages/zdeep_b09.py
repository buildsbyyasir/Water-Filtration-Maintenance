# Deep-content batch 9, Dec 15, 2026. Original documented content kept (ORIG) plus new sections.
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, OL, TB, CO, CARDS, DIY, CTA, M, SLOT, Q, L, ORIG = Z.H, Z.P, Z.UL, Z.OL, Z.TB, Z.CO, Z.CARDS, Z.DIY, Z.CTA, Z.M, Z.SLOT, Z.Q, Z.L, Z.ORIG

REWRITE = {
 'home-pvc-drain-pipe-sizes.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'household-drain-pipe-sizes-by-fixture', 'Household drain pipe sizes by fixture: lavatory, tub and shower, kitchen sink, toilet, building drain and sewer', 'House section with drain lines labeled by role (not inventing sizes beyond the code table on the page); arrows to building drain. Mobile vertical.'),
   H('Slope basics'),
   P('Horizontal drains need a steady downward slope so water carries solids. The International Plumbing Code sets minimum slopes by pipe size; too little slope lets solids settle and too much can leave solids behind as water runs ahead. Follow your local code table.'),
   H('Joining PVC correctly'),
   UL('Cut square and deburr.', 'Use primer and cement listed for the pipe, as local code requires.', 'Dry-fit and mark alignment first.', 'Hold joints briefly so they do not push back out.'),
   SLOT('image', 'pvc-dwv-pipe-and-fittings-assortment', 'Assortment of white PVC DWV drain pipe and fittings with primer and cement', 'Real-looking photo: PVC pipe sections, wyes, elbows, primer and cement cans on workbench. No brand labels readable.'),
  ],
  guides_add=[L('Drain and sewer pipe types', 'home-drain-sewer-pipe-types.dc.html'), L('Plumbing vents', 'home-plumbing-vents.dc.html')]),

 'brand-samsung-filter.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'samsung-fridge-filter-locations-by-style', 'Refrigerator filter locations by fridge style: inside upper right, inside top center, base grille', 'Outline of French-door and side-by-side fridges with filter positions marked. No brand. Mobile.'),
   H('Flushing after a change'),
   OL('Install until it locks, per the manual.', 'Dispense water for the time or volume the manual states to clear air and carbon fines.', 'Reset the filter indicator.', 'Check the housing for drips.'),
   SLOT('image', 'fridge-filter-upper-right-housing', 'Refrigerator water filter in its housing at the upper right inside a fridge', 'Real-looking photo: open fresh-food compartment with filter cartridge in a corner housing. No brand.'),
  ],
  tools=[L('Filter change interval', 'tool-filter-interval.dc.html')],
  guides_add=[L('Refrigerator filter brands', 'filt-fridge-brands.dc.html')]),

 'brand-springwell.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'salt-free-conditioner-vs-salt-softener', 'Salt-free conditioner vs salt-based softener: conditioner changes how minerals form scale; softener removes calcium and magnesium', 'Two tank cutaways: TAC media forming micro-crystals vs resin beads exchanging ions. Mobile stacked.'),
   H('Questions before buying any whole-house system'),
   UL('What are my hardness, iron and pH levels?', 'What flow rate does my home need at peak?', 'What certifications apply to the exact model?', 'What maintenance and replacement media cost over time?'),
   SLOT('image', 'whole-house-filter-and-conditioner-tanks-garage', 'Whole-house filter and salt-free conditioner tanks installed in a garage', 'Real-looking photo: two tall tanks on main line with bypass. No brand marks.'),
  ],
  tools=[L('Peak flow calculator', 'tool-peak-flow.dc.html')],
  guides_add=[L('Salt-free vs softener', 'filt-salt-free-vs-softener.dc.html')]),

 'prob-low-water-pressure.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'low-water-pressure-troubleshooting-flow', 'Low water pressure troubleshooting: one fixture or whole house, hot or cold, city water or well, with likely causes', 'Decision tree: one fixture → aerator/cartridge; hot only → water heater; whole house city → PRV/main valve/utility; well → pressure switch/tank/pump. Mobile vertical.'),
   H('Pressure test at home'),
   OL('Buy a hose-bib pressure gauge.', 'Screw it onto an outdoor faucet nearest the main and open fully with no other water running.', 'Read static pressure; then open a tub faucet and watch how far it drops.', 'Compare with your PRV setting or well pressure switch range.'),
   SLOT('image', 'water-pressure-gauge-on-hose-bib', 'Water pressure gauge attached to an outdoor hose bib showing pressure in psi', 'Real-looking photo: round gauge on brass spigot, needle mid-scale. No brand.'),
  ]),

 'filt-resin.dc.html': dict(
  title='Water Softener Resin: Life, Cleaning and Replacement',
  desc='Water softener resin explained: how long it lasts, iron fouling vs chlorine damage, resin cleaners, signs of failure, and replacement steps.',
  blocks=[ORIG(),
   H('What shortens resin life'),
   TB(['Cause', 'Effect', 'Prevention'], [['Chlorine or chloramine', 'Resin beads swell and break down', 'Carbon pre-filter; check resin type'], ['Iron and manganese', 'Fouling reduces capacity', 'Pre-treat iron; resin cleaner'],
                                         ['Sediment', 'Clogs bed, pressure drop', 'Sediment pre-filter'], ['Age', 'Gradual capacity loss', 'Plan replacement']]),
   SLOT('diagram', 'water-softener-resin-healthy-vs-fouled', 'Water softener resin: healthy beads vs iron-fouled and chlorine-damaged beads', 'Three magnified bead clusters (clean amber, rust-coated, cracked/mushy) with labels. Mobile.'),
   H('Replacement outline'),
   OL('Bypass the softener and depressurize.', 'Remove the control valve and old resin.', 'Add a gravel underbed if used, then new resin to the maker’s level.', 'Reinstall the valve, fill slowly, and run a regeneration.'),
   P('Many owners hire this out: tanks are heavy and valve O-rings must seat correctly.'),
   SLOT('image', 'new-softener-resin-being-poured-into-tank', 'New water softener resin beads being poured into a resin tank through a funnel', 'Real-looking photo: funnel in tank neck with amber beads pouring. No brand.'),
  ],
  guides_add=[L('How long does a water softener last?', 'soft-lifespan.dc.html'), L('How ion exchange works', 'tr-ion-exchange-softening.dc.html')]),

 'well-annual-inspection.dc.html': dict(
  title='Annual Well Inspection Checklist for Homeowners',
  desc='A yearly private well checklist: wellhead and cap, surroundings, pump cycling, pressure tank, treatment equipment, CDC water tests and records.',
  blocks=[ORIG(),
   SLOT('diagram', 'annual-well-inspection-checklist-points', 'Annual well inspection points: well cap and casing, grading, setbacks, pressure tank, pressure switch, treatment equipment', 'Property sketch with numbered inspection points from wellhead to basement. Mobile vertical list.'),
   H('Around the wellhead'),
   UL('Cap is secure, vented and screened; no cracks.', 'Casing extends above grade; ground slopes away.', 'No chemicals, fuel or fertilizer stored nearby.', 'No new septic, livestock or drainage changes near the well.'),
   H('Keep records'),
   UL('Well log and construction details.', 'Every water test result, dated.', 'Pump, tank and treatment service history.'),
   SLOT('image', 'private-well-cap-casing-lawn', 'Private well casing and vented well cap above grade in a lawn', 'Real-looking photo: steel casing with cap 1–2 feet above ground, grass sloping away. No people.'),
  ],
  tools=[L('Well testing schedule', 'tool-well-testing.dc.html')],
  guides_add=[L('Well inspection cost', 'cost-well-inspection.dc.html'), L('Private well anatomy', 'well-anatomy.dc.html')]),

 'wq-surface-water.dc.html': dict(
  title='Surface Water vs Groundwater: Differences Explained',
  desc='Surface water vs groundwater: where each comes from, how they connect, typical quality differences, treatment needs, and why it matters for wells and utilities.',
  blocks=[ORIG(),
   TB(['', 'Surface water', 'Groundwater'], [['Sources', 'Rivers, lakes, reservoirs', 'Aquifers via wells and springs'], ['Typical issues', 'Turbidity, microbes, algae, runoff', 'Minerals, iron, nitrate, arsenic, radon'],
                                           ['Temperature and quality', 'Changes with weather and season', 'More stable'], ['Treatment at utilities', 'Filtration and disinfection required', 'Often disinfection; more if needed']]),
   SLOT('diagram', 'surface-water-and-groundwater-connection', 'Surface water and groundwater connection: rain, runoff to streams and lakes, infiltration to aquifers, wells, and groundwater feeding streams', 'Landscape cross-section: rain, runoff arrows, lake, infiltration, water table, aquifer, well, baseflow to river. Mobile.'),
   H('Groundwater under the influence'),
   P('Some wells draw groundwater closely connected to nearby surface water. Regulators treat these sources more like surface water because they can carry the same microbes.'),
   SLOT('image', 'river-and-farmland-water-sources', 'River winding through farmland with houses, illustrating surface water and wells nearby', 'Real-looking aerial-style landscape photo: river, fields, homes. No people.'),
  ],
  guides_add=[L('Aquifers', 'wq-aquifers.dc.html'), L('Watersheds', 'wq-watershed.dc.html'), L('Turbidity', 'wq-turbidity.dc.html')]),

 'soft-lifespan.dc.html': dict(
  blocks=[ORIG(),
   H('Parts wear at different rates'),
   TB(['Part', 'What fails', 'Fix'], [['Resin', 'Capacity loss, fouling', 'Clean or rebed'], ['Control valve', 'Seals, pistons, motor', 'Rebuild kit or valve replacement'],
                                     ['Brine tank', 'Float, safety valve, bridging', 'Clean, replace parts'], ['Tank', 'Leaks', 'Replace tank or system']]),
   SLOT('diagram', 'water-softener-parts-wear-timeline', 'Water softener parts wear: resin, control valve seals and motor, brine tank parts, tank shell', 'Labeled softener cutaway with each part and its wear sign; no year numbers. Mobile.'),
   H('Repair or replace?'),
   UL('Repair when one part fails on an otherwise sound unit.', 'Consider replacing when resin, valve and tank all show age.', 'Replace when your household or hardness has outgrown the capacity.'),
   SLOT('image', 'older-water-softener-with-salt-stains', 'Older water softener with salt residue on the brine tank lid in a basement', 'Real-looking photo: worn softener and brine tank with salt crust. No brand.'),
  ],
  guides_add=[L('Water softener resin', 'filt-resin.dc.html')]),

 'sep-drain-field-anatomy.dc.html': dict(
  title='Drain Field (Leach Field): How It Works and Lasts',
  desc='How a septic drain field works: trenches, gravel and chamber systems, distribution, the biomat, soil treatment, reserve area, signs of trouble and protection.',
  blocks=[ORIG(),
   SLOT('diagram', 'drain-field-trench-cross-section-biomat', 'Drain field trench cross-section: perforated pipe in gravel or chamber, fabric, soil cover, biomat layer, unsaturated soil treating effluent', 'Trench section with labels; inset of chamber alternative; arrows of effluent through biomat into soil. Mobile.'),
   H('The biomat'),
   P('A thin layer of microbes and organic material forms where effluent meets soil. It helps treat wastewater but slows absorption. When too many solids reach the field, the biomat thickens until the soil cannot accept water — one reason regular tank pumping protects the field.'),
   H('Warning signs'),
   UL('Soggy ground or bright green strips over the field.', 'Odors in the yard.', 'Slow drains and gurgling throughout the house.', 'Standing water near the distribution box.'),
   SLOT('image', 'drain-field-trench-gravel-perforated-pipe', 'Open drain field trench with gravel and perforated pipe during installation', 'Real-looking photo: excavated trench, gravel bed, white perforated pipe. No people.'),
  ],
  tools=[L('Drain field size estimator', 'tool-drain-field.dc.html')],
  guides_add=[L('Drain field failure', 'sep-drain-field-failure.dc.html'), L('Drain field cost', 'cost-drain-field.dc.html')]),

 'well-anatomy.dc.html': dict(
  title='How Does a Well Work? Private Well Parts Explained',
  desc='How a private well works: casing, grout seal, screen, submersible pump, pitless adapter, well cap, pressure tank and switch, with a diagram.',
  blocks=[ORIG(),
   SLOT('diagram', 'private-well-anatomy-cross-section', 'Private drilled well cross-section: well cap, casing, grout seal, pitless adapter, drop pipe, submersible pump, screen, water table, aquifer, pressure tank in house', 'Full cutaway from ground to aquifer with labeled parts and house plumbing. Mobile vertical.'),
   H('Parts at a glance'),
   TB(['Part', 'Job'], [['Well cap', 'Seals the top, keeps insects and runoff out'], ['Casing and grout', 'Line the borehole, block surface water'], ['Pitless adapter', 'Below-frost connection from well to house line'],
                       ['Submersible pump', 'Pushes water up the drop pipe'], ['Pressure tank and switch', 'Store pressure, control pump on and off'], ['Screen (some wells)', 'Lets water in, keeps sand out']]),
   H('Drilled, driven and dug wells'),
   TB(['Type', 'Notes'], [['Drilled', 'Deep, cased; most common today'], ['Driven', 'Shallow, small pipe driven into sand or gravel'], ['Dug', 'Shallow, wide; more vulnerable to contamination']]),
   SLOT('image', 'submersible-well-pump-and-drop-pipe', 'Submersible well pump attached to drop pipe being lowered into a well casing', 'Real-looking photo: stainless pump on PVC drop pipe at casing top, well rig in background. No logos, no faces.'),
  ],
  guides_add=[L('Well pumps', 'bg-well-pumps.dc.html'), L('Pressure tanks', 'bg-pressure-tanks.dc.html')]),

 'well-tank-replacement.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'well-pressure-tank-tee-assembly', 'Well pressure tank tee assembly: tank, tank tee, pressure switch, gauge, relief valve, drain valve, union and shutoff', 'Exploded diagram of tank tee with labeled fittings in order. Mobile.'),
   H('Tools and parts'),
   UL('New tank sized for your pump and switch setting.', 'Tank tee kit if the old one is corroded.', 'Thread sealant, unions, and a tire gauge and pump.', 'Hand truck — tanks are bulky.'),
   CO('warn', 'Power off at the breaker:', 'the pressure switch is live. If you are not confident isolating power, hire a well contractor.'),
   SLOT('image', 'old-and-new-well-pressure-tanks-side-by-side', 'Old rusty well pressure tank next to a new blue replacement tank in a basement', 'Real-looking photo: corroded tank beside new tank on floor. No brand.'),
  ],
  guides_add=[L('Pressure tank cost', 'cost-pressure-tank.dc.html')]),

 'prob-ro-system-problems.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'ro-system-troubleshooting-points', 'Reverse osmosis troubleshooting points: pre-filters, membrane, flow restrictor, check valve, auto shut-off valve, tank air pressure, faucet', 'Under-sink RO diagram with numbered troubleshooting points matching the symptom table. Mobile.'),
   H('Check the tank air pressure'),
   OL('Turn off the feed valve and open the RO faucet until flow stops.', 'Check the air valve on the tank with a low-pressure gauge.', 'Set air to the maker’s value (often a few psi) with a hand pump.', 'Close the faucet and reopen the feed; let the tank refill.'),
   SLOT('image', 'ro-storage-tank-air-valve-gauge', 'Checking air pressure on a reverse osmosis storage tank valve with a gauge', 'Real-looking photo: small RO tank with gauge on Schrader valve under sink. No brand.'),
  ],
  guides_add=[L('Under-sink RO systems', 'filt-under-sink-ro.dc.html')]),

 'wq-find-lab.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'how-to-get-water-tested-certified-lab', 'How to get water tested: find a state-certified lab, order kit, collect sample correctly, ship or drop off, read results', 'Five-step horizontal (mobile vertical) process with icons. Labels.'),
   H('Sampling tips'),
   UL('Use only the lab’s bottles and follow their instructions exactly.', 'Bacteria samples have short holding times — check drop-off hours.', 'For lead, follow first-draw instructions.', 'Keep samples cold if the lab says so.'),
   SLOT('image', 'water-sample-bottles-lab-kit', 'Water testing lab kit with sample bottles, labels and chain-of-custody form', 'Real-looking photo: sterile bottles, cooler, form on counter. No lab name.'),
  ],
  guides_add=[L('Sample collection', 'wq-sample-collection.dc.html'), L('Reading a lab report', 'wq-read-lab-report.dc.html')]),

 'sep-distribution-box.dc.html': dict(
  title='Septic Distribution Box: Job, Problems and Repair',
  desc='What a septic distribution box (D-box) does, how it splits effluent to drain field lines, signs of a tilted or broken box, flow levelers, inspection and repair.',
  blocks=[ORIG(),
   SLOT('diagram', 'septic-distribution-box-even-vs-uneven-flow', 'Septic distribution box: level box splitting flow evenly to laterals vs tilted box overloading one line', 'Top view of D-box with outlets and flow arrows; level vs tilted comparison; inset flow leveler caps. Mobile stacked.'),
   H('Flow levelers'),
   P('Speed-leveler or flow-equalizer caps fit on the outlet pipes inside the box and can be rotated to balance flow when the box has settled slightly. A badly settled or broken box usually needs resetting or replacing.'),
   Z.SEPTIC_SAFETY,
   SLOT('image', 'concrete-septic-distribution-box-opened', 'Opened concrete septic distribution box showing inlet and outlet pipes', 'Real-looking photo: small concrete box with lid off, pipes in walls, dirt around. No people.'),
  ],
  guides_add=[L('Drain field', 'sep-drain-field-anatomy.dc.html')]),

 'home-main-sewer-clog.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'main-sewer-line-clog-symptoms', 'Main sewer line clog: lowest drains back up first, toilet gurgles when sink drains, water at floor drain', 'House section showing main line blockage and water backing up into basement drain/tub; symptom callouts. Mobile.'),
   H('What the plumber does'),
   UL('Opens the cleanout (water may rush out — stand clear).', 'Clears the line with a cable machine or hydro-jetter.', 'Often runs a camera to find roots, bellies or breaks.', 'Recommends repair if the line is damaged.'),
   SLOT('image', 'plumber-sewer-cable-machine-at-cleanout', 'Sewer cable machine set up at an outdoor cleanout to clear a main line', 'Real-looking photo: drum machine with cable feeding into PVC cleanout. No company logos, face not visible.'),
  ],
  guides_add=[L('Hydro jetting cost', 'cost-hydro-jetting.dc.html'), L('Sewer camera inspection cost', 'cost-sewer-camera.dc.html'), L('Plumbing cleanouts', 'home-cleanouts.dc.html')]),
}
