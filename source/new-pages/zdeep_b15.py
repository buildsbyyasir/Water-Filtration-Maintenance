# Deep-content batch 15, Dec 15, 2026. Original documented content kept (ORIG) plus new sections.
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, OL, TB, CO, CARDS, DIY, CTA, M, SLOT, Q, L, ORIG = Z.H, Z.P, Z.UL, Z.OL, Z.TB, Z.CO, Z.CARDS, Z.DIY, Z.CTA, Z.M, Z.SLOT, Z.Q, Z.L, Z.ORIG

REWRITE = {
 'prob-rotten-egg-odor.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'rotten-egg-smell-hot-vs-cold-source', 'Rotten egg smell troubleshooting: hot water only points to water heater anode reaction; hot and cold points to hydrogen sulfide in the well or sulfate-reducing bacteria', 'Decision diagram with water heater cutaway (anode) and well cutaway (H2S). Mobile stacked.'),
   H('Water heater smell: common fixes'),
   UL('Flush and disinfect the tank as the maker instructs.', 'Replace a magnesium anode with an aluminum/zinc or powered anode — check your warranty first.', 'Do not remove the anode entirely; that can void the warranty and shorten tank life.'),
   SLOT('image', 'water-heater-anode-rod-removed-corroded', 'Corroded water heater anode rod removed from a tank', 'Real-looking photo: pitted anode rod on rag next to heater. No brand.'),
  ],
  tools=[L('Anode rod check', 'tool-anode-rod.dc.html')],
  guides_add=[L('Iron and sulfur removal', 'tr-iron-sulfur-removal.dc.html')]),

 'well-vfd.dc.html': dict(
  title='Constant Pressure Well Pump Systems (VFD) Explained',
  desc='How constant-pressure well systems work: variable frequency drives, pressure transducers, smaller tanks, benefits and trade-offs, surge protection and service.',
  blocks=[ORIG(),
   H('How it works'),
   P('A variable frequency drive (VFD) changes the pump motor’s speed. A pressure sensor reports system pressure; when you open more taps, the drive speeds the pump up to hold the set pressure, and slows it down as demand falls. A small pressure tank still smooths very low flows.'),
   SLOT('diagram', 'constant-pressure-vfd-well-system', 'Constant pressure well system: submersible pump, VFD controller, pressure transducer, small pressure tank, house supply', 'Schematic with well, cable to VFD box, sensor on tee, small tank; graph inset of pressure flat vs conventional sawtooth. Mobile.'),
   TB(['', 'Conventional switch and tank', 'Constant pressure (VFD)'], [['Pressure at taps', 'Swings between cut-in and cut-out', 'Steady'], ['Tank size', 'Larger', 'Smaller'],
                                                                     ['Electronics', 'Simple switch', 'Drive needs protection from heat, surges'], ['Repairs', 'Most contractors', 'May need trained service']]),
   H('Protecting the drive'),
   UL('Install where the maker allows — temperature and ventilation matter.', 'Use surge protection as recommended.', 'Keep the manual; fault codes speed up troubleshooting.'),
   SLOT('image', 'vfd-controller-well-pump-wall', 'Variable frequency drive controller for a well pump mounted on a basement wall next to a small pressure tank', 'Real-looking photo: gray drive box with display, conduit, small tank on tee. No brand.'),
  ],
  guides_add=[L('Well pumps', 'bg-well-pumps.dc.html'), L('Pressure tanks', 'bg-pressure-tanks.dc.html')]),

 'filt-apartment.dc.html': dict(
  title='Water Filters for Apartments and Renters',
  desc='Renter-friendly water filters: pitchers, faucet mounts, countertop and countertop RO, shower filters, lease checks and certification.',
  blocks=[ORIG(),
   TB(['Option', 'Install', 'Notes'], [['Pitcher or dispenser', 'None', 'Cheapest; slow'], ['Faucet-mount', 'Screws on aerator threads', 'Not for pull-down faucets'], ['Countertop diverter', 'Hose to faucet', 'Takes counter space'],
                                      ['Countertop RO', 'None; refill by hand', 'Needs outlet'], ['Shower filter', 'Screws onto shower arm', 'Keep original head to restore']]),
   SLOT('diagram', 'renter-friendly-water-filter-options', 'Renter-friendly water filter options in an apartment kitchen and bathroom: pitcher, faucet mount, countertop, countertop RO, shower filter', 'Apartment floor sketch with five option icons placed. Mobile stacked.'),
   H('Before you install anything'),
   UL('Check your lease about plumbing changes.', 'Keep original parts (aerators, showerheads) to put back when you move.', 'Ask the landlord about lead service lines or old plumbing in older buildings.'),
   SLOT('image', 'apartment-kitchen-faucet-mount-filter', 'Small apartment kitchen with a faucet-mount water filter and pitcher', 'Real-looking photo: compact kitchen sink, faucet filter, pitcher on counter. No brand.'),
  ],
  guides_add=[L('Countertop reverse osmosis', 'filt-countertop-ro.dc.html'), L('Is tap water safe?', 'wq-tap-water-safety.dc.html')]),

 'wq-radon-voc.dc.html': dict(
  title='Radon and VOCs in Well Water: Testing and Treatment',
  desc='Radon and volatile organic compounds in private wells: sources, how they reach indoor air, testing, aeration vs carbon treatment, retesting.',
  blocks=[ORIG(),
   H('Radon vs VOCs'),
   TB(['', 'Radon', 'VOCs'], [['Source', 'Natural uranium decay in rock', 'Fuels, solvents, industrial spills'], ['Main exposure', 'Breathing air released from water', 'Drinking and breathing'],
                             ['Typical treatment', 'Aeration (whole house), carbon for lower levels', 'Activated carbon, aeration'], ['Test', 'Special radon-in-water sample', 'Lab VOC panel']]),
   SLOT('diagram', 'radon-from-well-water-to-indoor-air', 'Radon from well water to indoor air: radon in groundwater released during showers and laundry, aeration system venting outside', 'House section with well, shower steam arrows, aeration tank venting through roof. Mobile.'),
   H('Testing tips'),
   UL('Radon-in-water samples need special collection to avoid losing gas.', 'Test indoor air for radon too — usually the larger source.', 'For VOCs, test if near gas stations, landfills or industrial sites.'),
   SLOT('image', 'radon-aeration-system-well-water', 'Radon aeration system for well water with vent fan in a basement', 'Real-looking photo: plastic aeration tank with fan and vent pipe. No brand.'),
  ],
  guides_add=[L('Uranium', 'wq-uranium.dc.html'), L('Fuels and solvents', 'wq-fuel-solvents.dc.html')]),

 'soft-iron-manganese.dc.html': dict(
  title='Water Softeners for Iron and Manganese: Limits',
  desc='Can a water softener remove iron? Limits for clear-water iron and manganese, iron settings, resin cleaners, when to add an iron filter, and order of equipment.',
  blocks=[ORIG(),
   SLOT('diagram', 'softener-vs-iron-filter-by-iron-type', 'Softener vs iron filter: softener handles low clear-water iron; oxidized iron, iron bacteria or higher levels need an iron filter first', 'Decision diagram with iron type and level → equipment order. Mobile vertical.'),
   H('Equipment order'),
   OL('Sediment filter.', 'Iron or manganese filter (if needed).', 'Water softener.', 'Carbon or UV as required.'),
   SLOT('image', 'iron-fouled-softener-resin-sample', 'Sample of iron-fouled water softener resin with orange-brown coating', 'Real-looking macro: resin beads with rusty coating in a cup. No brand.'),
  ],
  guides_add=[L('Iron and sulfur removal', 'tr-iron-sulfur-removal.dc.html'), L('Water softener resin', 'filt-resin.dc.html')]),

 'wq-alkalinity-lsi.dc.html': dict(
  title='pH, Alkalinity and the Langelier Saturation Index',
  desc='Water pH vs alkalinity explained, the Langelier Saturation Index for corrosive or scaling water, its inputs, and how to read the result.',
  blocks=[ORIG(),
   SLOT('diagram', 'langelier-saturation-index-scale', 'Langelier Saturation Index scale: negative is corrosive, near zero is balanced, positive is scale-forming', 'Horizontal scale with pipe icons (pitted vs scaled) at each end. Mobile.'),
   H('pH vs alkalinity'),
   TB(['', 'pH', 'Alkalinity'], [['What it measures', 'How acidic or basic water is', 'Buffering capacity — resistance to pH change'], ['Units', '0–14 scale', 'mg/L as CaCO₃'],
                                ['Why it matters', 'Corrosion, taste', 'Stability of pH and scaling tendency']]),
   H('Reading your LSI'),
   UL('Clearly negative: water tends to dissolve calcium and corrode metals.', 'Near zero: balanced.', 'Clearly positive: water tends to deposit scale, especially when heated.'),
   SLOT('image', 'water-test-kit-ph-alkalinity-hardness', 'Water test kit vials for pH, alkalinity and hardness on a counter', 'Real-looking photo: test vials with colored samples and reagent bottles. No brand.'),
  ],
  guides_add=[L('Water pH', 'wq-ph.dc.html'), L('Acid neutralizer', 'filt-acid-neutralizer.dc.html')]),

 'prob-septic-backup.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'septic-backup-where-blockage-is', 'Septic backup: blockage in building drain vs full tank vs failed drain field, and which fixtures back up first', 'System cutaway with three blockage points and symptoms list. Mobile vertical.'),
   H('What the septic pro checks'),
   UL('Liquid level in the tank — high means the outlet or field is blocked.', 'Inlet baffle and line from the house.', 'Effluent filter.', 'Pump and alarm (if present).', 'Drain field condition.'),
   Z.SEPTIC_SAFETY,
   SLOT('image', 'septic-backup-basement-floor-drain', 'Basement floor drain with wastewater backing up from a septic system', 'Real-looking photo: dark water pooling around floor drain, boots nearby. No faces.'),
  ],
  guides_add=[L('Is my septic tank full?', 'sep-is-tank-full.dc.html'), L('Emergency septic pumping', 'sep-emergency-pumping.dc.html')]),

 'wq-nitrate.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'nitrate-sources-to-private-well', 'Nitrate sources reaching a private well: fertilizer, manure, septic systems, moving through soil to groundwater', 'Landscape section with farm field, septic, livestock and arrows to aquifer and well. Mobile.'),
   SLOT('image', 'farm-field-near-rural-home-well', 'Rural home with a private well near a fertilized farm field', 'Real-looking photo: farmhouse, wellhead in yard, crop field beyond. No people.'),
  ]),

 'wq-turbidity.dc.html': dict(
  title='Turbidity in Water: Causes, Risks and Fixes',
  desc='What water turbidity is, how it is measured in NTU, why it matters for disinfection, causes in wells and utilities, and treatment options.',
  blocks=[ORIG(),
   SLOT('diagram', 'turbidity-shields-microbes-from-disinfection', 'Turbidity shields microbes: particles block UV light and chlorine from reaching bacteria, so filtration comes first', 'Magnified view of particles with microbes hidden behind them, UV rays blocked; then filtered clear water with UV reaching microbes. Mobile stacked.'),
   H('Treatment options'),
   TB(['Cause', 'Fix'], [['Sand or silt from the well', 'Spin-down and sediment filters; well service'], ['Fine clay', 'Settling, coagulation and filtration'], ['After storms (well)', 'Test for bacteria; inspect wellhead'], ['Air bubbles', 'Not turbidity — clears from bottom up']]),
   SLOT('image', 'turbid-vs-clear-water-samples', 'Two water samples side by side: cloudy turbid water and clear water', 'Real-looking photo: two lab bottles, one hazy tan, one clear. No labels.'),
  ],
  guides_add=[L('Sediment filtration', 'tr-sediment-filtration.dc.html'), L('Cloudy water', 'prob-cloudy-water.dc.html')]),

 'bg-uv-systems.dc.html': dict(
  title='UV Water Purification Systems: How to Choose',
  desc='Choose a UV water system: NSF/ANSI 55 Class A vs B, sizing by flow rate, UV transmittance and pretreatment, lamp and sleeve maintenance, and power-loss alarms.',
  blocks=[ORIG(),
   H('Class A vs Class B'),
   TB(['', 'Class A', 'Class B'], [['Intended use', 'Disinfect microbiologically unsafe water', 'Supplemental treatment of already-safe water'], ['UV sensor and alarm', 'Required', 'Not required'], ['Best for', 'Wells with bacteria risk', 'Extra protection on treated water']]),
   SLOT('diagram', 'uv-system-sizing-and-pretreatment', 'UV system sizing and pretreatment: sediment, iron and hardness removal before UV, flow rate rating and UV transmittance', 'Pipeline with pretreatment icons → UV chamber; inset gauge for flow rating ≥ peak flow. Mobile.'),
   H('Sizing'),
   UL('Rate the unit at or above your peak flow — our peak flow calculator helps.', 'Check UV transmittance (UVT) and pretreat iron, manganese, hardness and turbidity.', 'Plan for a bypass and power supply.'),
   SLOT('image', 'uv-system-with-sediment-filter-on-well', 'UV water purification system with sediment filter on a well water line', 'Real-looking photo: steel UV chamber, filter housing, controller on wall. No brand.'),
  ],
  tools=[L('UV sizing calculator', 'tool-uv-sizing.dc.html'), L('Peak flow calculator', 'tool-peak-flow.dc.html')],
  guides_add=[L('UV disinfection', 'tr-uv-disinfection.dc.html')]),

 'filt-housing-sizes.dc.html': dict(
  title='Water Filter Housing Sizes: Standard vs Big Blue',
  desc='Water filter housing sizes explained: standard 2.5 inch vs big 4.5 inch diameter, 10 and 20 inch lengths, port sizes, flow and pressure drop, and choosing one.',
  blocks=[ORIG(),
   TB(['Housing', 'Typical cartridge size', 'Use'], [['Standard (slim)', 'About 2.5" × 10"', 'Under-sink, RO pre-filters'], ['Standard 20"', 'About 2.5" × 20"', 'Light whole-house'],
                                                   ['Big (4.5") 10"', 'About 4.5" × 10"', 'Whole-house, moderate flow'], ['Big (4.5") 20"', 'About 4.5" × 20"', 'Whole-house, higher flow, longer life']]),
   SLOT('diagram', 'filter-housing-size-comparison', 'Water filter housing sizes compared: standard 2.5 inch and big 4.5 inch diameters in 10 and 20 inch lengths', 'Four housing silhouettes to scale with labels and port size notes. Mobile 2×2.'),
   H('Measuring an old cartridge'),
   UL('Measure length and outside diameter.', 'Note the inner core size.', 'Check end caps — open, flat, or with gaskets.', 'Match micron rating and media to your needs.'),
   SLOT('image', 'measuring-filter-cartridge-with-tape', 'Measuring a water filter cartridge with a tape measure to find the right size', 'Real-looking photo: cartridge on bench with tape measure along length. No brand.'),
  ],
  guides_add=[L('Pentair Big Blue', 'brand-pentair-big-blue.dc.html'), L('Replacing filter cartridges', 'filt-cartridge-replacement.dc.html')]),

 'prob-well-pump-problems.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'well-pump-symptom-to-component-map', 'Well pump problems: symptom map to components — pressure switch, pressure tank, control box, pump, drop pipe, wiring', 'Well system diagram with symptom callouts linked to components. Mobile vertical.'),
   H('Information to give the contractor'),
   UL('What the pressure gauge does when you open a tap.', 'How long the pump runs and rests.', 'Breaker status and any tripping.', 'Recent storms, power surges or heavy water use.', 'Pump age and well depth if known.'),
   SLOT('image', 'well-pump-control-box-basement-wall', 'Well pump control box mounted on a basement wall near the pressure tank', 'Real-looking photo: gray control box with conduit, pressure tank in background. No brand.'),
  ],
  guides_add=[L('Well pump cost', 'cost-well-pump.dc.html')]),

 'filt-greensand.dc.html': dict(
  title='Greensand Iron Filters: How They Work and Upkeep',
  desc='How greensand filters remove iron, manganese and hydrogen sulfide, permanganate vs chlorine regeneration, safety and maintenance.',
  blocks=[ORIG(),
   SLOT('diagram', 'greensand-filter-oxidation-and-regeneration', 'Greensand filter: manganese dioxide coating oxidizes iron and manganese, particles trapped, regenerant restores coating', 'Tank cutaway with media coating inset, service and regeneration arrows, regenerant tank. Mobile.'),
   H('Handling regenerant safely'),
   UL('Potassium permanganate stains and is an oxidizer — wear gloves and eye protection.', 'Store away from children and other chemicals.', 'Follow the maker’s dose and tank instructions.', 'Some newer systems use chlorine instead; ask your installer.'),
   SLOT('image', 'greensand-iron-filter-tank-regenerant-tank', 'Greensand iron filter with regenerant solution tank in a basement', 'Real-looking photo: mineral tank with control head and small solution tank. No brand.'),
  ],
  tools=[L('Iron filter sizing', 'tool-iron-filter.dc.html')],
  guides_add=[L('Birm filter media', 'filt-birm.dc.html')]),

 'prob-water-odor.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'water-odor-glass-test-sink-vs-water', 'Water odor glass test: smell the glass away from the sink to tell if the water or the drain is the source', 'Two-step illustration: fill glass, walk away, smell; branch outcomes. Mobile.'),
   H('Odor and likely cause'),
   TB(['Odor', 'Likely cause'], [['Rotten egg', 'Hydrogen sulfide or water heater anode'], ['Chlorine or bleach', 'Disinfectant residual'], ['Musty or earthy', 'Organic matter, algae byproducts'],
                                ['Fuel or solvent', 'Contamination — stop drinking and test'], ['Sewage', 'Drain trap dry or venting issue; or contamination']]),
   SLOT('image', 'person-smelling-glass-of-water-away-from-sink', 'Person smelling a glass of water away from the kitchen sink', 'Real-looking photo: hand holding glass near nose, sink in background; face not identifiable. No brand.'),
  ],
  guides_add=[L('Rotten egg smell', 'prob-rotten-egg-odor.dc.html')]),

 'sep-safe-products.dc.html': dict(
  title='Septic-Safe Products: What to Flush and What to Avoid',
  desc='What is safe for septic systems: toilet paper, cleaners and detergents in normal amounts, what never goes down drains, wipes labeled flushable, and medicines.',
  blocks=[ORIG(),
   TB(['Product', 'Septic guidance'], [['Toilet paper', 'Yes'], ['“Flushable” wipes', 'Avoid — they often do not break down'], ['Normal cleaners and detergents', 'Normal amounts are generally fine'],
                                      ['Bleach in large amounts', 'Avoid — can disrupt bacteria'], ['Grease, oils', 'Never'], ['Paint, solvents, chemicals', 'Never'], ['Medicines', 'Use take-back programs, not drains']]),
   SLOT('diagram', 'septic-safe-vs-avoid-chart', 'Septic safe vs avoid chart: toilet paper and normal cleaning yes; wipes, grease, chemicals, medicines no', 'Two-column check/cross chart with icons. Mobile stacked.'),
   H('Garbage disposals and septic'),
   P('Disposals add solids that fill the tank faster. If you have one, expect to pump more often and keep fats and fibrous scraps out.'),
   SLOT('image', 'septic-safe-toilet-paper-bathroom', 'Roll of toilet paper and trash can for wipes in a bathroom on a septic system', 'Real-looking photo: toilet paper holder, small lidded bin labeled for wipes. No brand.'),
  ],
  guides_add=[L('Septic additives', 'sep-additives.dc.html')]),
}
