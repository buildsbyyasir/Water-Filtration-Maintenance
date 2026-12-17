# Depth pass 11 (Dec 17, 2026). Each addition answers something searchers of the page's keyword look for
# and the page did not yet cover (checked against the top results; see docs/DEPTH-TARGETS.md).
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, OL, TB, CO, Q = Z.H, Z.P, Z.UL, Z.OL, Z.TB, Z.CO, Z.Q

C17 = 'checked Dec 17, 2026'
NOTE17 = CO('info', 'About the prices:', 'ranges are figures published by the sources named in each row (' + C17 + '), not quotes we collected. Use them to sanity-check two or three itemized local quotes.')

MORE = {
 'home-wh-expansion.dc.html': dict(blocks=[
   H('What an expansion tank costs'),
   TB(['Item', 'Published figure', 'Source'], [
      ['Installed, average range', '$150 – $450; national average $325', 'Angi'],
      ['Tank only', '$40 – $200 (a 2-gallon tank, enough for many smaller homes, $40 – $60)', 'Angi'],
      ['Labor only', '$50 – $150', 'Angi'],
      ['Replacement, total', '$300 – $800; average $500', 'HomeGuide']]),
   P('HomeGuide lists the tank’s size and type, local labor rates, your location and any permit as what moves the price.'),
   NOTE17,
   H('How long they last and signs of failure'),
   P('HomeServe puts the typical life of a thermal expansion tank at about five to ten years, and suggests replacement when you notice pressure swings, mineral deposits or dripping fixtures.'),
   UL('Water comes out of the air valve when its pin is pressed — the diaphragm has failed.',
      'The whole tank feels warm, top to bottom. Normally only the water end should; a warm air end can mean the membrane has ruptured.',
      'Rust, weeping or a wet spot at the tank fitting.',
      'The T&P valve starts dripping again after heating cycles.'),
   P('A failed tank cannot be repaired; it is replaced as a unit.'),
   H('Expansion tank, T&P valve and PRV: who does what'),
   TB(['Device', 'Job', 'Replaces the others?'], [
      ['Thermal expansion tank', 'Absorbs the extra volume of heated water in a closed system', 'No'],
      ['Temperature & pressure (T&P) relief valve', 'Safety valve that opens if the heater gets too hot or too high in pressure', 'No — always required'],
      ['Pressure-reducing valve (PRV)', 'Lowers high street pressure entering the house', 'No — and it creates the closed system that makes the tank necessary']]),
  ], faq_add=[
   Q('How much does a water heater expansion tank cost?', 'About $150 to $450 installed, with a national average of $325, according to Angi (' + C17 + ').'),
   Q('How long does an expansion tank last?', 'About five to ten years as a rule of thumb, per HomeServe.'),
   Q('How do I know my expansion tank is bad?', 'Water from the air valve, a tank that is warm all over, or a T&P valve that drips again after heating cycles. Have a plumber confirm it.')],
  sources_add=['Angi — Water heater expansion tank cost', 'HomeGuide — Expansion tank replacement cost', 'HomeServe — Water heater expansion tank cost (lifespan)',
               'Hunker — What is a water heater expansion tank (warm-tank sign)']),

 'home-dry-wells.dc.html': dict(blocks=[
   H('What a dry well costs'),
   TB(['Source', 'Published range', 'Note'], [
      ['Angi / HomeAdvisor', '$1,344 – $5,167', 'Average $3,126, from projects reported by members'],
      ['HomeGuide', '$1,200 – $5,200', 'Materials and labor'],
      ['Lawn Love', '$1,165 – $4,420', 'Average $3,030; extremes $500 and $10,000']]),
   TB(['Dry well type', 'Material cost, before installation (HomeGuide)'], [
      ['Gravel pit (seepage pit)', '$50 – $250'], ['Plastic basin', '$90 – $650'], ['Concrete basin', '$300 – $4,500+']]),
   UL('A soil evaluation with test holes costs $100 to $1,000, depending on how many holes are needed (Angi).',
      'Where a permit is needed, HomeAdvisor reports dry well permits typically cost $25 to $50.',
      'Concrete basins hold the most water but need machinery to dig and set, which raises labor cost.'),
   NOTE17,
   H('Signs a dry well is not keeping up'),
   UL('Water backs up at the downspout or inlet during ordinary storms.',
      'The overflow runs in rains the system should handle.',
      'Water still stands in the inspection port days after rain.',
      'Soggy ground or sinking soil over the chamber.'),
   P('The usual causes are sediment and leaves washing in, soil that drains more slowly than the design assumed, or a chamber too small for the roof area. Cleaning gutter guards and the inlet screen prevents the first; the other two need a contractor to re-test the soil and resize or add a unit.'),
   CO('warn', 'Never climb into a dry well or open chamber.', 'Deep pits can collapse. Inspect only through the port from above, and leave cleaning out of large chambers to a contractor.'),
  ], faq_add=[
   Q('How much does a dry well cost?', 'Published averages are roughly $3,000, with typical ranges of about $1,200 to $5,200 (' + C17 + ').'),
   Q('Why is my dry well overflowing?', 'Usually silt or leaves have clogged it, the soil drains slower than planned, or the chamber is too small for the roof area draining to it.')],
  sources_add=['Angi — Dry well installation cost', 'HomeAdvisor — Construct a dry well (permit cost)', 'HomeGuide — Dry well installation cost', 'Lawn Love — Dry well installation cost']),

 'tr-ion-exchange-softening.dc.html': dict(blocks=[
   H('How to tell an efficient softener'),
   P('In May 2026 EPA’s WaterSense program published buyer guidance for softeners. It advises:'),
   UL('Choose demand-initiated regeneration, which is more efficient than a softener that regenerates on a set schedule.',
      'Choose a model certified to NSF/ANSI 44.',
      'Look for 4 gallons of water or less per 1,000 grains of hardness removed, and more than 3,350 grains removed per pound of salt.',
      'Size the system to your hardness and household use.',
      'Install one only where hardness is substantial — EPA gives the example of above 180 mg/L (about 10 grains per gallon) — or where a local water authority or health code recommends it.'),
   P('EPA notes a typical softener uses 20 to 70 gallons of water per regeneration, and some larger systems up to 200 gallons.'),
   H('What NSF/ANSI 44 efficiency certification means'),
   P('According to NSF, a softener certified for efficiency under NSF/ANSI 44 must regenerate on demand and remove at least 3,350 grains per pound of salt (4,000 for models rated for California), using no more than 5 gallons of regeneration water per 1,000 grains. Maker data sheets add that the efficiency rating applies only at the lowest salt setting listed.'),
   H('Worked example (our arithmetic)'),
   P('An industry example published by WaterWorld: regenerating 1 cubic foot of resin with 15 pounds of salt to get 32,000 grains of capacity works out to about 2,133 grains per pound. At the 3,350 grains-per-pound line, the same 32,000 grains would take about 9.6 pounds of salt — roughly a third less salt for the same capacity.'),
   TB(['', 'Timer (clock) regeneration', 'Demand-initiated (metered)'], [
      ['When it regenerates', 'On a set schedule, used or not', 'After a measured amount of water'],
      ['Salt and water use', 'Higher; can regenerate early', 'Lower; matches real use'],
      ['Eligible for NSF/ANSI 44 efficiency rating', 'No', 'Yes']]),
  ], faq_add=[
   Q('How much water does a water softener use?', 'EPA says a typical softener uses 20 to 70 gallons per regeneration, and some large systems up to 200.'),
   Q('What is a good water softener salt efficiency?', 'More than 3,350 grains of hardness removed per pound of salt, the line EPA WaterSense and NSF/ANSI 44 use.'),
   Q('Is a timer or demand softener better?', 'Demand-initiated (metered) regeneration is more efficient, according to EPA WaterSense.')],
  sources_add=['US EPA WaterSense — Water softener fact sheet and guide (May 2026)', 'NSF International, via WaterWorld — Water softening: evaluating efficiency',
               'WaterWorld — In search of softener efficiency (worked example)', 'GE GXSF30V softener owner’s manual (efficiency rating note)']),

 'filt-under-sink-ro.dc.html': dict(blocks=[
   H('How much water an RO system sends to the drain'),
   P('RO membranes need a constant flow to rinse rejected contaminants away. IAPMO R&T, a certifier, says a typical under-sink system sends 5 to 10 gallons to the drain for every gallon of treated water. EPA released a WaterSense specification for point-of-use RO in November 2024: labeled systems send 2.3 gallons or less to the drain per gallon produced, and must also meet NSF/ANSI 58.'),
   P('EPA estimates a WaterSense-labeled model saves more than 3,100 gallons a year on average compared with a typical system — about 47,000 gallons over its life.'),
   TB(['Drain ratio', 'Water to drain for 3 gallons of drinking water a day (our arithmetic)'], [
      ['10 : 1', '30 gallons a day'], ['5 : 1', '15 gallons a day'], ['2.3 : 1 (WaterSense)', 'About 7 gallons a day']]),
   P('Low inlet pressure generally cuts production and raises the drain ratio, which is one reason maker manuals list a minimum feed pressure and why a booster pump can help on a low-pressure well.'),
   H('Reading an RO spec sheet'),
   UL('Contaminants claimed — each one should appear on the NSF/ANSI 58 listing for that exact model.',
      'Efficiency rating or drain ratio — compare with the 2.3 : 1 WaterSense line.',
      'Daily production (gallons per day) — tested at a stated pressure and temperature; colder or lower-pressure water produces less.',
      'Minimum and maximum feed pressure — check against your gauge.',
      'Replacement part numbers and intervals for each stage.'),
  ], faq_add=[
   Q('How much water does reverse osmosis waste?', 'A typical under-sink system sends 5 to 10 gallons to the drain per gallon produced (IAPMO R&T); WaterSense-labeled models send 2.3 gallons or less.'),
   Q('Is there a WaterSense label for RO systems?', 'Yes. EPA published the point-of-use RO specification in November 2024; labeled models must also meet NSF/ANSI 58.')],
  sources_add=['US EPA WaterSense — Point-of-use reverse osmosis systems and specification (Nov 2024)', 'US EPA WaterSense — Point-of-use RO fact sheet',
               'IAPMO R&T — EPA recognizes IAPMO R&T to certify point-of-use RO systems for WaterSense']),

 'bg-pressure-tanks.dc.html': dict(blocks=[
   H('What a replacement costs'),
   TB(['Source', 'Published figure', 'Note'], [
      ['Angi', '$300 – $700', 'Normal range; labor $125 – $200; tanks about $10 – $15 per gallon of capacity'],
      ['Angi', '$100 – $300', 'Older one-compartment (air-over-water) tanks'],
      ['HomeGuide', '$800 – $1,500', 'Average $1,000 with professional labor; $450 low, $3,000+ high']]),
   P('The spread is wide because tank size, type, access and whether the pressure switch or tank tee is replaced at the same visit all change the bill.'),
   NOTE17,
   H('How long tanks last and when to replace'),
   P('HomeAdvisor gives an expected life of about seven to ten years and lists these signs that a tank needs replacing:'),
   UL('Inconsistent water pressure.', 'The pump turning on and off rapidly (short cycling).', 'Visible leaks around the tank.', 'Unusual noises from the well system.', 'Physical damage or corrosion.'),
   P('FreshWater Systems names three common reasons tanks fail — ordinary wear, corrosion from aggressive water, and a failing pressure switch — and suggests a yearly inspection. Angi explains waterlogging: in a tank with no bladder or diaphragm, air and water mix until the air cushion is lost, which is why those older tanks need air added.'),
   CO('warn', 'Short cycling costs more than the tank.', 'A pump that starts every few seconds wears its motor and switch quickly. If you see rapid cycling, have the tank checked soon rather than living with it.'),
   H('Replacing with the right tank'),
   UL('Start from the drawdown you need (pump GPM × minimum run time), not the size printed on the old tank.',
      'Check the new tank’s maximum working pressure against your switch cut-out.',
      'Set the pre-charge before the tank is filled, as the manual directs.',
      'Replace a corroded tank tee, gauge or switch at the same time if a pro recommends it.'),
  ], faq_add=[
   Q('How much does it cost to replace a well pressure tank?', 'Published ranges run from about $300 – $700 (Angi) to $800 – $1,500 (HomeGuide), depending on size and labor (' + C17 + ').'),
   Q('How long does a well pressure tank last?', 'About seven to ten years, according to HomeAdvisor; water quality and correct sizing affect it.'),
   Q('What does a waterlogged pressure tank mean?', 'The tank has lost its air cushion, so the pump short-cycles. In a bladder or diaphragm tank it usually means that part has failed; a pro can tell you whether your model can be repaired or must be replaced.')],
  sources_add=['Angi — Well pressure tank replacement cost', 'HomeGuide — Cost to replace a well pressure tank', 'HomeAdvisor — Well pump install or replace (pressure tank signs and lifespan)',
               'FreshWater Systems — Well pressure tank problems and how to fix them']),
}
