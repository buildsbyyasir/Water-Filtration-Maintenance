# Depth pass 24 (Dec 17, 2026) — 27 pages + 3 tools (tools in tools_guide.py).
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, OL, TB, CO, Q = Z.H, Z.P, Z.UL, Z.OL, Z.TB, Z.CO, Z.Q

C17 = 'checked Dec 17, 2026'
def NOTE(extra='Site, access and permits change the total.'):
    return CO('info', 'About the prices:', 'figures are published by the sources named (' + C17 + '), not quotes we collected. ' + extra)
SEPTIC_SAFETY = CO('warn', 'Safety:', 'never open, enter or lean into a septic tank. Sewer gases can kill within minutes. Measuring sludge is a job for a septic professional.')

MORE = {
 # ---------------- SEPTIC ----------------
 'sep-is-tank-full.dc.html': dict(blocks=[
   H('The measurements that decide pumping'),
   P('EPA says a tank should be pumped if the bottom of the scum layer is within 6 inches of the bottom of the outlet, the top of the sludge is within 12 inches of the outlet, or sludge and scum together take up more than 25% of the liquid depth. Some states and extension services use tighter numbers:'),
   TB(['Source', 'Pump when…'], [
      ['US EPA', 'Scum within 6 in of outlet bottom; sludge within 12 in; or solids over 25% of liquid depth'],
      ['Massachusetts Title 5 (310 CMR 15.351)', 'Sludge within 12 in of outlet tee bottom, or scum within 2 in of the tee top or bottom; pump at least every three years, yearly with a garbage grinder'],
      ['University of Arizona Extension', 'Sludge deeper than 24 in, or scum bottom less than 3 in above the outlet']]),
   SEPTIC_SAFETY,
   H('How household size changes the answer'),
   TB(['1,000-gallon tank', 'Estimated years between pumpings (Ohio State Extension)'], [['1 person', 'about 12.4'], ['2 people', 'about 5.9'], ['4 people', 'about 2.6'], ['6 people', 'about 1.5']]),
   P('Ask your pumper to write down both layer depths each visit; the trend tells you your real interval.'),
  ], faq_add=[
   Q('How do I know when my septic tank needs pumping?', 'A professional measures sludge and scum. EPA says pump when scum is within 6 inches of the outlet, sludge within 12 inches, or solids exceed 25% of the liquid depth.'),
   Q('How often does a 1,000-gallon tank need pumping for a family of four?', 'Ohio State Extension estimates about every 2.6 years; measuring tells you for sure.')],
  sources_add=['US EPA — How to care for your septic system', 'Massachusetts 310 CMR 15.351 — System pumping and routine maintenance', 'University of Arizona Extension — Maintaining your septic tank', 'Ohio State University Extension AEX-740 — Septic system care and maintenance']),

 'sep-aerators.dc.html': dict(blocks=[
   H('What maintenance contracts cover — and cost'),
   UL('In Texas, new aerobic systems come with a two-year maintenance contract in the purchase price; after that the owner must renew or, where allowed, maintain it after approved training (Fort Bend County, TCEQ).', 'Oklahoma requires the installer to maintain an aerobic system for its first two years at no extra cost.',
      'Some Texas county contracts cover inspection, testing and reporting only — parts and repair labor cost extra.', 'Texas visits are required three times a year (every four months) for most homes.'),
   TB(['Item', 'Published figure', 'Source'], [['Annual maintenance contract', '$175 – $600 a year, depending on service level', 'InspectAPedia survey of providers'],
      ['Example Minnesota ATU contract', '$430 a year, two visits plus testing', 'Aitkin County contract on file']]),
   NOTE('Disinfectant tablets, pumping and repairs are often extra.'),
   H('Before you sign'),
   UL('Does it include parts, or only visits?', 'How fast will they respond to an alarm?', 'Who files required reports with the county?', 'Is chlorine or disinfectant included?'),
  ], faq_add=[
   Q('How much does an aerobic septic maintenance contract cost?', 'One survey found $175 to $600 a year depending on service level (' + C17 + '); ask what parts and visits are included.'),
   Q('Do I have to have an aerobic septic contract?', 'In many states, yes. Texas, for example, requires one after the initial two-year period unless you complete approved training and are allowed to self-maintain.')],
  sources_add=['Fort Bend County, TX — Aerobic maintenance information', 'Oklahoma DEQ — Residential aerobic treatment systems (2025)', 'InspectAPedia — Aerobic septic system maintenance costs', 'Aitkin County, MN — Maintenance service contract example (2024)']),

 # ---------------- WELLS ----------------
 'well-drop-pipe.dc.html': dict(blocks=[
   H('Check valves: how many and where'),
   P('The Water Systems Council says more than one check valve should always be used with a submersible pump. If the pump has no built-in check valve, one goes in the discharge pipe within 25 feet of the pump and below the drawdown level; for deeper settings, one is recommended every 200 feet. Swing-type check valves should never be used with submersibles.'),
   UL('Why it matters: a missing or leaking check valve lets water fall back down the pipe, causing backspin, water hammer and upthrust that can shorten pump and motor life (Franklin Electric manual).', 'Many well codes also call for a check valve at the surface, upstream of the pressure switch and tank.'),
   H('What the installer secures'),
   UL('Pump cable taped or clamped to the drop pipe about every 10 feet (Franklin Electric).', 'A torque arrestor to center the pump and absorb start-up twist.', 'A safety rope or cable on plastic pipe installations.', 'Pump set at least 5 feet off the bottom of the well, per the same manual.'),
  ], faq_add=[
   Q('How many check valves should a submersible well pump have?', 'More than one: within 25 feet of the pump if it has no built-in valve, then about every 200 feet in deeper wells, per the Water Systems Council.'),
   Q('Can I use a swing check valve on a well pump?', 'No. The Water Systems Council says swing-type check valves should never be used with submersible pumps.')],
  sources_add=['Water Systems Council — Valves information sheet', 'Franklin Electric — Submersible pump installation manual']),

 'well-air-in-lines.dc.html': dict(blocks=[
   H('Tell them apart by what you see'),
   TB(['What you notice', 'Likely cause', 'Next step'], [
      ['Milky water that clears from the bottom of the glass up', 'Harmless dissolved air', 'No action needed'],
      ['Sputtering only in the morning', 'Check valve leaking overnight, letting water drain back', 'Have the check valves tested'],
      ['Spurting during long use, worse in dry weather', 'Water level drawn down to the pump intake', 'Have the well’s yield and pump setting checked'],
      ['Gurgling from hot taps only', 'Gas released by heating water', 'Usually not a well problem'],
      ['Bubbles that cling to a glass and take minutes to clear', 'Dissolved gas such as carbon dioxide or methane', 'Test the water; methane needs venting by a professional']]),
   CO('warn', 'Gas safety:', 'if you suspect methane (a fizzing well or gas smell), do not use flames near the well or wellhead and call a well professional. Do not open a sealed well pit.'),
   H('After work on the system'),
   P('Air after a pump replacement or repair is normal: open cold taps one at a time, starting nearest the tank, until the flow runs smooth. If it keeps coming back, the cause is mechanical.'),
  ], faq_add=[
   Q('Why do my faucets sputter in the morning?', 'Often a leaking check valve lets water drain back overnight; a well professional can test the valves.'),
   Q('Is air in well water dangerous?', 'Dissolved air is not. Gases like methane are a safety issue and need professional venting.')],
  sources_add=['Water Systems Council — Valves information sheet', 'Angi — What causes air in water pipes with a well']),

 'well-vfd.dc.html': dict(blocks=[
   H('Constant pressure vs a standard pressure switch'),
   TB(['', 'Pressure switch system', 'Constant pressure (VFD)'], [
      ['How pressure behaves', 'Swings between cut-in and cut-out, for example 40 – 60 psi', 'Held near one setting while demand varies'],
      ['Pressure tank', 'Sized for pump run time', 'Usually smaller'],
      ['Electronics', 'Simple switch', 'Drive and pressure sensor — needs surge protection'],
      ['Up-front cost', 'Lower', 'Higher; a failed drive can be expensive']]),
   P('Industry articles note many constant-pressure drives can be fitted to an existing 4-inch submersible system regardless of brand, but compatibility with your motor must be confirmed. Some installers and owners suggest a simpler cycle-stop valve or a larger tank can solve short-cycling for less money.'),
   H('Before you upgrade'),
   UL('Is the problem pressure swings or low yield? A VFD does not add water to a low-yield well.', 'Ask about surge protection and where the drive will be mounted (dry, ventilated).', 'Ask what the drive costs to replace and whether parts are stocked locally.'),
  ], faq_add=[
   Q('Is a constant pressure well system worth it?', 'It gives steadier pressure, especially with several fixtures running. It costs more and adds electronics; a cycle-stop valve or larger tank can be simpler alternatives.'),
   Q('Can I add constant pressure to my existing well pump?', 'Often, if the motor is compatible. A well professional should confirm.')],
  sources_add=['WaterTech — Going with the flow: constant pressure systems (2015)', 'Green Building Advisor — Variable vs constant well pump discussion']),

 # ---------------- WATER QUALITY ----------------
 'wq-purified-vs-tap.dc.html': dict(blocks=[
   H('What the bottle label must say'),
   UL('Bottled water from a community water system must say “from a community water system” or “from a municipal source” unless it has been treated to meet the definition of purified water and is labeled as such (FDA rules, as summarized by Kentucky and Texas regulators).',
      '“Purified” water has been made by distillation, deionization, reverse osmosis or another suitable process (21 CFR 165.110).', 'Texas notes the label must name the source and, if the bottler treated the water, the treatment method.'),
   H('Who checks what'),
   TB(['', 'Tap water (public system)', 'Bottled water'], [
      ['Regulator', 'EPA and states under the Safe Drinking Water Act', 'FDA, as a food'], ['Public report', 'Annual Consumer Confidence Report', 'No standard label of test results; CDC suggests checking the source on the label'],
      ['Can it be contaminated?', 'Yes — and violations must be reported', 'Yes — CDC notes bottled water can be contaminated at the source or during bottling']]),
  ], faq_add=[
   Q('Is purified bottled water just tap water?', 'Sometimes. FDA notes some bottled water comes from municipal sources; if it has been purified, it can be labeled purified rather than “from a municipal source.”'),
   Q('Is bottled water safer than tap water?', 'Not automatically. Both are regulated; read your utility’s report and the bottle’s source and treatment.')],
  sources_add=['US FDA — Bottled water everywhere: keeping it safe', 'TCEQ — Bottled water labels', 'Kentucky Division of Water — Bottled water fact sheet', 'CDC — About bottled water safety']),

 'wq-test-chlorine.dc.html': dict(blocks=[
   H('Free vs total chlorine'),
   UL('Free chlorine reacts quickly with DPD reagent to give a pink-red color; chloramine reacts more slowly. Read free chlorine promptly, as the kit says.', 'Total chlorine includes free and combined chlorine (chloramines). Total minus free gives combined chlorine (a Newfoundland and Labrador operator training note).',
      'If your utility uses chloramine, a free-chlorine test will read low — use a total chlorine test.'),
   H('Reading the result'),
   TB(['Situation', 'What to look for'], [
      ['City water, chlorine', 'A small free chlorine residual at the tap'], ['City water, chloramine', 'Total chlorine; little free chlorine'],
      ['Well after shock chlorination', 'No chlorine before collecting a bacteria sample'], ['Any tap', 'Up to EPA’s maximum residual disinfectant level of 4.0 mg/L']]),
   P('Missouri DNR requires water systems to use a department-approved DPD kit and to check that reagents have not expired and sample cells are clean — sensible habits for home testers too.'),
  ], faq_add=[
   Q('What is the difference between free and total chlorine?', 'Free chlorine is the active disinfectant; total chlorine adds combined chlorine such as chloramine.'),
   Q('Why does my chlorine test show nothing on city water?', 'Your utility may use chloramine; test total chlorine instead of free chlorine.')],
  sources_add=['Missouri DNR PUB2730 — Monitoring free and total chlorine', 'Newfoundland and Labrador — Chlorine and chloramine operator training notes']),

 'wq-test-iron.dc.html': dict(blocks=[
   H('Know which iron you have'),
   TB(['Type', 'What you see', 'Treatment direction'], [
      ['Ferrous (clear-water) iron', 'Water clear at first, turns yellow or orange after standing 15 – 30 minutes', 'Softener for low levels, or oxidizing filter'],
      ['Ferric (red-water) iron', 'Rusty when drawn; particles settle', 'Filtration'], ['Iron bacteria', 'Slime or orange gunk in the toilet tank', 'Shock chlorination; ongoing treatment'],
      ['Organic iron / tannins', 'Color stays mixed; doesn’t settle', 'Specialized treatment']]),
   P('NDSU Extension notes visible problems begin when dissolved iron exceeds about 0.2 mg/L. EPA’s secondary standard is 0.3 mg/L.'),
   H('Tell the lab what you want'),
   UL('Ask for total iron and, if possible, dissolved iron separately.', 'Add manganese, pH and hardness — all affect treatment choice.', 'If you see slime, ask about an iron bacteria test.'),
  ], faq_add=[
   Q('At what level does iron stain?', 'NDSU Extension says problems become visible above about 0.2 mg/L of dissolved iron; EPA’s guideline is 0.3 mg/L.'),
   Q('How can I tell clear-water iron from red-water iron?', 'Let a glass stand: clear water that turns orange in 15 – 30 minutes has dissolved (ferrous) iron.')],
  sources_add=['NDSU Extension WQ1030 — Iron and manganese removal', 'Morton softener manual — Clear-water iron oxidation time']),

 'wq-tannins.dc.html': dict(blocks=[
   H('How tannin treatment works'),
   P('Tannin systems use anion-exchange resin, regenerated with salt like a softener. Tannins carry a slight negative charge and are exchanged for chloride on the resin. A Water & Wastes Digest technical article notes:'),
   UL('Water is usually softened first, because hardness and metals like iron can foul the anion resin.', 'Hardness above about 10 grains entering a tannin unit can precipitate calcium carbonate and blind the resin.', 'Tannin resin can give a faint fishy odor from amines; the odor threshold is very low.',
      'One treatment can work in one area and fail 10 miles away — a pilot test or water analysis helps.'),
   P('The University of Nevada extension table lists anion exchange for yellow water caused by tannins.'),
   H('Order of equipment'),
   OL('Sediment filter.', 'Iron removal if needed.', 'Softener.', 'Tannin (anion) unit.', 'UV last, if used — tannins absorb UV light, so they must be reduced first.'),
  ], faq_add=[
   Q('How do you remove tannins from well water?', 'Usually with an anion-exchange tannin system, typically after softening, according to industry technical guidance.'),
   Q('Do tannins affect UV systems?', 'Yes. Most UV makers set a low limit for tannins because they block UV light.')],
  sources_add=['Water & Wastes Digest — Tannin removal (Sybron Chemicals)', 'University of Nevada, Reno Extension SP-00-19 — Matching drinking water quality problems to treatment']),

 'wq-chlorine.dc.html': dict(blocks=[
   H('Who must remove it — and who does not'),
   UL('Kidney dialysis: chlorine and chloramine must be removed from water used in dialysis machines because that water contacts blood. Dialysis centers treat their water; home dialysis users should ask their equipment maker (CDC, EPA).', 'Dialysis patients can safely drink, cook and bathe in chloraminated water (EPA, utilities).',
      'Fish, amphibians and ponds: chlorine and chloramine must be neutralized or removed; pet stores sell dechlorinators that handle chloramine (EPA, Englewood Utilities).', 'Most other uses — drinking, bathing, cooking — need no removal.'),
   H('Removing it at home if you choose to'),
   TB(['Goal', 'Option'], [['Taste at one tap', 'Carbon filter certified for chlorine (or chloramine) reduction'], ['Bath', 'Vitamin C (SFPUC says a 1,000 mg tablet treats an average tub)'], ['Aquarium', 'Dechlorinator labeled for chloramine; monitor ammonia']]),
  ], faq_add=[
   Q('Can dialysis patients drink chloraminated water?', 'Yes. EPA and utilities say they can drink, cook and bathe with it; only dialysis machine water must be treated.'),
   Q('Do I need to remove chloramine for my fish?', 'Yes. Use a dechlorinator labeled for chloramine or carbon filtration, and watch ammonia.')],
  sources_add=['US EPA — Can chloraminated or chlorinated water be used for dialysis or aquariums', 'CDC — About water disinfection with chlorine and chloramine', 'Pinellas County Utilities — Facts about chloramines', 'Englewood, CO — Water disinfectant precautions']),

 'wq-radon-voc.dc.html': dict(blocks=[
   H('Putting radon in water in perspective'),
   UL('EPA says only about 1 – 2% of radon in indoor air comes from drinking water.', 'Most of the risk from radon in water — nearly 90%, per EPA — comes from breathing radon released during showers and other uses, not from drinking it.',
      'EPA estimates about 10,000 pCi/L in water adds about 1 pCi/L to indoor air, so 4 pCi/L in air corresponds to about 40,000 pCi/L in water.', 'In 1999 EPA proposed a 300 pCi/L limit for community water systems, with a 4,000 pCi/L alternative where states run indoor air programs; the rule has not been finalized, and it would not apply to private wells.'),
   P('Test your indoor air first — it is usually the bigger source. Test well water where your state reports high radon in groundwater.'),
   H('VOCs: when to test'),
   UL('Near gas stations, fuel tanks, dry cleaners, landfills or industrial sites.', 'Fuel or solvent odor in the water.', 'After a spill nearby.'),
  ], faq_add=[
   Q('Is radon in well water dangerous?', 'Mostly through breathing it after it is released into air during water use. EPA says only 1 – 2% of indoor air radon comes from water, so test air first.'),
   Q('What level of radon in water is a concern?', 'EPA proposed 300 pCi/L (or 4,000 pCi/L with an indoor air program). Ask your state radon program.')],
  sources_add=['US EPA — Proposed radon in drinking water rule fact sheet (1999)', 'US EPA — Radon in drinking water technical fact sheet']),

 'wq-alkalinity-lsi.dc.html': dict(blocks=[
   H('How to read an LSI number'),
   TB(['LSI range', 'Interpretation used by USGS assessment'], [['Below −0.5', 'Potentially corrosive'], ['−0.5 to +0.5', 'Generally balanced'], ['Above +0.5', 'Potential to form scale']]),
   P('UGA Extension uses a broader table for household wells, calling −1.0 to +1.0 no corrosive or scale-forming effect and suggesting treatment only at higher scale-forming values. Both agree the index is an indicator, not a measurement of corrosion.'),
   H('What you need from the lab'),
   UL('pH (measured promptly).', 'Total alkalinity.', 'Calcium hardness (or total hardness).', 'Total dissolved solids.', 'Water temperature — hot water is more scale-forming than cold, so a heater can scale even when cold water is balanced.'),
   P('USGS has published state-level LSI values for groundwater, which show broad regional patterns but not your well.'),
  ], faq_add=[
   Q('What is a good Langelier Saturation Index?', 'Near zero. USGS treats −0.5 to +0.5 as roughly balanced; below that leans corrosive, above leans scale-forming.'),
   Q('Why does my water heater scale if my LSI is near zero?', 'Heating water raises its scaling tendency; LSI calculated at tap temperature can understate it.')],
  sources_add=['USGS — Langelier saturation indices computed for U.S. groundwater, 1991–2015', 'UGA Extension C858-9 — Corrosive or scaling water', 'Government of Newfoundland and Labrador — Langelier Index']),

 'wq-turbidity.dc.html': dict(blocks=[
   H('The standard utilities must meet'),
   P('Under EPA’s Surface Water Treatment Rules, systems using conventional or direct filtration must keep filtered water at or below 0.3 NTU in at least 95% of monthly measurements and never above 1 NTU. Health Canada uses the same values for those filter types.'),
   P('For a home, that gives a useful yardstick: clear tap water is well under 1 NTU. Water you can see is cloudy is far above it.'),
   H('Turbidity and UV'),
   P('UV makers commonly require turbidity below 1 NTU, because particles shield microbes from UV light. If your well water is cloudy, filter it before UV and test for bacteria.'),
   H('Cloudy after rain?'),
   UL('Test for coliform bacteria after the next heavy rain.', 'Check the well cap and grading.', 'A sediment filter treats the symptom; the well may need repair.'),
  ], faq_add=[
   Q('What turbidity is acceptable in drinking water?', 'Utilities using conventional filtration must stay at or below 0.3 NTU in 95% of measurements and never exceed 1 NTU.'),
   Q('Why does my well get cloudy after rain?', 'Surface water may be getting in; test for bacteria and have the well inspected.')],
  sources_add=['eCFR 40 CFR 141.551 — Turbidity limits (LT1ESWTR)', 'Health Canada — Guidelines for Canadian drinking water quality: Turbidity', 'US EPA — Surface Water Treatment Rules turbidity guidance']),

 # ---------------- FILTRATION / SOFTENING ----------------
 'soft-service.dc.html': dict(blocks=[
   H('A yearly owner checklist'),
   OL('Test softened water with a hardness strip after a regeneration.', 'Confirm the hardness setting matches a recent raw-water test (plus any iron allowance from the manual).', 'Check the brine tank for bridges or mush.', 'Look at the drain line for kinks and an air gap at the drain.', 'Check the clock or time setting after power outages.', 'Inspect the bypass valve for leaks.'),
   H('What professional service costs'),
   TB(['Item', 'Published range', 'Source'], [['Annual service plan', '$100 – $250', 'HomeGuide'], ['Typical repair', '$150 – $600; average about $430', 'HomeGuide'], ['Resin replacement', '$200 – $400', 'HomeGuide']]),
   NOTE('Brand, valve type and travel affect the price.'),
  ], faq_add=[
   Q('How often should a water softener be serviced?', 'Owners can check it monthly; many choose a professional visit yearly. HomeGuide lists service plans at $100 to $250 a year (' + C17 + ').'),
   Q('How do I know my softener is working?', 'Test softened water for hardness after a regeneration; it should be near zero.')],
  sources_add=['HomeGuide — Water softener repair cost']),

 'soft-regeneration.dc.html': dict(blocks=[
   H('Allowing for iron'),
   P('Several softener makers give the same rule for clear-water (ferrous) iron: add about 5 grains per gallon to the hardness setting for every 1 ppm of iron. GE, Rheem and Morton manuals all describe it.'),
   TB(['Hardness', 'Iron', 'Setting (our arithmetic)'], [['15 gpg', '0 ppm', '15'], ['15 gpg', '1 ppm', '20'], ['20 gpg', '2 ppm', '30']]),
   P('GE adds that with clear-water iron, periodic resin cleaning is needed. Check your own manual — some brands use a different multiplier.'),
   H('Timer vs metered valves'),
   UL('Timer valves regenerate on a schedule whatever you use; the University of Minnesota recommends demand-initiated valves to save salt.', 'Metered valves need the correct hardness to calculate capacity.', 'Reserve capacity settings keep you from running out between regenerations.'),
  ], faq_add=[
   Q('How do I set my softener for iron?', 'Many makers say add about 5 gpg to the hardness setting for each 1 ppm of clear-water iron. Check your manual.'),
   Q('Should my softener regenerate every night?', 'Not necessarily. A metered valve regenerates when capacity is used; a timer may waste salt.')],
  sources_add=['GE Appliances — Water softener: the effect of iron', 'Rheem RHS softener manual — Programming hardness with iron', 'Morton softener support — Iron compensation', 'University of Minnesota Water Resources Center — Residential softening']),

 'soft-iron-manganese.dc.html': dict(blocks=[
   H('Hardness setting with iron'),
   P('Softener makers including GE, Rheem and Morton say to add about 5 gpg to the hardness setting for every 1 ppm of clear-water iron. For example, 20 gpg hardness and 2 ppm iron means a setting of 30 (our arithmetic). Without this, the softener runs out of capacity early and iron slips through.'),
   H('When a softener alone is not enough'),
   TB(['Condition', 'Why', 'Source'], [
      ['Dissolved iron above 5 mg/L', 'Exceeds what softeners handle reliably', 'Penn State Extension'],
      ['pH below 6.7', 'Outside Penn State’s range for softener iron removal', 'Penn State Extension'],
      ['Oxidized (red) iron', 'Fouls resin', 'Penn State Extension'],
      ['Iron bacteria or hydrogen sulfide', 'Need separate treatment', 'Extension guides']]),
   H('Keep resin clean'),
   UL('Use a resin cleaner approved by the softener maker on clear-water iron.', 'Consider an iron-fighting salt where the maker allows.', 'Watch for orange staining returning — a sign the resin is fouled or the setting is too low.'),
  ], faq_add=[
   Q('Can a water softener remove iron?', 'Up to a point. Penn State lists dissolved iron under 5 mg/L, pH above 6.7 and hardness 3 – 20 gpg as suitable conditions.'),
   Q('How much should I add to the hardness setting for iron?', 'Commonly about 5 gpg per 1 ppm of clear-water iron, per softener makers’ manuals.')],
  sources_add=['GE Appliances — Water softener: the effect of iron', 'Rheem softener manual — Iron compensation', 'Penn State Extension — Iron and manganese in private water systems']),

 'filt-sand-filters.dc.html': dict(blocks=[
   H('What studies show'),
   UL('A University of North Carolina study found biosand filters reduced bacteria by 90 – 99% in the lab, and E. coli by about 80% on average in the field.', 'A 2020 study found turbidity removal of 88 – 99%, but filtered water still contained some microorganisms; the authors recommend adding point-of-use disinfection.',
      'An EPA-funded Lehigh University project found effluent turbidity was consistently 1 NTU or less across concrete and bucket designs.'),
   P('Performance improves as the biological layer matures over weeks, and depends on correct use. In the US, a sand filter is not a substitute for disinfection of a contaminated supply.'),
   H('Where sand filters fit at home'),
   UL('Pre-filtering rain or surface water before disinfection.', 'Emergency or off-grid use, followed by boiling or chlorination.', 'Irrigation and livestock water.'),
  ], faq_add=[
   Q('Does a biosand filter make water safe to drink?', 'It removes most bacteria and turbidity but not all; researchers recommend disinfection afterward.'),
   Q('How long before a biosand filter works well?', 'Studies show better removal after the biological layer matures, often after a few weeks.')],
  sources_add=['Stauber, UNC Chapel Hill (2007) — Biosand filter evaluation', 'Duran Romero et al. (2020) — Biosand filter: influence of turbidity on microorganism removal', 'US EPA NCER — Optimizing the biosand filter (Lehigh University)', 'CDC — Household water treatment: slow sand filtration']),

 'filt-ro-aquarium.dc.html': dict(blocks=[
   H('Why tap water needs treating for fish'),
   P('EPA says chlorine and monochloramine must be neutralized or removed before water is used in aquariums. Utilities using chloramine add that fish owners should use a dechlorinator labeled for chloramine or carbon filtration and monitor ammonia.'),
   H('Running an RO/DI unit for aquariums'),
   UL('Measure TDS after the RO stage and after DI; product water from a fresh DI stage should read at or near zero.', 'When the DI reading climbs, replace the DI resin.', 'Flush the membrane per the maker’s instructions after it sits.',
      'Remineralize RO/DI water to the levels your species need before use.', 'Keep the system’s waste line running to a drain or reuse it for the garden.'),
   H('Wastewater'),
   P('RO units send some water to the drain. EPA’s WaterSense specification sets 30% efficiency as a minimum for labelled drinking-water units; aquarium RO/DI units are not covered, so check the maker’s ratio.'),
  ], faq_add=[
   Q('Do I need RO water for an aquarium?', 'Not always. Many freshwater tanks do well on dechlorinated tap water; reef tanks commonly use RO/DI.'),
   Q('How do I know when DI resin is used up?', 'A TDS reading after the DI stage that rises above zero means it is time to replace it.')],
  sources_add=['US EPA — Chloraminated water for dialysis or aquariums', 'Englewood, CO — Water disinfectant precautions', 'US EPA WaterSense — Point-of-use RO specification']),

 'filt-microplastics.dc.html': dict(blocks=[
   H('What a certified microplastics claim means'),
   UL('Microplastics reduction is a claim under NSF/ANSI 401; NSF’s listing database shows which products carry it.', 'The test challenges filters with particles in a small size band — about 0.5 to 1 micron — and requires at least 85% reduction, according to SimpleLab’s summary of the standard.',
      'A certified claim applies to the tested model and cartridge, not a whole brand.'),
   P('Elkay’s certification notice defines microplastics as particles from 5 mm down to 1 micron; nanoplastics are smaller. A filter certified for one size band is not proven for particles far smaller.'),
   H('How to check a product'),
   OL('Find the exact model and replacement cartridge number.', 'Search the NSF, IAPMO or WQA listing for “microplastics reduction.”', 'Read the performance data sheet for the claim and the rated capacity.', 'Replace the cartridge on schedule.'),
  ], faq_add=[
   Q('Which water filters remove microplastics?', 'Look for a certified NSF/ANSI 401 microplastics reduction claim on the exact model; RO and fine carbon-block filters are the usual technologies.'),
   Q('Does a microplastics claim cover nanoplastics?', 'No. The test uses particles of about 0.5 to 1 micron; smaller particles are not covered.')],
  sources_add=['NSF — Certified product listings, NSF/ANSI 401', 'SimpleLab — Microplastics and your drinking water', 'Plumbing & Mechanical — Elkay expands certified filter capabilities to microplastics (2024)']),

 'filt-apartment.dc.html': dict(blocks=[
   H('Older buildings and lead'),
   P('EPA says lead pipes are more likely in older cities and homes built before 1986, and that among homes without lead service lines the most common problem is brass or chrome-plated brass faucets and plumbing with lead solder. Congress banned non-lead-free pipe, solder and flux in drinking water plumbing in 1986.'),
   UL('If your building is older, choose a filter certified to NSF/ANSI 53 for lead.', 'Ask the landlord or utility whether the building has a lead service line.', 'Run cold water before drinking if water has sat for hours, and use cold water for cooking.'),
   H('Renter-friendly installs'),
   TB(['Type', 'Tools needed', 'Leaves no trace?'], [['Pitcher or dispenser', 'None', 'Yes'], ['Faucet-mount', 'Hand-tight adapter', 'Yes, keep the original aerator'],
      ['Countertop', 'Faucet diverter', 'Usually'], ['Under-sink', 'Plumbing connections', 'Ask the landlord first']]),
  ], faq_add=[
   Q('Do apartments built before 1986 have lead pipes?', 'They are more likely to have lead pipes, solder or fixtures, according to EPA. Test the water or use a filter certified for lead.'),
   Q('Can I install a water filter in a rental?', 'Pitchers, faucet-mount and countertop filters usually need no permission; ask before under-sink installs.')],
  sources_add=['US EPA — Basic information about lead in drinking water', 'US EPA — Use of lead free pipes, fittings, fixtures, solder and flux']),

 'filt-housing-sizes.dc.html': dict(blocks=[
   H('What the size and port do to flow'),
   P('Pentair’s data for its Big Blue housings (4.5-inch-wide cartridges) shows how port size and length change the starting pressure loss:'),
   TB(['Housing', 'Initial pressure drop (Pentair)'], [['#10 Big Blue, 3/4-inch ports', '2 psi at 15 gpm'], ['#10 Big Blue, 1-inch ports', '1 psi at 15 gpm'],
      ['#20 Big Blue, 1-inch ports', '1 psi at 15 gpm'], ['#10 or #20 Big Blue, 1-1/2-inch ports', '1 psi at 20 gpm']]),
   P('These figures are for the empty housing; the cartridge adds its own pressure drop. Pentair lists a maximum working pressure of 90 psi for the 20-inch housing and says to protect housings from freezing.'),
   H('Matching the housing to the house'),
   UL('Use 1-inch ports on a 1-inch main line, so the housing is not the bottleneck.', 'A 20-inch cartridge holds more dirt than a 10-inch one, so changes are less frequent.', 'Leave room below the housing to lower the sump for cartridge changes.'),
  ], faq_add=[
   Q('Do bigger filter housings increase water pressure?', 'They reduce pressure loss. Pentair’s data shows 1-inch ports losing about half as much pressure as 3/4-inch ports at the same flow.'),
   Q('What is the difference between 10-inch and 20-inch housings?', 'A 20-inch housing holds a longer cartridge with more capacity, usually with similar flow at the same port size.')],
  sources_add=['Pentair — Pentek Big Blue heavy duty filter housings data sheet', 'Pentair — Pentek 20" Big Blue housing specifications']),

 'tr-uv-disinfection.dc.html': dict(blocks=[
   H('Class A vs Class B'),
   TB(['', 'NSF/ANSI 55 Class A', 'NSF/ANSI 55 Class B'], [['UV dose', '40 mJ/cm²', '16 mJ/cm²'], ['Purpose', 'Disinfect water that may contain pathogenic bacteria, viruses, Cryptosporidium or Giardia', 'Supplemental treatment of already-safe water for nuisance organisms'],
      ['Health claims', 'Allowed', 'Not allowed'], ['Safeguards', 'UV sensor and fail-safe required', 'Fewer requirements']]),
   P('The San Francisco Public Utilities Commission’s list of validated systems notes Class A reactors must have a UV sensor, and the system must divert or shut off flow if the sensor reading drops below the level that corresponds to 40 mJ/cm².'),
   H('Matching a unit to your water'),
   UL('Use Class A for a well with any bacterial risk.', 'Check the maximum flow rating against your peak flow.', 'Check the minimum UV transmittance (UVT) the unit needs — validated listings range from about 50% to 97% for different models.'),
  ], faq_add=[
   Q('What is the difference between Class A and Class B UV?', 'Class A delivers 40 mJ/cm² and can be used to disinfect contaminated water; Class B delivers 16 mJ/cm² and is only for supplemental treatment of safe water.'),
   Q('Does a UV system need a sensor?', 'Class A systems do, with a fail-safe that stops or diverts water if UV output drops.')],
  sources_add=['NSF/ANSI 55 — Ultraviolet microbiological water treatment systems (ANSI blog summary)', 'San Francisco PUC — Validated UV systems list (2026)']),

 # ---------------- HOME ----------------
 'home-tub-bathroom-drains.dc.html': dict(blocks=[
   H('Skip the caustic cleaner for hair clogs'),
   P('Hair clogs sit in the stopper and trap, where a hand snake or plastic hair tool reaches them. Caustic drain cleaners caused more than 8,000 reported exposures at US poison centers in 2019, mostly in young children, according to the Utah Poison Control Center. If you do use one, never plunge or snake afterward, and tell a plumber what is in the drain.'),
   H('When it is not a local clog'),
   UL('Tub drains slowly and the toilet gurgles: the blockage is probably in the branch or main line.', 'Water backs up in the tub when the washer drains: main line.', 'Several fixtures slow at once on a septic system: check the tank and effluent filter.'),
   H('Prevent it'),
   UL('Fit a hair catcher in tubs and showers.', 'Pull and clean pop-up stoppers every few months.', 'Run hot water after shaving or grooming.', 'Do not pour grease or oils down any drain.'),
  ], faq_add=[
   Q('What is the best way to unclog a tub drain full of hair?', 'Remove the stopper and use a plastic hair tool or hand snake; it reaches the clog without caustic chemicals.'),
   Q('Why does my toilet gurgle when the tub drains?', 'The blockage is likely past the tub, in a shared branch or the main line.')],
  sources_add=['Utah Poison Control Center — Pediatric caustic exposures']),

 'home-sewer-bills.dc.html': dict(blocks=[
   H('Spot a leak from your bill'),
   UL('EPA WaterSense suggests checking winter water use: a family of four using more than 12,000 gallons in a winter month probably has serious leaks.', 'Read the meter before and after two hours with no water use; any change means a likely leak.',
      'Ten percent of homes have leaks wasting 90 gallons or more a day, according to WaterSense.'),
   P('Because many utilities base sewer charges on winter water use, a leak during the winter averaging period can raise your sewer bill for the whole year. Fix leaks before that period begins — your utility can tell you which months count.'),
   H('Ask your utility about'),
   UL('Which months set your sewer average.', 'Leak adjustment credits after a repair (with a plumber’s receipt).', 'Separate irrigation meters, where water that does not go to the sewer is not billed for sewer.', 'Credits for filling a pool.'),
  ], faq_add=[
   Q('How do I check for a leak using my meter?', 'Read it, use no water for two hours, then read it again. Any change suggests a leak.'),
   Q('Can a leak raise my sewer bill?', 'Yes, especially if it happens during the months your utility uses to set winter-average sewer charges.')],
  sources_add=['US EPA WaterSense — Fix a Leak Week', 'US EPA WaterSense — Detect and chase down leaks checklist']),

 'home-leaking-pipes.dc.html': dict(blocks=[
   H('Three quick leak tests'),
   OL('Meter test: read the meter, use no water for two hours, read it again. Any change suggests a leak (EPA WaterSense).', 'Toilet dye test: put a few drops of food coloring in the tank and wait 10 minutes without flushing. Color in the bowl means a leaking flapper (EPA).', 'Winter bill check: more than 12,000 gallons a month for a family of four in winter points to serious leaks (WaterSense).'),
   P('EPA says toilet flappers wear out and should be replaced at least every five years, and a showerhead dripping 10 times a minute wastes more than 500 gallons a year.'),
   H('If water is spraying'),
   OL('Shut the main valve — know where it is before you need it.', 'Turn off the water heater if the leak is on the hot side, following its manual.', 'Open a low faucet to drain pressure.', 'Turn off power to circuits that could get wet — only if you can reach the panel without standing in water.', 'Call a plumber; photograph damage for insurance.'),
  ], faq_add=[
   Q('How can I tell if I have a hidden water leak?', 'Use the two-hour meter test: any change with no water running suggests a leak.'),
   Q('How often should toilet flappers be replaced?', 'EPA says at least every five years.')],
  sources_add=['US EPA WaterSense — Fix a Leak Week', 'US EPA WaterSense — Home maintenance']),

 'home-wh-maintenance.dc.html': dict(blocks=[
   H('A maintenance schedule from the makers'),
   TB(['Task', 'How often', 'Source'], [['Test the temperature and pressure (T&P) relief valve', 'Yearly', 'A. O. Smith; Home Depot'], ['Flush sediment', 'At least yearly; more often in hard water', 'Retailer and maker guides'],
      ['Inspect the anode rod', 'Every few years; more often with softened water', 'Retailer and maker guides'], ['Descale a tankless heater', 'About every six months in hard water areas', 'Rheem']]),
   CO('warn', 'T&P valve caution:', 'This Old House notes that testing an old valve isn’t risk-free — it may not reseal. Place a bucket under the discharge pipe, and be ready to replace the valve. A. O. Smith says drips from the discharge pipe usually mean a thermal expansion tank is needed or water pressure is too high.'),
   H('Hard water makes it more urgent'),
   UL('Scale insulates the bottom of gas tanks and coats electric elements.', 'Rumbling or popping usually means sediment.', 'A softener reduces scale but can speed anode wear — check the anode more often.'),
  ], faq_add=[
   Q('How often should I test my water heater relief valve?', 'Makers such as A. O. Smith recommend yearly; place a bucket under the discharge pipe first.'),
   Q('Why does my relief valve drip?', 'A. O. Smith says it usually means a thermal expansion tank is needed or pressure is too high.')],
  sources_add=['A. O. Smith — Water heater maintenance', 'Home Depot — Water heater maintenance', 'This Old House — How to maintain a water heater']),

 # ---------------- COST ----------------
 'cost-well-drilling.dc.html': dict(blocks=[
   H('National figures at a glance'),
   TB(['Item', 'Published range', 'Source'], [
      ['Drilling, residential, per foot', '$25 – $65', 'Angi'], ['Typical total', 'About $5,500; ranging roughly $1,800 – $24,500', 'Angi'],
      ['Drilling only, per foot', '$15 – $25', 'HomeGuide'], ['Complete installation, per foot', '$25 – $61', 'HomeGuide'],
      ['Average total cost', '$3,750 – $15,300 (national average $9,180)', 'HomeGuide'], ['Artesian wells, per foot', '$35 – $90', 'Angi']]),
   NOTE('Rock, depth to water and local rules can move totals well outside these ranges.'),
   H('Everything besides the hole'),
   TB(['Component', 'Published range', 'Source'], [
      ['Well pump system', '$900 – $2,500', 'HomeAdvisor'], ['Pressure tank and switch', '$300 – $500 (HomeAdvisor); $300 – $2,500 (HomeGuide)', 'HomeAdvisor, HomeGuide'],
      ['Casing for a 100-ft well', 'About $3,550 (4-in PVC) or $6,120 (6-in steel)', 'HomeAdvisor'], ['Electrical line', '$50 – $150 per foot plus $160 – $500 labor', 'HomeAdvisor'],
      ['Electrical wiring and control box', '$500 – $1,500', 'HomeGuide'], ['Permit', '$200 – $500 (Angi); $350 – $700 (HomeGuide)', 'Angi, HomeGuide'],
      ['Water quality testing', '$50 – $650', 'HomeGuide'], ['Water treatment system', '$500 – $3,000 (HomeGuide); $1,000 – $15,000 (HomeAdvisor)', 'HomeGuide, HomeAdvisor'],
      ['Redrilling deeper', '$3,000 – $6,000, or $35 – $84 per foot', 'HomeGuide']]),
   P('A rough complete budget (our arithmetic, using the low and high ends above): a 150-ft well at $25 – $65 per foot is $3,750 – $9,750 for drilling; adding a pump system, tank, electrical, permit and a basic test brings it to roughly $5,700 – $15,600 before any treatment. Your quotes decide the real figure.'),
   H('Ongoing costs'),
   UL('Annual inspection: $250 – $550 (HomeAdvisor).', 'Pump repairs: $320 – $1,620 (HomeAdvisor).', 'Yearly bacteria and nitrate testing.', 'Electricity for the pump.'),
   H('Help paying for a well'),
   P('USDA’s Section 504 Home Repair program offers very-low-income rural homeowners loans up to $40,000 at a fixed 1% for 20 years, and grants up to $10,000 for homeowners 62 and older to remove health and safety hazards; loans and grants can be combined up to $50,000. Some states and counties also run well assistance programs — ask your health department.'),
   H('Comparing quotes'),
   UL('Get at least two written quotes with the same depth assumption.', 'Ask what happens and what you pay if the hole is dry or low-yield.', 'Confirm whether casing, grout, cap, pump, tank and trenching are included.', 'Ask who files the well log and permit.', 'Check that the driller is licensed in your state.'),
  ], faq_add=[
   Q('How much does it cost to drill a well in 2026?', 'Angi lists about $25 to $65 per foot and a typical total around $5,500; HomeGuide’s average range is $3,750 to $15,300 (' + C17 + ').'),
   Q('What costs are not included in a per-foot drilling price?', 'Often the pump, pressure tank, electrical line, trenching, permit, testing and treatment. Ask for an itemized quote.'),
   Q('Can I get help paying for a new well?', 'USDA’s Section 504 program offers loans up to $40,000 and grants up to $10,000 to eligible rural homeowners; some states have well programs too.')],
  sources_add=['Angi — How much does well drilling cost', 'HomeGuide — Well drilling cost', 'HomeAdvisor — Cost to drill a well', 'USDA Rural Development — Single family housing repair loans and grants (Section 504)']),
}

REWRITE = {'cost-well-drilling.dc.html': dict(blocks=[Z.ORIG()])}
