# Depth pass 22 (Dec 17, 2026). Each addition answers something searchers of the page's keyword look for
# and the page did not yet cover (checked against the top results; see docs/DEPTH-TARGETS.md).
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, OL, TB, CO, Q = Z.H, Z.P, Z.UL, Z.OL, Z.TB, Z.CO, Z.Q

C17 = 'checked Dec 17, 2026'
NOTE17 = CO('info', 'About the prices:', 'figures are published by the sources named (' + C17 + '), not quotes we collected. Site, soil, permits and access change the total.')

MORE = {
 'sep-drain-field-anatomy.dc.html': dict(blocks=[
   H('What drain field work costs'),
   TB(['Job', 'Published range', 'Source'], [
      ['Drain field repair or rejuvenation', '$1,000 – $5,000', 'HomeGuide'],
      ['Drain field replacement', '$3,000 – $15,000', 'HomeGuide'],
      ['Septic tank and drain field replaced together', '$2,000 – $20,000; average about $6,000', 'Angi'],
      ['Permits for a new drain field', '$400 – $2,000', 'Angi']]),
   NOTE17,
   H('What sets the size of a field'),
   UL('How fast the soil absorbs water — measured by a perc test or soil evaluation.', 'The design flow, which most codes base on the number of bedrooms, not on how many people live there.',
      'Depth to groundwater, bedrock or restrictive layers, which can force a mound or other alternative design.', 'Local rules for trench width, spacing and setbacks.'),
   P('That is why a field cannot simply be copied from a neighbor’s: two lots on the same road can need very different systems.'),
   H('What a professional checks when a field struggles'),
   OL('Tank levels and baffles — high levels can point to a field that is not accepting effluent.', 'The distribution box, for settling or solids.', 'Inspection ports in the trenches, for ponded effluent.',
      'Water use records and leaks, since overloading is a common cause.', 'Whether resting, a second field or replacement is the right fix under local rules.'),
  ], faq_add=[
   Q('How much does it cost to replace a drain field?', 'HomeGuide lists $3,000 to $15,000 (' + C17 + '); soil, size, access and permits drive the price.'),
   Q('How is drain field size decided?', 'From the soil’s absorption rate and the design flow, usually based on bedrooms, under your state or county code.')],
  sources_add=['HomeGuide — Drain or leach field replacement cost', 'Angi — Septic tank and drain field replacement cost']),

 'filt-resin.dc.html': dict(blocks=[
   H('Clean or replace?'),
   TB(['Finding', 'Usual answer'], [
      ['Capacity down, beads look whole, iron in the water', 'Try a manufacturer-approved resin cleaner and add iron pretreatment'],
      ['Beads broken, mushy or swollen', 'Replace — usually chlorine or chloramine damage'],
      ['Beads in faucets or the brine tank', 'Replace the distributor or underdrain; resin often at the same time'],
      ['Resin over a decade old with steady capacity loss', 'Plan replacement']]),
   H('What resin replacement costs'),
   P('HomeGuide puts resin replacement at about $200 to $400, and notes that if resin fragments are reaching the house, the bottom distributor also needs replacing. Angi lists general softener repairs at $160 to $980 and suggests a 50% rule: if a repair costs more than half the price of a new unit, replacement may make more sense.'),
   NOTE17,
   H('Standard and high-crosslink resin'),
   P('Softener resin is sold in standard grades and in higher-crosslink grades meant to stand up better to chlorine. Sellers of high-crosslink resin claim it lasts considerably longer in chlorinated water; we have not seen independent testing that puts a reliable number on that, so treat lifespan claims as estimates. On chlorinated or chloraminated city water, a carbon prefilter protects any resin.'),
  ], faq_add=[
   Q('How much does it cost to replace water softener resin?', 'HomeGuide puts it at about $200 to $400 (' + C17 + '); more if the distributor also needs replacing.'),
   Q('Can chlorine damage softener resin?', 'Yes. Chlorine and chloramine break down resin beads over time; a carbon prefilter helps on treated city water.')],
  sources_add=['HomeGuide — Water softener repair cost (resin replacement)', 'Angi — Water softener repair vs replacement (50% rule)']),

 'sep-distribution-box.dc.html': dict(blocks=[
   H('What D-box replacement costs'),
   TB(['Item', 'Published range', 'Source'], [
      ['Full replacement', '$500 – $1,500; average about $1,000', 'Angi'],
      ['The box itself', '$50 – $200 (Angi); $50 – $400 (HomeGuide)', 'Angi, HomeGuide'],
      ['Installation labor', '$500 – $1,300', 'HomeGuide'],
      ['Permits', '$50 – $300', 'HomeGuide']]),
   NOTE17,
   P('Most of the bill is digging and labor, so depth and access matter more than the box. Angi notes that heavy machinery driving over a D-box can collapse it, and soil settling can tip it so effluent flows unevenly.'),
   H('Concrete or plastic?'),
   TB(['Material', 'Points to weigh'], [
      ['Concrete', 'Heavy and durable; can crack if the ground settles or vehicles drive over it'],
      ['Plastic', 'Light and corrosion-resistant; HomeGuide notes it may float in high groundwater']]),
   H('Make it easy to check'),
   UL('Ask your pumping company to inspect the D-box when they pump the tank — Angi suggests doing both at the same visit.', 'Have a riser added to the box if your local rules allow, so it can be opened without digging.', 'Mark the box location on your septic diagram and keep vehicles off it.'),
  ], faq_add=[
   Q('How much does it cost to replace a septic distribution box?', 'Angi puts it at about $500 to $1,500, averaging about $1,000 (' + C17 + '); the box itself is a small part of the price.'),
   Q('How often should the distribution box be checked?', 'A practical time is whenever the tank is pumped; the same crew can look at both.')],
  sources_add=['Angi — Septic distribution box replacement cost', 'HomeGuide — Septic distribution box replacement cost', 'Angi — Septic tank distribution box']),

 'soft-lifespan.dc.html': dict(blocks=[
   H('Repair or replace: the numbers'),
   TB(['Job', 'Published range', 'Source'], [
      ['Typical softener repair', '$150 – $600; national average about $430', 'HomeGuide'],
      ['Resin replacement', '$200 – $400', 'HomeGuide'],
      ['Annual service plan', '$100 – $250', 'HomeGuide'],
      ['Replace a softener (installed)', 'About $1,063 – $1,387 per softener, January 2026 estimate', 'Homewyse']]),
   NOTE17,
   P('Angi suggests a 50% rule: when a repair would cost more than half the price of a new softener, replacing it is usually better value. A unit near the end of its expected life with one failed part can still be worth repairing if the tank and valve are sound.'),
   H('Make it last longer'),
   UL('Keep salt topped up and break up salt bridges.', 'Set hardness to a recent test, not a guess.', 'Add a sediment prefilter on well water, iron treatment where needed, and carbon on chlorinated city water.',
      'Have the valve serviced if it starts cycling oddly.'),
  ], faq_add=[
   Q('Is it worth repairing an old water softener?', 'Often yes for a single part on a sound unit. Angi suggests replacing when a repair would cost more than half the price of a new softener.'),
   Q('How much does it cost to replace a water softener?', 'Homewyse estimated about $1,063 to $1,387 per softener in January 2026 (' + C17 + '); larger and premium units cost more.')],
  sources_add=['HomeGuide — Water softener repair cost', 'Homewyse — Cost to replace a water softener (January 2026)', 'Angi — Should I repair or replace my water softener']),

 'filt-commercial.dc.html': dict(blocks=[
   H('Food Code rules that touch water treatment'),
   P('Most states base their restaurant rules on the FDA Food Code. Several sections matter for water treatment equipment:'),
   UL('Backflow, air gap (5-202.13): an air gap between the water supply inlet and the flood-level rim must be at least twice the inlet diameter and never less than 1 inch.',
      'Where an air gap is not used, an approved backflow prevention device is required (5-202.14).',
      'Water treatment devices and backflow preventers must be scheduled for inspection and service under the manufacturer’s instructions, with records kept.',
      'Ice machines drain to the sewer through an indirect connection; FDA plan-review guidance calls for an air gap on water-cooled condensers and an air break for ice bins.'),
   H('A service log that satisfies inspectors and warranties'),
   TB(['Record', 'Why'], [
      ['Cartridge and membrane changes, by machine', 'Food Code service records; equipment warranties'],
      ['Gallons or months since each change', 'Cartridges are often rated by gallons and by months'],
      ['Backflow assembly test reports', 'Your utility or code may require periodic testing by a certified tester'],
      ['Scale inspections on steam equipment', 'Shows the treatment is working']]),
  ], faq_add=[
   Q('Does an ice machine need an air gap?', 'Yes for the drain: ice machines must drain through an indirect connection. FDA plan-review guidance calls for an air gap on water-cooled condensers and an air break for ice bins.'),
   Q('Do restaurants have to keep records of water filter changes?', 'Under the FDA Food Code, water treatment devices must be inspected and serviced on the manufacturer’s schedule, with records kept.')],
  sources_add=['US FDA — Food Code, Chapter 5 (5-202.13 air gap; 5-202.14 backflow device; water system device service records)', 'US FDA — Plan review guidance for food establishments (indirect drain connections)',
               'Sacramento County EMD — Requirements for manufacturing ice']),

 'well-annual-inspection.dc.html': dict(blocks=[
   H('What a professional checkup includes'),
   P('The National Ground Water Association recommends an annual inspection of private water systems, and suggests spring, before heavy summer use. Its checklist includes:'),
   UL('A flow test of system output, with the water level checked before and during pumping.', 'Pump motor performance, the pressure tank and the pressure switch contacts.',
      'An inspection of the well equipment to make sure it is sanitary and meets local code.', 'A water test for coliform bacteria, nitrates and anything of local concern.',
      'A clear written report with the results and recommendations.'),
   H('How often to test for what'),
   TB(['Test', 'How often', 'Source'], [
      ['Total coliform bacteria', 'Every year', 'Penn State Extension; Michigan DHHS'],
      ['Nitrate (and nitrite)', 'Every year', 'NGWA; Michigan DHHS'],
      ['pH and total dissolved solids', 'Every three years (Penn State); CDC lists them in yearly testing', 'Penn State Extension; CDC'],
      ['Arsenic, copper and lead', 'Every three to five years', 'Michigan DHHS'],
      ['Anything else of local concern', 'As your health department advises', 'NGWA']]),
   P('Retest after flooding, repairs or any change in taste, odor or appearance. Recommendations differ slightly between agencies; when in doubt, follow your state’s list.'),
  ], faq_add=[
   Q('What does an annual well inspection include?', 'NGWA lists a flow test, a check of water level, pump, pressure tank and switch, a sanitary inspection, a water test, and a written report.'),
   Q('When is the best time to inspect a well?', 'NGWA suggests spring, before the peak water-use season.')],
  sources_add=['National Ground Water Association — Annual water well inspection recommendations', 'Indiana DNR — National Groundwater Awareness Week (NGWA checkup)', 'Penn State Extension — Best management practices for private water wells',
               'Michigan EGLE — Drinking water well maintenance (MDHHS testing recommendations)', 'CDC — Maintaining your well']),
}
