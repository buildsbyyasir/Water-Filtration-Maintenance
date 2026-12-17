# Depth pass 26 (Dec 17, 2026) — 30 pages.
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, OL, TB, CO, Q = Z.H, Z.P, Z.UL, Z.OL, Z.TB, Z.CO, Z.Q

C17 = 'checked Dec 17, 2026'
SEPTIC_SAFETY = CO('warn', 'Safety:', 'never open, enter or lean into a septic tank. Sewer gases can kill within minutes. Tank work is a job for a septic professional.')
PRICE = CO('info', 'About the prices:', 'national figures published by the cost-data sites named (' + C17 + '), not quotes we collected. Length, depth, access and permits change the total.')

MORE = {
 # ---------------- HOME PLUMBING ----------------
 'home-pressure-reducing-valves.dc.html': dict(blocks=[
   H('What a typical residential PRV looks like on paper'),
   P('Watts, a major PRV maker, publishes the same basic numbers across its residential lines. These are manufacturer specifications:'),
   TB(['Specification', 'Watts LF25AUB-Z3 / LFN45B-EZ (maker data)'], [
      ['Factory setting', '50 psi'], ['Adjustable range', '25–75 psi (low- and high-range versions sold separately)'],
      ['Inlet pressure rating', '300 psi (LF25AUB-Z3) or 400 psi (LFN45B-EZ)'],
      ['Built in', 'Removable stainless strainer; thermal-expansion bypass'],
      ['Listings (LFN45B-EZ sheet)', 'ASSE 1003, IAPMO, CSA B356']]),
   P('Watts’ spec sheet also reports that a test program cut water use about 30% by lowering supply pressure from 80 to 50 psi. That is the maker’s own claim, not an independent study.'),
   H('Maintenance that keeps it working'),
   UL('Check pressure yearly with a hose-bib gauge; creeping pressure overnight can mean a worn seat or thermal expansion.', 'Clean the built-in strainer when flow drops — follow the valve manual.', 'If the home has a closed system (check valve or backflow preventer), the water heater needs expansion control.'),
   CO('info', 'Who adjusts it:', 'a small turn of the adjusting screw is a common homeowner task on many models, but follow the maker’s instructions and call a plumber if the valve will not hold pressure.'),
  ], faq_add=[
   Q('What pressure is a PRV set to from the factory?', 'Watts residential PRVs ship at 50 psi with a 25–75 psi adjustable range.'),
   Q('Does a PRV need maintenance?', 'Yes — check pressure yearly and clean the integral strainer as the manual describes.')],
  sources_add=['Watts — LF25AUB-Z3 pressure reducing valve specifications', 'Watts — LFN45B-EZ specification sheet']),

 'home-outdoor-faucets.dc.html': dict(blocks=[
   H('Why frost-free faucets still burst'),
   P('A frost-free sillcock shuts water off inside the heated wall so the exposed barrel can drain. Manufacturer instructions repeat two conditions:'),
   TB(['Requirement', 'What the makers say'], [
      ['Downward pitch', 'Legend’s TM-550 manual calls for about a 5° downward pitch from inlet to outlet; A.Y. McDonald also says about five degrees'],
      ['Hose removed', 'A hose, splitter or timer left on traps water in the barrel, which can freeze and split'],
      ['Valve seat in heated space', 'Legend: the faucet resists freezing only if the inlet is inside a heated space']]),
   H('Signs of a split barrel'),
   UL('Water appears inside the wall or ceiling below when the faucet is first used in spring.', 'Water sprays from the vacuum breaker or handle area.', 'Flow at the spout is weak while you hear water inside the wall.'),
   P('If any of these appear, shut the supply and call a plumber — the leak is inside the building.'),
   H('Backflow protection'),
   P('Legend lists its T-550 as certified to ASSE 1019 Type A, the standard for wall hydrants with a built-in vacuum breaker — that is how many frost-free models meet the code rule against hose backflow.'),
  ], faq_add=[
   Q('Can I leave a hose on a frost-free faucet in winter?', 'No. Makers say the hose must be removed or water is trapped and can freeze.'),
   Q('How much slope does a frost-free sillcock need?', 'Installation manuals call for roughly a 5° downward pitch toward the spout.')],
  sources_add=['Legend Valve — TM-550 frost-free sillcock installation instructions', 'A.Y. McDonald — Frostproof sillcock installation', 'Woodford — Frost-proof faucet product overview']),

 'home-pvc-drain-pipe-sizes.dc.html': dict(blocks=[
   H('Minimum slope by pipe size (IPC Table 704.1)'),
   TB(['Pipe size', 'Minimum slope', 'Drop over 10 ft (our arithmetic)'], [
      ['2½ in or smaller', '¼ in per foot (about 2%)', '2½ in'],
      ['3 to 6 in', '⅛ in per foot (about 1%)', '1¼ in'],
      ['8 in or larger', '1/16 in per foot', '⅝ in']]),
   P('The IPC also requires ¼ in per foot for drainage upstream of a grease interceptor. Under the Uniform Plumbing Code, ¼ in per foot is the baseline for horizontal drainage, with flatter slopes only where the authority approves. Minnesota’s plumbing rule uses the same breakpoints as the IPC.'),
   H('Why slope matters'),
   UL('Too flat: solids settle and the line clogs.', 'Steady, uniform slope is required — sags hold water and debris.', 'Your local code edition decides; check with the building department before rerouting a drain.'),
  ], faq_add=[
   Q('What slope does a 2-inch drain need?', 'At least ¼ inch per foot under IPC Table 704.1.'),
   Q('Can a 4-inch drain run at ⅛ inch per foot?', 'Under the IPC, yes — 3- to 6-inch pipe may run at ⅛ inch per foot. Local amendments can differ.')],
  sources_add=['International Plumbing Code — Table 704.1 (as adopted by Chicago and Philadelphia codes)', 'Minnesota Rules 4715.2400 — Slope of horizontal drainage piping']),

 'home-plumbing-vents.dc.html': dict(blocks=[
   H('Numbers from the code'),
   TB(['Item', 'Requirement'], [
      ['Roof vent height', 'Open vents through a roof end at least 12 in above it (IPC 2024 as adopted in Utah; Ohio’s code too)'],
      ['Roof used for other purposes', 'Ohio requires vents at least 7 ft above it'],
      ['At least one open vent', 'The vent system serving each building drain needs at least one vent to the outdoors (Ohio 903.1)'],
      ['AAV standards', 'Stack-type: ASSE 1050; individual and branch: ASSE 1051 (IPC 918)'],
      ['AAV placement', 'At least 6 in above insulation; stack-type at least 6 in above the flood rim of the highest fixture served']]),
   P('The ICC’s CodeNotes add that AAVs are installed after the drain-waste-vent test and must be reachable. Oregon’s guidance bars them from sumps, chemical waste and air plenums.'),
   H('When to suspect a vent'),
   UL('Gurgling at a sink when a toilet flushes.', 'Slow drains on several fixtures with no clog found.', 'Sewer odor near a fixture whose trap is full.'),
   CO('warn', 'Roof safety:', 'clearing a roof vent means working at height. Hire a plumber or roofer rather than climbing on a steep or icy roof.'),
  ], faq_add=[
   Q('How high must a plumbing vent be above the roof?', 'At least 12 inches under the IPC; some jurisdictions require more.'),
   Q('Can an air admittance valve replace all roof vents?', 'No. Codes still require at least one vent to the open air for the building drain.')],
  sources_add=['ICC — CodeNotes: Installation of air admittance valves', 'International Plumbing Code 2024 (Utah adoption) — Chapter 9 vents', 'Ohio Plumbing Code — Sections 903–904', 'Oregon Building Codes Division — Air admittance valves statewide alternate method']),

 'home-plumbing-diagrams.dc.html': dict(blocks=[
   H('Code numbers that show up on a plumbing drawing'),
   TB(['Part of the diagram', 'Number to know', 'Where it comes from'], [
      ['Horizontal drains', '¼ in/ft for 2½ in and smaller; ⅛ in/ft for 3–6 in', 'IPC Table 704.1'],
      ['Roof vent', 'At least 12 in above the roof', 'IPC (2024 Utah adoption)'],
      ['Air admittance valve', '6 in above insulation; ASSE 1050 or 1051', 'IPC 918'],
      ['Incoming pressure', 'PRV required above 80 psi static', 'IPC 604.8 / IRC P2903.3.1'],
      ['Hose connections', 'Vacuum breaker required', 'IPC 608 / IRC P2902']]),
   H('Reading your own house'),
   OL('Find where the water service enters and mark the main shutoff and any PRV.', 'Follow cold water to the water heater and mark its shutoff.', 'Trace the largest drain to where it leaves the house and find the cleanout.', 'Note vent pipes through the roof and any AAVs under sinks.'),
   P('A hand sketch with these marks is often more useful in an emergency than a professional drawing you cannot find.'),
  ], faq_add=[
   Q('What should a home plumbing diagram show?', 'Main shutoff, water heater, drain path to the cleanout, vents and fixture shutoffs.'),
   Q('Where do the code numbers come from?', 'Mostly the International Plumbing Code; your state or city adopts it with amendments.')],
  sources_add=['International Plumbing Code — Table 704.1, Sections 604.8, 608, 918']),

 'home-water-main-line.dc.html': dict(blocks=[
   H('Published price ranges'),
   TB(['Work', 'Published range', 'Source (' + C17 + ')'], [
      ['Main water line replacement', 'About $1,710 average; $647–$2,828 typical', 'Angi'],
      ['Per foot, trenched', '$50–$250', 'Angi'],
      ['Per foot, trenchless', '$75–$150', 'Angi, Fixr'],
      ['Leak repair (not replacement)', '$400–$1,500; about $950 typical', 'HomeGuide']]),
   PRICE,
   H('Repair or replace?'),
   UL('One leak on an otherwise sound line: repair is usually enough.', 'Repeated leaks, low flow from corrosion, or an old galvanized or lead line: get a replacement quote.', 'Ask whether the utility offers a lead service line program before paying privately.', 'Confirm who owns which part — the utility usually owns up to the curb stop or meter; check your local rule.'),
   CO('info', 'Before digging:', 'call 811 so buried utilities are marked. A permit is often required for service line replacement.'),
  ], faq_add=[
   Q('How much does it cost to replace a main water line?', 'Angi lists an average of about $1,710, typically $647–$2,828, or $50–$250 per foot (checked Dec 17, 2026).'),
   Q('Is trenchless water line replacement cheaper?', 'Angi and Fixr list $75–$150 per foot; savings depend mostly on avoided landscape and paving repair.')],
  sources_add=['Angi — Main water line replacement cost', 'Fixr — Main water line installation cost', 'HomeGuide — Main water line repair cost']),

 'home-tankless-water-heaters.dc.html': dict(blocks=[
   H('Descaling: what the makers say'),
   P('Navien recommends descaling a tankless heater at least once a year and says harder water, higher temperature settings and heavier use mean more frequent descaling. Navien also recommends hiring a professional for it, though its manuals give a procedure.'),
   TB(['Factor', 'Effect on scale'], [['Hardness', 'More minerals, faster buildup'], ['Set temperature', 'Hotter settings scale faster'], ['Hot water use', 'More gallons, more scale'], ['Softener ahead of heater', 'Usually slows scaling — check the manual’s water-quality limits']]),
   H('What a descale involves'),
   OL('Shut off gas or power and water to the heater.', 'Connect a small pump and hoses to the service valves.', 'Circulate the maker-approved descaling solution for the time the manual gives.', 'Flush with clean water, clean the inlet filter, restore water, then power.'),
   P('Read your manual’s water-quality table. Some makers state limits for hardness, pH and chloride; also check what maintenance the warranty requires.'),
  ], faq_add=[
   Q('How often should a tankless water heater be descaled?', 'Navien says at least yearly, more often with hard water, high temperature settings or heavy use.'),
   Q('Can I descale a tankless heater myself?', 'Some makers give homeowner procedures; Navien recommends a professional. Follow your model’s manual.')],
  sources_add=['Navien — How to descale tankless water heaters']),

 # ---------------- FILTRATION ----------------
 'bg-uv-systems.dc.html': dict(blocks=[
   H('The two NSF/ANSI 55 classes'),
   TB(['Class', 'Dose', 'Intended use'], [
      ['A', '40 mJ/cm²', 'Disinfect contaminated water; may claim bacteria, viruses, Cryptosporidium and Giardia'],
      ['B', '16 mJ/cm²', 'Supplemental treatment of water already judged acceptable; nuisance organisms only']]),
   P('For a private well with any bacteria risk, look for Class A certification on the exact model, not just the brand.'),
   H('Water the lamp must see through'),
   P('Residential UV manuals commonly list iron under 0.3 mg/L, manganese under 0.05 mg/L, hardness under 7 grains per gallon, turbidity under 1 NTU and UV transmittance above 75%. Treat those first or the dose falls.'),
   H('What to compare between models'),
   UL('Certified Class A flow rate versus your peak flow.', 'UV intensity sensor and alarm or solenoid shut-off.', 'Lamp price and rated hours (most manuals say yearly replacement).', 'Sleeve access for cleaning.'),
  ], faq_add=[
   Q('What is the difference between Class A and Class B UV?', 'Class A delivers 40 mJ/cm² and can claim disinfection of contaminated water; Class B delivers 16 mJ/cm² for water already considered safe.'),
   Q('Does UV need pretreatment?', 'Often. Iron, manganese, hardness and turbidity shield microbes and coat the sleeve.')],
  sources_add=['ANSI — NSF/ANSI 55-2024 ultraviolet microbiological water treatment systems', 'NSF — NSF/ANSI 55 classifications']),

 'filt-ro-installation.dc.html': dict(blocks=[
   H('Check operating limits before buying'),
   TB(['Manual', 'Feed pressure', 'Other limits'], [
      ['Pentair PRF-RO', '40–80 psi', '40–100°F; never on hot water; 1.5 in air gap shown at drain'],
      ['APEC (one model)', '40–85 psi', '40–100°F'],
      ['Home Master', '40–100 psi', 'TDS up to 2,000 ppm; hardness up to 10 gpg; pH 4–10']]),
   P('If house pressure is below the minimum, makers sell booster-pump versions. If water is harder than the manual allows, soften it first.'),
   H('Yearly upkeep from one manual'),
   P('Home Master’s schedule lists, once a year: replace filters, sanitize the tank, check tank pressure (7 psi empty) and inspect tubing and fittings.'),
   CO('warn', 'Drain connection:', 'use the air gap or air-gap faucet your code requires. A drain saddle placed after a dishwasher or disposal connection can foul the system.'),
  ], faq_add=[
   Q('What water pressure does an RO system need?', 'Most manuals list 40 psi minimum; Pentair’s range is 40–80 psi.'),
   Q('Can RO be connected to hot water?', 'No. Manuals limit feed water to about 100°F and say not to connect to hot lines.')],
  sources_add=['Pentair — PRF-RO installation and operating instructions', 'APEC — RO system owner’s manual', 'Home Master — RO owner’s manual']),

 # ---------------- SEPTIC ----------------
 'sep-types-of-systems.dc.html': dict(blocks=[
   H('Maintenance rules change with the system'),
   TB(['System', 'Typical owner obligation'], [
      ['Conventional or chamber', 'Inspect and pump on schedule'],
      ['Aerobic treatment unit (ATU)', 'Often a maintenance contract required by law'],
      ['Mound', 'Pump chamber, alarm and dosing checks'],
      ['Drip distribution', 'Filters, controls and pump checks; do not probe the lines']]),
   H('ATU contract rules in four places'),
   UL('Iowa: a maintenance contract with a certified technician for the life of the system.', 'Florida: a current maintenance contract with an approved entity is a condition of approval.', 'Texas (TCEQ): after the first two years, homeowners may do some maintenance themselves; some counties require an approved course first.', 'Fort Bend County, TX: a certified provider tests and reports every 4 months.'),
   P('EPA notes ATUs and drip systems need electricity and more maintenance than conventional systems. Mound systems suit shallow soil, high groundwater or shallow bedrock.'),
   SEPTIC_SAFETY,
  ], faq_add=[
   Q('Do aerobic septic systems need a maintenance contract?', 'In many places, yes. Iowa requires one for the life of the system; Florida requires a current contract.'),
   Q('When is a mound system used?', 'EPA says mounds suit shallow soil, high groundwater or shallow bedrock.')],
  sources_add=['US EPA — Types of septic systems', 'Iowa Administrative Code 567—69.14 — Aerobic treatment units', 'Florida Administrative Code 62-6.012', 'TCEQ — OSSF maintenance', 'Fort Bend County, TX — Aerobic maintenance information']),

 'sep-find-tank.dc.html': dict(blocks=[
   H('Distances and depths agencies give'),
   TB(['Source', 'Location guidance'], [
      ['Oklahoma State Extension', 'Usually 10–25 ft from the house; not closer than 5 ft; probe every 2 ft along the sewer line'],
      ['UGA Extension', 'Often 10–20 ft out, in line with the building sewer; top usually 1–4 ft deep; start probing about 6 ft out'],
      ['San Bernardino County EHS', 'Top usually 2–4 ft down; begin 6–7 ft from the house']]),
   P('UGA suggests probing after rain, when the soil is softer. Oklahoma State warns not to probe drip-distribution lines, which are thin-walled.'),
   H('Before probing'),
   UL('Call 811 so buried utilities are marked.', 'Check county permit records and old pumping receipts for a sketch.', 'Look for a cleanout where the sewer leaves the house to set your direction.'),
   SEPTIC_SAFETY,
  ], faq_add=[
   Q('How far from the house is a septic tank?', 'Oklahoma State Extension says usually 10–25 feet and not closer than 5 feet.'),
   Q('How deep is a septic tank lid?', 'UGA Extension says the tank top is usually 1–4 feet below ground.')],
  sources_add=['Oklahoma State University Extension — Inspection of septic systems (PSS-2924)', 'UGA Extension — A beginner’s guide to septic systems (B 1421)', 'San Bernardino County EHS — Where is my septic system?']),

 'prob-septic-warning-signs.dc.html': dict(blocks=[
   H('Extra signs for advanced systems'),
   TB(['System', 'Warning sign', 'Do this'], [
      ['Aerobic (ATU)', 'Alarm light or buzzer; compressor silent', 'Call your maintenance provider'],
      ['Mound or pump system', 'High-water alarm', 'Cut water use and call the service provider'],
      ['Any system in winter', 'Backup with little snow cover', 'See freezing guidance; do not run water to thaw']]),
   H('Records that speed up a diagnosis'),
   UL('Pumping receipts with sludge and scum depths.', 'Permit drawing showing tank and field location.', 'Dates of any repairs, new fixtures or extra occupants.', 'Recent well test if you have a private well nearby.'),
   P('Oregon State University Extension recommends keeping pumping records to set the next interval — the same records help a professional see whether a problem is new.'),
   SEPTIC_SAFETY,
  ], faq_add=[
   Q('What does a septic alarm mean?', 'Usually high water in a pump chamber or a fault in an aerobic unit. Cut water use and call your provider.'),
   Q('Which records should I keep for my septic system?', 'Pumping receipts with layer depths, the permit drawing and repair dates.')],
  sources_add=['Fort Bend County, TX — Aerobic maintenance information', 'Oregon State University Extension — Septic system maintenance']),

 'prob-septic-backup.dc.html': dict(blocks=[
   H('Clean-up guidance from health departments'),
   TB(['Step', 'Guidance'], [
      ['Protect yourself', 'Rubber gloves, boots and eye protection (Washington DOH); add an N95 or HEPA respirator (Illinois DPH)'],
      ['Porous items', 'Saturated carpet and pad usually cannot be cleaned (Washington DOH); NDSU says discard porous materials'],
      ['Hard surfaces', 'Wash with detergent, then rinse with 1 tablespoon unscented bleach per gallon of water (Washington DOH)'],
      ['Chemicals', 'Never mix ammonia and bleach (NDSU)'],
      ['Septic homes', 'Call the local health department about disposing of the water (Virginia DOH)']]),
   P('Keep children and pets out until clean-up is done, wash hands thoroughly and launder clothes separately. Virginia also suggests photographing damage for insurance.'),
   H('After the clean-up'),
   UL('Find the cause before using water normally — a full tank, a blocked outlet, a failed field or a pump fault.', 'Discard food that touched sewage water.', 'Dry the area quickly with fans and dehumidifiers to limit mold.'),
   SEPTIC_SAFETY,
  ], faq_add=[
   Q('What bleach mix is used after a sewage backup?', 'Washington DOH suggests 1 tablespoon of unscented bleach per gallon of water as a rinse after washing.'),
   Q('Can carpet be saved after a sewage backup?', 'Saturated wall-to-wall carpet and pad usually cannot be adequately cleaned, per Washington DOH.')],
  sources_add=['Washington State Department of Health — Sewage spills: cleaning them up', 'Illinois Department of Public Health — Flood and sewer overflow clean-up', 'NDSU Extension — Cleaning sewage backup', 'Virginia Department of Health — Sewage backup fact sheet']),

 # ---------------- WELLS ----------------
 'well-contractor.dc.html': dict(blocks=[
   H('License versus certification'),
   TB(['Credential', 'What it means'], [
      ['State license or certification', 'Legal permission to work; requirements vary (not every state licenses)'],
      ['NGWA Certified Well Driller (CWD)', 'Voluntary national exam in general knowledge plus at least one drilling method'],
      ['NGWA Certified Pump Installer (CPI)', 'Voluntary national exam for pump work'],
      ['NGWA Master Ground Water Contractor (MGWC)', 'Highest NGWA level, covering all specialty exams']]),
   P('NGWA says 14 states and two counties use its exams in their licensing. North Carolina issues certified contractors a photo wallet card showing valid dates; Iowa requires a certified contractor on site whenever hired well work is done.'),
   H('What a written contract should cover'),
   P('NGWA’s hiring guide lists liability insurance for both owner and contractor, and a statement that all work complies with local and state rules. Owners usually also want these spelled out:'),
   UL('Depth, casing, grout and disinfection details.', 'How unexpected conditions (dry hole, extra depth) are priced.'),
  ], faq_add=[
   Q('Is NGWA certification required?', 'No, it is voluntary; your state license is the legal requirement where one exists.'),
   Q('How do I verify a well driller’s license?', 'Check your state agency’s list; North Carolina contractors carry a photo wallet card.')],
  sources_add=['National Ground Water Association — How to hire a water well contractor', 'NGWA — Contractor state licensing and exams', 'North Carolina DHHS — Find a certified well contractor', 'Iowa DNR — Well contractor certification']),

 'well-anatomy.dc.html': dict(blocks=[
   H('Casing height rules differ'),
   TB(['Source', 'Casing above ground'], [
      ['EPA Region 8 tech tip', '18 in above natural ground outdoors; 12 in above a concrete floor'],
      ['Minnesota Department of Health', 'At least 12 in; screened vent pointing down, 12 in above ground'],
      ['Wisconsin DNR', 'At least 12 in; floodplain wells 24 in above the flood elevation'],
      ['Water Systems Council', 'At least 12 in; higher near rivers or streams']]),
   H('The sanitary cap'),
   P('Penn State Extension describes a sanitary cap as one with a rubber gasket that seals to the casing and a screened vent. EPA Region 8 warns that caps with only side set screws may have no sanitary gasket and should not be used on drinking-water wells without one.'),
   P('Penn State also notes grout seals are often missing on older Pennsylvania wells unless local rules required them — a reason older wells can be more exposed to surface water.'),
   CO('warn', 'Safety:', 'turn off pump power before lifting a well cap; wires pass through it. Mice nests under caps call for careful clean-up — EPA points to CDC hantavirus precautions.'),
  ], faq_add=[
   Q('How high should a well casing stick out of the ground?', 'Most rules say at least 12 inches; EPA Region 8 guidance uses 18 inches outdoors.'),
   Q('What is a sanitary well cap?', 'A cap with a gasket that seals to the casing and a screened vent, per Penn State Extension.')],
  sources_add=['US EPA Region 8 — Tech tips: simple fixes for wellheads', 'Minnesota Department of Health — Wellhead requirements', 'Wisconsin DNR — DG105', 'Penn State Extension — Sanitary water well construction', 'Water Systems Council — Your well cap']),

 'well-pump-restart.dc.html': dict(blocks=[
   H('How long pumps last — sources disagree'),
   TB(['Source', 'Lifespan estimate'], [
      ['Angi', '15–25 years'], ['American Home Shield', 'About 14 years on average'],
      ['Fixr', 'Submersible 8–15 years; jet 8–10 years']]),
   P('Short cycling, sand, a dry well and poor power shorten life. Pump makers and installers commonly size pressure tanks for at least one minute of run time per cycle; A.Y. McDonald suggests two minutes above 1½ hp.'),
   H('Published replacement and repair costs'),
   TB(['Work', 'Published range', 'Source (' + C17 + ')'], [
      ['Well pump replacement', 'About $1,897 average; $974–$2,821 typical', 'Angi'],
      ['Well pump repair', 'About $950 average; $100–$2,900', 'Angi']]),
   PRICE,
   CO('warn', 'Electrical safety:', 'resetting a low-pressure cutoff switch puts hands near live terminals. If the pump will not hold pressure after one restart, stop and call a pump installer.'),
  ], faq_add=[
   Q('How long does a well pump last?', 'Estimates range from about 8–15 years (Fixr) to 15–25 years (Angi).'),
   Q('How much does well pump replacement cost?', 'Angi lists about $1,897 on average, typically $974–$2,821 (checked Dec 17, 2026).')],
  sources_add=['Angi — Well pump replacement cost', 'Angi — How to pull a well pump', 'American Home Shield — Well pump replacement cost', 'Fixr — Water pump installation price', 'A.Y. McDonald — Four factors to sizing a pressure tank']),

 'well-records-lookup.dc.html': dict(blocks=[
   H('State databases with large public archives'),
   TB(['State', 'Database', 'Notes'], [
      ['Minnesota', 'County Well Index / Minnesota Well Index', 'Over 599,000 wells and borings (June 2025); search by map or text'],
      ['Wisconsin', 'DNR well construction reports', 'Reports required since 1936; pre-1988 wells: search by township, range and section'],
      ['Texas', 'Submitted Drillers Reports (TWDB/TDLR)', 'Over 650,000 well reports since 2001'],
      ['Texas', 'TCEQ Water Well Report Viewer', 'At least one million scanned reports since 1960']]),
   H('If you have a unique well number'),
   P('Minnesota and Wisconsin both assign unique well numbers; entering it is the fastest search. Look for a tag on the casing or a number on the original permit.'),
   H('If nothing turns up'),
   UL('Search neighboring parcels — nearby wells often reach similar depths.', 'Ask the driller named on any receipt; many keep their own logs.', 'A pump installer can measure depth and water level when the pump is pulled.'),
  ], faq_add=[
   Q('How can I find out how deep my well is?', 'Search your state’s well record database; Wisconsin says the construction report shows drillhole and casing depth.'),
   Q('Where are Texas well reports?', 'Post-2003 reports are in the TWDB Submitted Drillers Reports database; older scanned reports are in the TCEQ Water Well Report Viewer.')],
  sources_add=['Minnesota Geological Survey — County Well Index', 'Wisconsin DNR — Look up groundwater and well data', 'Texas Water Development Board — Locating a water well report', 'Texas Groundwater Protection Committee — Water wells']),

 'well-sand-point-shallow.dc.html': dict(blocks=[
   H('Depth and permit rules'),
   TB(['Source', 'Rule or guidance'], [
      ['Illinois DPH', 'Hand-driven wells reach about 30 ft; a construction permit from the local health department is required'],
      ['University of Minnesota (historic guide)', 'A wellpoint should not exceed 25 ft'],
      ['Minnesota Department of Health', 'Owners must return a notification form within 10 days of completing a drive-point well'],
      ['North Dakota DEQ', 'Owner installation allowed only for the owner’s own use; shallow wells in sandy soil are vulnerable']]),
   H('Published cost'),
   P('HomeGuide lists a sand point well at $300–$3,000, delivering up to about 3 gpm, and notes it needs a shallow water table (' + C17 + '). This is a published estimate, not a quote.'),
   H('Why testing matters more'),
   UL('Shallow water is closer to septic systems, fertilizer and runoff.', 'Test for coliform bacteria and nitrate before drinking and at least yearly after.', 'Keep the required setbacks from septic tanks and drain fields.'),
  ], faq_add=[
   Q('How deep can a sand point well go?', 'Illinois says hand-driven wells reach about 30 feet depending on soil.'),
   Q('Do I need a permit for a driven well?', 'Often. Illinois requires a local health department permit; Minnesota requires notification within 10 days.')],
  sources_add=['Illinois Department of Public Health — Driven wells', 'Minnesota Department of Health — Requirements for drive-point wells', 'North Dakota DEQ — Well testing brochure', 'HomeGuide — Well drilling cost']),

 # ---------------- WATER QUALITY ----------------
 'wq-microbiology.dc.html': dict(blocks=[
   H('How the bacteria groups nest'),
   TB(['Group', 'What a positive means'], [
      ['Total coliform', 'A pathway for contamination exists; the group lives in soil and vegetation'],
      ['Fecal coliform', 'Subgroup from warm-blooded animals’ gut'],
      ['E. coli', 'Subgroup of fecal coliform; signals recent fecal contamination'],
      ['Heterotrophic plate count (HPC)', 'General bacteria; no health standard attached'],
      ['Iron and sulfur bacteria', 'Nuisance (stains, odor); tested separately']]),
   P('University of Nebraska–Lincoln explains the nesting: E. coli is part of fecal coliform, which is part of total coliform. Penn State calls an E. coli result much more serious than coliform alone because it points to human or animal waste.'),
   H('Why the indicator approach'),
   P('UGA Extension notes that E. coli comes only from warm-blooded animals, so it is a better sign than total coliform of possible pathogens such as Salmonella, Shigella, Cryptosporidium, Giardia and viruses.'),
   P('Connecticut’s health department adds that iron and sulfur bacteria are not coliform and need their own tests.'),
  ], faq_add=[
   Q('What is the difference between total coliform and E. coli?', 'Total coliform is a broad indicator group; E. coli is a subgroup that signals fecal contamination.'),
   Q('Is a high heterotrophic plate count dangerous?', 'UNL says HPC bacteria have no health standard and do not by themselves indicate a health risk.')],
  sources_add=['University of Nebraska–Lincoln Extension — Drinking water contaminants: bacteria (G1826)', 'Penn State Extension — Coliform bacteria', 'UGA Extension — Bacteria in drinking water (C 858-7)', 'Connecticut DPH — Total coliform bacteria in private wells']),

 'wq-boil-water.dc.html': dict(blocks=[
   H('Flushing when the advisory ends'),
   TB(['Item', 'Typical agency guidance'], [
      ['Cold taps', 'Run each on full for at least 5 minutes (Vermont DEC, King County, North Port, CT DPH)'],
      ['Hot water', 'Run hot taps about 15 minutes for a 40-gal tank, 30 for 80 gal (CT DPH, Maui County)'],
      ['Ice makers', 'Make and discard three batches (CT DPH)'],
      ['Softeners', 'Run a full regeneration cycle (CT DPH, Macomb County)'],
      ['Dishwasher', 'Run empty once on the hottest or sanitize cycle'],
      ['Fridge dispenser', 'Flush at least 5 minutes']]),
   H('Water filters: agencies differ'),
   P('Connecticut’s guidance says household filters are not designed for the bacteria behind most advisories and should be removed and replaced; Pinellas County, Florida says replacement is not needed. Follow your own utility’s notice.'),
   P('Multi-story homes: Oklahoma DEQ suggests starting at the top floor and working down.'),
  ], faq_add=[
   Q('How long should I run water after a boil advisory is lifted?', 'Many agencies say each cold tap for at least 5 minutes, and hot taps about 15 minutes for a 40-gallon heater.'),
   Q('Do I need to replace my filter after a boil advisory?', 'Agencies disagree; Connecticut says replace, Pinellas County says no. Follow your utility.')],
  sources_add=['Connecticut DPH — Boil water notice concluded (residential)', 'Vermont DEC — Flushing premise plumbing after a boil notice', 'Maui County — After a boil water advisory', 'Oklahoma DEQ — What to do after a boil advisory', 'Pinellas County — After a boil water notice is lifted']),

 'wq-sulfate.dc.html': dict(blocks=[
   H('What the federal numbers mean'),
   TB(['Number', 'Meaning'], [
      ['250 mg/L', 'EPA secondary standard (taste); also the taste threshold EPA cites'],
      ['400 mg/L', 'WHO guideline, also taste-based (per 1999 Federal Register notice)'],
      ['500 mg/L', 'Expert panel suggested a health advisory above this level'],
      ['600 mg/L', 'EPA and CDC concluded adverse effects in adults are unlikely below this']]),
   P('The main concern is a laxative effect when someone switches abruptly from low- to high-sulfate water. EPA and CDC singled out infants receiving their first bottles made with tap water, and travelers.'),
   P('EPA has estimated that about 3% of public water systems may have sulfate at 250 mg/L or more; private wells in some regions run higher.'),
   H('Sulfate and hot-water odor'),
   P('NDSU Extension notes that a rotten-egg smell only from the hot tap usually means sulfate in the water is reacting with the heater’s magnesium anode.'),
  ], faq_add=[
   Q('Is sulfate in water dangerous?', 'EPA and CDC concluded adult health effects are unlikely below 600 mg/L; the main risk is a laxative effect, especially for infants.'),
   Q('Why does my hot water smell when sulfate is high?', 'Sulfate can react with a magnesium anode in the water heater to form hydrogen sulfide.')],
  sources_add=['US EPA — Regulatory determination support document for sulfate (2003)', 'Federal Register 64 FR 7028 (1999) — Sulfate study notice', 'US EPA — Sulfate (unregulated contaminants archive)', 'NDSU Extension — Rotten egg odor only from the hot water tap']),

 'wq-asbestos.dc.html': dict(blocks=[
   H('How common asbestos-cement mains are'),
   P('An EPA memo on asbestos-cement (AC) pipe replacement says AC pipe makes up about 15% of North American water mains, roughly 600,000 miles, mostly installed between 1940 and 1980 with a typical life of about 50 years.'),
   P('A 2023 Utah State University survey of water main breaks found cast iron and AC together fell from 41% of installed mains in 2018 to 33% in 2023 as utilities replace them, and that 41% of AC pipe is over 50 years old.'),
   H('What to ask your utility'),
   UL('Does my street have asbestos-cement mains, and is replacement planned?', 'What was the last asbestos result in the Consumer Confidence Report?', 'Are main breaks followed by flushing before service is restored?'),
   P('Asbestos is mostly a concern for utilities with aging AC mains; private wells rarely need this test unless a local source is known.'),
  ], faq_add=[
   Q('How much water pipe is asbestos-cement?', 'EPA estimates about 15% of North American water mains, roughly 600,000 miles.'),
   Q('Should I test my well for asbestos?', 'Usually only if a local source is known; it is mainly a concern with old asbestos-cement mains.')],
  sources_add=['US EPA — Asbestos cement pipe replacement memo (2022)', 'Utah State University — Water main break rates in the USA and Canada (2023)']),

 'wq-cryptosporidium.dc.html': dict(blocks=[
   H('Reading filter labels for Crypto'),
   TB(['Label says', 'Likely to work against Crypto?'], [
      ['Reverse osmosis', 'Yes (CDC)'],
      ['Absolute pore size 1 micron or smaller', 'Yes'],
      ['NSF/ANSI 53 or 58 “cyst reduction” or “cyst removal”', 'Yes'],
      ['Nominal 1 micron', 'Not reliably — an archived CDC guide says some let 20–30% of 1-micron particles through'],
      ['“Carbon filter” or “water purifier” alone', 'Not enough information']]),
   P('CDC explains the difference: an absolute 1-micron rating means every pore is 1 micron or smaller, while a nominal rating is only an average.'),
   H('UV as a barrier'),
   P('Under NSF/ANSI 55, Class A UV systems (40 mJ/cm²) may claim disinfection of Cryptosporidium and Giardia. Crypto’s tough shell makes it highly tolerant of chlorine, which is why filtration or UV matters.'),
  ], faq_add=[
   Q('Do water filters remove Cryptosporidium?', 'Reverse osmosis, absolute 1-micron filters and NSF 53/58 cyst-reduction filters do, per CDC.'),
   Q('Does chlorine kill Crypto?', 'Crypto is highly tolerant of chlorine; boiling, suitable filters or Class A UV are the home barriers.')],
  sources_add=['CDC — About choosing home water filters', 'CDC (archived) — A guide to water filters for Cryptosporidium', 'ANSI — NSF/ANSI 55-2024']),

 # ---------------- PROBLEMS ----------------
 'prob-water-filter-leak.dc.html': dict(blocks=[
   H('Service sequence from whole-house manuals'),
   OL('Turn off the supply and bypass the filter.', 'Relieve pressure with the housing’s release button or a nearby cold faucet.', 'Remove the sump; wash it and check for cracks.', 'Inspect, clean and lightly lubricate the O-ring with the lubricant the maker specifies.', 'Reassemble hand-tight or with the maker’s wrench, then repressurize slowly.'),
   H('Leak pattern and likely cause'),
   TB(['Pattern', 'Likely cause'], [
      ['Drip at the housing seam', 'O-ring out of its groove, dirty or worn'],
      ['Leak at the threads to the head', 'Cracked head or fitting'],
      ['Hairline crack in the sump', 'Age, overtightening, freezing or pressure spikes — replace the housing'],
      ['Leaks only at night or after water heater runs', 'High static pressure or thermal expansion — check with a gauge']]),
   P('Respect the housing’s pressure rating. One whole-house system manual lists a 20–100 psi operating range; 3M’s softener manual also covers adding a pressure-regulating valve where needed.'),
  ], faq_add=[
   Q('Why does my filter housing leak after a cartridge change?', 'Most often the O-ring is out of its groove, dirty or dry. Relieve pressure, reseat and lubricate it.'),
   Q('Can a cracked filter housing be repaired?', 'No — replace it. Tightening a cracked housing can make it fail suddenly.')],
  sources_add=['Home Depot product manuals — Whole-house filter change instructions', '3M — Water softener installation manual']),

 'prob-slow-ro-output.dc.html': dict(blocks=[
   H('Numbers to check'),
   TB(['Check', 'Typical manual value'], [
      ['Tank air pressure, empty', '5–7 psi (Brita, Vitapur); 7–10 psi (iSpring, some others)'],
      ['Tank pressure with permeate pump', '7–8 psi empty; the pump needs about 7 psi to operate (one maker)'],
      ['Feed pressure', 'At least 40 psi; 60+ preferred (SoftPro); Pentair range 40–80'],
      ['Shut-off point', 'Automatic shut-off valve closes at about two-thirds of feed pressure (SoftPro)']]),
   P('Check tank air only when the tank is empty of water — a gauge reading on a full tank is meaningless.'),
   H('Order of checks'),
   OL('Note when pre-filters were last changed.', 'Measure feed pressure at the cold line.', 'Drain the tank and set air pressure to the manual value.', 'Check tubing for kinks and the drain saddle for blockage.', 'If output is still low, the membrane may be fouled — compare TDS in and out.'),
  ], faq_add=[
   Q('What should RO tank pressure be?', 'Many manuals say 5–7 psi with the tank empty; some specify 7–10 psi.'),
   Q('Why does low house pressure slow an RO system?', 'Manuals list 40 psi as a minimum; below that, production and shut-off both suffer.')],
  sources_add=['Brita — RO tank pressure', 'iSpring — RCC7 manual', 'SoftPro — RO install guide', 'Pentair — PRF-RO manual']),

 'prob-water-odor.dc.html': dict(blocks=[
   H('Odors with a known cause'),
   TB(['Odor', 'Common cause', 'Source'], [
      ['Rotten egg, both taps', 'Hydrogen sulfide or sulfur bacteria in the well', 'Minnesota Dept. of Health'],
      ['Rotten egg, hot only', 'Sulfate reacting with the magnesium anode', 'NDSU Extension'],
      ['Musty, with brown tint', 'Iron bacteria', 'Connecticut DPH'],
      ['Fizzing, spitting faucet, worse hot', 'Dissolved gas such as methane', 'Minnesota Dept. of Health'],
      ['Chlorine', 'Disinfectant in city water', 'Utility']]),
   P('EPA’s secondary standard for odor is 3 threshold odor number. Odor is a useful warning, but EPA notes odor-free water is not necessarily safe.'),
   CO('warn', 'If it smells like gas:', 'a sulfur smell near a gas appliance can be the odorant added to natural gas. Leave the house and call the gas company from outside.'),
  ], faq_add=[
   Q('Why does only my hot water smell?', 'Usually sulfate reacting with the water heater’s magnesium anode, per NDSU Extension.'),
   Q('What causes a musty smell in well water?', 'Iron bacteria are a common cause and often come with brownish water.')],
  sources_add=['Minnesota Department of Health — Hydrogen sulfide and sulfur bacteria', 'NDSU Extension — Rotten egg odor only from the hot water tap', 'Connecticut DPH — Total coliform bacteria in private wells', 'Minnesota Department of Health — Methane in well water']),

 'prob-rotten-egg-odor.dc.html': dict(blocks=[
   H('Anode options for a hot-only smell'),
   TB(['Option', 'What sources say'], [
      ['Remove or replace the magnesium anode', 'Minnesota Department of Health lists this; a different material such as aluminum may protect without making the gas'],
      ['Aluminum/zinc anode', 'Water Technology magazine says it often works when no softener is used, but often fails in softened water'],
      ['Disinfect and flush the heater', 'Minnesota Department of Health lists this alongside anode changes']]),
   P('Removing the anode entirely can shorten tank life and may affect the warranty — check the heater manual first.'),
   H('When the well itself is the source'),
   P('If hot and cold both smell, the gas is in the supply. Minnesota Department of Health warns that hydrogen sulfide can build up in well pits and other enclosed spaces — do not enter them without proper safety precautions.'),
   CO('warn', 'Gas leak check:', 'natural gas odorant smells similar. If the smell is strongest near a gas appliance or meter, leave and call the gas company.'),
  ], faq_add=[
   Q('Will an aluminum/zinc anode fix rotten egg hot water?', 'Often, if there is no water softener; in softened water it often does not, per Water Technology.'),
   Q('Is hydrogen sulfide in a well pit dangerous?', 'Yes. Minnesota Department of Health warns against entering enclosed spaces where the gas may collect.')],
  sources_add=['Minnesota Department of Health — Hydrogen sulfide and sulfur bacteria in well water', 'Water Technology — Replacing anodes, getting rid of odor', 'NDSU Extension — Rotten egg odor only from the hot water tap']),

 'prob-pressure-tank-problems.dc.html': dict(blocks=[
   H('Is the tank too small?'),
   P('Pressure tanks are sized so the pump runs long enough each cycle. Many pump makers and installers recommend at least one minute of run time; A.Y. McDonald suggests two minutes for motors above 1½ hp.'),
   TB(['Step', 'Example (our arithmetic)'], [
      ['Pump flow × minimum run time = drawdown needed', '10 gpm × 1 min = 10 gal'],
      ['Drawdown ÷ maker’s multiplier for your switch = tank size', 'Pentair’s WellMate sheet example: 1 gpm × 1 min ÷ 0.35 ≈ 2.86 gal at 20/40']]),
   P('Use your tank maker’s drawdown chart — multipliers differ by pressure setting.'),
   H('Precharge drifts too'),
   P('Pentair notes precharge can rise over time and cut drawdown; Amtrol and Pentair both say set it 2 psi below cut-in with the tank empty. Check it yearly.'),
   CO('warn', 'Safety:', 'turn pump power off before draining a tank. Never exceed the tank’s rated working pressure.'),
  ], faq_add=[
   Q('How do I know if my pressure tank is too small?', 'If the pump runs less than about a minute per cycle, the tank may lack drawdown for that pump.'),
   Q('How is pressure tank size calculated?', 'Pump gpm times minimum run time gives drawdown; divide by the maker’s multiplier for your pressure setting.')],
  sources_add=['Pentair WellMate — In-line pressure tank data sheet', 'A.Y. McDonald — Four factors to sizing a pressure tank', 'Amtrol — Well tank FAQs']),

 'prob-cloudy-water.dc.html': dict(blocks=[
   H('When cloudiness is gas'),
   P('Minnesota’s Department of Health says a sputtering or spitting faucet or gurgling from the well can mean methane or another dissolved gas, and that the problem is often worse at the hot tap because heat releases gas. Fewer than about 1% of Minnesota wells contain methane, mostly in glacial sediments.'),
   TB(['Fact', 'Detail (Minnesota Dept. of Health)'], [
      ['Health from drinking', 'Not known to be a health hazard when ingested'],
      ['Real danger', 'Explosive between about 5% and 14% in air; can displace oxygen in confined spaces'],
      ['Fix', 'Vent well, storage tanks and heaters outdoors; removal usually by aeration']]),
   P('Penn State Extension adds that a vent tube on the well cap can lower dissolved methane, and basement wells are especially risky because gas escapes indoors.'),
   CO('warn', 'If you suspect methane:', 'keep flames and sparks away from well pits and basement wells, ventilate, and have a licensed well contractor and a certified lab test the water.'),
  ], faq_add=[
   Q('Can methane make tap water cloudy?', 'Yes — dissolved gas can make water cloudy and faucets spit, often worse on the hot side.'),
   Q('Is methane in well water dangerous?', 'Not to drink, per Minnesota health officials, but it can explode or displace oxygen in enclosed spaces.')],
  sources_add=['Minnesota Department of Health — Methane in Minnesota well water', 'Penn State Extension — Methane gas and its removal from water wells']),

 'prob-brown-water.dc.html': dict(blocks=[
   H('Numbers behind the color'),
   TB(['Substance', 'EPA secondary level', 'Typical sign'], [
      ['Iron', '0.3 mg/L', 'Orange-brown stains, metallic taste'],
      ['Manganese', '0.05 mg/L', 'Black-brown stains'],
      ['Color', '15 color units', 'Tea-colored water (tannins can cause this)'],
      ['Iron bacteria', 'No standard', 'Brownish tint and musty odor (Connecticut DPH)']]),
   H('City water versus a well'),
   UL('City water, sudden onset: main breaks and hydrant flushing stir up sediment. Run cold water a few minutes and call the utility if it lasts.', 'Well water, steady: test iron, manganese, pH and tannins, plus bacteria.', 'Hot water only: the water heater may hold sediment — flush it per the manual.'),
   P('A lab test should come before any treatment purchase; iron filters, softeners and oxidizing systems each suit different forms and levels of iron.'),
  ], faq_add=[
   Q('What level of iron makes water brown?', 'EPA’s secondary level is 0.3 mg/L; above that, staining and color become common.'),
   Q('Can bacteria make water brown?', 'Yes — iron bacteria can give a brownish tint and musty odor, per Connecticut DPH.')],
  sources_add=['eCFR — 40 CFR 143.3 Secondary maximum contaminant levels', 'Connecticut DPH — Total coliform bacteria in private wells']),
}
