# Depth pass 23 (Dec 17, 2026) — 28 pages + 2 tools (tools in tools_guide.py).
# Each addition answers something searchers of the page's keyword look for and the page did not yet cover.
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, OL, TB, CO, Q = Z.H, Z.P, Z.UL, Z.OL, Z.TB, Z.CO, Z.Q

C17 = 'checked Dec 17, 2026'
def NOTE(extra='Site, access and permits change the total.'):
    return CO('info', 'About the prices:', 'figures are published by the sources named (' + C17 + '), not quotes we collected. ' + extra)

MORE = {
 # ---------------- WELLS ----------------
 'well-tank-replacement.dc.html': dict(blocks=[
   H('Set the air charge to match your pressure switch'),
   P('Amtrol, which makes Well-X-Trol tanks, says the pre-charge should be 2 psi below the pressure switch’s cut-in setting, measured with the tank empty of water:'),
   TB(['Pressure switch (cut-in / cut-out)', 'Tank pre-charge (Amtrol)'], [['20 / 40 psi', '18 psi'], ['30 / 50 psi', '28 psi'], ['40 / 60 psi', '38 psi'], ['50 / 70 psi', '48 psi']]),
   P('A new tank often arrives pre-charged for a different switch setting, so it must be checked and adjusted before it goes into service. Amtrol’s manuals warn that re-pressurizing an old tank that may be corroded inside can cause it to rupture — leave that to a well professional.'),
   H('What replacement costs'),
   TB(['Item', 'Published range', 'Source'], [
      ['Tank replacement (typical)', '$300 – $700', 'Angi'], ['Tank plus professional installation', '$800 – $1,500; average about $1,000', 'HomeGuide'],
      ['Labor alone', '$125 – $200', 'Angi']]),
   NOTE('Bigger tanks, tight well pits and replacing the switch, gauge and tank tee at the same time add cost.'),
  ], faq_add=[
   Q('What should a well pressure tank be set at?', 'Amtrol says 2 psi below the pressure switch cut-in, with the tank empty — 38 psi for a 40/60 switch.'),
   Q('How much does it cost to replace a well pressure tank?', 'Angi lists $300 to $700 typically; HomeGuide puts tank plus professional installation at $800 to $1,500 (' + C17 + ').')],
  sources_add=['Amtrol — Well tank support FAQ (pre-charge 2 psi below cut-in)', 'Angi — Well pressure tank replacement cost', 'HomeGuide — Cost to replace a well pressure tank']),

 'well-submersible-vs-jet.dc.html': dict(blocks=[
   H('Cost and reliability side by side'),
   TB(['', 'Jet pump', 'Submersible pump'], [
      ['Pump price (Angi)', '$400 – $1,200', '$400 – $2,000'],
      ['Priming', 'Can lose prime and stop working', 'Self-priming — sits in the water'],
      ['Noise', 'Above ground, audible', 'Quieter; in the well'],
      ['Service', 'Easy to reach', 'Pump, pipe and cable must be pulled from the well']]),
   P('Angi puts a new well pump at about $1,330 to $5,300 including installation, depending on size and type, and notes submersibles are generally considered more reliable and quieter. Switching from a jet pump to a submersible may also need new pipework in the well.'),
   NOTE('Well depth and pump horsepower drive the total.'),
   H('When a jet pump still makes sense'),
   UL('A shallow well or cistern where the water is close to the surface.', 'A pump that must sit outside the well for access.', 'Replacing a working jet system like-for-like where the well and piping suit it.'),
  ], faq_add=[
   Q('Is a submersible pump better than a jet pump?', 'For most drilled wells, yes: Angi notes submersibles are generally more reliable and quieter, and they do not lose prime. Jet pumps suit shallow wells.'),
   Q('How much does a submersible well pump cost?', 'Angi lists the pump at $400 to $2,000 and a complete installed job at about $1,330 to $5,300 (' + C17 + ').')],
  sources_add=['Angi — Cost to install or replace a well pump (submersible vs jet)']),

 'well-cap-wellhead.dc.html': dict(blocks=[
   H('How high must the casing be?'),
   P('Most state well codes require the casing to end at least 12 inches above the ground (or the well-house floor). Examples:'),
   UL('Minnesota: at least 12 inches above ground, a slab or a well-house floor, with a screened vent pointing down.', 'Michigan and North Carolina (wells built after July 1, 1993): at least 12 inches above the land surface.',
      'Wisconsin: at least 12 inches above final grade, and at least 2 feet above the regional flood elevation in floodplains.', 'Oklahoma (Water Systems Council state-code database): at least 3 feet above the 100-year flood elevation in a floodplain.'),
   P('Penn State Extension lists a casing at least 12 inches above ground as one of five basic features of a sanitary well, even though Pennsylvania does not regulate private well construction.'),
   H('If your casing is too short or buried'),
   UL('Buried or below-grade casings let surface water and insects reach the well — have a licensed well contractor extend the casing.', 'Do not mound soil around a short casing; it hides the problem and can trap water.',
      'Test for bacteria after any casing or cap work.'),
  ], faq_add=[
   Q('How high should a well casing stick out of the ground?', 'Most state codes require at least 12 inches above the ground surface, and more in floodplains.'),
   Q('Can I bury my well cap?', 'No. Codes require the casing above grade so surface water cannot enter; a buried well should be extended by a licensed contractor.')],
  sources_add=['Minnesota Department of Health — Wellhead requirements', 'Michigan Admin. Code R 325.10817 — Top of well casing', '15A NC Admin Code 18A .1721', 'Wisconsin Admin. Code NR 812.12 — Final casing height',
               'Water Systems Council — State well codes database', 'Penn State Extension — Five parts of sanitary water well construction']),

 'well-artesian.dc.html': dict(blocks=[
   H('Uncontrolled flow is the owner’s problem'),
   P('Several states make the owner responsible for controlling a flowing well. Idaho law declares a flowing artesian well that is not capped or fitted with a device to control its flow a common nuisance, and its owner guilty of a misdemeanor. California’s Water Code treats an uncapped artesian well that cannot readily stop its flow as a public nuisance.'),
   P('The Minnesota Department of Health warns that uncontrolled flows can erode land, cause subsidence, damage structures and waste groundwater — and once flow is uncontrolled it can be hard or impossible to regain control. Minnesota requires wells in flowing conditions to be built so they can stop all flow.'),
   H('What owners should do'),
   UL('Keep the control valve or cap in working order and know where it is.', 'Protect the wellhead from freezing.', 'Call a licensed well contractor if water leaks around the outside of the casing — NRCS standards require a licensed contractor for any work on an existing flowing well.',
      'Test the water like any other well; flowing water is not automatically clean.'),
  ], faq_add=[
   Q('Can I let my artesian well flow all the time?', 'Usually not. Many states require flowing wells to be capped or fitted with a device to control the flow; check your state’s rules.'),
   Q('Is artesian well water safer?', 'Not automatically. Test it for bacteria and other contaminants like any private well.')],
  sources_add=['Idaho Code 42-1601 — Artesian wells', 'Minnesota Department of Health — Flowing wells', 'Minnesota DNR — Flowing wells fact sheet', 'USDA NRCS Practice Standard 352 — Controlling existing flowing well']),

 # ---------------- WATER QUALITY ----------------
 'wq-surface-water.dc.html': dict(blocks=[
   H('Why surface water gets more treatment'),
   P('EPA’s Surface Water Treatment Rules apply to public water systems that use surface water or groundwater under the direct influence of surface water (GWUDI). They require most of those systems to filter and disinfect. Systems using protected groundwater fall under the separate Ground Water Rule instead.'),
   TB(['', 'Surface water', 'Groundwater'], [
      ['Exposure', 'Runoff, wildlife, algae, temperature swings', 'Filtered by soil and rock; changes slowly'],
      ['Typical treatment', 'Filtration and disinfection', 'Varies; may need disinfection, and some sources need iron or hardness treatment'],
      ['Common complaints', 'Earthy taste in algae season, chlorine taste', 'Hardness, iron, manganese, sulfur smell']]),
   H('Where does your water come from?'),
   UL('City water: your Consumer Confidence Report names the source.', 'Private well: groundwater — but a shallow or poorly sealed well near a pond or stream can behave like surface water; test for bacteria after heavy rain.', 'Springs and dug wells are more vulnerable than drilled wells.'),
  ], faq_add=[
   Q('Is groundwater safer than surface water?', 'Groundwater is usually better protected, but it can still carry bacteria, nitrate, arsenic and other contaminants. Surface water used by utilities must be filtered and disinfected.'),
   Q('What is groundwater under the influence of surface water?', 'A groundwater source that responds quickly to surface conditions; EPA treats it like surface water for treatment rules.')],
  sources_add=['US EPA — Surface Water Treatment Rules', 'US EPA — Ground Water Rule']),

 'wq-find-lab.dc.html': dict(blocks=[
   H('Timing matters: holding times'),
   P('Labs can only start some tests within a set time after you collect the sample. Federal rules give public water systems 30 hours from collection to the start of a coliform bacteria test, and Wisconsin DNR lists 48 hours for nitrate and nitrite. Montana State University notes there is no hold-time rule for private well samples, but results from samples held well past 30 hours may be less reliable.'),
   UL('Collect bacteria samples early in the week so they do not sit in the mail over a weekend.', 'Ask the lab whether to keep the sample cold and how to ship it.', 'Check the “collected” and “received” times on your report.'),
   H('Is the lab certified for your test?'),
   P('EPA’s coliform rule requires public systems to use a lab certified for each method used. For a private well, ask the lab which of its drinking-water methods are state-certified — a lab can be certified for bacteria but not for, say, PFAS or uranium.'),
  ], faq_add=[
   Q('How long can a water sample sit before testing?', 'For public systems, coliform tests must start within 30 hours of collection; nitrate often has 48 hours. Ask your lab about its limits.'),
   Q('Does the lab need to be certified for each test?', 'Certification is by method. Ask which of your tests the lab is state-certified to run.')],
  sources_add=['40 CFR 141 Subpart Y (Revised Total Coliform Rule) — 30-hour holding time', 'Wisconsin DNR — Sample hold times and shipping advice', 'Montana State University Well Educated — Testing for bacteria', 'US EPA — RTCR methods table']),

 'wq-manganese.dc.html': dict(blocks=[
   H('How the guideline numbers compare'),
   TB(['Value', 'Level', 'Who sets it'], [
      ['Secondary standard (taste, staining)', '0.05 mg/L', 'US EPA'],
      ['Lifetime health advisory', '0.3 mg/L', 'US EPA (2004)'],
      ['Infants under 6 months', 'Not above 0.3 mg/L for more than 10 days a year', 'US EPA, as summarized by Maine CDC'],
      ['Maximum acceptable concentration', '0.12 mg/L', 'Health Canada (2019)'],
      ['Aesthetic objective', '0.02 mg/L', 'Health Canada']]),
   P('Health Canada based its limit on formula-fed infants, the most sensitive group. Some states advise lower values for infants; Montana DEQ cites Minnesota’s infant guidance of 0.1 mg/L.'),
   H('If you have an infant'),
   UL('Test before using well water for formula.', 'If manganese is above guidance, use another water source for formula and ask your pediatrician.', 'Point-of-use RO or a well-designed whole-house system can reduce it; retest after treatment.'),
  ], faq_add=[
   Q('What level of manganese is safe in drinking water?', 'EPA’s lifetime health advisory is 0.3 mg/L; Health Canada’s limit is 0.12 mg/L. Infants need extra care.'),
   Q('Can I make baby formula with water that has manganese?', 'EPA advises infants under 6 months should not get water above 0.3 mg/L for more than 10 days a year; ask your pediatrician and test first.')],
  sources_add=['Health Canada — Guidelines for Canadian drinking water quality: Manganese (2019)', 'Maine CDC — Manganese in drinking water Q&A', 'Montana DEQ — Manganese fact sheet']),

 'prob-yellow-water.dc.html': dict(blocks=[
   H('Yellow water from a city supply'),
   P('Utilities say temporary yellow or brown water usually follows hydrant flushing, a main break or nearby work that stirs up sediment. Their advice is similar:'),
   OL('Run a cold tap — ideally the one nearest your meter — for a few minutes (Seattle says three minutes; Massachusetts DEP says up to 15).', 'If it does not clear, stop and wait an hour or two before trying again; running water nonstop does not clear it faster (Portland).',
      'Avoid hot water and laundry until it runs clear, so sediment does not enter the water heater or stain clothes.', 'Do not flush through a tap with a filter attached.', 'Once clear, run every cold tap for a minute or two. If it still will not clear, call the utility.'),
   H('Hot water only?'),
   P('If only hot water is yellow, the water heater is the likely source (Richmond Department of Public Utilities). Flushing sediment from the heater is routine maintenance; on a well, test for iron and tannins.'),
  ], faq_add=[
   Q('Is yellow water safe to drink after hydrant flushing?', 'Utilities say it is usually not harmful; some, such as Madison Water Utility, recommend not drinking or cooking with it until it runs clear.'),
   Q('Why is only my hot water yellow?', 'Usually sediment or corrosion in the water heater.')],
  sources_add=['Portland Water Bureau — Discolored water', 'Seattle Public Utilities — Fire hydrant inspections and discolored water', 'Massachusetts DEP — Water main flushing FAQ', 'Richmond Department of Public Utilities — Discolored water causes and solutions', 'Madison Water Utility — Discolored water']),

 # ---------------- FILTRATION ----------------
 'tr-sediment-filtration.dc.html': dict(blocks=[
   H('Use gauges to know when to change it'),
   P('The USDA Forest Service water guide recommends pressure gauges before and after a filter: replace or backwash when the inlet reading is much higher than the outlet reading. Makers set their own limits:'),
   TB(['Source', 'Change-out point'], [
      ['Pentair Everpure (foodservice)', 'Outlet reads 15 – 20 psi lower than when the filter was new'],
      ['Boshart (well supply maker)', 'About 5 – 7 psi difference across the filter'],
      ['3M (high-flow series)', 'No later than 6 or 12 months, or sooner if flow, taste or odor changes']]),
   P('The differences show why your own filter’s manual governs. A pressure drop of zero is a warning too — it can mean the cartridge is bypassing or the seal has failed.'),
   H('Before carbon, RO or UV'),
   UL('Put sediment filtration first so finer stages last longer.', 'UV makers require low turbidity; a sediment stage helps meet it.', 'On a well, size for the pump’s full flow, not the average.'),
  ], faq_add=[
   Q('When should I replace a sediment filter?', 'When the pressure drop across it reaches the maker’s limit, or at the time limit in the manual, whichever comes first.'),
   Q('Why put pressure gauges on a filter?', 'Comparing inlet and outlet pressure shows how clogged the cartridge is.')],
  sources_add=['USDA Forest Service — Water guide: filtration (differential pressure)', 'Pentair Everpure — Foodservice FAQs', 'Boshart — Using pressure drop to time cartridge changes', '3M — High flow series cartridge change-out instructions']),

 'filt-cartridge-replacement.dc.html': dict(blocks=[
   H('Change by time, gallons or pressure — whichever comes first'),
   UL('Time: many makers set a maximum regardless of use; 3M’s high-flow instructions say no later than every 6 or 12 months.', 'Gallons: compare your use with the rated capacity on the cartridge.',
      'Pressure: fit gauges before and after the housing and change at the drop the maker specifies.', 'Change early if flow, taste or odor changes.'),
   H('After the change'),
   UL('Flush new carbon cartridges before use — Everpure’s manual says five minutes at full flow.', 'Inspect the housing O-ring; Pentair says replace it if it is torn, cut or flat instead of round.',
      'Write the date and gallon reading on the housing or a log.', 'Check for drips again after an hour.'),
  ], faq_add=[
   Q('Do I need to flush a new water filter?', 'Usually yes for carbon cartridges; Everpure, for example, says five minutes at full flow. Follow your cartridge’s instructions.'),
   Q('Should I replace the O-ring?', 'Pentair says to replace it if it is torn, cut or flattened; lubricate it with the grease the maker specifies.')],
  sources_add=['3M — High flow series cartridge change-out instructions', 'Everpure QC71 manual — Cartridge change determination', 'Pentair — Frequently asked questions (O-ring inspection)']),

 'filt-ro-membranes-tanks.dc.html': dict(blocks=[
   H('Typical replacement intervals'),
   TB(['Part', 'Interval', 'Source'], [
      ['Pre- and post-filters', 'Annually', 'Home Master owner’s manual'],
      ['Membrane', 'Every 3 – 5 years, or sooner if needed', 'Home Master owner’s manual'],
      ['Sediment / carbon prefilters', '3 – 6 months / 6 – 12 months', 'Ferguson trade guide'],
      ['Membrane', '2 – 3 years', 'Ferguson trade guide'],
      ['Tank sanitizing and air check', 'Annually (7 psi in that manual)', 'Home Master owner’s manual']]),
   P('The spread is real: intervals depend on feed water, chlorine, hardness and how much water you make. Use your own model’s manual and a TDS meter to decide.'),
   H('Sanitizing safely'),
   P('Follow the maker’s sanitizing steps and product exactly, wear gloves, and flush thoroughly afterward. Never mix cleaning chemicals.'),
  ], faq_add=[
   Q('How often should an RO membrane be replaced?', 'Manuals vary — Home Master says 3 to 5 years, some trade guides 2 to 3 years. Rising TDS at the RO tap is the best sign.'),
   Q('Do I need to sanitize my RO tank?', 'Many manuals call for yearly sanitizing when filters are changed.')],
  sources_add=['Home Master RO owner’s manual (maintenance schedule)', 'Ferguson — Water filter maintenance (trade guide)']),

 'filt-countertop-ro.dc.html': dict(blocks=[
   H('What the efficiency number means'),
   P('NSF/ANSI 58 tests RO systems for TDS reduction and sets how makers may state recovery and efficiency — the share of incoming water that ends up as drinking water. EPA’s WaterSense specification for point-of-use RO (November 2024) requires at least 30% efficiency for systems with a tank, and treats recovery as the efficiency rating for systems without a tank.'),
   UL('Look for the efficiency or recovery percentage on the box or performance data sheet.', 'Under NSF/ANSI 58, a stated rating may not be higher than the tested value.', 'WaterSense-labelled models must also print the efficiency rating.'),
   H('Day-to-day tips'),
   UL('Empty the wastewater tank promptly and rinse it so it does not grow slime.', 'Use cold tap water unless the manual allows warm.', 'Keep the unit away from heat and direct sun.', 'Replace filters on the indicator or schedule even if the water tastes fine.'),
  ], faq_add=[
   Q('How much water does a countertop RO waste?', 'Check the efficiency or recovery rating. EPA WaterSense requires at least 30% for labelled point-of-use RO systems.'),
   Q('Is countertop RO certified like under-sink RO?', 'It can be. Look for NSF/ANSI 58 certification of the exact model.')],
  sources_add=['US EPA WaterSense — Specification for point-of-use reverse osmosis systems (Nov 2024)', 'NSF — NSF/ANSI 58 reverse osmosis drinking water treatment systems']),

 'filt-kdf.dc.html': dict(blocks=[
   H('Hot water and KDF'),
   P('KDF’s maker publishes its own lab results showing that its media removed more chlorine at normal shower temperatures (about 103 – 105 °F) than at cooler ones (82 – 84 °F) in the shower filter tested. Treat these as manufacturer data, not independent certification.'),
   UL('For a shower filter, the claim that matters is certification of the complete product to NSF/ANSI 177 for free chlorine.', 'Check the product’s operating temperature range; one KDF shower filter maker lists 40 – 120 °F.',
      '“Chlorine” and “chloramine” are different; ask for evidence of chloramine reduction if your utility uses it.'),
   H('Where KDF falls short'),
   UL('It is not a disinfectant and does not make unsafe water safe.', 'It does not soften water.', 'Claims about skin or hair are not part of any certification.'),
  ], faq_add=[
   Q('Does KDF work in hot water?', 'The maker’s own tests show its media removing chlorine in hot shower water. Look for NSF/ANSI 177 certification of the specific filter.'),
   Q('Does KDF remove chloramine?', 'Do not assume so. Ask for documentation that the specific product reduces chloramine.')],
  sources_add=['KDF Fluid Treatment — Lab test results for chlorine removal in hot water (manufacturer data)', 'Multipure — Aquashower specifications (operating temperature)']),

 'filt-birm.dc.html': dict(blocks=[
   H('Sizing numbers from the data sheet'),
   TB(['Parameter', 'Clack Birm data sheet'], [
      ['Bed depth', '30 – 36 in'], ['Freeboard', 'At least 50% of bed depth'], ['Service flow', '3.5 – 5 gpm per sq ft'],
      ['Backwash rate (regular Birm)', '10 – 12 gpm per sq ft'], ['Backwash bed expansion', '20 – 40% of bed depth']]),
   P('Backwash rate is the usual limit at home. A WQA technical article works through the arithmetic: a 30-inch tank is needed for 20 gpm at 5 gpm per square foot. One distributor’s table shows a 10 × 54 inch tank needs about 4.5 gpm of backwash at 40 °F — check that your pump can supply it.'),
   H('Signs Birm is not working'),
   UL('Iron returns soon after backwash: check pH, oxygen and backwash flow against the data sheet.', 'Sulfur smell: Birm is not for hydrogen sulfide — a different media is needed.'),
  ], faq_add=[
   Q('How much backwash flow does Birm need?', 'Clack lists 10 to 12 gpm per square foot of bed area for regular Birm.'),
   Q('How deep should a Birm bed be?', 'Clack lists 30 to 36 inches with at least 50% freeboard.')],
  sources_add=['Clack Corporation — Birm data sheet', 'Water Quality Association — Numbers don’t lie (media filter sizing)']),

 'filt-pfas.dc.html': dict(blocks=[
   H('What a PFAS claim on a filter means now'),
   UL('NSF says a filter must reduce PFAS below 20 parts per trillion to make its PFAS reduction claim.', 'NSF lowered the combined total PFAS claim limit from 70 ppt to 20 ppt and added PFHpA, PFHxS, PFNA and PFBS to a “Total PFAS” claim.',
      'The 2025 edition of NSF/ANSI 53 updated the PFOA and PFOS effluent limits to align with EPA’s MCLs.', 'Claims apply to NSF/ANSI 53 (carbon, anion exchange) and NSF/ANSI 58 (reverse osmosis).'),
   P('Because standards changed, an older certificate may cover an older limit. Check the listing date and the exact claim on the certifier’s website.'),
   H('Practical steps'),
   OL('Test first — public water customers can check the utility’s report; well owners need a certified lab.', 'Choose a product listed for the specific PFAS you need to reduce.', 'Replace cartridges on schedule — PFAS breakthrough is not visible or tasteable.', 'Some states publish lists of certified point-of-use units, such as Pennsylvania DEP’s list.'),
  ], faq_add=[
   Q('How do I know a filter removes PFAS?', 'Look for NSF/ANSI 53 or 58 certification for PFOA/PFOS or total PFAS on the certifier’s listing for the exact model.'),
   Q('Do older PFAS certifications still count?', 'Check the listing. Standards were updated, so the claim limit on an older certificate may differ.')],
  sources_add=['NSF — PFOA and PFOS in drinking water (claim below 20 ppt)', 'NSF — Forever chemicals: advancement of filtration standards', 'ANSI blog — NSF/ANSI 53-2025 changes', 'Pennsylvania DEP — Point-of-use devices certified for PFAS reduction (Nov 2025)']),

 'filt-acid-neutralizer.dc.html': dict(blocks=[
   H('When a neutralizer is not enough'),
   P('The Extension drinking water resource notes that neutralizing filters raise hardness and can reduce water pressure because water must pass through finely ground media, while soda ash or sodium hydroxide injection can treat water with pH as low as 4 without adding hardness. Equipment suppliers commonly suggest a calcite and magnesium oxide blend or chemical feed when pH is below about 6.'),
   H('Keeping it working'),
   UL('Check the media level regularly and top up as the maker directs — the media dissolves as it works.', 'Test pH at a tap after the neutralizer a few times a year.',
      'Retest lead and copper after installation to confirm corrosion has slowed.', 'If hardness rises enough to cause scale, a softener may be added after the neutralizer.'),
   H('Signs it needs attention'),
   UL('Blue-green stains coming back.', 'Low pH readings after the tank.', 'Pressure drop through the tank (media packed or fouled).'),
  ], faq_add=[
   Q('How often do you add calcite to a neutralizer?', 'It depends on pH and water use; check the media level regularly and follow the maker’s guidance.'),
   Q('Will an acid neutralizer make my water hard?', 'Yes, somewhat — calcite adds calcium as it dissolves. Soda ash injection does not.')],
  sources_add=['Extension Foundation — Drinking water treatment: pH adjustment']),

 'soft-parts.dc.html': dict(blocks=[
   H('Which part, which symptom'),
   TB(['Symptom', 'Part usually involved'], [
      ['Hard water, salt level not dropping', 'Injector or brine line clogged; salt bridge'],
      ['Water running to drain constantly', 'Valve seals and spacers or piston'],
      ['Brine tank overfilling', 'Brine valve, float or refill control'],
      ['Resin beads at faucets', 'Distributor or underdrain'],
      ['Blank or erratic display', 'Control board, transformer or power supply']]),
   H('What repairs cost'),
   TB(['Repair', 'Published range', 'Source'], [
      ['Typical softener repair', '$150 – $600; average about $430', 'HomeGuide'],
      ['Control head or timer replacement', '$150 – $600', 'Modernize'],
      ['Resin replacement', '$200 – $400', 'HomeGuide']]),
   NOTE('Older or discontinued valves can cost more to repair.'),
  ], faq_add=[
   Q('What parts of a water softener can be replaced?', 'Most residential valves have replaceable seals, pistons, injectors and boards; resin, floats and brine valves can also be replaced.'),
   Q('How much does it cost to fix a water softener?', 'HomeGuide lists $150 to $600 for typical repairs (' + C17 + ').')],
  sources_add=['HomeGuide — Water softener repair cost', 'Modernize — Water softener repair cost']),

 'filt-brine-tank.dc.html': dict(blocks=[
   H('Salt type and cleaning'),
   TB(['Salt', 'Residue in the tank'], [
      ['Evaporated pellets', 'Least insoluble material; leaves the least residue (Culligan)'],
      ['Solar salt', 'May contain more insoluble minerals than evaporated salt'],
      ['Rock salt', 'Most insoluble matter; Cargill recommends it only if you are willing to clean the brine tank routinely']]),
   P('If you see sludge at the bottom of the tank, the salt type is often why. Switching to a higher-purity salt can cut how often the tank needs cleaning.'),
   H('Simple monthly check'),
   UL('Lift the lid and look at the salt level and whether it is moving down.', 'Press gently on the salt with a broom handle to check for a hard bridge.', 'Look for standing water higher than normal for your model.', 'Keep the lid on to keep debris out.'),
  ], faq_add=[
   Q('Can I use rock salt in a water softener?', 'It works, but Cargill recommends it only if you are willing to clean the brine tank routinely because of its insoluble matter.'),
   Q('How do I prevent salt bridges?', 'Avoid overfilling, keep the area dry and check the salt monthly.')],
  sources_add=['Cargill — Water softener salt FAQ', 'Culligan — What is the best water softener salt']),

 'filt-bath-filters.dc.html': dict(blocks=[
   H('Vitamin C: the bath option utilities mention'),
   P('The San Francisco Public Utilities Commission has said vitamin C (ascorbic acid) can neutralize both chlorine and chloramine for bathing, and that a 1,000 mg tablet will neutralize chloramine in an average bathtub. The USDA Forest Service reports that 1 gram of ascorbic acid neutralizes 1 mg/L of chlorine in 100 gallons, and the reaction is fast.'),
   UL('It works in still water like a bath, not a flowing shower.', 'Once dissolved, vitamin C degrades within a day or two, according to the Forest Service.',
      'SFPUC does not recommend removing disinfectant from drinking water.'),
   H('Choosing a bath filter'),
   UL('Check that it fits your tub spout.', 'Look for certification of the claim (NSF/ANSI 177 covers shower filters for free chlorine).', 'Replace media on schedule; it cannot show you when it is spent.'),
  ], faq_add=[
   Q('Does vitamin C remove chlorine from bath water?', 'Yes. SFPUC says a 1,000 mg vitamin C tablet neutralizes chloramine in an average bathtub.'),
   Q('Do bath filters remove chloramine?', 'Many are tested only for free chlorine; ask for evidence of chloramine reduction.')],
  sources_add=['San Francisco Public Utilities Commission — Chloramine removal Q&A (vitamin C for bathing)', 'USDA Forest Service — Using vitamin C to neutralize chlorine in water systems']),

 # ---------------- SEPTIC ----------------
 'sep-drain-field-failure.dc.html': dict(blocks=[
   H('Why fields fail'),
   P('The National Small Flows Clearinghouse (West Virginia University) names hydraulic and biological overloading as the two most common causes. Too much water, or too many solids and organic load, thickens the biomat until the soil cannot accept effluent. Other causes include heavy rain, roots and vehicles crushing pipes.'),
   UL('Hydraulic overload: leaks, running toilets, roof drains plumbed into the system, more people than the design (Washington DOH).', 'Solids carry-over: missed pumping, broken outlet baffles (Virginia Extension).', 'Seasonal failure: often points to wet weather and high groundwater.'),
   H('Resting and alternating fields'),
   P('Where a second field exists, switching between them lets the resting field’s biomat break down and regain some permeability. When a clogged field is replaced, keeping it as an alternate can help. Alternating requires a diversion valve and must be part of a permitted design.'),
   H('What repair costs'),
   TB(['Job', 'Published range', 'Source'], [['Repair or rejuvenation', '$1,000 – $5,000', 'HomeGuide'], ['Replacement', '$3,000 – $15,000', 'HomeGuide']]),
   NOTE(),
  ], faq_add=[
   Q('What causes a drain field to fail?', 'Most often too much water or too many solids reaching the field; roots, vehicles and wet weather also contribute.'),
   Q('Can a failed drain field recover?', 'Sometimes, with reduced water use, resting or an alternate field; a professional must diagnose the cause first.')],
  sources_add=['National Small Flows Clearinghouse — Drainfield rehabilitation; Alternating drainfields', 'Virginia Cooperative Extension SPES-379 — What happens if my septic system fails', 'Washington DOH — Onsite sewage system hydraulic overloading', 'HomeGuide — Drain or leach field replacement cost']),

 'sep-rv-septic.dc.html': dict(blocks=[
   H('What the agencies say about RV chemicals'),
   UL('EPA Region 9 warns that formaldehyde, an active ingredient in some RV deodorizers, can kill the bacteria a septic system needs, so the system cannot treat waste.', 'University of Arizona Extension notes most RV products either mask odor or kill bacteria, and some contain very toxic chemicals such as formaldehyde.',
      'Washington DOH encourages RV owners not to use any chemicals in holding tanks.'),
   H('If you must dump at home'),
   UL('Skip formaldehyde products for the trip home.', 'Dump into a cleanout upstream of the septic tank, never past the tank toward the field.', 'Dump small loads, not several tanks at once.',
      'Ask your septic professional whether your system can take it.', 'Never dump on the ground.'),
  ], faq_add=[
   Q('Can RV chemicals hurt my septic system?', 'Yes. EPA warns formaldehyde-based deodorizers can kill the bacteria a septic system needs.'),
   Q('Where should I connect an RV dump at home?', 'Upstream of the septic tank, through a cleanout — never between the tank and the drain field.')],
  sources_add=['US EPA Region 9 — RV wastewater (EPA 909-F-99-002)', 'University of Arizona Extension AZ1233 — RV holding-tank treatments and deodorizers', 'Washington DOH — Septic systems and RVs (337-135)']),

 'sep-effluent-filter.dc.html': dict(blocks=[
   H('How often to clean it'),
   TB(['Source', 'Guidance'], [
      ['Penn State Extension', 'Clean every 1 – 3 years depending on system size and use; not a substitute for inspection and pumping'],
      ['Branchburg Township (NJ) Health Department', 'Inspect every year; clean at least whenever the tank is pumped'],
      ['Alabama Public Health', 'Have a licensed technician clean the tank and filter every 3 – 5 years']]),
   P('The ranges differ because use differs. A filter that clogs every few months may be telling you about grease, wipes or high water use upstream.'),
   CO('warn', 'Safety:', 'cleaning means opening the tank. Do not lean into or enter a septic tank; sewer gases can kill. Many owners have the pumper clean the filter at each pumping.'),
   H('Adding a filter to an older tank'),
   P('Alabama Public Health suggests installing an effluent filter the next time the tank is pumped. Check that your local permit office allows it and that the filter fits the outlet tee.'),
  ], faq_add=[
   Q('How often should a septic effluent filter be cleaned?', 'Penn State says every 1 to 3 years depending on use; many health departments say at least whenever the tank is pumped.'),
   Q('Can I add an effluent filter to an existing tank?', 'Often yes, at the next pumping; check local rules and fit.')],
  sources_add=['Penn State Extension — Septic tank effluent filters', 'Branchburg Township Health Department — How to clean a septic effluent filter', 'Alabama Department of Public Health — Onsite maintenance']),

 'sep-lifespan.dc.html': dict(blocks=[
   H('What other sources say'),
   UL('Angi says septic tanks can last 15 to 40 years.', 'An article in Water & Wastes Digest says properly designed, installed and maintained systems have a minimum life expectancy of 20 to 30 years.',
      'The Texas Commission on Environmental Quality notes that a system more than 15 years old may need replacing — a reminder that age alone prompts an evaluation, not an automatic replacement.'),
   H('What replacement costs'),
   TB(['Job', 'Published range', 'Source'], [
      ['Tank-only replacement', '$3,500 – $10,000', 'HomeGuide'], ['Full conventional system', '$7,000 – $15,000', 'HomeGuide'],
      ['Advanced or alternative system', '$15,000 – $30,000', 'HomeGuide']]),
   NOTE('Soil, permits and the type of system required on your lot decide the real number.'),
  ], faq_add=[
   Q('How long does a septic system last?', 'EPA says concrete tanks can last 50 years or more, while systems older than 25 – 30 years are often near the end of their drain field life.'),
   Q('How much does it cost to replace a septic system?', 'HomeGuide lists $7,000 to $15,000 for a full conventional system and more for alternative systems (' + C17 + ').')],
  sources_add=['Angi — Converting a cesspool to septic (tank lifespan)', 'Water & Wastes Digest — Investigating drain field rehabilitation', 'TCEQ — Advice for an owner of an on-site sewage facility', 'HomeGuide — Septic tank replacement cost']),

 'sep-permits-diy.dc.html': dict(blocks=[
   H('Example: what Texas allows'),
   UL('TCEQ says almost all systems need a permit before construction, repair or alteration, and work must be done by a licensed installer or by the homeowner on their own single-family residence.',
      'Even a homeowner-installer needs a site evaluation by a TCEQ-licensed site evaluator or a professional engineer.', 'County guidance adds that if you hire anyone to help (other than a licensed electrician), that person must hold an installer license.',
      'The “10-acre rule” only exempts some permit and planning steps for a single-family home on 10 or more acres; TCEQ says all other requirements still apply.', 'Local permitting authorities can be stricter.'),
   P('Other states differ widely — some never allow homeowner installation. Call your county health or environmental office before buying materials.'),
   H('What still needs a professional even when DIY is allowed'),
   UL('Soil evaluation and system design.', 'Electrical work for pumps and alarms.', 'Final inspection before backfilling.'),
  ], faq_add=[
   Q('Can I install my own septic system?', 'In some states, yes, on your own single-family home with a permit. Texas allows it; many states do not. Check with your county.'),
   Q('Does the Texas 10-acre rule mean no rules?', 'No. TCEQ says it only exempts certain permit and planning steps; all other requirements still apply.')],
  sources_add=['TCEQ — Getting a permit for an OSSF', 'TCEQ — FYI: on-site sewage facilities', 'TCEQ — Rule adoption clarifying the 10-acre exception', 'Harrison County, TX — Environmental Health (homeowner installation)']),

 # ---------------- HOME ----------------
 'home-recirculation-pumps.dc.html': dict(blocks=[
   H('What studies found'),
   P('A Building America study for the US Department of Energy in multifamily buildings measured average hot-water fuel savings of 9% with demand controls and 14% with demand plus temperature controls; it cites earlier studies showing 12 – 44% savings. The PNNL Building America Solution Center says demand-initiated systems are more energy-efficient than timer- or temperature-based ones because water only enters the loop when it is needed.'),
   P('The energy code agrees: the International Energy Conservation Code requires recirculation pump controls that turn the pump off when the loop is hot and there is no demand.'),
   H('Choosing controls'),
   TB(['Control', 'Pump runs', 'Note'], [
      ['Continuous', 'All the time', 'ENERGY STAR warns it can use more energy than it saves'], ['Timer', 'Set hours', 'Better; still runs when no one needs hot water'],
      ['Demand (button or sensor)', 'Only when someone asks', 'The approach ENERGY STAR and DOE favor']]),
  ], faq_add=[
   Q('Do hot water recirculation pumps save energy?', 'Demand-controlled ones can; continuously running pumps can use more energy than they save, according to ENERGY STAR.'),
   Q('How much can a demand pump save?', 'A DOE Building America multifamily study measured 9 – 14% hot-water fuel savings; results vary by home.')],
  sources_add=['US DOE Building America — Control retrofits for multifamily DHW recirculation systems (webinar)', 'PNNL Building America Solution Center — Demand plumbing', 'ACEEE — Domestic hot water recirculation pump controls (IECC requirement)']),

 'home-booster-pumps.dc.html': dict(blocks=[
   H('Code rules for boosters on city water'),
   UL('The International Plumbing Code requires a booster system when street pressure cannot provide the minimum flow pressure at fixtures (IPC 604.7, referring to 606.5).', 'Boosters must have a low-pressure cutoff so they cannot pull a vacuum on the suction side; the IPC (606.5) and Minnesota’s plumbing code set it at 10 psi.',
      'Some utilities require the same: Ohio’s rule bars a connection where a booster lacks a low-pressure cutoff.', 'Illinois and Chicago codes set the cutoff at 5 psi, with a shut-off valve within 5 feet of the pump inlet and a gauge.'),
   P('The point of these rules is to protect neighbors: a booster drawing too hard on a weak main can drop pressure for others and risk contamination.'),
   H('Before you call a plumber'),
   UL('Measure static and flowing pressure at a hose bibb.', 'Ask the utility about your service pressure and booster rules.', 'Use our booster pump calculator for a first estimate.'),
  ], faq_add=[
   Q('Do booster pumps need a low-pressure cutoff?', 'Yes, under the IPC and many state codes — commonly at 10 psi on the suction side.'),
   Q('Can I add a booster pump to city water?', 'Often, with a permit and the protections your code and utility require. Ask the utility first.')],
  sources_add=['International Code Council — IPC 604.7 and 606.5', 'Minnesota Rules 4715.1810 — Water pressure booster systems', 'Ohio Admin. Code 3745-95-07 — Booster pumps', 'Illinois Plumbing Code 890.1210']),

 'home-basement-toilet-pumps.dc.html': dict(blocks=[
   H('What an upflush toilet costs'),
   TB(['Item', 'Published range', 'Source'], [
      ['Upflush or macerating toilet, before labor', '$750 – $1,500', 'HomeGuide'], ['Installed total', '$1,000 – $2,000', 'HomeGuide'],
      ['Installed (Fixr)', '$600 – $1,300', 'Fixr'], ['Average unit (Angi)', 'About $1,000', 'Angi']]),
   NOTE('Venting, a dedicated electrical circuit and the distance to the drain stack change the total.'),
   P('This Old House notes the macerator pump needs a dedicated electrical connection and that installation is more complex than a standard toilet — plan for an electrician as well as a plumber.'),
   H('Living with a macerator'),
   UL('Flush only toilet paper and waste; wipes and other items can jam the macerator.', 'Follow the maker’s descaling schedule in hard water areas.', 'Know where the unit’s service access is before finishing walls.'),
  ], faq_add=[
   Q('How much does it cost to install an upflush toilet?', 'HomeGuide puts the installed total at $1,000 to $2,000 (' + C17 + ').'),
   Q('Does a macerating toilet need its own outlet?', 'This Old House notes the pump requires a dedicated electrical connection.')],
  sources_add=['HomeGuide — Toilet installation cost (upflush)', 'Fixr — Toilet installation cost (2026)', 'Angi — Toilet installation cost', 'This Old House — Pricing a below-grade toilet']),

 'home-yard-storm-drains.dc.html': dict(blocks=[
   H('What must stay out of storm drains'),
   P('EPA’s stormwater guidance is “only rain down the drain.” Storm drains carry runoff without treatment to streams, so EPA and states ask homeowners to keep these out:'),
   UL('Leaves and grass clippings — rake and compost them; they clog drains and add nutrients.', 'Motor oil and automotive fluids — recycle them.', 'Paint, solvents and household chemicals.', 'Pet waste.', 'Pool water with chlorine — drain only when a test shows no chlorine, or to the sanitary sewer where allowed.'),
   P('Fort Worth and many other cities note that dumping anything into a storm drain is illegal.'),
   H('Keep water on your property'),
   UL('Direct downspouts to lawns or rain gardens rather than driveways.', 'Install a rain barrel.', 'Use permeable pavers where you can.', 'Sweep, don’t hose, driveways and patios.'),
  ], faq_add=[
   Q('Can I put grass clippings in the storm drain?', 'No. EPA and states ask homeowners to keep yard waste out; it clogs drains and pollutes streams.'),
   Q('Where can I drain my pool?', 'Only after a test shows no chlorine, and to the sanitary sewer where your city allows; check local rules.')],
  sources_add=['US EPA — Stormwater Smart brochures (2022)', 'South Carolina DES / EPA — The home solution to pollution', 'Rhode Island DEM — Stormwater solutions around the yard', 'City of Fort Worth — Stormwater pollution']),
}
