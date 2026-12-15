# Deep-content batch 17, Dec 15, 2026. Original documented content kept (ORIG) plus new sections.
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, OL, TB, CO, CARDS, DIY, CTA, M, SLOT, Q, L, ORIG = Z.H, Z.P, Z.UL, Z.OL, Z.TB, Z.CO, Z.CARDS, Z.DIY, Z.CTA, Z.M, Z.SLOT, Z.Q, Z.L, Z.ORIG

REWRITE = {
 'tr-specialty-media.dc.html': dict(
  title='Specialty Water Treatment Media: Arsenic, Fluoride, More',
  desc='Specialty treatment media: iron-based arsenic adsorbents, activated alumina for fluoride, selective resins for nitrate, uranium and PFAS, and limits.',
  blocks=[ORIG(),
   TB(['Contaminant', 'Media often used', 'Watch for'], [['Arsenic', 'Iron-based adsorbents, activated alumina', 'Arsenic III needs oxidizing first; pH'], ['Fluoride', 'Activated alumina, bone char', 'pH; capacity drops fast'],
                                                       ['Nitrate', 'Nitrate-selective anion resin', 'Sulfate competes; brine regeneration'], ['Uranium', 'Strong-base anion resin', 'Spent media disposal rules'], ['PFAS', 'Activated carbon, PFAS-selective resin', 'Breakthrough; certified capacity']]),
   SLOT('diagram', 'specialty-media-contaminant-matching', 'Specialty media matched to contaminants: arsenic adsorbent, activated alumina for fluoride, nitrate-selective resin, uranium resin, PFAS media', 'Matrix of contaminant icons to media tanks with key condition notes (pH, competing ions). Mobile stacked.'),
   H('Before choosing a specialty system'),
   UL('Get a full lab panel — competing ions change which media works.', 'Ask for performance data under your water conditions.', 'Plan for testing treated water on a schedule.', 'Ask how spent media is handled.'),
   SLOT('image', 'specialty-media-tanks-well-treatment-room', 'Row of specialty media tanks in a well water treatment room', 'Real-looking photo: several mineral tanks with valves and labels. No brand.'),
  ],
  guides_add=[L('Arsenic', 'wq-arsenic.dc.html'), L('Uranium', 'wq-uranium.dc.html'), L('Nitrate', 'wq-nitrate.dc.html')]),

 'prob-septic-drainage-problems.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'septic-slow-drains-one-vs-all', 'Septic drainage problems: one slow drain means a local clog; all drains slow means tank, line or drain field issue', 'House cutaway with one-fixture vs whole-house scenario and septic system. Mobile stacked.'),
   H('Water use tips while you wait'),
   UL('Spread laundry over the week.', 'Take shorter showers.', 'Run the dishwasher only when full.', 'Fix running toilets and dripping faucets.'),
   SLOT('image', 'slow-draining-bathtub-water', 'Bathtub slowly draining with standing water from a septic drainage problem', 'Real-looking photo: tub with few inches of water, drain visible. No brand.'),
  ],
  guides_add=[L('Septic warning signs', 'prob-septic-warning-signs.dc.html')]),

 'prob-septic-warning-signs.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'septic-warning-signs-house-and-yard', 'Septic warning signs: slow drains, gurgling, sewage odors indoors and outdoors, soggy ground, lush grass, backups', 'Split illustration: indoor signs and yard signs with icons. Mobile stacked.'),
   H('Sign and likely cause'),
   TB(['Sign', 'Often points to'], [['Gurgling drains', 'Blockage or venting issue'], ['Odors near tank', 'Lid seal or full tank'], ['Soggy, green strips over field', 'Drain field overload or failure'],
                                   ['Alarm sounding', 'Pump or high water level'], ['Backups in lowest drains', 'Full tank or blocked line']]),
   SLOT('image', 'lush-green-stripes-lawn-septic-field', 'Lawn with unusually lush green stripes over a septic drain field', 'Real-looking photo: parallel greener grass strips in yard. No people.'),
  ],
  guides_add=[L('Septic inspection cost', 'cost-septic-inspection.dc.html')]),

 'wq-sample-collection.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'water-sample-collection-steps', 'Water sample collection steps: choose the right tap, remove aerator, disinfect if told, run water, fill without touching inside, label, keep cold, deliver on time', 'Eight numbered steps with icons. Mobile 2-column.'),
   H('Which tap to use'),
   TB(['Test', 'Tap'], [['Well water quality', 'Cold tap before treatment, often a pressure tank drain or nearby tap'], ['What you drink', 'Kitchen cold tap, after any filter'], ['Lead', 'Kitchen or bathroom tap after water sits, per lab instructions']]),
   SLOT('image', 'labeling-water-sample-bottle-with-date', 'Labeling a water sample bottle with date and time before delivery to a lab', 'Real-looking photo: hand writing on label of bottle, cooler nearby. No lab name.'),
  ],
  guides_add=[L('Find a certified lab', 'wq-find-lab.dc.html')]),

 'prob-slow-ro-output.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'slow-ro-output-check-sequence', 'Slow RO output check sequence: pre-filters, feed pressure, tank air pressure, membrane, flow restrictor, check valve', 'Numbered sequence over RO schematic. Mobile.'),
   H('Feed pressure matters'),
   P('RO production drops as feed pressure falls and in cold water. If your home pressure is low — common on wells with a low cut-in — a permeate pump or booster pump can restore output. Check the manual’s minimum and ideal pressures.'),
   SLOT('image', 'ro-faucet-slow-trickle-glass', 'RO faucet with a slow trickle filling a glass', 'Real-looking photo: thin stream from slim faucet into glass. No brand.'),
  ],
  tools=[L('Booster pump calculator', 'tool-booster-pump.dc.html')],
  guides_add=[L('RO membrane and tank replacement', 'filt-ro-membranes-tanks.dc.html')]),

 'wq-read-lab-report.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'water-test-report-annotated', 'Annotated water test report: sample info, analyte, result, units, reporting limit, standard, qualifier flags', 'Generic report table with callouts for each column. No real lab. Mobile cards.'),
   SLOT('image', 'water-test-report-with-highlighter', 'Water test report on a table with a highlighted result line', 'Real-looking photo: printed generic report, highlighter, glass of water. No lab name.'),
  ]),

 'well-precharge.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'pressure-tank-precharge-check-steps', 'Pressure tank precharge check: power off, drain to zero, measure at air valve, adjust to 2 psi below cut-in, restore power', 'Five-step graphic with tank, gauge, pump. Mobile.'),
   H('Why it matters'),
   UL('Correct precharge gives the full drawdown the tank was designed for.', 'Too low: less drawdown, more pump starts.', 'Too high: pressure drops at cut-in before water flows smoothly.', 'Water at the air valve means the bladder or diaphragm has failed.'),
   CO('warn', 'Power off first:', 'turn off the pump breaker before draining the system so the pump does not run dry.'),
   SLOT('image', 'tire-gauge-on-pressure-tank-air-valve', 'Tire pressure gauge on the air valve of a well pressure tank', 'Real-looking close-up: gauge pressed on Schrader valve on tank top. No brand.'),
  ],
  guides_add=[L('Pressure tank problems', 'prob-pressure-tank-problems.dc.html')]),

 'filt-freeze-protection.dc.html': dict(
  title='Freeze Protection for Water Filters and Softeners',
  desc='Protect water filters, softeners, RO and UV from freezing: heated locations, enclosures, heat cable, draining for vacant homes, and after-freeze checks.',
  blocks=[ORIG(),
   SLOT('diagram', 'water-treatment-freeze-protection-options', 'Freeze protection for water treatment: heated room, insulated enclosure, heat cable on pipes, draining equipment for vacant homes', 'Four options with icons around a garage installation. Mobile 2×2.'),
   H('After a freeze'),
   UL('Do not use heat guns or open flames on plastic housings.', 'Thaw slowly and check housings and tanks for cracks before restoring pressure.', 'Replace cracked housings — they can burst later.', 'Check resin and media tanks for damage.'),
   SLOT('image', 'cracked-frozen-filter-housing', 'Cracked water filter housing after freezing in an unheated garage', 'Real-looking photo: clear housing with visible crack, frost on pipes. No brand.'),
  ],
  guides_add=[L('Winterizing a septic system', 'sep-winterizing.dc.html')]),

 'prob-water-filter-clogging.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'used-cartridge-color-diagnosis', 'Reading a used filter cartridge: sand or grit, orange iron, black manganese, slime from bacteria, white scale', 'Five cartridge illustrations with color coding and likely cause. Mobile stacked.'),
   H('Clogging fast? Common fixes'),
   TB(['Cause', 'Fix'], [['Sand or grit', 'Add a spin-down screen ahead of cartridges'], ['Iron or manganese', 'Treat iron before fine filters'], ['Biological slime', 'Disinfect the well and plumbing; consider UV'], ['Wrong micron', 'Stage coarse to fine']]),
   SLOT('image', 'clean-vs-clogged-sediment-cartridges', 'New white sediment cartridge next to a clogged brown cartridge', 'Real-looking photo: two cartridges side by side on bench. No brand.'),
  ],
  guides_add=[L('Sediment filtration', 'tr-sediment-filtration.dc.html')]),

 'home-pressure-reducing-valves.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'pressure-reducing-valve-cutaway', 'Pressure reducing valve cutaway: inlet high pressure, spring and diaphragm, adjusting screw, outlet reduced pressure', 'Cutaway valve with flow arrows and labeled parts; gauge before/after. Mobile.'),
   H('Expansion control'),
   P('A PRV usually creates a closed system. That is why codes require thermal expansion control on storage water heaters downstream — typically an expansion tank.'),
   SLOT('image', 'brass-pressure-reducing-valve-main-line', 'Brass pressure reducing valve installed on a home’s main water line', 'Real-looking photo: bell-shaped brass PRV with adjusting screw on copper line. No brand.'),
  ],
  guides_add=[L('Expansion tanks', 'home-wh-expansion.dc.html')]),

 'home-outdoor-faucets.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'frost-free-sillcock-cutaway', 'Frost-free sillcock cutaway: valve seat inside the heated wall, long stem, sloped body draining when hose removed, vacuum breaker', 'Cutaway through wall with interior seat, slope, vacuum breaker; warning about leaving hose attached. Mobile.'),
   H('Types of outdoor faucets'),
   TB(['Type', 'Notes'], [['Standard hose bib', 'Needs an indoor shutoff and draining in cold climates'], ['Frost-free sillcock', 'Valve seat inside the heated wall; must slope outward'], ['Yard hydrant', 'Freestanding; drains below frost line — check local rules']]),
   SLOT('image', 'frost-free-hose-bib-with-vacuum-breaker', 'Frost-free outdoor hose bib with vacuum breaker on a brick wall', 'Real-looking photo: brass spigot with vacuum breaker cap. No brand.'),
  ],
  guides_add=[L('Freeze protection', 'filt-freeze-protection.dc.html')]),

 'bg-whole-house-filters.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'whole-house-filter-system-layout', 'Whole-house water filter system layout: main shutoff, bypass, sediment stage, carbon tank, pressure gauges, softener and UV if needed', 'Pipeline schematic with bypass loop and gauges. Mobile vertical.'),
   H('Common mistakes'),
   UL('Buying a system without a lab test.', 'Sizing to the pipe instead of peak flow.', 'No bypass for service.', 'Skipping sediment ahead of carbon or UV.'),
   SLOT('image', 'whole-house-carbon-tank-and-sediment-filter', 'Whole-house carbon filter tank with sediment prefilter on a main water line', 'Real-looking photo: tall tank and housing with bypass valves in garage. No brand.'),
  ],
  guides_add=[L('Whole-house water filter cost', 'cost-whole-house-water-filter.dc.html')]),

 'wq-asbestos.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'asbestos-cement-pipe-fiber-release', 'Asbestos-cement water main: aggressive water and age can release fibers; filtration certified for asbestos reduces them at the tap', 'Pipe section with fibers shedding; point-of-use filter icon. Mobile.'),
   SLOT('image', 'old-asbestos-cement-water-main-section', 'Section of old gray asbestos-cement water pipe on a work site', 'Real-looking photo: gray cement pipe segment, caution tape. No people.'),
  ]),

 'wq-cryptosporidium.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'cryptosporidium-barriers-at-home', 'Home barriers for Cryptosporidium and Giardia: boiling, absolute 1 micron filters, reverse osmosis, UV', 'Four barrier icons with check marks; note chlorine is not reliable for Crypto. Mobile.'),
   SLOT('image', 'absolute-one-micron-filter-cartridge', 'Absolute 1 micron filter cartridge used for cyst reduction', 'Real-looking photo: pleated cartridge on counter. No brand.'),
  ]),

 'wq-sulfate.dc.html': dict(
  blocks=[ORIG(),
   SLOT('diagram', 'sulfate-vs-hydrogen-sulfide', 'Sulfate vs hydrogen sulfide: sulfate is dissolved and tastes bitter or salty; hydrogen sulfide is a gas with rotten-egg smell', 'Two-column comparison with molecule icons and symptom icons. Mobile.'),
   SLOT('image', 'gypsum-rock-sulfate-source', 'Gypsum rock, a natural source of sulfate in groundwater', 'Real-looking close-up: white gypsum crystals. No text.'),
  ]),
}
