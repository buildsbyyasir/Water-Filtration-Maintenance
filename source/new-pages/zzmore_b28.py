# Depth pass 28 (Dec 17, 2026) — 16 cost pages toward 1,300 words (tools in tools_guide.py).
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, OL, TB, CO, Q = Z.H, Z.P, Z.UL, Z.OL, Z.TB, Z.CO, Z.Q

C17 = 'checked Dec 17, 2026'
SEPTIC_SAFETY = CO('warn', 'Safety:', 'never open, enter or lean into a septic tank. Sewer gases can kill within minutes.')

MORE = {
 'cost-sewer-camera.dc.html': dict(blocks=[
   H('Access changes the price most'),
   TB(['Situation', 'Published range', 'Source (' + C17 + ')'], [
      ['Home with a cleanout', '$125–$500', 'HomeAdvisor, HomeGuide'],
      ['No cleanout (toilet pulled for access)', '$175–$750', 'HomeAdvisor, HomeGuide'],
      ['Added to a home inspection', '$100–$250', 'HomeGuide'],
      ['Roto-Rooter camera inspection', '$295–$350', 'HomeGuide']]),
   P('HomeAdvisor notes the price covers the inspection only; any repair found is extra. Angi adds that line length is the other main cost factor.'),
   H('If the camera finds a problem'),
   TB(['Fix', 'Published range per foot (Angi)'], [['Dig and replace', '$50–$250'], ['Cured-in-place lining', '$80–$250'], ['Pipe bursting', '$60–$200']]),
   P('Our arithmetic: a 60-ft lateral at $80–$250 per foot for lining is $4,800–$15,000 — which is why a clear, measured recording matters before you accept a quote.'),
   UL('Ask whether a spot repair at the defect is possible instead of the whole line.', 'Ask the contractor to re-scope after the repair and give you the video.'),
  ], faq_add=[
   Q('Why does a sewer scope cost more without a cleanout?', 'The plumber must pull a toilet for access; HomeAdvisor lists $175–$750 versus $125–$500 with a cleanout (checked Dec 17, 2026).')],
  sources_add=['HomeAdvisor — Sewer line camera inspection cost', 'HomeGuide — Sewer camera inspection cost', 'Angi — Sewer line replacement or repair costs']),

 'cost-hydro-jetting.dc.html': dict(blocks=[
   H('When the camera shows more than a clog'),
   P('If jetting reveals broken or root-filled pipe, the next price is a repair. Angi publishes these per-foot ranges:'),
   TB(['Repair method', 'Per foot (Angi, ' + C17 + ')'], [['Dig and replace', '$50–$250'], ['Trenchless (overall)', '$60–$250'], ['Cured-in-place (CIPP) lining', '$80–$250'], ['Pipe bursting', '$60–$200']]),
   P('Angi also lists root removal at $100–$600 as a separate line. This Old House notes trenchless repairs can last up to 50 years.'),
   H('Our arithmetic: jet again or fix once?'),
   P('A 50-ft lateral lined at $80–$250 per foot is $4,000–$12,500. At $475 per jetting visit, that equals roughly 8 to 26 visits. If roots return every year, the break-even comes within the lining’s expected life; if the line clogs once a decade, jetting stays cheaper.'),
   UL('Ask for the before-and-after video.', 'Ask what nozzle and pressure will be used for your pipe material.'),
  ], faq_add=[
   Q('How much does sewer pipe lining cost?', 'Angi lists cured-in-place lining at $80–$250 per foot (checked Dec 17, 2026).')],
  sources_add=['Angi — Sewer line replacement or repair costs', 'This Old House — Sewer line repair']),

 'cost-well-inspection.dc.html': dict(blocks=[
   H('What an annual checkup should include'),
   P('The National Ground Water Association recommends a yearly well checkup by a licensed or certified contractor. NGWA lists these items:'),
   UL('A flow test to determine system output, with the water level checked before and during pumping.', 'Pump motor performance (amp load, grounding, line voltage).', 'Pressure tank and pressure switch contact.', 'A check that the cap, casing and equipment meet sanitary and code requirements.', 'A water test for coliform bacteria, nitrate and anything of local concern, including PFAS where relevant.'),
   P('NGWA also advises testing whenever taste, odor or appearance changes, and keeping the construction report and yearly test results on file. Indiana DNR suggests spring, before peak water use.'),
   H('A one-time vs yearly budget (our arithmetic)'),
   P('If a basic yearly checkup costs $250 (low end of HomeGuide’s inspection range) and a bacteria-plus-nitrate test about $100, a decade of checkups is about $3,500 — less than two pump replacements at Angi’s $1,897 average.'),
  ], faq_add=[
   Q('How often should a private well be inspected?', 'NGWA and CDC recommend a checkup every year, plus testing when water changes.')],
  sources_add=['National Ground Water Association — Annual well inspection recommendations', 'Indiana DNR — Schedule your annual water well checkup', 'CDC — Private well maintenance']),

 'cost-pressure-tank.dc.html': dict(blocks=[
   H('Buy the right size, not just the same size'),
   P('Tank size follows pump flow. Installers commonly size for at least one minute of pump run time per cycle; Pentair’s WellMate sheet gives the formula pump gpm × minimum run time ÷ drawdown multiplier = tank size.'),
   TB(['Pump flow', 'Drawdown needed at 1 minute (our arithmetic)'], [['5 gpm', '5 gal'], ['10 gpm', '10 gal'], ['15 gpm', '15 gal']]),
   P('A tank that is too small makes the pump start more often, which shortens pump life — a common reason a cheap tank swap turns into a pump replacement later.'),
   H('Before you pay for a new tank'),
   UL('Check precharge with the tank empty: 2 psi below cut-in (Amtrol, Pentair).', 'Water from the air valve means a failed bladder — replacement, not recharge.', 'Ask the installer to set precharge and record it on the invoice.'),
  ], faq_add=[
   Q('What size pressure tank do I need?', 'Enough drawdown for at least about one minute of pump run time: roughly 10 gallons of drawdown for a 10 gpm pump.')],
  sources_add=['Pentair WellMate — In-line pressure tank data sheet', 'Amtrol — Well tank FAQs']),

 'cost-slab-leak.dc.html': dict(blocks=[
   H('Price by repair method'),
   TB(['Method', 'Published range', 'Source (' + C17 + ')'], [
      ['Pipe lining', '$500–$3,500', 'HomeGuide'],
      ['Dig into slab and replace pipe', '$700–$5,000', 'HomeGuide'],
      ['Reroute plumbing', '$3,900–$7,500 (HomeGuide); $600–$4,000 (HomeAdvisor)', 'HomeGuide, HomeAdvisor'],
      ['Replace the slab', '$5,400–$10,800', 'HomeGuide'],
      ['Overall slab leak repair', '$630–$4,400 normal; about $2,280 average', 'HomeAdvisor']]),
   P('Fixr’s range is $1,000–$4,000, about $2,500 on average, including leak detection, tunneling and crack filling. The spread between sources reflects what each counts as one job.'),
   H('Choosing a method'),
   UL('One leak, sound pipe, easy floor access: a spot repair is often reasonable.', 'Repeat leaks or old pipe: compare reroute or repipe against repeated spot repairs.', 'Expensive flooring: tunneling or rerouting may cost less than replacing finishes.'),
  ], faq_add=[
   Q('Is rerouting cheaper than breaking the slab?', 'Sometimes. HomeAdvisor lists reroutes at $600–$4,000; HomeGuide lists $3,900–$7,500. Compare both quotes with flooring costs.')],
  sources_add=['HomeGuide — Slab leak repair cost', 'HomeAdvisor — Slab leak repair cost', 'Fixr — Slab leak repair cost']),

 'cost-repipe.dc.html': dict(blocks=[
   H('How long old pipe lasts'),
   P('Lifespan estimates vary by source and water chemistry. Common ranges quoted by plumbers and inspectors:'),
   TB(['Material', 'Typical quoted lifespan'], [['Galvanized steel supply pipe', 'About 20–50 years; many fail after 40'], ['Copper', 'About 50 years or more'], ['Brass', 'About 40–70 years']]),
   P('InspectAPedia notes galvanized supply pipe was common until about 1950 and typically lasts 40–60 years, so where it remains in a house today it is usually near the end of its life.'),
   H('When galvanized pipe raises a lead question'),
   P('Cape May City notes that galvanized pipe once downstream of a lead service line can trap lead particles and release them later. If your home ever had a lead service line, test for lead before and after a repipe.'),
   UL('Ask the utility whether your service line is listed as lead or galvanized-requiring-replacement.', 'Ask about lead service line replacement programs before paying privately.'),
  ], faq_add=[
   Q('How long do galvanized water pipes last?', 'Quoted ranges are about 20–50 years; InspectAPedia says 40–60 years, so most remaining galvanized pipe is near the end of its life.')],
  sources_add=['InspectAPedia — Galvanized iron pipes', 'Benjamin Franklin Plumbing — How long will your pipes last', 'Repipe.com — How long do galvanized pipes last', 'Cape May City — Why you need to swap out your galvanized pipes']),

 'cost-septic-inspection.dc.html': dict(blocks=[
   H('What a standard point-of-sale inspection checks'),
   P('Many inspectors work to the National Association of Wastewater Technicians (NAWT) standards. An EPA webinar describes them as a standard method for real-estate inspections, adapted to state and local rules.'),
   TB(['Step', 'Purpose'], [['Septic tank inspection', 'Measure layers, check baffles and watertightness'], ['Hydraulic load test (HLT)', 'Add a set volume of water and watch whether it backs up or surfaces'], ['Site assessment', 'Wet spots, setbacks, odors'], ['Report and plot plan', 'Written record for buyer and seller']]),
   P('NAWT says an HLT is meant for soil treatment areas that have been in continuous use for at least 30 days; vacant homes may not give a meaningful result. Marin County’s guideline describes a test of about 150 gallons over 20–30 minutes for gravity leachfields.'),
   SEPTIC_SAFETY,
  ], faq_add=[
   Q('What is a hydraulic load test?', 'Adding a measured volume of water to see whether the drain field accepts it without backing up or surfacing.')],
  sources_add=['National Association of Wastewater Technicians — Inspection standards (2025)', 'Marin County EHS — Performance evaluation guideline', 'US EPA — NAWT webinar transcript']),

 'cost-reverse-osmosis.dc.html': dict(blocks=[
   H('Our arithmetic: what the drain water costs'),
   P('At the 20% efficiency in our table, a home making 2 gallons of RO water a day sends about 2,920 gallons a year to drain. At a combined water-and-sewer rate of $10 per 1,000 gallons (an example rate), that is about $29 a year; at 30% efficiency, about $17. On a well with septic, the cost is pump run time and extra septic loading instead.'),
   H('Point-of-use versus whole-house'),
   UL('Point-of-use RO treats one faucet and is the common home setup.', 'Whole-house RO needs a storage tank, repressurizing pump and often post-treatment for corrosive water.', 'Many contaminants only need treatment at the drinking tap.'),
  ], faq_add=[
   Q('Does RO waste water raise my bill much?', 'For point-of-use systems, usually tens of dollars a year at typical rates, by our arithmetic; check your own rate.')],
  sources_add=[]),

 'cost-drain-field.dc.html': dict(blocks=[
   H('Partial fixes worth pricing first'),
   P('HomeGuide lists drain field repair or rejuvenation at $1,000–$5,000 — far below replacement. HomeServe notes that if the field is overloaded by water use, enlarging it may be the fix, and that clogged lines can sometimes be cleared by jetting.'),
   UL('Fix running toilets and leaks first — overloading is a common cause.', 'Ask whether a single failed trench or a distribution box can be replaced alone.', 'Ask what the professional expects jetting or resting to buy, in years.'),
  ], faq_add=[
   Q('Can a failing drain field be repaired instead of replaced?', 'Sometimes. HomeGuide lists repair or rejuvenation at $1,000–$5,000 (checked Dec 17, 2026).')],
  sources_add=['HomeServe — Drain field repair costs']),

 'cost-sump-pump.dc.html': dict(blocks=[
   H('Backup options and their published costs'),
   TB(['Backup type', 'Published installed cost', 'Source (' + C17 + ')'], [
      ['Battery backup', '$600–$2,000+', 'HomeGuide'],
      ['Water-powered backup', '$300–$1,000', 'HomeGuide'],
      ['Combination primary + backup', '$1,000–$3,000', 'HomeGuide']]),
   P('Water-powered backups use city water pressure, so they do not work on a private well (HomeGuide, Consumer Reports). Consumer Reports says they typically use about 2 gallons of city water to remove 1 gallon from the pit; Ferguson notes many municipalities require a permit and inspection of the backflow preventer. Angi says even good backup batteries are meant to last up to about five years.'),
  ], faq_add=[
   Q('Can I use a water-powered sump backup with a well?', 'No. They need municipal water pressure.')],
  sources_add=['HomeGuide — Sump pump battery backup cost', 'Consumer Reports — Sump pump buying guide', 'Angi — Sump pump backup options', 'Ferguson — Sump pump backup options']),

 'cost-alternative-septic.dc.html': dict(blocks=[
   H('Who may service the system'),
   UL('Iowa requires a maintenance contract for the life of an ATU, with servicing by a manufacturer’s certified technician.', 'Florida requires a current maintenance contract with an approved entity as a condition of system approval.', 'In Texas, after the first two years, some owners may do certain maintenance themselves; Austin requires contracts in perpetuity for some advanced systems.'),
   P('Ask whether your quote includes the first contract period and what renewal costs — it is a recurring line for the life of the system.'),
  ], faq_add=[
   Q('Can I maintain my own aerobic septic system?', 'It depends on the state; Iowa requires a certified technician for the life of the system.')],
  sources_add=['Iowa Administrative Code 567—69.14', 'Florida Administrative Code 62-6.012', 'City of Austin — OSSF maintenance requirements']),

 'cost-septic-pumping.dc.html': dict(blocks=[
   H('How often you will pay'),
   TB(['Source', 'Guidance'], [['US EPA', 'Inspect about every 3 years; typical household tanks pumped every 3–5 years'], ['Massachusetts Title 5', 'At least every 3 years; yearly with a garbage grinder'], ['Ohio State Extension', '1,000-gal tank: about 5.9 years for 2 people, 2.6 for 4, 1.5 for 6']]),
   H('Yearly cost worked example (our arithmetic)'),
   P('A $450 pumping every 3 years is $150 a year; with a garbage disposal and a yearly schedule, it is $450 a year. Measured sludge depth, not the calendar alone, should set your interval.'),
   SEPTIC_SAFETY,
  ], faq_add=[
   Q('How much should I budget yearly for septic pumping?', 'About the pumping price divided by your interval — $150 a year for a $450 visit every 3 years, by our arithmetic.')],
  sources_add=['US EPA — How to care for your septic system', 'Massachusetts 310 CMR 15.351', 'Ohio State University Extension AEX-740']),

 'cost-whole-house-water-filter.dc.html': dict(blocks=[
   H('Installation details that raise the bill'),
   UL('A bypass valve so the filter can be serviced without shutting off the house.', 'Pressure gauges before and after the housing to time cartridge changes.', 'Larger housings and ports for homes with high peak flow.'),
  ], faq_add=[], sources_add=[]),

 'cost-well-drilling.dc.html': dict(blocks=[
   H('Contract terms to settle before drilling'),
   P('NGWA’s hiring guide suggests a written contract and lists liability insurance for both owner and contractor, and a statement that all work complies with local and state rules. Also agree in writing:'),
   UL('Price per foot and the maximum depth you approve before the driller must call you.', 'What happens if the hole is dry or low-yield.', 'Casing type and length, grouting and disinfection.', 'Who files the well log with the state.'),
  ], faq_add=[
   Q('What should a well drilling contract include?', 'NGWA lists insurance and code compliance; also set per-foot price, a depth limit, dry-hole terms, casing and grouting.')],
  sources_add=['National Ground Water Association — How to hire a water well contractor']),

 'cost-tankless-water-heater.dc.html': dict(blocks=[
   H('Ten-year view'),
   P('Add the install quote, yearly descaling (Navien recommends at least yearly) and any gas line or venting work. Compare that total, not just the unit price, with a tank replacement.'),
  ], faq_add=[], sources_add=[]),

 'cost-well-pump.dc.html': dict(blocks=[
   H('Same visit, two decisions'),
   P('Pulling the pump is often the largest labor item. If the pressure tank is also near the end of its life, replacing both on one visit avoids a second service call.'),
  ], faq_add=[], sources_add=[]),
}

# --- second round: close the remaining gap to 1,300 ---
EXTRA = {
 'cost-sewer-camera.dc.html': [
   H('Buying a house: why the scope is separate'),
   P('Thumbtack notes that a standard home inspection includes plumbing but usually not the sewer line; most home inspectors sell the camera check as an add-on. Redfin explains that the camera runs through the cleanout or a drain to the city connection or the septic tank, and flags outdated materials such as Orangeburg, clay or old cast iron.'),
   UL('Ask for the full video and a written note of footage distances for each defect.', 'If a defect shows up, you can ask the seller to repair it, lower the price or give a credit (List with Clever).', 'Schedule the scope before your inspection contingency ends.'),
 ],
 'cost-hydro-jetting.dc.html': [
   H('Lining or bursting: how they differ'),
   P('Cured-in-place lining puts a resin liner inside the old pipe, which stays in the ground. Pipe bursting breaks the old pipe apart while pulling a new one through the same path. Angi notes bursting sits at the high end of trenchless prices and can cost up to 50% more than open excavation.'),
   P('Trenchless work saves restoration costs. This Old House lists resodding a lawn at $0.50–$2 per square foot and replacing an asphalt driveway at $1–$15 per square foot (checked Dec 17, 2026) — add these to any dig-and-replace quote before comparing.'),
 ],
 'cost-well-inspection.dc.html': [
   H('Between yearly checkups'),
   P('NGWA and Nebraska’s environment department ask owners to do a few checks themselves. None of them involve opening electrical boxes or entering the well.'),
   UL('Look at the well cap for cracks and make sure it is sealed.', 'Check the casing above ground for damage.', 'Keep chemicals, fuel and fertilizer away from the wellhead.', 'Note any change in taste, smell or color and test when it happens.', 'Keep the construction report, service records and test results together.'),
 ],
 'cost-pressure-tank.dc.html': [
   H('Signs the tank, not the pump, is the problem'),
   UL('The pump clicks on and off every few seconds while one tap runs (short cycling).', 'Pressure swings sharply at the shower.', 'Water comes out of the air valve on top of the tank.', 'The tank sounds or feels full of water when tapped near the top.'),
   P('Our arithmetic: with only 1 gallon of drawdown, a 5 gpm faucet empties the tank in about 12 seconds, so the pump could start about 5 times a minute. Fixing the tank usually costs far less than the pump it protects.'),
 ],
 'cost-slab-leak.dc.html': [
   H('Signs that point to a slab leak'),
   UL('Warm spots on the floor, which can mean a hot-water line is leaking (Angi).', 'The sound of running water when nothing is on (HomeAdvisor).', 'Sustained low pressure, new foundation cracks, or warped floorboards (This Old House).', 'A water meter that keeps moving with every fixture off.'),
   P('Turn off the water and call a licensed plumber; leak detection before any digging keeps the repair small.'),
 ],
 'cost-repipe.dc.html': [
   H('Mixing old and new pipe'),
   P('A partial repipe often joins new copper to old galvanized steel. Square One Insurance notes corrosion occurs when steel is connected directly to copper or brass, so the joint needs a proper dielectric fitting. Ask the plumber how each transition will be made, or price a full repipe instead of repeated partial fixes.'),
 ],
 'cost-reverse-osmosis.dc.html': [
   H('Questions to ask before you buy'),
   UL('Is this exact model certified to NSF/ANSI 58, and for which contaminants?', 'What efficiency rating is listed on the certification?', 'What do the replacement filters and membrane cost today?', 'Does the price include the faucet, drain saddle and installation?'),
 ],
 'cost-septic-inspection.dc.html': [
   H('Negotiating the result'),
   P('Penn State Extension notes that the inspection cost and any repairs found can often be negotiated into the sale, and that skipping the inspection risks problems that only appear after move-in. Get the report before your contingency deadline.'),
 ],
 'cost-septic-pumping.dc.html': [
   H('On pump-out day'),
   UL('Ask for the sludge and scum depths in writing.', 'Ask whether the baffles and effluent filter look sound.', 'Keep the ticket with the date and gallons pumped.'),
 ],
 'cost-sump-pump.dc.html': [
   H('Our arithmetic: water a water-powered backup uses'),
   P('At about 2 gallons of city water per gallon removed, clearing 500 gallons from the pit uses about 1,000 gallons — about $10 at an example $10 per 1,000-gallon rate.'),
 ],
 'cost-tankless-water-heater.dc.html': [
   UL('Ask whether the gas line or venting needs upgrading, and what it adds.', 'Ask what descaling service costs if you will not do it yourself.'),
 ],
 'cost-well-drilling.dc.html': [
   H('Keep the paperwork'),
   P('NGWA and Mississippi’s environmental agency advise keeping the construction report and later test results somewhere safe. The well log is what the next contractor or buyer will ask for.'),
 ],
 'cost-well-pump.dc.html': [
   P('Ask the installer to write the pump model, setting depth and amp reading on the invoice; the next yearly checkup can compare against them.'),
 ],
 'cost-whole-house-water-filter.dc.html': [
   P('A pressure difference between the two gauges that grows over time is a good sign the cartridge is loading up; change it before flow drops badly.'),
 ],
 'cost-drain-field.dc.html': [
   H('Protect the new field'),
   UL('Do not drive or park on it.', 'Plant trees and shrubs away from it.', 'Keep roof drains and sump discharge away from it.', 'Fix leaks quickly so the field is not overloaded.'),
 ],
}
EXTRA_SRC = {
 'cost-sewer-camera.dc.html': ['Thumbtack — Plumbing inspection cost', 'Redfin — What is a sewer scope inspection', 'List with Clever — Sewer line inspection'],
 'cost-hydro-jetting.dc.html': ['Angi — What is pipe bursting', 'This Old House — Sewer line replacement cost'],
 'cost-well-inspection.dc.html': ['Nebraska Department of Water, Energy and Environment — Proper water well construction and maintenance'],
 'cost-slab-leak.dc.html': ['Angi — What is a slab leak', 'This Old House — Slab leak repair cost'],
 'cost-repipe.dc.html': ['Square One Insurance — Galvanized steel plumbing'],
 'cost-septic-inspection.dc.html': ['Penn State Extension — On-lot septic system inspections during real estate transactions'],
 'cost-sump-pump.dc.html': [],
 'cost-well-drilling.dc.html': ['Mississippi DEQ — Homeowner’s water well checklist'],
 'cost-drain-field.dc.html': ['US EPA — How to care for your septic system'],
}
for _k, _b in EXTRA.items():
    MORE[_k]['blocks'] = MORE[_k]['blocks'] + _b
    MORE[_k]['sources_add'] = MORE[_k]['sources_add'] + EXTRA_SRC.get(_k, [])

# --- third round: small finishing notes ---
EXTRA3 = {
 'cost-drain-field.dc.html': P('Before signing for replacement, ask for the inspection or load-test findings in writing, so a second contractor can price the same scope and you can see whether a repair was ruled out.'),
 'cost-hydro-jetting.dc.html': P('Our arithmetic: on a 60-ft line, $10 per foot of difference between two lining quotes is $600. Compare quotes on the same length, access points and restoration, not just the headline price.'),
 'cost-repipe.dc.html': P('Ask whether wall patching and painting are in the price; they are often quoted separately.'),
 'cost-reverse-osmosis.dc.html': P('Write the purchase date and filter change dates on the housing; RO costs climb fastest when prefilters are left too long and the membrane fouls early.'),
 'cost-septic-inspection.dc.html': P('Ask which standard the inspector follows (NAWT or a state protocol) and whether pumping is included.'),
 'cost-septic-pumping.dc.html': P('Mark the lid locations on a sketch for next time.'),
 'cost-slab-leak.dc.html': P('Photograph floors and walls before work starts and keep every invoice; your insurer may ask for both when you claim the water damage.'),
 'cost-sump-pump.dc.html': P('Test it yearly.'),
 'cost-well-drilling.dc.html': P('Ask for a copy.'),
 'cost-well-inspection.dc.html': P('Ask the contractor to note each reading on the report so next year’s visit can compare.'),
 'cost-pressure-tank.dc.html': P('Ask the installer to note the tank size, precharge and pump cut-in and cut-out pressures on the invoice for future service.'),
 'cost-well-pump.dc.html': P('Keep that invoice with the well log.'),
 'cost-whole-house-water-filter.dc.html': P('Note the date on the housing.'),
}
for _k, _b in EXTRA3.items():
    MORE[_k]['blocks'] = MORE[_k]['blocks'] + [_b]
