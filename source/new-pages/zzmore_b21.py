# Depth pass 21 (Dec 17, 2026). Each addition answers something searchers of the page's keyword look for
# and the page did not yet cover (checked against the top results; see docs/DEPTH-TARGETS.md).
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, OL, TB, CO, Q = Z.H, Z.P, Z.UL, Z.OL, Z.TB, Z.CO, Z.Q

MORE = {
 'wq-distilled-di-ro.dc.html': dict(blocks=[
   H('What the labels on bottled water mean'),
   P('FDA’s bottled water rule (21 CFR 165.110) lets water made by distillation, deionization, reverse osmosis or another suitable process be sold as “purified water” or “demineralized water” if it meets the U.S. Pharmacopeia definition of purified water. It may instead be named for the process: “distilled water,” “deionized water” or “reverse osmosis water.”'),
   UL('So a jug labelled “purified” may have been made by any of the three methods; the label or the bottler can tell you which.',
      'If an appliance manual says “distilled,” buy water labelled distilled rather than just purified, unless the maker says otherwise.'),
   H('Making it at home'),
   TB(['Method', 'Home equipment', 'What to check'], [
      ['Distillation', 'Countertop distiller', 'Certification to NSF/ANSI 62 for the contaminants you care about; uses electricity for every batch; descale the boiling chamber'],
      ['Reverse osmosis', 'Under-sink system with tank or tankless unit', 'NSF/ANSI 58 certification; sends some water to the drain; filter and membrane changes'],
      ['Deionization', 'Mixed-bed DI cartridge, usually after RO', 'Resin is used up and must be replaced; a TDS meter reading rising above zero shows it is exhausted']]),
   H('Matching the water to the job'),
   TB(['Use', 'Usual choice'], [
      ['CPAP humidifier, some irons and humidifiers', 'Distilled, if the manual says so'],
      ['Drinking and cooking', 'Tap water that meets standards, or RO from a certified system'],
      ['Reef and freshwater aquariums', 'RO/DI, then remineralized as the species needs'],
      ['Spot-free car or window rinse', 'DI or RO/DI'],
      ['Car battery and cooling system top-up', 'Distilled or deionized, as the vehicle manual says']]),
  ], faq_add=[
   Q('Is purified water the same as distilled water?', 'Not necessarily. Under FDA rules, purified water can be made by distillation, deionization or reverse osmosis; distilled water must be made by distillation.'),
   Q('Can I use RO water in a CPAP?', 'Follow the machine’s manual. Many CPAP makers specify distilled water for the humidifier.')],
  sources_add=['US FDA — 21 CFR 165.110 Bottled water (purified, distilled, deionized and reverse osmosis water)', 'NSF/ANSI 62 — Drinking water distillation systems', 'NSF/ANSI 58 — Reverse osmosis drinking water treatment systems']),

 'home-float-valves.dc.html': dict(blocks=[
   H('How big an air gap?'),
   P('The International Plumbing Code treats an air gap as the most dependable backflow protection. For a tank fill, the gap is measured from the lowest point of the water outlet down to the tank’s flood-level rim, and as a rule of thumb it must be at least twice the diameter of the outlet’s effective opening, and never less than 1 inch. Nearby walls can require more. Your local code table sets the exact figure.'),
   TB(['Fill outlet opening', 'Approximate minimum air gap (2 × diameter, 1 in. minimum)'], [
      ['1/2 in.', '1 in.'], ['3/4 in.', '1.5 in.'], ['1 in.', '2 in.'], ['Over 1 in.', 'Twice the opening']]),
   P('Figures in the second column are our arithmetic from the rule above, for an outlet away from walls. Where an air gap is not practical, the code lists backflow assemblies instead — a plumber can tell you which one your local code accepts.'),
   H('Troubleshooting by symptom'),
   TB(['Symptom', 'Likely cause', 'What to try'], [
      ['Tank overflows', 'Float stuck or waterlogged; seat worn', 'Free or replace the float; replace the washer or seat'],
      ['Valve chatters or hammers', 'Float bobbing on ripples; high pressure', 'Add a stilling tube around the float; fit a pressure reducer'],
      ['Tank fills slowly', 'Debris in the inlet screen; valve too small', 'Clean the screen; check the valve’s flow rating at your pressure'],
      ['Tank level drops but valve won’t open', 'Arm bent or float tangled', 'Straighten the arm; clear the float’s travel']]),
   H('Cisterns and stock tanks'),
   UL('Cover potable tanks and screen vents and overflows so animals and insects stay out.', 'In freezing climates, use a heated or frost-protected valve for stock troughs.',
      'Inspect the valve at least seasonally; a stuck valve can waste a large amount of water or leave animals without it.'),
  ], faq_add=[
   Q('How high above the water should a float valve outlet be?', 'High enough to leave an air gap above the tank’s flood-level rim: generally at least twice the outlet diameter and never less than 1 inch, under the International Plumbing Code.'),
   Q('Why does my float valve hammer?', 'Usually the float is bobbing on ripples or the pressure is high. A stilling tube around the float or a pressure reducer often fixes it.')],
  sources_add=['International Code Council — 2018 IPC Code Essentials: backflow protection and air gaps (Section 608)', 'ICC PMG CodeNotes — Backflow prevention']),

 'sep-holding-tanks.dc.html': dict(blocks=[
   H('What state rules can require: Minnesota example'),
   P('Holding tank rules vary by state and county. Minnesota’s septic rule is a clear example of what to expect:'),
   UL('Minimum size for a home: 1,000 gallons or 400 gallons per bedroom, whichever is greater.', 'An alarm that signals at 75% of capacity, unless pumping is regularly scheduled.',
      'The tank must meet the same watertightness, setback and access rules as septic tanks.'),
   P('For a four-bedroom home under that rule, the minimum is 4 × 400 = 1,600 gallons (our arithmetic). Some local standards, such as the University of Minnesota’s campus septic standard, allow holding tanks only where a conventional or other approved system cannot be installed.'),
   H('How often will it need pumping?'),
   P('Divide the usable volume by daily water use. A 1,600-gallon tank with an alarm at 75% holds about 1,200 gallons before the alarm. A household using 150 gallons a day would reach the alarm in about 8 days (our arithmetic). That is why water saving matters so much with a holding tank.'),
   TB(['Daily use', 'Days to 75% of a 1,600-gal tank (our arithmetic)'], [['100 gal', 'about 12'], ['150 gal', 'about 8'], ['200 gal', 'about 6']]),
   H('Ways to cut pumping trips'),
   UL('Low-flow toilets and showerheads; full loads only in washers.', 'Keep water softener backwash and sump pumps out of the tank if your rules allow another outlet.', 'Fix running toilets right away — one can fill a tank fast.', 'Ask the pumper about a regular schedule; some rules drop the alarm requirement when pumping is scheduled.'),
  ], faq_add=[
   Q('How big does a holding tank need to be?', 'It depends on local rules. Minnesota, for example, requires at least 1,000 gallons or 400 gallons per bedroom, whichever is greater.'),
   Q('Does a holding tank need an alarm?', 'Usually. Minnesota requires one that signals at 75% of capacity unless pumping is regularly scheduled.')],
  sources_add=['Minnesota Rules 7080.2290 — Holding tanks', 'University of Minnesota — Septic standard (holding tanks)']),

 'prob-ro-system-problems.dc.html': dict(blocks=[
   H('The numbers to check first'),
   TB(['Check', 'Typical value in maker manuals', 'What a wrong value causes'], [
      ['Feed water pressure', 'Often at least 40 psi (some systems 30 psi)', 'Slow production, poor TDS rejection, constant draining'],
      ['Tank air pressure, tank empty', 'About 5 – 7 psi (some makers 7 – 8)', 'Too low: little water at the faucet; too high: tank won’t fill'],
      ['Feed water TDS and hardness', 'Many manuals list a maximum TDS and hardness', 'Above the limit, membranes foul or scale faster'],
      ['Filter and membrane schedule', 'Filters often yearly; membranes every few years', 'Bad taste, slow flow, rising TDS']]),
   P('RO systems shut off when tank pressure reaches about two-thirds of the line pressure, according to Fresh Water Systems’ troubleshooting guide — so low house pressure means less water in the tank and more water to the drain.'),
   H('Low pressure fixes'),
   UL('On a well, check the pressure switch setting with your pump installer.', 'Look for a clogged sediment prefilter — it is the most common cause of a sudden drop.',
      'Where pressure is simply low, makers offer permeate pumps or booster pumps sized for RO; check that your model supports one.'),
   H('When the tank holds too little'),
   P('A full tank takes a few hours to refill on most systems. If you get far less than the tank’s rated volume, empty the tank, set the air to the maker’s value with a low-pressure gauge, and let it refill. If air keeps leaking out or water comes out of the air valve, the bladder has failed and the tank needs replacing.'),
  ], faq_add=[
   Q('What pressure should an RO tank be?', 'Most maker manuals say about 5 – 7 psi of air when the tank is empty; some say 7 – 8 psi. Check yours.'),
   Q('Why is my RO system slow?', 'Most often low feed pressure, clogged prefilters or wrong tank air pressure. Many systems need at least 40 psi of feed pressure.')],
  sources_add=['Home Master RO owner’s manual (feed 40 – 100 psi; tank 7 psi)', 'Brita help center — RO storage tank pressure (5 – 7 psi empty)', 'GE Appliances — Reverse osmosis: reasons for little or no water (40 psi minimum)',
               'Fresh Water Systems — How to troubleshoot your reverse osmosis system']),
}
