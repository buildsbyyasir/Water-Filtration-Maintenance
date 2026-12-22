# Depth pass 25 (Dec 17, 2026) — 19 pages + 11 tools (tools in tools_guide.py).
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, OL, TB, CO, Q = Z.H, Z.P, Z.UL, Z.OL, Z.TB, Z.CO, Z.Q

C17 = 'checked Dec 17, 2026'
SEPTIC_SAFETY = CO('warn', 'Safety:', 'never open, enter or lean into a septic tank. Sewer gases can kill within minutes. Tank and line work is a job for a septic professional.')

MORE = {
 # ---------------- FILTRATION / TREATMENT ----------------
 'filt-greensand.dc.html': dict(blocks=[
   H('What the media data sheets actually say'),
   P('Clack, which distributes GreensandPlus, and the Inversand data sheet list the same operating window. These are manufacturer figures, not our tests:'),
   TB(['Specification', 'GreensandPlus (manufacturer data)'], [
      ['Raw water pH', '6.2–8.5; water below 6.2 should be raised to about 6.5–6.8 first'],
      ['Service flow', '2–12 gpm per ft² in the Inversand sheet; one distributor sheet suggests 2–5'],
      ['Backwash flow', 'At least 12 gpm per ft² at 55°F'],
      ['Bed', 'About 30 in of GreensandPlus alone, or 15–24 in under an anthracite cap'],
      ['Removes', 'Iron, manganese, hydrogen sulfide; the maker also lists arsenic and radium']]),
   P('The silica-sand core is the difference from older manganese greensand: the maker says it tolerates water low in silica, TDS and hardness, plus higher temperatures and pressure differences.'),
   H('Why backwash flow decides the size'),
   P('Our arithmetic: a 10-inch tank has about 0.55 ft² of bed area, so 12 gpm per ft² means roughly 6.5 gpm of backwash. A 13-inch tank (about 0.92 ft²) needs about 11 gpm. If your well cannot deliver that for the full backwash, the bed never cleans properly. Measure pump flow before choosing a tank size.'),
   H('Oxidant choices'),
   UL('Continuous chlorine feed ahead of the tank (common with GreensandPlus).', 'Intermittent potassium permanganate regeneration.', 'Some manganese-type media prohibit certain oxidants — Clack’s Filter-Ox sheet, for example, forbids hydrogen peroxide. Check the sheet for your exact media.'),
  ], faq_add=[
   Q('What pH does a greensand filter need?', 'GreensandPlus data sheets list a raw-water pH of 6.2 to 8.5; lower pH should be corrected first.'),
   Q('How much backwash flow does greensand need?', 'The manufacturer lists at least 12 gpm per square foot of bed at 55°F — about 6.5 gpm for a 10-inch tank by our arithmetic.')],
  sources_add=['Clack Corporation — GreensandPlus media data sheet', 'Inversand — GreensandPlus technical data', 'Clack Corporation — Filter-Ox data sheet']),

 'tr-specialty-media.dc.html': dict(blocks=[
   H('Match the media to the contaminant'),
   TB(['Contaminant', 'Options named by extension services', 'Watch for'], [
      ['Nitrate', 'Anion exchange, reverse osmosis, distillation (Penn State, Arizona)', 'Sulfate competes on anion resin; boiling raises nitrate'],
      ['Arsenic', 'Iron-based adsorption media, activated alumina, anion exchange, RO (Maryland, UGA)', 'Arsenic III needs pre-oxidation for most methods'],
      ['Radium', 'The GreensandPlus maker lists radium among the contaminants it removes', 'Ask a certified professional how spent media and backwash are handled']]),
   H('Arsenic: why the form matters'),
   P('Well water can hold arsenic III or arsenic V. Health Canada’s technical guidance explains that arsenic III carries no charge at normal pH, so it is removed poorly; oxidizing it to arsenic V first (with chlorine or permanganate, for example) makes removal efficient. University of Maryland Extension notes that activated alumina and anion exchange need this pre-oxidation step.'),
   P('UGA Extension reports that whole-house arsenic media typically lasts 2–3 years and point-of-use media about a year — ask the provider to estimate media life from your test and water use.'),
   H('Nitrate: what not to do'),
   CO('warn', 'Do not boil nitrate water:', 'Penn State and Oregon State extension both warn that boiling does not remove nitrate and concentrates it as water evaporates.'),
   P('After any specialty system goes in, retest the treated water. Several media lose capacity without any change in taste or color.'),
  ], faq_add=[
   Q('What removes nitrate from well water?', 'Anion exchange, reverse osmosis or distillation. Boiling does not and can raise the level.'),
   Q('Why does arsenic treatment need pre-oxidation?', 'Arsenic III is poorly removed by most media; oxidizing it to arsenic V first makes removal efficient.')],
  sources_add=['Penn State Extension — Nitrates in drinking water', 'Oregon State University Extension — Nitrate in your drinking water (EM 9400)', 'University of Maryland Extension — Arsenic water treatment for individual wells', 'UGA Extension — Arsenic treatment (C 996)', 'Health Canada — Arsenic guideline technical document']),

 'filt-freeze-protection.dc.html': dict(blocks=[
   H('Temperature limits in real equipment manuals'),
   P('Manuals state their own limits; these examples show why an unheated garage or crawlspace can void a warranty:'),
   TB(['Manual', 'Cold-side instruction'], [
      ['3M WTS series softeners', 'Protect from freezing; drain the system if temperatures will fall below 33°F'],
      ['3M 3MWTS100', 'Relieve pressure and drain if temperatures will fall below 40°F'],
      ['Watts PWS commercial softener', 'Ambient 34–100°F; do not let the system freeze'],
      ['Fleck 7000SXT valve', 'The unit cannot be subjected to freezing conditions']]),
   H('Practical protection'),
   UL('Install equipment indoors, inside the heated envelope, where the manual allows.', 'Route the drain line and brine overflow to a drain that cannot freeze.', 'For a seasonal home, bypass, relieve pressure and drain housings and tanks before shutting the heat off — following the manual.', 'Do not run untreated well water through a frozen unit after a thaw; inspect housings and valves for cracks first.'),
   CO('info', 'After a freeze:', 'replace cartridges that froze wet and check RO membranes and UV quartz sleeves before use. Cracked plastic can fail days later under pressure.'),
  ], faq_add=[
   Q('Can a water softener be installed in an unheated garage?', 'Only if it never freezes there. Manuals typically require ambient temperatures above about 33–40°F.'),
   Q('What should I do with a filter in a vacant winter home?', 'Bypass it, relieve pressure and drain it as the manual describes before turning off the heat.')],
  sources_add=['3M — WTS series water softener installation manual', 'Watts — PWS commercial softener installation manual', 'Fleck 7000SXT installation instructions']),

 # ---------------- SEPTIC ----------------
 'sep-safe-products.dc.html': dict(blocks=[
   H('Items public agencies say to keep out'),
   P('EPA’s SepticSmart materials, Penn State Extension and the International Code Council list items that should not go down toilets or drains on a septic system:'),
   TB(['Group', 'Examples'], [
      ['Do not flush', 'Wipes (including “flushable”), paper towels, diapers, feminine products, cotton swabs, dental floss, cigarette butts, cat litter'],
      ['Kitchen', 'Fats, oils and grease, coffee grounds, egg shells, food scraps'],
      ['Chemicals', 'Medications, paints, solvents, pesticides and other hazardous products']]),
   H('Medicines'),
   P('Use a drug take-back site. The International Code Council notes that FDA keeps a short “flush list” of medicines that may be flushed only when no take-back option exists; anything not on that list should not be flushed.'),
   H('Cleaners in normal use'),
   UL('Use ordinary household cleaners at label strength; avoid pouring large volumes down the drain at once.', 'Do not treat additives as a substitute for regular inspection and pumping.', 'Spread laundry over the week rather than many loads in one day.'),
   SEPTIC_SAFETY,
  ], faq_add=[
   Q('Are flushable wipes safe for septic systems?', 'Public agencies including EPA’s SepticSmart program list wipes, even “flushable” ones, as items not to flush.'),
   Q('How should I get rid of old medicines if I have a septic tank?', 'Use a take-back program; flush only medicines on FDA’s flush list when no take-back is available.')],
  sources_add=['US EPA — SepticSmart: Be septic smart (bathroom poster)', 'Penn State Extension — What not to flush', 'International Code Council — Private sewage disposal: Flushing out the facts']),

 'sep-disposal-softener.dc.html': dict(blocks=[
   H('What the softener research found'),
   P('The question is not settled by opinion; it was studied. A Water Quality Research Foundation study (2013), run with NOWRA, WQA, NSF and state regulators, concluded that efficiently operated softeners may improve septic tank performance, while inefficient ones may increase solids washed to the drain field. The study was industry-funded and lab-based.'),
   P('WQA’s guidance focuses on one number: the ratio of sodium plus potassium to calcium plus magnesium reaching the tank. Researchers found a ratio above 5 could harm performance; WQA tells installers to keep the predicted ratio at or below 5.'),
   TB(['Keep the ratio low', 'Why'], [
      ['Demand-initiated (metered) regeneration', 'Brine volume follows water use'],
      ['Correct hardness setting', 'Overstated hardness wastes salt'],
      ['Follow local code', 'Some places restrict softener discharge to septic']]),
   H('Using a disposal with a septic tank'),
   P('Disposals add solids, so codes size up. Minnesota’s rule, for example, requires at least 50% more tank capacity when a disposal is installed, and New Mexico State University Extension advises pumping more often in homes that use one.'),
   SEPTIC_SAFETY,
  ], faq_add=[
   Q('Does water softener discharge hurt a septic system?', 'Research for WQA and NOWRA found efficient softeners may help and inefficient ones may push more solids to the drain field. Keep the sodium/potassium to calcium/magnesium ratio at or below 5.'),
   Q('Do I need a bigger septic tank with a garbage disposal?', 'Often. Minnesota, for example, requires at least 50% more capacity.')],
  sources_add=['Water Quality Research Foundation / NOWRA — Changes in septic tank effluent due to water softener use (2013)', 'Water Quality Association — Water softeners and septic systems', 'Minnesota Rules 7080.1930 — Septic tank capacity']),

 'sep-winterizing.dc.html': dict(blocks=[
   H('Where systems freeze'),
   P('University of Minnesota’s septic program names four freeze points: the pipe from house to tank, the septic or pump tank, the pipe to the soil treatment area, and the soil treatment area itself. Lack of snow cover with very cold air is the usual trigger.'),
   TB(['Source', 'Prevention advice'], [
      ['Minnesota Pollution Control Agency', 'Fix leaky fixtures; a slow cold trickle can freeze in the line'],
      ['Minnesota Pollution Control Agency', 'Place 8–12 in of mulch over pipes, tank and soil treatment area'],
      ['NDSU Extension', 'For seasonal use, insulate at least 1 ft deep over the tank, extending 5 ft past its edges'],
      ['NDSU Extension', 'A house sewer less than 4 ft deep without insulation is likely to freeze in a hard winter'],
      ['University of Nebraska–Lincoln', 'Spread warm-water use through the day and week']]),
   H('What not to do'),
   UL('Do not run water continuously to thaw the system.', 'Do not start a fire or use open flame over the system.', 'Do not add antifreeze or chemicals.', 'Keep vehicles, snowmobiles and livestock off the area — compacted snow drives frost deeper.'),
   P('If a system freezes, University of Minnesota advises finding where and why it froze, because the same spot will freeze again unless the cause is corrected.'),
   SEPTIC_SAFETY,
  ], faq_add=[
   Q('How do I keep my septic system from freezing?', 'Keep snow and mulch cover over it, fix dripping fixtures, use warm water regularly and keep traffic off.'),
   Q('Should I leave a faucet dripping to protect the septic system?', 'No. MPCA advises fixing leaky fixtures; a cold trickle can freeze in the line.')],
  sources_add=['University of Minnesota Onsite Sewage Treatment Program — Freezing problems and septic systems', 'Minnesota Pollution Control Agency — Don’t let your septic system freeze', 'NDSU Extension — Precautions can prevent frozen septic systems', 'University of Nebraska–Lincoln Water — Minimizing the impact of winter weather']),

 'sep-tank-materials.dc.html': dict(blocks=[
   H('The trade-off in one table'),
   TB(['Factor', 'Concrete', 'Plastic (polyethylene)', 'Fiberglass'], [
      ['Weight', 'Several tons', 'Light', 'Light'],
      ['Floating when groundwater is high', 'Resists it by weight', 'Can float if empty; may need anchoring', 'Can float if empty; may need anchoring'],
      ['Corrosion', 'Can be attacked by acidic soil or septic gases over time', 'Does not corrode', 'Does not corrode'],
      ['Delivery', 'Needs heavy equipment', 'Easier on tight sites', 'Easier on tight sites']]),
   P('These are general properties described by cost-guide and supplier sites, not test results. Lifespan claims vary widely between sources, so we do not publish one figure.'),
   H('Questions that decide it for your lot'),
   UL('Does your county require or approve only certain tank types?', 'How high does groundwater rise in spring? Ask the designer about anchoring for any lightweight tank.', 'Can a crane or boom truck reach the tank location?', 'Is the exact tank model approved by your state or county?'),
   H('A pumping caution'),
   P('A lightweight tank is most likely to shift when it is pumped empty while the ground is saturated. Ask your pumper whether to schedule outside the wet season.'),
   SEPTIC_SAFETY,
  ], faq_add=[
   Q('Can a plastic septic tank float?', 'Yes. An empty or nearly empty lightweight tank can rise in saturated soil, so designers anchor them where groundwater is high.'),
   Q('Is concrete always better?', 'No. Concrete resists floating, but acidic soil can attack it and it needs heavy equipment. Local code and site conditions decide.')],
  sources_add=['Angi — Concrete vs plastic septic tank', 'HomeServe — Guide to septic tank materials']),

 'sep-landscaping.dc.html': dict(blocks=[
   H('What extension services agree on'),
   TB(['Do', 'Do not'], [
      ['Grow turf grass — the most common recommendation', 'Plant vegetables or edible plants over the field'],
      ['Use shallow-rooted perennials, annuals, groundcovers or native grasses', 'Plant water-loving trees such as willow, birch, poplar, elm or magnolia'],
      ['Carry materials in by hand', 'Drive vehicles or equipment over the field'],
      ['Keep soil depth as installed', 'Add raised beds, plastic, landscape fabric or deep mulch']]),
   P('Sources: UGA, Clemson, Oklahoma State, UF/IFAS, UNH, Michigan State and Washington State extension publications. UGA adds not to rototill deeply, because drain lines can be shallow.'),
   H('How far to keep trees'),
   P('Oklahoma State Extension advises planting aggressive-rooted shrubs at least 15 feet from the drain field, and trees at least 10 feet beyond their expected mature root spread.'),
   H('Why vegetables are discouraged'),
   P('UF/IFAS warns that bacteria or pollutants could reach the food chain, and UGA notes frequent cultivation can damage lines. A county health office in Indiana adds that extra soil or fabric limits air exchange the system needs.'),
   SEPTIC_SAFETY,
  ], faq_add=[
   Q('Can I plant a vegetable garden over my drain field?', 'Extension services advise against it because of contamination risk and digging damage.'),
   Q('How far should trees be from a drain field?', 'Oklahoma State Extension suggests at least 10 feet beyond the tree’s mature root spread.')],
  sources_add=['UGA Extension — Ornamental plantings on septic drainfields (C 1030)', 'Clemson HGIC — Landscaping over septic drain fields', 'Oklahoma State University Extension — Planting on septic system drain fields', 'Michigan State University Extension — What to plant over a septic system', 'Washington State University Extension — Planting over septic drainfields', 'UF/IFAS — SS687 landscaping over septic drain fields', 'UNH Extension — Planting over a leach field']),

 # ---------------- WELLS ----------------
 'well-2wire-3wire.dc.html': dict(blocks=[
   H('Horsepower ranges from the maker'),
   P('Franklin Electric makes many of the 4-inch submersible motors used in North America. Trade and distributor sources report its ranges as:'),
   TB(['Motor type', 'Franklin single-phase range', 'Starting parts'], [
      ['2-wire', '1/3 to 1½ hp', 'Inside the motor (split-phase design, no start capacitor)'],
      ['3-wire', '1/3 to 15 hp', 'Above-ground control box: capacitors, relay, overloads']]),
   P('So a single-phase pump above 1½ hp is a 3-wire installation. Below that, either type may be offered. Wire count excludes the ground wire.'),
   H('Practical differences'),
   UL('A failed start capacitor on a 3-wire system is replaced at the box; on a 2-wire system the pump must be pulled.', 'A 3-wire system has more parts that can fail, but they are reachable.', 'Control boxes must match the motor’s make, horsepower and voltage.', 'If you add a variable-speed drive, check its manual for the motor types it supports.'),
   CO('warn', 'Electrical safety:', 'control boxes and pressure switches carry line voltage and capacitors can hold a charge. Testing and replacement are for a licensed pump installer or electrician.'),
  ], faq_add=[
   Q('What is the largest 2-wire well pump?', 'Franklin Electric’s 2-wire motors run up to 1½ hp; larger single-phase motors are 3-wire.'),
   Q('Does the ground wire count in “2-wire”?', 'No. A 2-wire pump has two power conductors plus a ground.')],
  sources_add=['The Driller — Single-phase electrical components', 'R.C. Worst — 2-wire versus 3-wire well pump motors', 'Franklin Electric — Motor control boxes']),

 'well-shock-chlorination.dc.html': dict(blocks=[
   H('How well it works'),
   P('Penn State Extension studied coliform-contaminated wells and found shock chlorination plus a sanitary well cap removed the bacteria for a year in only 15% of them. It worked best where counts were low (fewer than 10 colonies per 100 mL) and no E. coli was present. UGA Extension adds that it is not the fix for recurring bacteria; the source must be found.'),
   H('Retest schedule (Kentucky guidance)'),
   TB(['When', 'Test'], [
      ['At least 7–10 days after disinfection', 'Bacteria (coliform)'],
      ['2–4 weeks later', 'Bacteria again'],
      ['3–4 months later', 'Bacteria again'],
      ['Ongoing', 'At least twice a year, or sooner after changes']]),
   P('Boil water or use another source until a clean result comes back. Some labs ask for a separate sample to confirm no chlorine is left before testing for bacteria.'),
   H('Arsenic caution'),
   P('UGA Extension reports that chlorination can temporarily release arsenic in some wells. It advises a near-neutral solution, no longer contact than prescribed (12–24 hours), and an arsenic test afterward.'),
   CO('warn', 'Safety:', 'strong chlorine solutions burn skin and eyes and release fumes. Bypass carbon filters and softeners, keep chlorinated water away from the septic system, and follow your health department’s instructions or hire a well professional.'),
  ], faq_add=[
   Q('How long after shock chlorination should I test my well?', 'Kentucky guidance says wait at least 7–10 days, then retest at 2–4 weeks and 3–4 months.'),
   Q('Does shock chlorination fix a well permanently?', 'Not usually. A Penn State study found it cleared bacteria for a year in only 15% of contaminated wells.')],
  sources_add=['Penn State Extension — Shock chlorination of wells and springs', 'Kentucky Department for Public Health — Well disinfection', 'UGA Extension — Disinfecting your well water: shock chlorination (C 858-4)', 'Alberta Health — Shock chlorination of private water wells']),

 'well-sand-silt.dc.html': dict(blocks=[
   H('Common causes and who fixes them'),
   TB(['Cause', 'Clue', 'Usual fix'], [
      ['Pump draws faster than the formation allows', 'Started after a larger pump went in', 'Smaller pump, flow restriction or constant-pressure control — installer decides'],
      ['Pump set too low', 'Sand worst at the start of each cycle', 'Raise the pump'],
      ['Screen or casing damage', 'Sudden increase, coarse grains', 'Well driller repairs or relines'],
      ['New or under-developed well', 'Gradual decline over months', 'Redevelopment by the driller']]),
   P('Wisconsin DNR’s symptom chart lists an improperly developed well among the sources of sand and silt. Boshart and other industry guides list an oversized pump and a pump set too low as the next most common causes.'),
   H('Protect equipment while you wait'),
   UL('A spin-down sediment filter catches heavier grains before cartridges.', 'Softener resin and valves are damaged by sand — install sediment protection ahead of them.', 'Clean faucet aerators and appliance inlet screens.'),
   CO('info', 'Test after a sudden change:', 'a well that suddenly turns gritty or cloudy can also let in surface water. Test for bacteria as well as calling a driller.'),
  ], faq_add=[
   Q('Why is my well suddenly pumping sand?', 'Common causes are a damaged screen, a pump set too low or a pump that draws faster than the well can supply.'),
   Q('Can a filter fix sand in well water?', 'A spin-down or sediment filter protects fixtures, but the cause in the well still needs a driller.')],
  sources_add=['Wisconsin DNR — My water feels sandy or gritty', 'Boshart — Pumping sand from my well', 'Fresh Water Systems — Common well pump problems']),

 'well-decommissioning.dc.html': dict(blocks=[
   H('Who may plug a well depends on the state'),
   TB(['State', 'Rule'], [
      ['Washington', 'Property owners cannot legally decommission a well; a licensed driller must, and a notice of intent goes to Ecology at least 72 hours before work'],
      ['Texas', 'Landowners may plug their own well if they follow state specifications and file a plugging report'],
      ['Iowa', 'Certified well pluggers cannot plug drilled wells; grant-funded plugging needs county approval first and a DNR-certified well contractor']]),
   P('Check with your state well program before any work. The USDA NRCS small-scale guide says to contact the state agency for its plugging requirements first, and notes the main costs are casing and debris removal, fill materials and driller labor.'),
   H('Help with the cost'),
   UL('Iowa’s Private Well Grants program can share plugging costs when approved in advance.', 'Some Texas groundwater conservation districts offer cost sharing.', 'USDA NRCS may provide technical and financial help to landowners.'),
   CO('info', 'About price:', 'we did not find a national homeowner price from a source we could verify (' + C17 + '). Depth, diameter and geology drive the cost, so get a written quote from a licensed contractor.'),
   CO('warn', 'Safety:', 'an open or poorly capped well is a fall hazard for children and animals and a path for contamination. Cover it securely until it is plugged, and never climb into a dug well.'),
  ], faq_add=[
   Q('Can I plug an old well myself?', 'It depends on the state. Texas allows it with a report; Washington requires a licensed driller.'),
   Q('Is there help paying to plug a well?', 'Some states and districts offer cost sharing, such as Iowa’s Private Well Grants; USDA NRCS may also help.')],
  sources_add=['Washington Department of Ecology — Abandoned wells', 'Texas Water Development Board — Plugging abandoned water wells', 'Iowa DNR — Plugging abandoned wells', 'USDA NRCS — Small-scale solutions: abandoned well plugging']),

 'well-precharge.dc.html': dict(blocks=[
   H('Manufacturer settings'),
   P('Amtrol (Well-X-Trol) and Pentair both tell owners to set precharge 2 psi below the pressure switch cut-in, with no water in the tank:'),
   TB(['Pressure switch', 'Precharge (Pentair table)'], [['20/40 psi', '18 psi'], ['30/50 psi', '28 psi'], ['40/60 psi', '38 psi']]),
   P('Pentair adds that precharge can rise over time and cut the water delivered per cycle; if so, reduce it back to 2 psi below cut-in.'),
   H('Reading the result'),
   TB(['What you find', 'Likely meaning'], [
      ['Precharge low', 'Add air to the setting and recheck in a few weeks; Amtrol notes a tank with low or no air may need replacing'],
      ['Air keeps dropping after top-up', 'Leaking air valve or failing bladder'],
      ['Water from the air valve', 'Bladder or diaphragm has likely failed — have the tank checked'],
      ['Pump short-cycles despite correct precharge', 'Tank too small or another fault — call a pump installer']]),
   CO('warn', 'Safety:', 'switch the pump off at the breaker before draining. Never exceed the tank’s rated working pressure, and do not open the pressure switch cover — it carries line voltage.'),
  ], faq_add=[
   Q('What should my pressure tank precharge be?', 'Amtrol and Pentair say 2 psi below the cut-in pressure — 28 psi on a 30/50 switch, 38 psi on 40/60 — measured with the tank empty.'),
   Q('Why must the tank be empty to check precharge?', 'With water in the tank, the gauge reads system pressure, not the air charge.')],
  sources_add=['Amtrol — Well tank FAQs', 'Pentair — Pro-Source pressure tank owner’s manual', 'Amtrol — Well-X-Trol installation and operation instructions']),

 # ---------------- WATER QUALITY ----------------
 'wq-mcl-vs-smcl.dc.html': dict(blocks=[
   H('The secondary standards in the federal rule'),
   P('40 CFR 143.3 lists EPA’s secondary maximum contaminant levels. EPA does not enforce them; they guide public systems on taste, odor, color and staining.'),
   TB(['Contaminant', 'SMCL'], [
      ['Aluminum', '0.05–0.2 mg/L'], ['Chloride', '250 mg/L'], ['Color', '15 color units'], ['Copper', '1.0 mg/L'],
      ['Corrosivity', 'Non-corrosive'], ['Fluoride', '2.0 mg/L'], ['Foaming agents', '0.5 mg/L'], ['Iron', '0.3 mg/L'],
      ['Manganese', '0.05 mg/L'], ['Odor', '3 threshold odor number'], ['pH', '6.5–8.5'], ['Silver', '0.1 mg/L'],
      ['Sulfate', '250 mg/L'], ['Total dissolved solids', '500 mg/L'], ['Zinc', '5 mg/L']]),
   H('Same substance, two numbers'),
   P('Some substances have both kinds of limit. Fluoride has a secondary level of 2.0 mg/L for tooth staining and a separate enforceable primary MCL of 4.0 mg/L. Copper’s 1.0 mg/L secondary level is about taste; its health trigger is the 1.3 mg/L action level under the Lead and Copper Rule.'),
   H('What it means for a private well'),
   UL('Neither kind of limit is enforced on private wells.', 'Use primary MCLs to judge health risk and secondary levels to explain taste, staining and odor.', 'A result above an SMCL is usually a treatment-for-comfort decision, not an emergency.'),
  ], faq_add=[
   Q('How many secondary drinking water standards are there?', 'EPA lists 15 secondary standards in 40 CFR 143.3.'),
   Q('Is an SMCL a health limit?', 'No. EPA says the contaminants are not considered a health risk at the SMCL; the levels address taste, odor and appearance.')],
  sources_add=['eCFR — 40 CFR 143.3 Secondary maximum contaminant levels', 'US EPA — Secondary drinking water standards: guidance for nuisance chemicals']),

 'wq-sample-collection.dc.html': dict(blocks=[
   H('Holding times labs enforce'),
   TB(['Lab or agency', 'Bacteria sample must arrive within'], [
      ['Colorado State Public Health Laboratory', '24 hours, or it is rejected'],
      ['UGA Extension (Agricultural and Environmental Services Lab)', '24 hours; ship Monday–Wednesday only'],
      ['Oregon Health Authority', '30 hours'],
      ['Missouri State Public Health Laboratory', '48 hours'],
      ['Montana Environmental Laboratory', '48 hours']]),
   P('Keep bacteria samples cold but not frozen, out of sunlight, and collect early in the week so the lab is open when the sample arrives.'),
   H('Lead: the first-draw rule'),
   P('Under the Lead and Copper Rule, compliance samples come from a kitchen or bathroom cold tap after water has stood unused for at least 6 hours. Maryland’s form recommends no more than 18 hours, and Ohio EPA says not to flush the line before the stagnation period starts.'),
   H('After shock chlorination'),
   P('Some labs, such as the Community Science Institute in New York, ask for a second container so they can confirm no chlorine remains before testing for bacteria. Residual chlorine can give a falsely clean result.'),
  ], faq_add=[
   Q('How fast must a bacteria water sample reach the lab?', 'Many labs require 24 hours; others allow 30 or 48. Follow your lab’s instructions.'),
   Q('How long should water sit before a lead sample?', 'At least 6 hours under the Lead and Copper Rule; Maryland recommends no more than 18.')],
  sources_add=['Colorado CDPHE — Submitting a water sample to the State Lab', 'UGA Agricultural and Environmental Services Laboratory — Drinking water sampling form', 'Oregon Health Authority — Collecting a water sample', 'Missouri State Public Health Laboratory — Private water sample instructions', 'US EPA — LCRI technical fact sheet: tap monitoring requirements', 'Maryland Department of the Environment — Lead and Copper Rule sample collection form']),

 # ---------------- PROBLEMS ----------------
 'prob-bad-water-taste.dc.html': dict(blocks=[
   H('Match the taste to a test'),
   P('EPA groups its secondary standards by the effect they cause. Standards tied to taste and odor include chloride, copper, foaming agents, iron, manganese, pH, sulfate, threshold odor, total dissolved solids and zinc.'),
   TB(['Taste or smell', 'Test for', 'Secondary level (40 CFR 143.3)'], [
      ['Metallic', 'Iron, manganese, copper, zinc, pH', 'Iron 0.3, manganese 0.05, copper 1.0, zinc 5 mg/L; pH 6.5–8.5'],
      ['Salty or brackish', 'Chloride, sulfate, TDS', 'Chloride 250, sulfate 250, TDS 500 mg/L'],
      ['Bitter or soapy, foaming', 'Foaming agents, pH', 'Foaming agents 0.5 mg/L'],
      ['Chlorine or bleach', 'Free chlorine (city water)', 'Health limit, not secondary: MRDL 4 mg/L']]),
   H('A sudden change matters more than a mild taste'),
   UL('A new metallic taste with blue-green stains can mean corrosive water dissolving copper — test copper and lead.', 'Salty taste in a coastal or road-salted area can signal chloride intrusion.', 'Any new taste in a private well after flooding calls for a bacteria test.'),
   P('Secondary contaminants are not considered a health risk at their SMCLs, but the same test that explains a taste can catch something that is.'),
  ], faq_add=[
   Q('What causes a metallic taste in water?', 'Commonly iron, manganese, copper or zinc, or low pH that dissolves metal from pipes.'),
   Q('What causes salty-tasting water?', 'Usually chloride, sulfate or high total dissolved solids; EPA’s secondary levels are 250, 250 and 500 mg/L.')],
  sources_add=['US EPA — Secondary drinking water standards: guidance for nuisance chemicals', 'eCFR — 40 CFR 143.3']),

 'prob-septic-drainage-problems.dc.html': dict(blocks=[
   H('Sort the problem before calling'),
   TB(['Symptom', 'Points toward', 'Who to call'], [
      ['One slow fixture', 'That fixture’s trap or branch drain', 'Plumber'],
      ['Several fixtures slow, worst at the lowest drain', 'Building sewer or tank inlet', 'Plumber or septic professional'],
      ['Slow drains plus wet, smelly or lush ground over the field', 'Drain field saturated or failing', 'Septic professional'],
      ['Gurgling and backups after heavy rain', 'High groundwater or a saturated field', 'Septic professional'],
      ['Backups in winter with little snow cover', 'Frozen line or tank', 'Septic professional (see winterizing guide)']]),
   H('What you can do today'),
   UL('Cut water use: spread laundry out and fix running toilets and leaky fixtures.', 'Keep cars, sheds and pools off the tank and field.', 'Divert roof and sump water away from the field.', 'Find your last pumping receipt — sludge depth history helps the professional.'),
   CO('warn', 'Do not:', 'use chemical drain openers in quantity, add yeast or additives as a cure, or open the tank yourself.'),
   SEPTIC_SAFETY,
  ], faq_add=[
   Q('Why do my drains slow down after heavy rain?', 'A saturated drain field or high groundwater can stop effluent from soaking in. Cut water use and call a septic professional if it persists.'),
   Q('Can additives fix a slow septic system?', 'Do not rely on them. Have a septic professional find the cause.')],
  sources_add=['US EPA — How to care for your septic system', 'University of Minnesota Onsite Sewage Treatment Program — Seasonal care']),

 'prob-water-filter-clogging.dc.html': dict(blocks=[
   H('Use pressure gauges to decide'),
   P('A gauge before and after a whole-house housing shows how much pressure the cartridge is costing you. Owner’s manuals for several whole-house systems sold at Home Depot suggest replacing filters once pressure has dropped about 10–20 psi from the starting reading; one manual gives 10–12 psi. Your own manual sets the number for your housing.'),
   TB(['Pattern', 'Likely cause', 'Response'], [
      ['Steady slow drop over months', 'Normal loading', 'Replace on schedule'],
      ['Cartridge clogs in weeks', 'Heavy sediment or iron for that micron rating', 'Add a coarser spin-down or larger first stage'],
      ['Orange or black slime on the cartridge', 'Iron or manganese, or iron bacteria', 'Test water; treat the cause'],
      ['Pressure drops right after a change', 'Air lock or wrong cartridge', 'Purge air; confirm part number']]),
   H('Staging prevents early clogging'),
   P('Put the coarsest stage first. A 50- or 100-micron spin-down ahead of a 5-micron cartridge catches sand and grit that would otherwise blind the fine filter quickly.'),
   CO('info', 'Before changing a cartridge:', 'shut the supply, relieve pressure with the release button or a faucet, and check the O-ring. Follow the housing manual.'),
  ], faq_add=[
   Q('When should I change a whole-house filter?', 'Follow the manual; several suggest replacing when pressure has dropped about 10–20 psi from the starting reading.'),
   Q('Why does my sediment filter clog so fast?', 'Usually the water carries more sediment or iron than that micron rating can hold; add a coarser first stage and test the water.')],
  sources_add=['Home Depot product manuals — Whole-house system filter change instructions', 'Pentair PF6 — Owner’s manual']),

 # ---------------- HOME ----------------
 'home-main-sewer-clog.dc.html': dict(blocks=[
   H('Published price ranges'),
   TB(['Service', 'Published range', 'Source (' + C17 + ')'], [
      ['Main sewer clog repair', 'About $376 average; $186–$566 typical', 'Angi'],
      ['Hydro jetting', '$350–$600; about $475 average', 'Angi (2026)'],
      ['Snaking the main line', '$150–$500', 'HomeGuide'],
      ['Sewer camera inspection', '$270–$1,734 normal range', 'Angi'],
      ['After-hours call', '$45–$200 premium on the hourly rate', 'Fixr']]),
   CO('info', 'About the prices:', 'these are national figures from the cost-data sites named, not quotes we collected. A missing cleanout, a long line or roots can raise the bill.'),
   H('Why ask for a camera inspection'),
   P('Angi notes some municipalities require a camera inspection whenever sewer work is done, and a camera shows whether the cause is roots, grease, a sag or a break. Ask for the recording and the distance to any defect.'),
   H('Questions for the contractor'),
   UL('Will you clear from an outside cleanout, or must a toilet be pulled?', 'Is the price for snaking, jetting or both?', 'Is the camera inspection included?', 'If roots return, what repair options exist and what do they cost?'),
  ], faq_add=[
   Q('How much does it cost to clear a main sewer line?', 'Angi lists an average of about $376, with most jobs between $186 and $566 (checked Dec 17, 2026).'),
   Q('How much is a sewer camera inspection?', 'Angi’s normal range is $270–$1,734 (checked Dec 17, 2026).')],
  sources_add=['Angi — Cost to clear a main sewer line clog', 'Angi — Hydro jetting cost', 'Angi — Sewer line camera inspection cost', 'HomeGuide — Main sewer line cleaning cost', 'Fixr — Unclog main sewer line cost']),
}
