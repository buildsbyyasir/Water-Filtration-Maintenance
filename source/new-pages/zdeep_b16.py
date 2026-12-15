# Deep-content batch 16, Dec 15, 2026. Original documented content kept (ORIG) plus new sections.
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, OL, TB, CO, CARDS, DIY, CTA, M, SLOT, Q, L, ORIG = Z.H, Z.P, Z.UL, Z.OL, Z.TB, Z.CO, Z.CARDS, Z.DIY, Z.CTA, Z.M, Z.SLOT, Z.Q, Z.L, Z.ORIG

REWRITE = {
 'prob-bacteria-positive.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'positive-bacteria-test-action-plan', 'Positive well bacteria test action plan: switch to safe water, inspect wellhead, find source, shock chlorinate, flush, retest, consider UV', 'Seven-step flow with icons and loop back to retest. Mobile vertical.'),
   H('Common entry points'),
   TB(['Entry point', 'What to look for'], [['Well cap', 'Loose, cracked, unscreened vent'], ['Casing', 'Below grade, cracked, surface water pooling'], ['Nearby sources', 'Septic, livestock, flooding'],
                                           ['Plumbing work', 'Recent pump or pipe repairs without disinfection'], ['Treatment equipment', 'Unused filters, softeners needing sanitizing']]),
   SLOT('image', 'well-cap-inspection-cracked-vent', 'Inspecting a well cap for cracks and missing vent screen', 'Real-looking close-up: old well cap with gap and damaged screen. No brand.'),
  ],
  guides_add=[L('Water microbiology basics', 'wq-microbiology.dc.html'), L('UV water systems', 'bg-uv-systems.dc.html')]),

 'wq-mcl-vs-smcl.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'mcl-mclg-smcl-health-advisory-compared', 'Drinking water standards compared: MCLG goal, MCL enforceable limit, SMCL aesthetic guideline, health advisory', 'Four-level ladder graphic with definitions and enforceability tags. Mobile.'),
   H('Examples of secondary standards'),
   TB(['Contaminant', 'SMCL', 'Effect'], [['Iron', '0.3 mg/L', 'Rusty color, staining, metallic taste'], ['Manganese', '0.05 mg/L', 'Black staining, bitter taste'], ['pH', '6.5–8.5', 'Corrosion or scale'],
                                         ['Total dissolved solids', '500 mg/L', 'Taste, scale'], ['Sulfate', '250 mg/L', 'Salty taste, laxative effect']]),
   SLOT('image', 'stained-fixtures-secondary-contaminants', 'Bathroom sink with rust and dark mineral staining from secondary contaminants', 'Real-looking photo: white sink with orange and black staining. No brand.'),
  ],
  guides_add=[L('EPA standards', 'wq-epa-standards.dc.html')]),

 'well-2wire-3wire.dc.html': dict(
  title='2-Wire vs 3-Wire Well Pumps: Differences and Service',
  desc='2-wire vs 3-wire submersible well pumps: where the start components live, how to tell which you have, pros and cons, service access and replacement tips.',
  blocks=[ORIG(),
   TB(['', '2-wire pump', '3-wire pump'], [['Start components', 'Built into the pump motor', 'In a control box above ground'], ['Wires down the well', 'Two plus ground', 'Three plus ground'],
                                          ['Service if start parts fail', 'Pull the pump', 'Replace control box parts above ground'], ['Installation', 'Simpler', 'Extra box to mount and wire']]),
   SLOT('diagram', 'two-wire-vs-three-wire-well-pump-wiring', '2-wire vs 3-wire well pump wiring: pressure switch directly to pump vs pressure switch to control box to pump', 'Two simple wiring schematics with color-coded conductors. Mobile stacked.'),
   CO('danger', 'Live electrical parts:', 'control boxes and pressure switches carry line voltage. Leave electrical testing to a licensed well contractor or electrician.'),
   SLOT('image', 'well-pump-control-box-cover-closed', 'Well pump control box for a 3-wire pump mounted near a pressure tank', 'Real-looking photo: gray metal box on wall with conduit to switch. No brand.'),
  ],
  guides_add=[L('Well drop pipe and wiring', 'well-drop-pipe.dc.html'), L('Well pump problems', 'prob-well-pump-problems.dc.html')]),

 'sep-disposal-softener.dc.html': dict(
  title='Garbage Disposals and Water Softeners on Septic',
  desc='Using a garbage disposal or water softener with a septic system: extra solids and pumping, softener brine research, local rules, and options.',
  blocks=[ORIG(),
   SLOT('diagram', 'disposal-and-softener-discharge-to-septic', 'Garbage disposal solids and water softener brine entering a septic tank, with alternative softener discharge route', 'House cutaway with disposal and softener lines to tank; dashed alternative drain route for brine where allowed. Mobile.'),
   H('Practical options'),
   UL('Use a high-efficiency, demand-initiated softener to reduce brine volume.', 'Keep disposal use light; compost scraps instead.', 'Ask your septic pro to adjust the pumping interval.', 'Check local code for softener discharge rules.'),
   SLOT('image', 'kitchen-sink-garbage-disposal-unit', 'Garbage disposal unit under a kitchen sink', 'Real-looking photo: disposal unit with drain connections in cabinet. No brand.'),
  ],
  guides_add=[L('High-efficiency softeners', 'soft-high-efficiency.dc.html'), L('Septic pumping interval', 'tool-septic-pumping.dc.html')]),

 'brand-viqua.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'uv-lamp-and-quartz-sleeve-replacement', 'UV lamp and quartz sleeve replacement: power off, remove lamp, clean or replace sleeve, reinstall with new O-rings', 'Step graphic with UV chamber, lamp, sleeve and O-rings. No brand. Mobile.'),
   SLOT('image', 'uv-lamp-quartz-sleeve-on-workbench', 'UV lamp and quartz sleeve removed from a water disinfection system', 'Real-looking photo: long UV lamp and glass sleeve on towel, gloves. No brand.'),
  ],
  guides_add=[L('UV water systems', 'bg-uv-systems.dc.html')]),

 'well-decommissioning.dc.html': dict(
  title='Decommissioning Abandoned Wells: Why and How',
  desc='Why unused wells must be decommissioned (plugged), risks of open wells, what a licensed contractor does, records to file, and finding old wells.',
  blocks=[ORIG(),
   SLOT('diagram', 'abandoned-well-contamination-pathway-and-plug', 'Abandoned well risk and fix: open casing lets surface contaminants reach the aquifer; plugging with grout seals the pathway', 'Two cross-sections: open old well with arrows of runoff down; plugged well filled with grout/bentonite. Mobile stacked.'),
   H('Finding old wells on your property'),
   UL('Check state well records for your address.', 'Look for pipes, casings or concrete pads in the yard and basement.', 'Ask previous owners or neighbors.', 'Old hand-dug wells may be hidden under boards or slabs.'),
   CO('danger', 'Fall hazard:', 'open or poorly covered wells are dangerous for children and animals. Cover securely and call a licensed contractor.'),
   SLOT('image', 'old-abandoned-well-casing-in-field', 'Old abandoned steel well casing sticking out of the ground in a field', 'Real-looking photo: rusty pipe in grass. No people.'),
  ],
  guides_add=[L('Find well records', 'well-records-lookup.dc.html')]),

 'well-sand-silt.dc.html': dict(
  title='Sand in Well Water: Causes, Fixes and Filters',
  desc='Why there is sand or silt in your well water: pump overdrawing, failed screen or casing, new wells, and fixes from spin-down filters to well rehabilitation.',
  blocks=[ORIG(),
   SLOT('diagram', 'sand-entering-well-causes', 'How sand enters a well: pump set too low or oversized, damaged screen, corroded casing, unstable formation', 'Well cross-section with numbered sand entry points. Mobile.'),
   H('Filters that help'),
   TB(['Filter', 'Notes'], [['Spin-down sediment screen', 'Flushable; catches sand before other equipment'], ['Centrifugal sand separator', 'Spins out heavy sand; good for larger amounts'], ['Cartridge sediment filter', 'Finer particles after a screen']]),
   SLOT('image', 'spin-down-sediment-filter-with-sand', 'Clear spin-down sediment filter with sand collected at the bottom', 'Real-looking photo: transparent housing with sand layer, flush valve. No brand.'),
  ],
  guides_add=[L('Sediment filtration', 'tr-sediment-filtration.dc.html')]),

 'well-shock-chlorination.dc.html': dict(
  title='Shock Chlorination of a Well: When and How',
  desc='Shock chlorination of a private well: when to do it, why it is temporary, process overview, bypassing equipment, flushing, safety, retesting.',
  blocks=[ORIG(),
   SLOT('diagram', 'well-shock-chlorination-process', 'Well shock chlorination process: bypass treatment, add chlorine to well, recirculate, run each tap until chlorine smell, wait, flush, retest', 'Numbered process around a well and house sketch. Mobile vertical.'),
   H('Safety'),
   UL('Use unscented household bleach or products made for wells, per your health department.', 'Never mix chlorine with acids or ammonia.', 'Wear eye protection and gloves; ventilate.', 'Do not drink the water until it has been flushed and retested.', 'Avoid sending heavily chlorinated water to a septic system all at once — follow local guidance.'),
   SLOT('image', 'well-cap-removed-for-disinfection', 'Well cap removed to add chlorine solution during well disinfection', 'Real-looking photo: open casing top, cap set aside, gloved hand with funnel. No brand.'),
  ],
  guides_add=[L('Positive bacteria test', 'prob-bacteria-positive.dc.html'), L('How to test chlorine', 'wq-test-chlorine.dc.html')]),

 'prob-water-filter-leak.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'filter-housing-leak-points', 'Filter housing leak points: housing O-ring, cracked sump, threaded inlet and outlet ports, pressure release button', 'Exploded filter housing with numbered leak points. Mobile.'),
   SLOT('image', 'filter-housing-o-ring-lubrication', 'Lubricating a filter housing O-ring with food-grade silicone grease', 'Real-looking close-up: fingers applying grease to black O-ring in groove. No brand.'),
  ],
  guides_add=[L('Replacing filter cartridges', 'filt-cartridge-replacement.dc.html')]),

 'sep-winterizing.dc.html': dict(
  title='Winterizing a Septic System and Preventing Freezing',
  desc='Prevent a frozen septic system: insulation, snow cover, steady water use, fixing leaks, protecting pumps and lines, and what to do if it freezes.',
  blocks=[ORIG(),
   SLOT('diagram', 'septic-system-freeze-points', 'Septic system freeze points: building sewer, tank inlet, pump chamber and force main, drain field laterals with thin snow cover', 'System cutaway with frost line and snowflake icons at vulnerable points; insulation mulch layer. Mobile.'),
   H('Seasonal or vacant homes'),
   UL('Ask your septic pro before leaving a system unused for long periods.', 'Keep heat on if plumbing stays in service.', 'Protect pump and alarm panels from power loss.', 'Never add antifreeze to a septic system unless the product says it is septic-safe and your pro agrees.'),
   SLOT('image', 'snow-covered-yard-over-septic-field', 'Snow-covered back yard over a septic drain field with an undisturbed snow layer', 'Real-looking winter photo: smooth snow over lawn, riser lids visible. No people.'),
  ]),

 'prob-bad-water-taste.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'bad-water-taste-causes-map', 'Bad water taste causes: chlorine, metallic, salty, earthy or musty, bitter — with likely sources and tests', 'Taste wheel with five segments and source icons. Mobile.'),
   SLOT('image', 'person-tasting-tap-water-kitchen', 'Glass of tap water held at a kitchen sink for a taste check', 'Real-looking photo: hand holding glass near faucet; no face. No brand.'),
  ],
  guides_add=[L('Water odor', 'prob-water-odor.dc.html')]),

 'sep-landscaping.dc.html': dict(
  title='Landscaping Over a Septic Drain Field: Do and Don’t',
  desc='Landscaping over a septic drain field: grasses and shallow-rooted plants, trees to avoid, no gardens or hardscape, and protecting access lids.',
  blocks=[ORIG(),
   SLOT('diagram', 'drain-field-landscaping-zones', 'Drain field landscaping zones: grass over field, shallow-rooted plants at edges, trees kept well away, no structures or driveways', 'Plan view of yard with field outline and planting zones; tree icons outside a buffer labeled “check local guidance”. Mobile.'),
   H('Plant choices'),
   TB(['Good choices', 'Avoid'], [['Lawn grasses', 'Trees and large shrubs with aggressive roots'], ['Shallow-rooted perennials and groundcovers', 'Vegetable gardens'], ['Native grasses', 'Plants needing heavy watering'], ['', 'Raised beds, patios, sheds']]),
   SLOT('image', 'drain-field-lawn-with-perennial-border', 'Septic drain field lawn with a shallow-rooted perennial border at the edge', 'Real-looking photo: open lawn with low flowers along edge, no trees nearby. No people.'),
  ],
  guides_add=[L('Drain field', 'sep-drain-field-anatomy.dc.html')]),

 'sep-tank-materials.dc.html': dict(
  title='Concrete vs Plastic vs Fiberglass Septic Tanks',
  desc='Septic tank materials compared: concrete, polyethylene and fiberglass — strength, weight, cracking and corrosion, flotation risk, and lifespan.',
  blocks=[ORIG(),
   TB(['', 'Concrete', 'Polyethylene', 'Fiberglass'], [['Weight', 'Very heavy', 'Light', 'Light'], ['Common issues', 'Top corrosion from gases, cracks', 'Deforming if installed wrong', 'Cracking if mishandled'],
                                                      ['Flotation risk when empty', 'Low', 'Higher in high groundwater', 'Higher in high groundwater'], ['Delivery', 'Crane truck', 'Pickup/trailer', 'Trailer']]),
   SLOT('diagram', 'septic-tank-material-failure-modes', 'Septic tank material failure modes: concrete top corrosion and cracks, plastic deformation, fiberglass cracking, flotation in high groundwater', 'Three tank cutaways with failure illustrations. Mobile stacked.'),
   SLOT('image', 'fiberglass-septic-tank-before-install', 'Fiberglass septic tank on a job site before installation', 'Real-looking photo: ribbed fiberglass tank on ground beside excavation. No logos.'),
  ],
  guides_add=[L('Buying a septic tank', 'sep-buying-a-tank.dc.html')]),

 'prob-pressure-tank-problems.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'pressure-tank-waterlogged-short-cycling', 'Waterlogged pressure tank: no air cushion causes pump short cycling and rapid pressure swings', 'Two tank cutaways (healthy air/water vs waterlogged) with gauge sawtooth graph. Mobile stacked.'),
   SLOT('image', 'tapping-pressure-tank-to-find-water-line', 'Tapping the side of a well pressure tank to find where water and air meet', 'Real-looking photo: knuckles knocking on blue tank side. No brand.'),
  ],
  guides_add=[L('Replacing a pressure tank', 'well-tank-replacement.dc.html'), L('Pressure tank cost', 'cost-pressure-tank.dc.html')]),

 'brand-ao-smith.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'ro-certification-lookup-steps', 'How to verify an RO certification: find model number, search NSF or WQA listing, confirm standard and contaminant claims', 'Four-step graphic with magnifier icon. No brand. Mobile.'),
   H('Questions before buying any RO system'),
   UL('Which contaminants does the listing name, and at what reduction?', 'What is the rated production and drain ratio?', 'What are filter and membrane costs per year?'),
   SLOT('image', 'under-sink-ro-with-tank-and-faucet', 'Under-sink RO system with storage tank and dedicated faucet above', 'Real-looking photo: cabinet open showing RO, faucet on sink. No brand.'),
  ],
  guides_add=[L('Under-sink RO systems', 'filt-under-sink-ro.dc.html'), L('Water heater brands', 'home-water-heater-brands.dc.html')]),
}
