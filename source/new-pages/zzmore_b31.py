# Depth pass 31 (Dec 17, 2026) — 15 pages under 700 words + 15 smallest 700–800.
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, OL, TB, CO, Q = Z.H, Z.P, Z.UL, Z.OL, Z.TB, Z.CO, Z.Q

C17 = 'checked Dec 17, 2026'
SEPTIC_SAFETY = CO('warn', 'Safety:', 'never enter or lean into a septic tank. Sewer gases can kill within minutes.')
ELEC = CO('danger', 'Electrical safety:', 'turn off the breaker before opening a pressure switch or control box, or leave electrical work to a licensed pump installer.')

MORE = {
 'filt-freeze-protection.dc.html': dict(blocks=[
   H('What emergency agencies advise'),
   UL('Keep the heat on and set no lower than 55°F, even when away (Red Cross, Maine Emergency Management).', 'Keep the thermostat the same day and night during a cold snap (Consumer Reports).', 'On the coldest nights, let hot and cold water trickle from a faucet on an outside wall (Maine).', 'Indiana’s utility consumer counselor suggests a pencil-size stream, and asking your utility about a billing adjustment for running water.', 'Open sink cabinets so room heat reaches the pipes; move cleaners out of children’s reach first.'),
   P('If a pipe is frozen, shut off the main water valve before thawing it, and warm the pipe with a hair dryer or space heater — never an open flame.'),
  ], faq_add=[
   Q('What temperature should I leave the heat at when I travel in winter?', 'No lower than 55°F, according to the Red Cross.')],
  sources_add=['Maine Emergency Management — Preventing or thawing frozen pipes', 'Indiana OUCC — Preventing frozen pipes', 'Bay County, FL — Protect your pipes']),

 'well-sand-silt.dc.html': dict(blocks=[
   H('The glass test and a centrifugal separator'),
   P('LAKOS, a separator maker, suggests filling a glass and waiting: particles that settle in under about 3 minutes can usually be removed in one pass through a centrifugal separator. The maker states removal of up to 98% of particles 74 microns and larger for quartz sand.'),
   UL('Install the separator between the pump and the pressure tank, with the check valve between pump and separator (LAKOS manual).', 'Purge the collected sand regularly; an automatic purge valve can do it.', 'Finer silt that stays suspended needs a cartridge filter after the separator.'),
   P('A separator protects the plumbing, not the pump. If sand is new, ask a contractor whether the screen or casing has failed.'),
  ], faq_add=[
   Q('Will a sand separator protect my well pump?', 'No — it sits after the pump. It protects the tank and plumbing; sand at the pump is a well problem.')],
  sources_add=['LAKOS — SandMaster separators (maker data)', 'LAKOS — SandMaster installation instructions']),

 'sep-landscaping.dc.html': dict(blocks=[
   H('Mound systems need extra care'),
   P('EPA says native grasses and ground covers are the most appropriate planting over a drain field. University of Minnesota Extension adds guidance for mounds: keep topsoil on the mound between 6 and 30 inches, use minimal tilling when planting, and establish cover quickly to limit erosion.'),
   UL('Do not add deep fill or raised beds over trenches.', 'Water new plantings lightly — the field already receives household water.', 'Keep access ports visible for pumping and inspection.'),
  ], faq_add=[
   Q('What should I plant over a septic mound?', 'Grasses and ground covers; Minnesota Extension advises minimal tilling and quick cover to limit erosion.')],
  sources_add=['US EPA — How to care for your septic system', 'University of Minnesota Extension — Landscaping septic systems']),

 'sep-safe-products.dc.html': dict(blocks=[
   H('Simple rules from agencies'),
   UL('Washington DOH sums it up as “pee, poo and paper” — nothing else down the toilet.', 'Alabama Extension lists coffee grounds, wipes, diapers, tissues, feminine products and cigarette butts as items that do not decompose.', 'Missouri Extension notes excessive drain cleaners and antiseptic products are more likely to disrupt a system than a water softener.', 'Arizona Extension suggests minimal amounts of mild cleaners, used only as needed.'),
   P('Normal household cleaning in normal amounts is not the issue; heavy, repeated use of disinfectants and drain openers is.'),
  ], faq_add=[
   Q('Can I flush “flushable” wipes into a septic tank?', 'Agencies advise against it; only human waste and toilet paper should go down the toilet.')],
  sources_add=['Washington DOH — Signs of failure (LOSS fact sheet)', 'Alabama Cooperative Extension — ANR-790-3.2.3', 'University of Missouri Extension — Do water softeners hurt septic tanks?', 'University of Arizona Extension — Antibacterial products in septic systems']),

 'wq-mcl-vs-smcl.dc.html': dict(blocks=[
   H('When a “guideline” becomes a rule'),
   UL('EPA does not enforce secondary levels, but states may adopt them as enforceable standards (EPA).', 'Florida, for example, publishes the secondary list as allowed levels for its systems.', 'Fluoride is a special case: even though its 2.0 mg/L secondary level is not federally enforced, EPA requires a special public notice when it is exceeded.'),
   P('Florida DEP notes no adverse health effects are generally associated with secondary contaminants at their listed levels, though health implications may exist at much higher concentrations.'),
  ], faq_add=[
   Q('Are secondary standards ever enforced?', 'Not federally, but states may adopt them as enforceable standards, and fluoride above 2.0 mg/L triggers a special notice.')],
  sources_add=['US EPA — Secondary drinking water standards: guidance for nuisance chemicals', 'Florida DEP — Secondary drinking water standards', '40 CFR 143.3']),

 'sep-disposal-softener.dc.html': dict(blocks=[
   H('Disposal loads, in numbers'),
   P('An EPA technical fact sheet reports that in-sink disposals raise septic tank loads of BOD by 20–65%, suspended solids by 40–90%, and fats, oils and grease by 70–150%. Alabama Extension advises yearly inspection and pumping, or more often, if you keep a disposer.'),
   H('Softener brine: the research disagrees'),
   P('A Water Quality Association summary of 1970s NSF and University of Wisconsin studies concluded softener discharge did not harm septic performance. A later WaterWorld article argues those studies did not test real septic tanks and reports field observations of slime layers in trenches receiving brine. Madera County, California advises checking with your local agency before sending softener backwash to a septic tank.'),
  ], faq_add=[
   Q('Is softener brine bad for a septic system?', 'Studies disagree; follow your local health department’s rule.')],
  sources_add=['US EPA — Onsite wastewater technology fact sheet (garbage disposals, via Miami County, IN)', 'Alabama Cooperative Extension — ANR-790-3.2.3', 'Water Quality Association — Softener brine disposal in septic systems (2019)', 'WaterWorld — Water softener discharges do harm septic systems', 'Madera County — Septic system care']),

 'well-2wire-3wire.dc.html': dict(blocks=[
   H('What the maker says about control boxes'),
   P('Franklin Electric’s catalog says its two-wire motors have starting components built in and need no control box. For three-wire single-phase motors, Franklin warns that running without a control box, or with the wrong one, can cause motor failure and voids the warranty.'),
   UL('Match the control box to the motor brand, voltage and horsepower on the nameplate.', 'Franklin lists built-in lightning arrestors on its single-phase motors; surge protection at the panel still helps.', 'Record the motor and box model numbers for future service.'),
   ELEC,
  ], faq_add=[
   Q('Can I use any control box with a 3-wire pump?', 'No. Franklin warns the wrong box can cause motor failure and void the warranty.')],
  sources_add=['Franklin Electric — Motors, drives and controls catalog', 'Franklin Electric — Single-phase 3-wire control boxes']),

 'well-decommissioning.dc.html': dict(blocks=[
   H('Cost-share examples (' + C17 + ')'),
   TB(['Program', 'What it offers (as published)'], [
      ['Wisconsin DNR well abandonment grant', 'Pays eligible materials and labor; the well must be filled by a licensed driller or pump installer first'],
      ['Southeast Minnesota (10 counties)', '50% cost-share up to $1,000 per well in vulnerable areas'],
      ['Story County, Iowa', 'Up to $500 per well; contact the county before plugging'],
      ['Some Texas groundwater districts (2018 survey)', 'For example, up to $1,500 per well in one district; half up to $300 in another']]),
   P('Minnesota law requires unused wells to be sealed by a licensed contractor, or kept under a yearly maintenance permit. Iowa lets owners plug their own wells only if they do all the work themselves.'),
  ], faq_add=[
   Q('Is there help paying to seal an old well?', 'Some states and counties offer cost-share; check your state well program and county health department.')],
  sources_add=['Wisconsin DNR — Well abandonment grants', 'Minnesota Legacy — SE MN well sealing program', 'Story County, Iowa — Plugging abandoned wells', 'Texas Groundwater Protection Committee — GCD plugging programs (2018)', 'Hennepin County — Well sealing cost-share', 'Iowa DNR — Well plugging']),

 'well-precharge.dc.html': dict(blocks=[
   H('Why a wrong precharge shows up as short cycling'),
   P('InspectAPedia names loss of air in the pressure tank as the most common cause of a pump turning on and off rapidly. A tank that feels heavy, or water spitting from the air valve, points to a waterlogged tank or failed bladder rather than low precharge.'),
   P('Our arithmetic: if drawdown falls to 1 gallon and a faucet runs at 5 gpm, the pump restarts about every 12 seconds. Restoring the right precharge — or replacing a failed tank — brings drawdown back toward the tank’s rating.'),
   ELEC,
  ], faq_add=[
   Q('Can low precharge make my pump cycle fast?', 'Yes. Lost air is the most common cause of short cycling, according to InspectAPedia.')],
  sources_add=['InspectAPedia — Water pump short cycling causes']),

 'sep-tank-materials.dc.html': dict(blocks=[
   H('Groundwater, floating and traffic'),
   UL('EPA warns not to pump a tank during flooded or saturated conditions; an empty tank can try to float out of the ground.', 'One plastic tank maker’s Massachusetts approval says not to install the tank where outside water rises above the outlet, and not in vehicle traffic areas.', 'Prefabricated tanks are tested to IAPMO/ANSI Z1000, which covers structural requirements.'),
   P('Ask your installer how the chosen tank is anchored or ballasted on your lot, and what the maker says about pumping it fully empty.'),
   SEPTIC_SAFETY,
  ], faq_add=[
   Q('Can a plastic septic tank float?', 'Yes, if empty in high groundwater. EPA advises against pumping during saturated conditions.')],
  sources_add=['US EPA — Septic systems: what to do after the flood', 'Massachusetts DEP — Infiltrator polyolefin tank approval', 'IAPMO R&T — Z1000 test report (Virginia DOH)']),

 'filt-greensand.dc.html': dict(blocks=[
   H('Sizing by “iron equivalent” (maker formula)'),
   P('A GreensandPlus brochure sizes continuous-regeneration systems by iron equivalent: Fe + 2 × Mn + 0.5 × H₂S. Our arithmetic: 3 mg/L iron, 0.5 mg/L manganese and 1 mg/L hydrogen sulfide give 3 + 1 + 0.5 = 4.5 mg/L iron equivalent.'),
   UL('GreensandPlus lists a pH range of 6.2–8.5; water below 6.2 should be raised to about 6.5–6.8 first.', 'Backwash needs at least 12 gpm per square foot of bed at 55°F — the main reason tank size matters.', 'One manganese greensand data sheet lists practical limits of 15 ppm iron or manganese and 5 ppm hydrogen sulfide.'),
   CO('warn', 'Safety:', 'potassium permanganate and chlorine regenerants are strong oxidizers. Wear gloves and eye protection and follow the label.'),
  ], faq_add=[
   Q('How is a greensand filter sized?', 'Makers use an iron equivalent that weights manganese and sulfide, then size the bed for service and backwash flow.')],
  sources_add=['Inversand — GreensandPlus technical data', 'GreensandPlus filter systems brochure', 'Manganese greensand data sheet']),

 'sep-winterizing.dc.html': dict(blocks=[
   H('Extra insulation ideas from extension'),
   UL('University of Minnesota: put foam board designed for burial, 1–3 inches thick, over the tank under the soil cover.', 'Minnesota: insulate under or over the manhole cover each fall, since a raised manhole loses heat.', 'NDSU: new systems on bare soil commonly freeze the first year; cover bare soil thickly.', 'NDSU: more than 12 inches of snow gives significant frost protection; a snow fence can trap snow over the tank.'),
   P('MPCA cautions that if a system is already frozen, adding mulch now delays spring thawing.'),
   SEPTIC_SAFETY,
  ], faq_add=[
   Q('Should I add straw if my septic is already frozen?', 'No. MPCA says mulch added to a frozen system delays thawing.')],
  sources_add=['University of Minnesota — Seasonal care for septic systems', 'NDSU Extension — Precautions can prevent frozen septic systems', 'MPCA — Septic tank freeze protection']),

 'tr-specialty-media.dc.html': dict(blocks=[
   H('Which oxidizers convert arsenic III'),
   TB(['Effective (Health Canada, EPA)', 'Not effective (EPA)'], [['Chlorine', 'Chloramine'], ['Potassium permanganate', 'Chlorine dioxide'], ['Ozone', 'UV light'], ['Ferric chloride, hydrogen peroxide', '—']]),
   P('The Water Quality Association adds that water treated only with monochloramine will not completely convert arsenic III to V. Because most removal methods work far better on arsenic V, ask your installer how oxidation is handled before buying arsenic media.'),
  ], faq_add=[
   Q('Does city chloramine convert arsenic to the removable form?', 'Not completely, according to the Water Quality Association.')],
  sources_add=['Health Canada — Guideline technical document: arsenic', 'US EPA — The Arsenic Rule seminar transcript (2004)', 'Water Quality Association — Arsenic fact sheet']),

 'prob-septic-drainage-problems.dc.html': dict(blocks=[
   H('Common causes Washington’s health department lists'),
   UL('A clogged pipe from the house to the tank makes drains run very slowly.', 'Vehicles or animals can crush the line; roots can block older pipes.', 'A saturated drain field — from heavy water use or flooding — can push sewage back toward the house.'),
   P('EPA warns not to pump a tank while the drain field is flooded or saturated; it is only a temporary fix and an empty tank can shift. Cut water use until the ground drains, then call a professional.'),
   SEPTIC_SAFETY,
  ], faq_add=[
   Q('Should I pump my tank when the yard is flooded?', 'No. EPA advises against pumping during saturated conditions.')],
  sources_add=['Washington DOH — Signs of septic failure', 'US EPA — Septic systems: what to do after the flood']),

 'prob-septic-warning-signs.dc.html': dict(blocks=[
   H('Signs you might not connect to the septic system'),
   UL('Bright green, spongy grass over the tank or field, even in dry weather (EPA, Washington DOH).', 'Algae blooms in a nearby pond or lake.', 'High nitrate or coliform results in your own or a neighbor’s well.', 'Gurgling in the plumbing.'),
   P('Washington DOH notes a responsible owner watches for these signs regardless of system age; a quick response can save money and prevent illness.'),
  ], faq_add=[
   Q('Can a septic problem show up in my well test?', 'Yes. High nitrate or coliform in a well is one of the warning signs agencies list.')],
  sources_add=['US EPA — Resolving septic system malfunctions', 'Washington DOH — Signs of septic failure']),

 'well-contractor.dc.html': dict(blocks=[
   H('NGWA certification levels'),
   TB(['Designation', 'What it shows'], [['Certified Well Driller (CWD)', 'Passed a general drilling exam and at least one specialized exam'], ['Certified Pump Installer (CPI)', 'Passed a water systems exam and at least one specialized pump exam'], ['Master Ground Water Contractor (MGWC)', 'Highest level; more testing and at least five years’ full-time experience']]),
   P('NGWA certifies individuals, not companies, so ask who will actually do the work. Many state licensing programs use the same exams. Iowa, for example, certifies well drillers, pump installers and well pluggers separately.'),
  ], faq_add=[
   Q('Is NGWA certification the same as a state license?', 'No. It is voluntary and for individuals; check your state license too.')],
  sources_add=['NGWA — Contractor certification FAQs', 'NGWA — Certification exams', 'Iowa DNR — Well contractor certification']),

 'prob-bad-water-taste.dc.html': dict(blocks=[
   H('Tastes EPA links to secondary levels'),
   TB(['Taste', 'Possible cause', 'EPA secondary level'], [['Salty', 'Chloride, sulfate or total dissolved solids', '250, 250 and 500 mg/L'], ['Metallic', 'Copper, iron, manganese or zinc', '1.0, 0.3, 0.05 and 5 mg/L'], ['Bitter', 'Low pH', 'Below 6.5']]),
   P('These levels are about taste and staining, not safety. A sudden change in taste is still a reason to test, because it can signal a new problem with the well or plumbing.'),
  ], faq_add=[
   Q('Why does my water taste metallic?', 'Often copper, iron, manganese or zinc above EPA’s taste levels; low pH can make copper worse.')],
  sources_add=['US EPA — Secondary drinking water standards', '40 CFR 143.3']),

 'prob-water-filter-clogging.dc.html': dict(blocks=[
   H('Heavy sand? Take it out before the cartridge'),
   P('If particles settle to the bottom of a glass within about 3 minutes, a centrifugal separator ahead of the cartridge can remove most of them, according to LAKOS, which makes separators. The maker states up to 98% removal of quartz sand 74 microns and larger.'),
   UL('Fit the separator between pump and pressure tank, as the maker directs.', 'Keep a cartridge after it for fine silt.', 'Track the pressure drop across the cartridge to see the improvement.'),
  ], faq_add=[
   Q('My sediment filter clogs in days. What helps?', 'Remove heavy sand first with a separator or a coarser prefilter, then use a finer cartridge.')],
  sources_add=['LAKOS — Residential filtration (maker data)']),

 'wq-microbiology.dc.html': dict(blocks=[
   H('Reading the result line'),
   TB(['Report wording', 'Meaning (University of Washington fact sheet)'], [['Satisfactory, absent, non-detect (ND), 0 CFU/100 mL', 'Safe to drink for coliform and E. coli'], ['Present, positive or any count', 'Not safe to drink until fixed and retested']]),
   P('The same sheet advises retesting first, because a sample bottle is easy to contaminate. Minnesota’s health department says water with E. coli present must not be used for drinking or food preparation.'),
  ], faq_add=[
   Q('What does “absent” on a bacteria test mean?', 'No coliform or E. coli was detected in the sample.')],
  sources_add=['University of Washington PNASH — Understanding your well water report', 'Minnesota Department of Health — Coliform bacteria']),

 'sep-find-tank.dc.html': dict(blocks=[
   H('Make next time easier'),
   UL('NC State Extension recommends risers over the tank if it is buried 6 inches or deeper.', 'University of Minnesota notes proper pumping is done through the manhole, which is more than 20 inches across — not a small inspection pipe.', 'Sketch the lid locations with measurements from two fixed points, such as house corners.'),
   SEPTIC_SAFETY,
  ], faq_add=[
   Q('Should I install risers on my septic tank?', 'NC State recommends them when the tank is buried 6 inches or deeper.')],
  sources_add=['NC State Extension — Septic system owner’s guide', 'University of Minnesota — Seasonal care']),

 'prob-slow-ro-output.dc.html': dict(blocks=[
   H('What “normal” looks like'),
   TB(['Check', 'Typical value (maker manuals and sellers)'], [['Feed pressure', 'At least 40 psi; some sellers cite 60–80 psi as best'], ['Empty-tank air', 'About 5–7 psi'], ['Tank refill time', 'Roughly 2–4 hours from empty (seller guidance)'], ['Membrane rejection', 'Replace below about 80%']]),
   P('Systems with a permeate pump may need the tank at about 7 psi before the pump runs, per one maker’s instructions. Follow your own unit’s manual where it differs.'),
  ], faq_add=[
   Q('How long should an RO tank take to refill?', 'Roughly 2–4 hours from empty, according to seller guidance; low pressure makes it slower.')],
  sources_add=['Vitapur VRO manual — Tank pressure', 'Fresh Water Systems — Permeate pump instructions', 'Ampac — RO troubleshooting (seller guidance)']),

 'home-tankless-water-heaters.dc.html': dict(blocks=[
   H('Hard water shortens the interval'),
   P('Rheem advises flushing or descaling about every six months in hard-water areas. A. O. Smith’s maintenance list for water heaters also includes testing the relief valve and checking the venting system.'),
   UL('Use the isolation valves installed with the heater to descale.', 'Clean the inlet screen at each descale.', 'Have gas models’ combustion and venting checked by a professional.'),
   CO('danger', 'Safety:', 'turn off gas and power before service. If you smell gas, leave the house and call the gas utility.'),
  ], faq_add=[
   Q('How often should a tankless heater be descaled?', 'At least as often as the maker says; Rheem suggests about every six months in hard water.')],
  sources_add=['Rheem — How often to flush your water heater', 'A. O. Smith — Water heater maintenance']),

 'filt-ro-installation.dc.html': dict(blocks=[
   H('Check house pressure before installing'),
   P('One RO manual requires at least 40 psi incoming pressure and suggests a booster pump below that. At the other end, the International Plumbing Code (604.8) requires a pressure-reducing valve meeting ASSE 1003 or CSA B356 when static pressure exceeds 80 psi.'),
   UL('A gauge on an outdoor faucet gives a quick static reading.', 'Between about 40 and 80 psi suits most under-sink RO units.', 'Above 80 psi, fix house pressure first; it protects the RO tank and fittings too.'),
  ], faq_add=[
   Q('What water pressure does an RO system need?', 'Many manuals call for at least 40 psi; above 80 psi, code requires a pressure-reducing valve.')],
  sources_add=['Vitapur VRO manual', 'International Plumbing Code 604.8 (ICC)']),

 'prob-water-filter-leak.dc.html': dict(blocks=[
   H('Housing limits that cause leaks'),
   P('A Boshart housing guide lists 100 psi maximum for blue housings and 60 psi for clear ones, with a 39–125°F temperature range. Clear housings on high-pressure city water, or any housing near a water heater, can crack or weep.'),
   UL('Check house pressure; above 80 psi, IPC 604.8 calls for a pressure-reducing valve.', 'Use the pressure-relief button on the filter head before opening.', 'Keep housings away from heat sources and freezing areas.'),
  ], faq_add=[
   Q('Why did my clear filter housing crack?', 'Clear housings often have lower pressure ratings; one guide lists 60 psi versus 100 psi for blue.')],
  sources_add=['Boshart — Filter housing selection guide', 'International Plumbing Code 604.8 (ICC)']),

 'well-pump-restart.dc.html': dict(blocks=[
   H('Protection devices worth asking about'),
   UL('Franklin lists Pumptec products for single-phase motors to protect against dry running.', 'Three-wire motors need the correct control box; the wrong one can cause motor failure (Franklin).', 'InspectAPedia notes a pump that runs nonstop can mean a leak, a falling water level, or a pump too large for the well.'),
   ELEC,
  ], faq_add=[
   Q('How do I protect a pump from running dry?', 'Ask about a dry-run protection device suited to your motor, such as the ones Franklin lists.')],
  sources_add=['Franklin Electric — Motors, drives and controls catalog', 'InspectAPedia — Pump runs on']),

 'sep-types-of-systems.dc.html': dict(blocks=[
   H('Mechanical parts change the upkeep'),
   P('EPA says alternative systems with float switches, pumps or other mechanical parts should be inspected more often, generally once a year, and that a service contract is important. EPA also links to each state’s list of approved advanced treatment technologies.'),
   UL('Ask which products your state has approved before choosing.', 'Budget for the yearly service contract.', 'Keep the alarm panel accessible and test it as directed.'),
  ], faq_add=[
   Q('How often should an aerobic or pump system be inspected?', 'EPA says generally once a year.')],
  sources_add=['US EPA — How to care for your septic system', 'US EPA — Advanced technology for onsite treatment']),

 'well-shock-chlorination.dc.html': dict(blocks=[
   H('Bleach details that matter'),
   UL('Use plain, unscented bleach; Ohio State warns against fresh-scent or detergent bleach.', 'University of Florida notes bleach weakens in the bottle — use one less than three months old — and splashless bleach may hold only 1–5% sodium hypochlorite.', 'Ontario’s well rule targets 50–200 mg/L free chlorine left at least 12 hours.', 'Ohio State advises sending flushed chlorinated water away from the septic system and lawn.'),
   P('Clark County, Washington suggests a cartridge filter afterward, because iron or sulfur bacteria loosened by chlorine can clog fixtures.'),
   CO('warn', 'Safety:', 'turn off pump power before opening the well, wear eye protection, and never mix bleach with other cleaners.'),
  ], faq_add=[
   Q('Can I use scented bleach to shock a well?', 'No. Ohio State advises plain bleach only.')],
  sources_add=['Ohio State University Extension — AEX-318 Shock chlorination of wells', 'University of Florida IFAS — SS700', 'Ontario — Well disinfection requirements', 'Clark County, WA — Testing and disinfecting a well']),

 'home-pressure-reducing-valves.dc.html': dict(blocks=[
   H('What code requires'),
   P('The International Plumbing Code (604.8) requires a pressure-reducing valve meeting ASSE 1003 or CSA B356, with a strainer, where static pressure in the building exceeds 80 psi. Lines to outdoor faucets and hydrants are exempt. Illinois’s plumbing code also calls for a strainer with a by-pass relief valve.'),
   UL('Measure static pressure with nothing running.', 'Set the valve to the pressure your plumber recommends, below 80 psi.', 'Check the strainer when pressure slowly drops.'),
  ], faq_add=[
   Q('When is a pressure-reducing valve required?', 'Under IPC 604.8, when static building pressure exceeds 80 psi.')],
  sources_add=['International Plumbing Code 604.8 (ICC)', 'Illinois Plumbing Code 890.1210']),

 'well-drop-pipe.dc.html': dict(blocks=[
   H('Where sources agree and differ'),
   UL('Franklin manuals: put a check valve within 25 feet of the pump, below the drawdown level, if the pump has none built in.', 'Iowa rule 567-49.15: a check valve within 20 feet of the pump for most installations.', 'Spacing above that varies: Flomatic and The Driller say every 200 feet; an older Franklin manual says every 100 feet for deep settings.', 'Franklin: a torque arrestor just above the pump keeps the cable from chafing when the pipe twists at startup.'),
   P('Follow the pump maker’s manual and your state rule; ask the installer to write down how many check valves were used and at what depths.'),
  ], faq_add=[
   Q('How many check valves should a deep well have?', 'Sources differ — often one every 100 to 200 feet; follow your pump maker and state rule.')],
  sources_add=['Franklin Electric — Submersible pumps owner’s manual', 'Iowa Administrative Code 567-49.15', 'Flomatic — Submersible check valve instructions', 'The Driller — Check valves for submersible installations']),

 'prob-water-odor.dc.html': dict(blocks=[
   H('Odor has a number too'),
   P('EPA’s secondary standard for odor is 3 threshold odor number (TON), a measure of how much the water must be diluted before the smell disappears. It is a nuisance guideline, not a health limit.'),
   UL('A sudden new odor in well water is a reason to test for bacteria.', 'After shock chlorination, Clark County suggests a cartridge filter to catch iron or sulfur bacteria loosened from pipes.', 'Odor only from hot water usually points to the water heater.'),
  ], faq_add=[
   Q('Is there a standard for water odor?', 'EPA’s secondary level is 3 threshold odor number; it is not enforced.')],
  sources_add=['40 CFR 143.3', 'Clark County, WA — Testing and disinfecting a well']),
}

EXTRA = {
 'filt-freeze-protection.dc.html': [UL('In a two-story house, Indiana’s counselor suggests a second small stream from an upstairs faucet.', 'If supply lines run through the garage, keep the garage door closed (Red Cross guidance via insurers).', 'Drain sprinkler and pool supply lines before winter as the installer directs.', 'Add insulation to attics, basements and crawl spaces where pipes run.')],
 'well-sand-silt.dc.html': [P('Separators work on density. Rain Bird describes its separators as removing particles with a specific gravity of 2 or more, and LAKOS notes that denser particles are removed at even finer sizes. Fit the purge valve directly below the separator, before any elbows, as the maker directs.')],
 'sep-landscaping.dc.html': [P('If you mulch a field for winter insulation, the Leech Lake Band’s Minnesota guidance (from University of Minnesota Extension) says remove it in spring so grass can grow back. EPA’s “Shield Your Field” tip video covers protecting the drain field year-round.')],
 'sep-safe-products.dc.html': [P('Georgia’s health department warns that chemical additives containing acids, solvents or strong caustics can upset the tank’s basic job of settling solids, and some are prohibited in Georgia. Washington DOH adds that dumping RV or boat waste into a home system fills the tank with solids faster.')],
 'wq-mcl-vs-smcl.dc.html': [P('EPA notes that public water systems test for secondary contaminants on a voluntary basis, so your utility’s report may not list them. On a private well, add pH, iron, manganese, chloride and total dissolved solids to your test if taste, color or staining bothers you.')],
 'tr-specialty-media.dc.html': [P('The Water Quality Association lists arsenic options for whole-house use — iron oxide or hydroxide media, activated alumina, anion exchange and manganese greensand — and for a single tap, reverse osmosis and distillation as well. It points buyers to products certified under NSF 53, 58 or 62, or WQA S-200, for arsenic reduction.')],
}
EXTRA_SRC = {
 'well-sand-silt.dc.html': ['Rain Bird — IMS series sand separators'],
 'sep-landscaping.dc.html': ['Leech Lake Band of Ojibwe — Septic system care (University of Minnesota Extension)'],
 'sep-safe-products.dc.html': ['Georgia DPH — Septic additives advisory', 'Washington DOH — Inspect your system'],
 'tr-specialty-media.dc.html': [],
}
for _k, _b in EXTRA.items():
    MORE[_k]['blocks'] = MORE[_k]['blocks'] + _b
    MORE[_k]['sources_add'] = MORE[_k]['sources_add'] + EXTRA_SRC.get(_k, [])
