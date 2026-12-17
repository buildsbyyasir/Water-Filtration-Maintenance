# Depth pass 1, part 3 (Dec 17, 2026): final layer for six top guides.
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, OL, TB, CO, Q = Z.H, Z.P, Z.UL, Z.OL, Z.TB, Z.CO, Z.Q

MORE = {
 'brand-culligan.dc.html': dict(blocks=[
   H('After installation: keeping records and checking results'),
   P('Once a system is in, test your water again after a few weeks. For a softener, a simple hardness test at a cold tap should read close to zero; for a drinking-water RO unit, compare tap and RO readings on a TDS meter, and retest any health contaminant with a certified lab. Keep the quote, the model numbers, the certification listings, the installer’s settings (hardness, capacity, regeneration time) and every service invoice together. These records make warranty claims easier, help a different technician service the equipment later, and show a future buyer what was installed and why.'),
   UL('Note the date and settings on a tag attached to the valve.', 'Keep spare O-rings and the filter part numbers on hand.', 'Set a calendar reminder for salt checks and filter changes.'),
 ]),
 'home-sewer-line-cost.dc.html': dict(blocks=[
   H('A realistic timeline from first symptom to finished repair'),
   OL('Day 1: backup or slow drains — stop using water and call a drain service to clear the line.',
      'Same visit or next day: camera inspection with video and depth readings.',
      'Within a week: two or three written quotes based on the same video.',
      'Permit application, and 811 utility marking before digging (usually a few business days).',
      'Repair day or days, then inspection before backfill.',
      'Restoration of lawn, driveway or sidewalk; keep all records.'),
   P('Emergencies compress this, but the order is the same. Rushing past the camera step is the most common reason people pay for the wrong repair.'),
 ]),
 'tr-reverse-osmosis.dc.html': dict(blocks=[
   H('RO compared with other drinking-water options'),
   TB(['Option', 'Strengths', 'Limits'], [
      ['Carbon block filter', 'Chlorine taste, some lead and PFAS if certified; no wastewater', 'Does not reduce dissolved salts, nitrate or fluoride'],
      ['Reverse osmosis', 'Widest range of dissolved contaminants when certified', 'Wastewater, slower flow, more parts to replace'],
      ['Distiller', 'Removes minerals and many contaminants', 'Slow, uses electricity, some volatile compounds carry over'],
      ['Bottled water', 'No equipment', 'Ongoing cost and plastic waste']]),
   P('If your lab report shows only chlorine taste or lead, a certified carbon block filter may be enough. If it shows nitrate, arsenic, fluoride or high TDS, RO is usually the better fit.'),
 ]),
 'sep-pumping.dc.html': dict(blocks=[
   H('How to choose a pumping company'),
   UL('Licensed or registered as your state or county requires.', 'Pumps through the main manhole, not only the inspection port.',
      'Measures scum and sludge and writes them down.', 'Checks baffles or tees and the effluent filter.', 'Gives a written report and keeps records for you.',
      'Quotes digging, filter cleaning and disposal fees up front.'),
   P('Ask neighbors and your county health department which companies they see doing thorough work. A slightly higher price that includes measurements and an inspection report is usually better value than the cheapest pump-out.'),
   H('Cost factors in plain terms'),
   P('Price depends on tank size, how hard the lids are to reach, local disposal fees, travel distance and whether it is an emergency call. Risers that bring lids to the surface cut digging costs at every future visit.'),
 ]),
 'filt-salt-free-vs-softener.dc.html': dict(blocks=[
   H('Checking whether your choice is working'),
   P('With a softener, test the water at a cold tap a few days after installation; hardness should be close to zero, soap should lather easily and spots on glasses should fade. If hardness creeps back, check the salt level, look for a salt bridge and confirm the hardness setting. With a TAC conditioner, a hardness test will still read hard — that is expected. Judge it instead by scale: check the aerators, showerheads and the water heater drain over several months, and compare with how quickly scale built up before.'),
   UL('Photograph a showerhead or kettle before installation for comparison.', 'Flush a little water from the water heater drain each year and look for loose scale.', 'Keep the maker’s media replacement date on the tank.'),
 ]),
 'filt-whole-house-ro.dc.html': dict(blocks=[
   H('Steps to take before buying'),
   OL('Get a full certified lab test, including TDS, hardness, iron, manganese, pH, chloride, sulfate and any health contaminant you suspect.',
      'Ask a water treatment professional whether targeted treatment (softener, iron filter, point-of-use RO) solves the problem.',
      'If whole-house RO is still needed, get a written design: production, recovery, storage, pumps, pre- and post-treatment.',
      'Confirm where the concentrate will go and that it is allowed, especially on septic.',
      'Price five years of operation, not just installation.',
      'Make sure someone local can service it.'),
   P('Taking these steps protects you from paying for a large system that wastes water, needs constant service and still leaves the original problem unsolved.'),
   H('Maintenance schedule at a glance'),
   TB(['Task', 'How often'], [
      ['Check pressures and flows', 'Monthly, or as the designer specifies'],
      ['Sediment and carbon pre-filters', 'As pressure drop or gallons dictate'],
      ['Antiscalant or softener service', 'Per the maker'],
      ['Membrane cleaning or replacement', 'When performance drops'],
      ['UV lamp (if fitted)', 'Yearly'],
      ['Storage tank sanitizing', 'Per the maker']]),
 ]),
}
