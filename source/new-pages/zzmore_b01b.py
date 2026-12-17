# Depth pass 1, part 2 (Dec 17, 2026): second layer for the top guides still under ~1,800 words.
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, OL, TB, CO, Q, CARDS = Z.H, Z.P, Z.UL, Z.OL, Z.TB, Z.CO, Z.Q, Z.CARDS

MORE = {
 'tr-whole-house-vs-pou.dc.html': dict(blocks=[
   H('Installation: what a whole-house system needs'),
   P('A whole-house system goes on the main line after the water meter on city water, or after the pressure tank on a well, and before the water heater so hot and cold water are both treated. Most installers add shutoff valves on each side, a bypass loop so water keeps flowing during service, and pressure gauges before and after the filters. Backwashing media tanks, softeners and iron filters also need a drain with an air gap and, for some models, an electrical outlet.'),
   UL('Space: a level floor with room to change cartridges and add salt or media.', 'Freeze protection: equipment must stay above freezing.',
      'Bonding: if metal pipe is cut and replaced with plastic, an electrician may need to restore the grounding jumper.', 'Permits: many towns require a plumbing permit for work on the main line.'),
   H('Point-of-use options at the kitchen tap'),
   P('Point-of-use systems treat only the water you drink and cook with, which is why they can use finer filtration at a lower cost. Under-sink carbon block filters handle chlorine taste and, if certified, lead and some PFAS. Under-sink reverse osmosis covers a wider range, including nitrate, arsenic and fluoride, when the model is certified for them. Faucet-mount and pitcher filters are the cheapest starting point and suit renters.'),
   P('Whatever you choose, change cartridges on schedule. An overdue cartridge can release what it caught, and a carbon filter that is never changed can grow bacteria inside. Write the change date on the housing.'),
   H('Common mistakes to avoid'),
   UL('Buying a whole-house system to solve a drinking-water health problem that a certified kitchen filter would handle better.',
      'Choosing slim 10-inch cartridges for a whole house — they clog fast and cut pressure.',
      'Skipping a lab test, then treating the wrong problem.',
      'Putting UV ahead of sediment, iron or hardness treatment, which shades or coats the lamp sleeve.',
      'Forgetting the bypass valve, so the house has no water during service.'),
  ], faq_add=[Q('Do I need a plumber to install a whole-house filter?', 'Cutting into the main line is plumbing work; many towns require a permit. Point-of-use units are often homeowner-installable following the manual.')]),

 'brand-culligan.dc.html': dict(blocks=[
   H('Culligan product types at a glance'),
   TB(['Product type', 'What it addresses', 'What to verify'], [
      ['Water softeners', 'Hardness and scale', 'Capacity at each salt setting; NSF/ANSI 44 listing for the exact model'],
      ['Drinking-water RO', 'Dissolved contaminants at one tap', 'NSF/ANSI 58 listing and the contaminants named on it'],
      ['Whole-house filters', 'Sediment, chlorine taste, iron or sulfur', 'Service flow rate and media replacement cost'],
      ['Bottled-water delivery', 'Drinking water without plumbing', 'Delivery fees and cooler rental terms']]),
   P('Product names and features change over time and can vary by local dealer, so base your decision on the model number, its certification listing and the written quote rather than on a brochure.'),
   H('How to compare three softener quotes fairly'),
   OL('Start from the same lab result and the same household water use.',
      'List the grain capacity each quote delivers at a moderate salt setting.',
      'Write down salt and water used per regeneration from each maker’s data.',
      'Add installation, permits, and any drain or electrical work.',
      'Add five years of salt, service visits and filter or resin replacement.',
      'Compare warranty length on tank, resin, valve and labor.'),
   CO('info', 'Our tip:', 'ask every company the same written questions. Differences in the answers often say more than differences in price.'),
   H('Red flags during a home sales visit'),
   UL('A “today only” price that expires if you do not sign immediately.', 'Health claims based on a color-change demo rather than a lab test.',
      'No model number or certification listing in writing.', 'Financing terms you cannot take home to read.', 'Pressure to sign before you have checked cancellation rights.'),
  ], faq_add=[Q('Do I have to use the dealer for salt and service?', 'Usually not for salt. Service depends on the model and valve; ask before buying whether independent technicians can get parts and settings.')]),

 'home-sewer-line-cost.dc.html': dict(blocks=[
   H('How each repair method works'),
   P('A spot repair digs one pit and replaces a short damaged section — the cheapest option when the rest of the pipe is sound. Cured-in-place pipe lining (CIPP) pulls a resin-soaked liner through the old pipe and hardens it, creating a new pipe inside the old one; it needs the old pipe to be mostly round and the line cleaned first. Pipe bursting pulls a cone-shaped head through the old pipe, splitting it outward while a new pipe follows; it needs access pits at each end and suits broken or undersized pipe. Open-trench replacement digs the full length and is often the only option for a sagging line, wrong slope or severe collapse.'),
   TB(['Method', 'Digging', 'Good for', 'Not good for'], [
      ['Spot repair', 'One pit', 'A single break or root intrusion', 'Long runs with many defects'],
      ['Lining (CIPP)', 'Usually none or small', 'Cracks, joint leaks, roots', 'Collapse, bellies, wrong slope'],
      ['Pipe bursting', 'Two pits', 'Broken or undersized pipe on a straight run', 'Many bends; nearby utilities that could be disturbed'],
      ['Trench', 'Full length', 'Bellies, collapse, wrong slope', 'Runs under driveways or mature trees if alternatives work']]),
   H('Preventing repeat problems'),
   UL('Keep grease, wipes and “flushable” products out of drains.', 'Have roots cut and the line inspected if a tree is close to the lateral.',
      'Install a two-way cleanout during any repair so future work is easier.', 'Consider a backwater valve if your local code allows it and your basement has floor drains below street level.',
      'Keep the camera video and repair records with your house documents.'),
  ], faq_add=[Q('How deep is a residential sewer line?', 'It varies by climate and slope — from a couple of feet to well over ten. A locator on the camera head shows the depth at each defect.')]),

 'tr-reverse-osmosis.dc.html': dict(blocks=[
   H('How to choose an RO system'),
   OL('Start from a lab test so you know which contaminants matter.', 'Pick a model certified under NSF/ANSI 58 for those contaminants.',
      'Check that your water pressure, temperature and TDS are within its operating limits.', 'Decide between tank and tankless based on cabinet space and power.',
      'Price the replacement filters and membrane for five years, not just the unit.', 'Check that an air-gap faucet or drain connection meets your local plumbing code.'),
   H('Installation basics'),
   P('An under-sink RO connects to the cold water line with a feed valve, to the sink drain with a saddle above the trap, to a storage tank (unless tankless), and to its own faucet. Most makers recommend discarding the first full tank or two to flush carbon fines and preservative. Check every push-fit connection for drips the next day.'),
   UL('Use the supplied tubing and cut it square.', 'Set tank air pressure with the tank empty, as the manual specifies.', 'Do not connect RO to a water line softened with potassium without checking the maker’s guidance.',
      'Keep the system out of freezing locations.'),
   H('Health questions people ask about RO water'),
   P('RO water is safe to drink when the system is maintained. It contains little calcium or magnesium, but most people get those minerals from food. Because RO removes chlorine, the storage tank and faucet must be kept clean; sanitize the system when you change filters, following the manual. If you are on a private well with a bacteria problem, fix the well and use disinfection — RO alone is not a substitute.'),
  ], faq_add=[Q('Can I connect my refrigerator to an RO system?', 'Often yes with an add-on kit, but the long tubing run and low tank pressure can slow ice makers; follow both makers’ instructions.')]),

 'sep-pumping.dc.html': dict(blocks=[
   H('Signs your tank may need pumping now'),
   UL('Slow drains in several fixtures at once.', 'Gurgling in pipes after flushing.', 'Sewage odor near the tank or drain field.',
      'Wet spots or unusually green grass over the field.', 'Backups in the lowest drains.', 'A high-water alarm on a pump system.'),
   P('These signs can also mean a clogged effluent filter, a failing pump or a saturated drain field. Call a septic professional rather than assuming pumping alone will fix it.'),
   H('Pumping vs inspection vs cleaning'),
   TB(['Service', 'What it involves', 'When'], [
      ['Pumping', 'Removing liquid, scum and sludge through the main opening', 'When measurements show it is due'],
      ['Inspection', 'Checking levels, baffles, filters, pipes and field', 'At least every three years (EPA); yearly for alternative systems'],
      ['Effluent filter cleaning', 'Removing and rinsing the outlet filter', 'As the provider recommends, often at each visit'],
      ['Full cleaning', 'Pumping plus breaking up and removing compacted solids', 'When solids are hard-packed or a tank needs repair']]),
   H('Habits that stretch the time between pumpings'),
   UL('Spread laundry across the week instead of doing it all in one day.', 'Fix running toilets and dripping faucets.', 'Use high-efficiency fixtures and appliances.',
      'Keep grease, wipes, coffee grounds and cat litter out of drains.', 'Limit the garbage disposal, or compost food scraps.', 'Send roof drains and sump water away from the system.'),
  ], faq_add=[Q('Does pumping clean out the drain field?', 'No. Pumping removes solids from the tank only; the drain field is not pumped.')]),

 'filt-salt-free-vs-softener.dc.html': dict(blocks=[
   H('Hardness levels and what they mean for your choice'),
   TB(['Hardness', 'Class (USGS)', 'Typical choice'], [
      ['0–60 mg/L (0–3.5 gpg)', 'Soft', 'Usually no treatment needed'],
      ['61–120 mg/L (3.5–7 gpg)', 'Moderately hard', 'Either; depends on what bothers you'],
      ['121–180 mg/L (7–10.5 gpg)', 'Hard', 'Softener for soap and spots; TAC for scale only'],
      ['Over 180 mg/L (over 10.5 gpg)', 'Very hard', 'Softener usually; check TAC limits carefully']]),
   P('Conversions use 17.1 mg/L per grain per gallon (our arithmetic). Many TAC media list a maximum hardness; above it, scale control drops.'),
   H('Installation differences'),
   P('A softener needs a drain with an air gap for regeneration water, often an electrical outlet for the control valve, space for a brine tank, and a place to store salt. A TAC conditioner usually needs only a tank or cartridge on the main line, a sediment pre-filter, and a bypass. Both should go after any iron or sulfur treatment and before the water heater.'),
   H('Living with each one'),
   UL('Softener: add salt, check for salt bridges, test hardness now and then, and service the valve when needed.', 'TAC: replace media on the maker’s schedule and keep the pre-filter clean; expect water to still test hard.',
      'Either: watch the water heater and fixtures for scale to judge whether it is working.'),
  ], faq_add=[Q('Does a salt-free conditioner work with tankless water heaters?', 'Some makers say so; check the water heater maker’s water-quality requirements and the conditioner’s test data before relying on it.')]),

 'filt-whole-house-ro.dc.html': dict(blocks=[
   H('Who actually needs whole-house RO'),
   P('Whole-house RO is a specialized solution. It makes sense when dissolved solids are so high that water damages fixtures and appliances, when a contaminant must be removed at every tap for a documented reason, or when a lab and a treatment professional find no simpler combination that works. For most homes, a softener plus point-of-use RO at the kitchen tap delivers the same drinking-water quality for a fraction of the cost and water use.'),
   H('Operating costs to plan for'),
   TB(['Cost', 'What drives it'], [
      ['Electricity', 'Booster and repressurization pumps'],
      ['Water to drain', 'Recovery rate and household use'],
      ['Pre-filters and antiscalant', 'Sediment load and hardness'],
      ['Membranes', 'Pretreatment quality and water chemistry'],
      ['Post-treatment', 'Remineralization media, UV lamps'],
      ['Service', 'Professional checks of pressures and flows']]),
   H('Power outages and backup supply'),
   P('Because whole-house RO depends on pumps, a power cut can leave the house without water once storage runs low. Ask whether the system has a manual bypass to untreated water, and consider backup power for the pumps if you live where outages are common.'),
  ], faq_add=[Q('Can whole-house RO water corrode my pipes?', 'Low-mineral water can be corrosive to copper and some metals, which is why post-treatment to adjust pH and minerals is common. Ask the designer how it is handled.')]),
}
