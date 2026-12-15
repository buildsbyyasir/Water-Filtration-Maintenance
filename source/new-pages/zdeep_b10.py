# Deep-content batch 10, Dec 15, 2026. Original documented content kept (ORIG) plus new sections.
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, OL, TB, CO, CARDS, DIY, CTA, M, SLOT, Q, L, ORIG = Z.H, Z.P, Z.UL, Z.OL, Z.TB, Z.CO, Z.CARDS, Z.DIY, Z.CTA, Z.M, Z.SLOT, Z.Q, Z.L, Z.ORIG

REWRITE = {
 'wq-hardness.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'water-hardness-scale-gpg-mg-l', 'Water hardness scale in grains per gallon and mg/L: soft, moderately hard, hard, very hard', 'Horizontal color bar with USGS class boundaries (0–60, 61–120, 121–180, >180 mg/L) and gpg equivalents. Mobile.'),
   H('Where hardness comes from'),
   P('Rain and groundwater dissolve calcium and magnesium as they pass through limestone, chalk and dolomite. That is why hardness varies so much by region and why wells in limestone areas often test harder than surface-water utilities nearby.'),
   SLOT('image', 'limestone-rock-formation-hard-water-source', 'Limestone rock formation, a common geologic source of calcium hardness in water', 'Real-looking landscape photo: limestone outcrop or quarry face. No people.'),
  ],
  guides_add=[L('Signs of hard water', 'wq-signs-hard-water.dc.html')]),

 'wq-manganese.dc.html': dict(
  title='Manganese in Water: Health Advisory, Stains, Treatment',
  desc='Manganese in drinking water: EPA secondary guideline and health advisory, black stains and taste, who is at higher risk, testing, and treatment options.',
  blocks=[ORIG(),
   H('Signs at the tap'),
   UL('Black or brown staining on fixtures and laundry.', 'Metallic or bitter taste.', 'Dark particles after water sits.', 'Often found with iron in well water.'),
   SLOT('diagram', 'manganese-treatment-options-by-level', 'Manganese treatment options: softener for low levels, oxidation plus filtration, greensand or catalytic media, RO at the tap', 'Flow from test result to treatment choices with notes on pH needs. Mobile vertical.'),
   H('Testing'),
   UL('Test well water for manganese along with iron, hardness and pH.', 'Use a state-certified lab for health decisions, especially for infant formula preparation.', 'Retest after installing treatment.'),
   SLOT('image', 'black-manganese-stains-sink', 'Black manganese stains in a white porcelain sink from well water', 'Real-looking photo: dark brown-black staining around drain. No brand.'),
  ],
  guides_add=[L('Iron and sulfur removal', 'tr-iron-sulfur-removal.dc.html'), L('Find a certified lab', 'wq-find-lab.dc.html')]),

 'well-cap-wellhead.dc.html': dict(
  title='Well Caps and Wellhead Protection: What Homeowners Check',
  desc='Well cap types (sanitary, vented, locking), casing height, grading and setbacks, protecting the wellhead from floods and chemicals, and when to replace a cap.',
  blocks=[ORIG(),
   H('Well cap types'),
   TB(['Type', 'Notes'], [['Sanitary (sealed, vented, screened)', 'Recommended for most drilled wells'], ['Vermin-proof vented cap', 'Screened vent keeps insects out'], ['Locking cap', 'Deters tampering'],
                         ['Old loose or concrete lids', 'Often let in insects and runoff — upgrade']]),
   SLOT('diagram', 'wellhead-protection-zone-and-sanitary-cap', 'Wellhead protection: sanitary cap, casing above grade, ground sloping away, setback distances to septic, livestock and fuel', 'Plan view circle zones around well with icons for hazards at distance (labels “check state setback”, no invented numbers); inset cap cross-section. Mobile.'),
   H('Replacing a cap'),
   UL('Match the cap to your casing diameter.', 'Cut power to the pump first if wiring passes through the cap.', 'Disinfect and test water if the old cap let in insects or runoff.', 'Many owners have a well contractor do it.'),
   SLOT('image', 'sanitary-well-cap-on-steel-casing', 'Sanitary well cap with screened vent on a steel well casing above grade', 'Real-looking close-up: aluminum or plastic cap bolted to steel casing, conduit entering. No brand.'),
  ],
  guides_add=[L('Annual well inspection', 'well-annual-inspection.dc.html'), L('Private well anatomy', 'well-anatomy.dc.html')]),

 'tr-sediment-filtration.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'sediment-filter-staging-coarse-to-fine', 'Sediment filter staging from coarse to fine: spin-down screen, 50 micron, 20 micron, 5 micron cartridges in series', 'Left-to-right (mobile vertical) filter housings with decreasing micron labels and particle size icons. Labels.'),
   H('Cartridge types'),
   TB(['Type', 'Notes'], [['Spun polypropylene', 'Depth filtration; common and inexpensive'], ['Pleated', 'Washable on some models; more surface area'], ['String-wound', 'Depth filter; varied ratings'],
                         ['Spin-down screen', 'Flushable; catches sand before cartridges'], ['Backwashing sediment tank', 'Large flows, heavy sediment']]),
   SLOT('image', 'clear-sediment-filter-housing-dirty-cartridge', 'Clear sediment filter housing with a brown, sediment-loaded cartridge on a well water line', 'Real-looking photo: transparent housing showing dirty cartridge, pressure gauge. No brand.'),
  ],
  guides_add=[L('Replacing filter cartridges', 'filt-cartridge-replacement.dc.html')]),

 'sep-drain-field-failure.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'failing-drain-field-signs-cross-section', 'Failing drain field signs: thick biomat, saturated soil, effluent surfacing, lush grass strips, backups in the house', 'Cross-section of field with ponded effluent rising to surface; surface icons for odor, soggy ground. Mobile.'),
   H('How it is diagnosed'),
   UL('Pump and inspect the tank and baffles first.', 'Check the distribution box for even flow.', 'Probe or dig test holes to look at the trenches.', 'Check for leaks and excess water use in the house.'),
   SLOT('image', 'soggy-lawn-over-failing-septic-field', 'Soggy lawn with standing water and lush grass over a failing septic drain field', 'Real-looking photo: wet patch in backyard lawn, darker green stripes. No people.'),
  ],
  guides_add=[L('Drain field cost', 'cost-drain-field.dc.html'), L('Distribution box', 'sep-distribution-box.dc.html')]),

 'filt-cartridge-replacement.dc.html': dict(
  title='How to Replace Whole House Water Filter Cartridges',
  desc='Replace whole-house filter cartridges step by step: shut off and depressurize, use the housing wrench, clean and lubricate the O-ring, flush, check for leaks.',
  blocks=[ORIG(),
   SLOT('diagram', 'whole-house-filter-cartridge-replacement-steps', 'Whole house filter cartridge replacement: close valves, press pressure release, unscrew housing, swap cartridge, lube O-ring, reassemble, open slowly', 'Six numbered mini-illustrations in a grid (mobile 2-column). Labels.'),
   H('Troubleshooting after a change'),
   TB(['Problem', 'Likely cause'], [['Housing leaks', 'O-ring twisted, dry or missing; housing cross-threaded'], ['Low pressure', 'Wrong micron cartridge or air in line'],
                                   ['Black specks', 'Carbon fines — flush longer'], ['Housing will not come off', 'Pressure not relieved; use the housing wrench']]),
   SLOT('image', 'filter-housing-wrench-whole-house-filter', 'Using a filter housing wrench to loosen a whole-house water filter housing', 'Real-looking photo: plastic wrench on blue housing, bucket below. No brand.'),
  ],
  tools=[L('Filter change interval', 'tool-filter-interval.dc.html')]),

 'filt-countertop-ro.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'countertop-reverse-osmosis-how-it-works', 'Countertop reverse osmosis purifier: tap-water reservoir, pump, pre-filters, membrane, clean tank and waste tank', 'Cutaway of a countertop RO box with two reservoirs and flow arrows. Mobile.'),
   H('Daily use and upkeep'),
   UL('Fill with cold tap water only.', 'Empty the waste reservoir as needed.', 'Clean reservoirs per the manual.', 'Replace filters on the indicator or schedule.'),
   SLOT('image', 'countertop-ro-purifier-kitchen', 'Countertop reverse osmosis water purifier on a kitchen counter dispensing water', 'Real-looking photo: white countertop unit with glass under spout. No brand.'),
  ],
  guides_add=[L('Countertop water filters', 'filt-countertop.dc.html'), L('Tankless RO', 'filt-tankless-ro.dc.html')]),

 'filt-birm.dc.html': dict(
  title='Birm Filter Media: How It Removes Iron and Limits',
  desc='How Birm filter media removes iron and manganese, the water conditions it needs (pH, oxygen, no H2S), backwashing, and alternatives that fit better.',
  blocks=[ORIG(),
   SLOT('diagram', 'birm-iron-filter-oxidation-process', 'Birm filter process: dissolved iron and oxygen react on Birm granules, iron particles trapped in bed, backwash removes them', 'Magnified Birm granule with Fe2+ + O2 → Fe3+ particle; tank cutaway with backwash arrows. Mobile.'),
   H('Backwashing'),
   P('Birm beds need regular backwashing to lift trapped iron out to the drain. The backwash rate and frequency depend on tank size and iron load; follow the valve and media maker’s settings, and make sure your well pump can supply the backwash flow.'),
   SLOT('image', 'birm-iron-filter-tank-well-system', 'Iron filter tank with backwashing control valve on a well water system', 'Real-looking photo: tall mineral tank with control head and drain line. No brand.'),
  ],
  tools=[L('Iron filter sizing', 'tool-iron-filter.dc.html')],
  guides_add=[L('Iron and sulfur removal', 'tr-iron-sulfur-removal.dc.html')]),

 'home-recirculation-pumps.dc.html': dict(
  title='Hot Water Recirculation Pumps: Types, Install, Savings',
  desc='How hot water recirculation pumps work: dedicated return line vs under-sink crossover, demand vs timer controls, energy trade-offs and installation notes.',
  blocks=[ORIG(),
   SLOT('diagram', 'hot-water-recirculation-dedicated-vs-crossover', 'Hot water recirculation: dedicated return line to the water heater vs under-sink crossover valve using the cold line', 'Two house plumbing sketches (mobile stacked) showing pump location, loop, crossover valve. Labels.'),
   H('Controls compared'),
   TB(['Control', 'How it runs', 'Notes'], [['Continuous', 'Always on', 'Highest energy use'], ['Timer', 'Runs at set times', 'Simple; may run when not needed'],
                                           ['Temperature (aquastat)', 'Cycles to keep loop warm', 'Moderate'], ['On-demand (button, sensor)', 'Runs only when called', 'ENERGY STAR favors this approach']]),
   SLOT('image', 'recirculation-pump-on-water-heater', 'Hot water recirculation pump installed on piping above a water heater', 'Real-looking photo: small circulator pump with timer on copper pipe above tank heater. No brand.'),
  ]),

 'sep-rv-septic.dc.html': dict(
  title='RV Septic Systems: Dumping, Tank Care, Hookups',
  desc='RV septic basics: black and gray tanks, dump station steps, hooking up to a home septic or cleanout, safer tank treatments, and long-term RV living rules.',
  blocks=[ORIG(),
   SLOT('diagram', 'rv-black-and-gray-tank-dumping-order', 'RV tank dumping order: black tank first, then gray tank to rinse the hose, with sewer hose to dump station inlet', 'RV underside with black and gray tanks, valves labeled 1 and 2, hose to station. Mobile.'),
   H('Dump station steps'),
   OL('Wear gloves; connect the sewer hose securely to the RV and dump inlet.', 'Open the black tank valve first and let it drain.', 'Close it, then open the gray tank to flush the hose.', 'Rinse with the non-potable hose, close valves, and store the hose.'),
   SLOT('image', 'rv-at-dump-station-sewer-hose', 'RV connected to a dump station with a sewer hose', 'Real-looking photo: RV side, gray sewer hose to ground inlet, rinse hose labeled non-potable. No people faces.'),
  ],
  guides_add=[L('Holding tanks', 'sep-holding-tanks.dc.html'), L('RV water filters', 'filt-rv.dc.html')]),

 'home-water-heater-brands.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'water-heater-comparison-checklist', 'Water heater comparison checklist: type, fuel, capacity, first-hour rating, UEF, warranty, venting, service availability', 'Checklist card with icons for each comparison point. No brands. Mobile.'),
   H('Questions for the installer'),
   UL('Which model numbers are you quoting, and what are their UEF and first-hour ratings?', 'What does the warranty cover — tank, parts, labor?', 'Do you register the warranty?', 'Are permits, expansion tank and code updates included?'),
   SLOT('image', 'new-water-heater-installed-utility-closet', 'New tank water heater installed in a utility closet with new connections', 'Real-looking photo: tank heater with flex connectors, expansion tank, drain pan. No brand.'),
  ],
  guides_add=[L('Water heater replacement cost', 'cost-water-heater-replacement.dc.html'), L('High-efficiency water heaters', 'home-high-efficiency-water-heaters.dc.html')]),

 'well-submersible-vs-jet.dc.html': dict(
  title='Submersible vs Jet Pump for Wells: Differences',
  desc='Submersible vs jet well pumps: depth limits, efficiency, noise, service access, shallow vs deep-well jets, how to tell which you have, and replacement.',
  blocks=[ORIG(),
   TB(['', 'Submersible', 'Jet pump'], [['Location', 'Down in the well', 'Above ground (house or pump house)'], ['Depth', 'Deep wells', 'Shallow (one pipe) or moderate (two pipes)'],
                                       ['Noise', 'Quiet', 'Audible'], ['Priming', 'Not needed', 'Needs priming if it loses water'], ['Service', 'Pulling the pump from the well', 'Easy access']]),
   SLOT('diagram', 'submersible-vs-jet-well-pump-setup', 'Submersible well pump in the well vs above-ground jet pump with suction pipe, showing depth limits', 'Two well cross-sections: submersible with drop pipe; shallow jet with single suction line; deep jet with two pipes and ejector. Mobile stacked.'),
   SLOT('image', 'shallow-well-jet-pump-pump-house', 'Shallow well jet pump with pressure tank in a small pump house', 'Real-looking photo: cast iron jet pump on concrete, pipe, small tank. No brand.'),
  ],
  guides_add=[L('Well pumps', 'bg-well-pumps.dc.html'), L('Well pump cost', 'cost-well-pump.dc.html')]),

 'filt-kdf.dc.html': dict(
  title='KDF Filter Media: KDF-55 vs KDF-85 Explained',
  desc='What KDF filter media is, how copper-zinc redox works, KDF-55 vs KDF-85 uses, KDF in shower filters and whole-house systems, and what it does not remove.',
  blocks=[ORIG(),
   TB(['', 'KDF-55', 'KDF-85'], [['Main use', 'Free chlorine, soluble heavy metals', 'Iron and hydrogen sulfide'], ['Common products', 'Shower filters, carbon pre-stages', 'Well water systems']]),
   SLOT('diagram', 'kdf-copper-zinc-redox-chlorine', 'KDF copper-zinc media: redox reaction converts free chlorine to chloride as water flows through granules', 'Magnified granules with electron-transfer arrows Cl2 → Cl−; context of shower filter. Mobile.'),
   H('What KDF does not do'),
   UL('It does not soften water.', 'It is not a replacement for carbon on many organic chemicals.', 'Its claims for chloramine are limited — check certified data.'),
   SLOT('image', 'kdf-copper-zinc-granules-closeup', 'Close-up of copper-zinc KDF filter media granules', 'Real-looking macro: brassy gold granules in a dish. No text.'),
  ],
  guides_add=[L('Shower water filters', 'filt-shower-filters.dc.html')]),

 'well-pump-restart.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'pressure-switch-low-pressure-cutoff-lever', 'Well pressure switch with low-pressure cutoff lever: lever position, contacts, gauge reading and restart sequence', 'Cover-off sketch of a generic switch with lever arrow; safety icons (power live). Mobile.'),
   H('Why a pump loses pressure'),
   UL('Water level dropped below the pump during heavy use.', 'A leak or running toilet kept the pump on.', 'Clogged filter or frozen line.', 'Failing pump, wiring or control box.'),
   CO('warn', 'Do not keep restarting:', 'if the pump will not build pressure after one try, stop — running dry can destroy it. Call a well contractor.'),
   SLOT('image', 'well-pressure-switch-and-gauge-tank-tee', 'Well pressure switch and pressure gauge on a tank tee beside a pressure tank', 'Real-looking photo: gray switch with cover on, gauge reading low. No brand.'),
  ],
  guides_add=[L('Pressure switch', 'well-pressure-switch.dc.html'), L('Well pump repair', 'well-pump-repair.dc.html')]),

 'filt-ro-membranes-tanks.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'ro-membrane-spiral-wound-cross-section', 'Reverse osmosis membrane cross-section: spiral-wound sheets, feed spacer, permeate tube, concentrate out', 'Cutaway of membrane element with flow arrows feed/permeate/reject. Mobile.'),
   H('Signs the membrane is due'),
   UL('TDS of RO water rising compared with when new.', 'Slow production even with fresh pre-filters and correct tank pressure.', 'Taste changes.'),
   SLOT('image', 'replacing-ro-membrane-housing-under-sink', 'Replacing a reverse osmosis membrane in its housing under a sink', 'Real-looking photo: hands sliding membrane element into housing, towel below. No brand.'),
  ],
  tools=[L('Filter change interval', 'tool-filter-interval.dc.html')],
  guides_add=[L('Reverse osmosis problems', 'prob-ro-system-problems.dc.html')]),
}
