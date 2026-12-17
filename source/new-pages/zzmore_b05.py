# Depth pass 5 (Dec 17, 2026). Each addition answers something searchers of the page's keyword look for
# and the page did not yet cover (checked against the top results; see docs/DEPTH-TARGETS.md).
# Facts come from the sources named; our own arithmetic is labeled.
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, OL, TB, CO, Q = Z.H, Z.P, Z.UL, Z.OL, Z.TB, Z.CO, Z.Q

C17 = 'checked Dec 17, 2026'
NOTE17 = CO('info', 'About the prices:', 'ranges are national figures published by the cost-data sites named in each row (' + C17 + '), not quotes we collected. Use them to sanity-check two or three itemized local quotes.')

MORE = {
 'home-drain-cleaning-service.dc.html': dict(blocks=[
   H('Cost by drain and by method'),
   P('Most searches for a drain cleaning service are really asking “what will this cost me?”. These national figures cover single drains as well as main lines:'),
   TB(['Job', 'Published range', 'Source'], [
      ['Unclogging one drain (average $241)', '$147 – $345', 'HomeAdvisor'],
      ['Sink or toilet unclogged by a plumber', '$100 – $275', 'HomeGuide'],
      ['Toilet clog', 'Around $200', 'HomeAdvisor'],
      ['Snaking a drain', '$150 – $350', 'HomeAdvisor'],
      ['Hydro jetting', '$350 – $600', 'HomeAdvisor'],
      ['Main sewer drain cleaning', '$175 – $800', 'HomeGuide'],
      ['French drain, storm drain or drain tile', '$200 – $600', 'HomeGuide'],
      ['Air-conditioner condensate drain line', '$75 – $250', 'HomeGuide'],
      ['National average to clean or unclog a drain', '$331 ($191 – $572)', 'Thumbtack']]),
   NOTE17,
   H('After-hours and emergency calls'),
   P('Inch Calculator notes that emergency calls after hours can cost double or triple a regular service call. If the clog can wait until morning — water off, fixtures unused — a daytime visit is usually far cheaper. If sewage is backing up into the house, do not wait.'),
   H('Ways to keep the bill down'),
   UL('Ask whether the price is flat-rate or hourly, and what the trip or diagnostic fee is.',
      'HomeAdvisor suggests gathering several estimates and looking for a satisfaction guarantee.',
      'Angi suggests bundling other small plumbing jobs — a running toilet, a dripping faucet — into the same visit.',
      'Thumbtack notes some plumbers include a free video inspection with a standard cleaning; ask.',
      'Keep the cleanout accessible; reaching the line through a roof vent or by pulling a toilet takes longer.'),
  ], faq_add=[
   Q('How much does a drain cleaning service cost?', 'HomeAdvisor puts the average at $241, with most jobs $147 to $345; main sewer lines run $175 to $800 per HomeGuide (' + C17 + ').'),
   Q('Is emergency drain cleaning more expensive?', 'Yes. Inch Calculator notes after-hours calls can cost double or triple a regular service call.')],
  sources_add=['HomeAdvisor — Cost to unclog a drain; drain cleaning cost by method, ' + C17, 'HomeGuide — Drain cleaning cost, ' + C17,
               'Thumbtack — Drain cleaning cost, ' + C17, 'Inch Calculator — Cost to unclog a drain (after-hours pricing), ' + C17,
               'Angi — How to hire a drain cleaning pro']),

 'sep-cesspools.dc.html': dict(blocks=[
   H('Cesspool, cesspit, holding tank: the words get mixed up'),
   P('People use these terms differently, which is why searches for “cesspool meaning” give conflicting answers:'),
   TB(['Term', 'How it is commonly used'], [
      ['Cesspool (US regulatory use)', 'A pit that receives untreated sewage and lets it seep into the soil — the meaning used by EPA and states such as Hawaii and New York'],
      ['Cesspool (some retailers and UK sources)', 'A sealed holding tank with no outlet that must be pumped out; Lowe’s describes it this way'],
      ['Cesspit', 'Angi uses it for a pit that drains into the soil, and “cesspool” for watertight storage — the reverse of US regulatory use'],
      ['Holding tank', 'A sealed tank with no discharge, pumped on a schedule'],
      ['Seepage pit / dry well', 'A pit that receives effluent after a septic tank has settled the solids']]),
   P('If you are buying a home, ask the seller or the county exactly which kind you have. A permit record or as-built drawing settles it.'),
   H('Why cesspools are being phased out'),
   P('A cesspool sends sewage into the ground with little treatment, close to groundwater. Wikipedia notes a cesspool is also easily overloaded or flooded by heavy rain or snowmelt because it is not sealed like a septic tank.'),
   CO('info', 'Hawaii in numbers:', 'the Hawaii Department of Health says the state has about 88,000 cesspools releasing roughly 53 million gallons of untreated sewage into the ground every day. Act 125, passed in 2017, requires all of them to be replaced by 2050.'),
   H('What converting a cesspool costs'),
   P('Fixr lists replacing a cesspool with a septic system at a minimum of $4,000 to $6,000; soil, lot size and the type of system your health department approves can push it much higher. See our septic installation cost guide for system-by-system ranges.'),
   UL('Ask your county or state whether grants, loans or tax credits exist — some areas with conversion deadlines offer help.',
      'If you are selling, ask whether an upgrade is required at transfer of ownership.',
      'Have a nearby private well tested for bacteria and nitrate before and after the change.'),
  ], faq_add=[
   Q('What is the difference between a cesspool and a cesspit?', 'The words are used inconsistently. US regulators use “cesspool” for a pit that seeps sewage into the soil; some retailers use it for a sealed holding tank. Ask your county which kind you have.'),
   Q('How much does it cost to replace a cesspool with a septic system?', 'Fixr lists at least $4,000 to $6,000 (' + C17 + '), and often more depending on soil and system type.'),
   Q('When do Hawaii cesspools have to be replaced?', 'By 2050, under Act 125 passed in 2017, according to the Hawaii Department of Health.')],
  sources_add=['Hawaii Department of Health — Cesspools in Hawaii (Act 125)', 'Lowe’s — What is a cesspool', 'Angi — Cesspit vs. cesspool',
               'Wikipedia — Cesspit', 'Fixr — Septic system installation cost (cesspool replacement), ' + C17]),

 'tr-deionization.dc.html': dict(blocks=[
   H('How pure is DI water? Resistivity explained'),
   P('Labs measure purity by electrical resistivity — the fewer ions, the less the water conducts:'),
   TB(['Water', 'Typical resistivity'], [
      ['Common tap water', 'About 15 kΩ·cm (chemeurope encyclopedia)'],
      ['Normal deionized water', 'About 1 MΩ·cm (Museum of Fine Arts Boston CAMEO)'],
      ['Ultrapure deionized water', 'About 18 MΩ·cm; theoretical maximum about 18.2 at 25 °C']]),
   P('Home and car-wash DI units are usually judged with a TDS meter instead: a reading that climbs above zero means the resin is exhausted.'),
   H('Why DI water reads acidic'),
   P('Pure water is pH 7, but DI water has no buffering. Exposed to air, it absorbs carbon dioxide and forms carbonic acid, so it quickly reads around pH 5 — the chemeurope encyclopedia explains this. That is normal and not a sign of contamination, though it also makes pH meters slow and unreliable in DI water.'),
   H('Is DI water safe to drink?'),
   P('A University of Illinois physics Q&A calls warnings that DI water is dangerous because it is “too pure” nonsense. The real issues are practical: deionization does not remove bacteria or many organic chemicals, and because DI water is so low in minerals it readily dissolves what it touches — Science Notes warns it can pick up metals, including lead, from plumbing fixtures. Drink water treated for drinking, not DI water from a lab, car-wash or aquarium unit.'),
   H('Where DI water shows up'),
   UL('Semiconductors and optics: cleaning wafers and lenses (chemeurope).',
      'Cosmetics and pharmaceuticals: often listed as “aqua” on ingredient labels (chemeurope).',
      'Laboratory glassware: a final rinse after washing.',
      'Spot-free car and window rinsing, aquariums and some humidifiers — follow the device maker’s instructions.'),
  ], faq_add=[
   Q('Is deionized water the same as distilled water?', 'No. Both are very low in minerals, but deionization removes ions with resin and does not remove bacteria or most organics; distillation boils and condenses the water.'),
   Q('Why does deionized water have a low pH?', 'It absorbs carbon dioxide from the air and forms carbonic acid, so it typically reads around pH 5.'),
   Q('Can you drink deionized water?', 'Small amounts are not dangerous, but DI units are not drinking-water treatment — they do not remove bacteria and the water can pick up metals from plumbing.')],
  sources_add=['chemeurope.com encyclopedia — Deionized water (resistivity, pH, uses)', 'Museum of Fine Arts Boston, CAMEO — Deionized water',
               'University of Illinois Department of Physics — Q&A: What is deionized water?', 'Science Notes — What is deionized water?']),

 'filt-emergency-purification.dc.html': dict(blocks=[
   H('Storing water before an emergency'),
   P('Purifying is the backup plan. CDC’s first advice is to have water already stored:'),
   UL('At least 1 gallon per person per day for 3 days — and a 2-week supply if you can.',
      'More for hot climates, pregnant people and anyone who is sick.',
      'Observe the expiration date on store-bought water; replace water you bottled yourself every 6 months.',
      'Label containers “drinking water” with the date, and keep them cool (50 °F to 70 °F) and out of direct sunlight.',
      'Never use containers that ever held toxic chemicals. Older CDC guidance also advises against milk jugs, which are hard to clean and break down.'),
   P('Worked example (our arithmetic): a family of four storing a 2-week supply needs 4 × 1 × 14 = 56 gallons.'),
   H('What “emergency RO” can and cannot do'),
   UL('Reverse osmosis removes parasites, bacteria, viruses and most dissolved salts — including seawater with units built for it.',
      'It needs pressure: a hand pump, a battery or power. A home under-sink RO system stops making water when city pressure fails.',
      'Membranes clog fast on muddy water; let water settle and pre-filter it.',
      'Output is slow, so match the rated gallons per day to your household before relying on one.',
      'Check the maker’s documentation for what the unit is certified to remove; marketing claims are not certification.'),
   H('If your well was flooded'),
   P('Do not drink well water after floodwater has reached the wellhead until the well has been disinfected and a certified lab test comes back clean. EPA says to test immediately when flooding occurs near the well. Use stored or bottled water in the meantime.'),
  ], faq_add=[
   Q('How much water should I store for an emergency?', 'CDC says at least 1 gallon per person per day for 3 days, and a 2-week supply if possible.'),
   Q('How often should I replace stored water?', 'Replace water you bottled yourself every 6 months; follow the expiration date on store-bought water (CDC).'),
   Q('Does a home reverse osmosis system work in a power or water outage?', 'Usually not. RO needs water pressure, and many units stop when pressure or power fails — store water as well.')],
  sources_add=['CDC — How to create an emergency water supply', 'US EPA — Protect your home’s water (test after flooding)']),

 'home-utility-pumps.dc.html': dict(blocks=[
   H('Utility pump or sump pump?'),
   TB(['', 'Utility (transfer) pump', 'Sump pump'], [
      ['Job', 'Removes water that is already there', 'Prevents flooding by draining a pit automatically'],
      ['Installation', 'Portable; hose connection', 'Permanently installed at the lowest point'],
      ['Typical uses', 'Draining a water heater, a flooded basement, an aquarium', 'Groundwater under the basement floor']]),
   P('Angi notes utility pumps are usually the less expensive of the two, and that many connect to a standard garden hose.'),
   H('Clear-water, semi-trash or full trash?'),
   P('Gas-engine pumps are sorted by how much debris they can pass. Harbor Freight describes the ratings as clear water, semi-trash and full trash; Tractor Supply explains that semi-trash pumps handle smaller particles and lighter debris, while full trash pumps leave room for larger solids. Trash pumps do not grind solids — they pass them through larger openings.'),
   H('Getting a pump to start moving water'),
   UL('Many engine-driven trash pumps need water in the pump chamber before starting — Tractor Supply notes this applies even to models called self-priming.',
      'A submersible utility pump that hums but moves no water may be air-locked. Harbor Freight’s fix: unplug it, tilt it to release the air bubble, set it back and plug it in.',
      'Do not run a pump dry for long; check the manual for how long it can run without water.',
      'Keep the intake off mud and gravel — a flat paver under the pump helps.'),
   P('Worked example (our arithmetic): a pump delivering 5 gallons per minute at your lift height empties a 40-gallon water heater in about 8 minutes. At 10 feet of lift the same pump may move far less than its zero-head rating — read the chart for your height.'),
  ], faq_add=[
   Q('What is the difference between a semi-trash and a full trash pump?', 'Semi-trash pumps handle smaller particles and lighter debris; full trash pumps pass larger solids, per Tractor Supply.'),
   Q('Why is my utility pump running but not pumping water?', 'It may be air-locked. Unplug it, tilt it to release the air, reset it and plug it back in, per Harbor Freight’s guidance.')],
  sources_add=['Angi — Utility pump vs. sump pump', 'Tractor Supply — Trash pumps', 'Harbor Freight — Pump FAQs (ratings, air lock)', 'GlobalSpec — Trash pumps information',
               'Lowe’s — Choose the right type of pump']),

 'wq-watershed.dc.html': dict(blocks=[
   H('Watershed, drainage basin, catchment'),
   P('USGS notes that “watershed” is often used interchangeably with drainage basin or catchment. The word once meant only the dividing ridge between basins; a Free University of Berlin learning module traces how, since the 1977 UN Water Conference, it has also come to mean the basin itself.'),
   P('Indiana’s environmental agency points out that watershed boundaries follow ridges and hills, so they are wavy and often cross county and state lines — one reason they are hard to manage.'),
   H('How much water a watershed collects'),
   P('USGS gives a striking example: one inch of rain on a 1-square-mile watershed is about 17.4 million gallons. In reality not all of it leaves at the outlet — some evaporates, some is used by plants and some soaks into groundwater.'),
   H('Watersheds inside watersheds'),
   P('The USGS Watershed Boundary Dataset numbers watersheds with hydrologic unit codes (HUCs). Each level adds two digits — 2, 4, 6, 8, 10 and 12 — so a longer code means a smaller watershed nested inside a larger one. The dataset is complete for the United States down to the 12-digit level; 14- and 16-digit units are optional and not complete nationwide.'),
   H('Land use changes the water'),
   P('King County, Washington, explains that clearing forest and adding concrete, asphalt and houses changes how the water cycle works: more rain runs off quickly instead of soaking in. That runoff carries fertilizer, oil, pet waste and road salt to streams — and, for many homes, toward the reservoir or aquifer they drink from.'),
  ], faq_add=[
   Q('Is a watershed the same as a drainage basin?', 'Yes, USGS says the terms are often used interchangeably, along with catchment.'),
   Q('How much water falls on a watershed in a storm?', 'USGS estimates one inch of rain on one square mile is about 17.4 million gallons, though not all of it reaches the outlet.'),
   Q('What is a HUC code?', 'A hydrologic unit code from the USGS Watershed Boundary Dataset; each extra two digits identifies a smaller watershed nested inside a larger one.')],
  sources_add=['USGS — Watersheds and drainage basins', 'USGS — Watershed Boundary Dataset', 'Indiana Department of Environmental Management — What is a watershed',
               'King County, Washington — What is a watershed', 'Freie Universität Berlin — Definition of watershed (IWM learning content)']),
}
