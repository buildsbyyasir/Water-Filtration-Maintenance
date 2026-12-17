# Depth pass 15 (Dec 17, 2026). Each addition answers something searchers of the page's keyword look for
# and the page did not yet cover (checked against the top results; see docs/DEPTH-TARGETS.md).
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, OL, TB, CO, Q = Z.H, Z.P, Z.UL, Z.OL, Z.TB, Z.CO, Z.Q

C17 = 'checked Dec 17, 2026'
NOTE17 = CO('info', 'About the prices:', 'ranges are figures published by the sources named in each row (' + C17 + '), not quotes we collected. Use them to sanity-check local quotes.')

MORE = {
 'filt-countertop.dc.html': dict(blocks=[
   H('Will it fit your faucet?'),
   P('Faucet-diverter countertop units attach where the aerator screws on. That works on many fixed spouts, but not all:'),
   UL('Unscrew the aerator and check whether the spout has male (outside) or female (inside) threads, then match an adapter from the filter’s kit.',
      'Pull-out and pull-down sprayer faucets usually cannot take a standard diverter; adapter makers note their parts are not suitable for pull-out or spray-style faucets.',
      'Never force an adapter onto mismatched or plastic threads — it can leak or damage the spray head.',
      'If the faucet will not work, a gravity unit, a countertop RO that you fill by hand, or an under-sink filter with its own faucet avoids the problem.'),
   H('Germs: what CDC says to look for'),
   P('CDC’s guidance on home filters explains that pore size matters. A filter with an absolute pore size of 1 micron catches anything larger than 1 micron, while a “nominal” or “mean” 1 micron filter can let some larger particles through. For Cryptosporidium, CDC says to look for:'),
   UL('“Reverse osmosis” on the label.', 'An absolute pore size of 1 micron or smaller.', 'Certification to NSF/ANSI 53 or 58 for “cyst reduction” or “cyst removal.”'),
   P('For bacteria, CDC lists filters with an absolute pore size of 0.3 micron or smaller, ultrafiltration, nanofiltration or reverse osmosis. Most countertop carbon units are not designed for bacteria; on unsafe water, disinfect first.'),
  ], faq_add=[
   Q('Will a countertop filter fit a pull-down faucet?', 'Usually not. Standard diverters need exposed aerator threads; pull-out and pull-down sprayers generally need a different setup.'),
   Q('Do countertop filters remove Cryptosporidium?', 'Only if they use reverse osmosis, have an absolute 1-micron pore size, or are certified to NSF/ANSI 53 or 58 for cyst reduction, per CDC.')],
  sources_add=['CDC — About choosing home water filters', 'QMP diverter adapter product notes (pull-out faucets not supported)', 'Crystal Quest — Installing a faucet adapter for a countertop filter']),

 'filt-rainwater.dc.html': dict(blocks=[
   H('How much water a roof can supply'),
   P('The Texas Water Development Board’s rule of thumb: about 0.62 gallons per square foot of roof per inch of rain in theory, and roughly 1,000 gallons per inch from a 2,000 square-foot roof after losses. Its example for Austin — 2,000 square feet, about 32 inches of rain a year and 85% collection efficiency — works out to about 34,000 gallons a year.'),
   TB(['Roof area', 'Annual rain', 'Collected per year (0.62 × 0.85, our arithmetic)'], [
      ['1,500 sq ft', '20 inches', 'About 15,800 gallons'],
      ['2,000 sq ft', '32 inches', 'About 33,700 gallons'],
      ['2,500 sq ft', '45 inches', 'About 59,300 gallons']]),
   P('A household using rainwater for everything needs enough storage to bridge the driest months, not just the annual total, which is why potable systems often use large cisterns.'),
   H('Roof material matters'),
   P('The Texas Water Development Board funded University of Texas research on how roof materials affect harvested water quality. Metal roofs are widely used for potable systems; for drinking water, avoid treated wood shakes and roofs with lead flashing, and ask the roofing maker whether coatings are suitable for potable collection.'),
   H('Upkeep for a drinking-water system'),
   UL('Empty and clean the first-flush diverter after storms.', 'Clean gutters and roof washers on a schedule.', 'Inspect and clean the cistern periodically; remove sediment.',
      'Change sediment and carbon cartridges and the UV lamp as the makers specify.', 'Test for bacteria regularly and after heavy rain or repairs.'),
  ], faq_add=[
   Q('How much rainwater can I collect from my roof?', 'About 0.62 gallons per square foot per inch of rain in theory; the Texas Water Development Board uses about 1,000 gallons per inch from a 2,000 sq ft roof after losses.'),
   Q('What roof is best for drinking rainwater?', 'Metal roofs are common for potable systems; avoid treated wood shakes and lead flashing, and check coatings.')],
  sources_add=['Texas Water Development Board — Rainwater harvesting FAQ and roof runoff estimates', 'Texas Water Development Board — The Texas Manual on Rainwater Harvesting (3rd ed.)',
               'University of Texas at Austin for TWDB — Effect of roof material on water quality for rainwater harvesting systems']),

 'home-unclog-sink.dc.html': dict(blocks=[
   H('Why grease is the main culprit'),
   P('Utilities across the country list fats, oils and grease as a leading cause of sewer backups. Oklahoma City’s utility calls FOG the No. 1 cause of sewer backups and overflows.'),
   UL('Hot water and soap do not fix it: Los Angeles County notes grease cools and hardens further down the pipe.',
      'A garbage disposal does not remove grease; Oklahoma City’s utility notes it breaks up solids but fats still cling to pipes.',
      'Texas’s environmental agency suggests rinsing greasy dishes with cold water before the dishwasher, so fat is not melted into the drain.',
      'Pour cooled grease into a can or container and put it in the trash.'),
   H('When to call a plumber'),
   UL('The clog returns within days of clearing it.', 'Water backs up in another fixture, such as a tub or floor drain, when the sink drains.', 'You smell sewage or hear gurgling in several drains.',
      'The trap or pipe is corroded, cracked or glued so you cannot open it.'),
   P('Those signs point to a blockage further down the line or in the main sewer, which needs a longer cable or a camera inspection.'),
  ], faq_add=[
   Q('Does hot water and dish soap clear grease from drains?', 'Not reliably. Utilities warn the grease cools and hardens further down the pipe.'),
   Q('Can a garbage disposal handle grease?', 'No. It breaks up solids, but fats still stick to pipes downstream.')],
  sources_add=['City of Oklahoma City Utilities — Disposing of fats, oils and grease', 'Los Angeles County Public Works — Protecting your sewer system from fats, oil and grease',
               'Texas Commission on Environmental Quality — Reducing FOG in your home']),

 'home-cleanouts.dc.html': dict(blocks=[
   H('What adding a cleanout costs'),
   TB(['Item', 'Published figure', 'Source'], [
      ['Two-way cleanout, installed', '$1,400 – $3,500; average about $2,700', 'Angi'],
      ['One-way cleanout', '$650 – $2,000', 'Angi'],
      ['Per linear foot of pipe', '$50 – $250', 'Angi'],
      ['Two-way cleanout, installed', '$2,000 – $5,000 (materials $200 – $900)', 'HomeGuide']]),
   P('Most of the cost is digging to the sewer line and permits, so adding a cleanout during sewer repair or replacement — when the line is already exposed — is usually the cheapest time.'),
   NOTE17,
   H('Why it pays off'),
   UL('A plumber can snake or camera the main line from outside, without pulling a toilet.', 'Backups can be relieved at the cleanout instead of inside the house.',
      'A two-way cleanout gives access toward the house and toward the street or septic tank.'),
   H('Don’t confuse these'),
   P('A sewer cleanout is a pipe fitting; “sewer cleaning” is the service of clearing the line. HomeAdvisor reports clearing a main sewer line typically costs $186 to $558 (' + C17 + ').'),
  ], faq_add=[
   Q('How much does it cost to install a sewer cleanout?', 'Angi reports about $1,400 to $3,500 for a two-way cleanout, averaging about $2,700; HomeGuide gives $2,000 to $5,000 (' + C17 + ').'),
   Q('Is a two-way cleanout better?', 'It lets a plumber reach the line in both directions — toward the house and toward the sewer or septic tank.')],
  sources_add=['Angi — Sewer cleanout installation cost; what is a sewer cleanout', 'HomeGuide — Sewer cleanout cost', 'HomeAdvisor — Cost to clean a sewer line']),

 'home-toilet-flange.dc.html': dict(blocks=[
   H('What a flange repair costs'),
   TB(['Item', 'Published figure', 'Source'], [
      ['Professional flange replacement', '$145 – $165 typical; most under $200', 'Angi (via This Old House and Bob Vila)'],
      ['Installed, wider range', '$85 – $350 (labor $75 – $300, parts $10 – $50)', 'HomeGuide'],
      ['Spacer rings', '$5 – $15', 'HomeGuide'],
      ['Brass flange', 'Up to about $75', 'Bob Vila'],
      ['Replacement wax ring', '$2 – $10', 'Angi']]),
   P('Costs rise when the subfloor has rotted, the drain pipe is damaged or a cast-iron flange must be cut out.'),
   NOTE17,
   H('Always replace the seal when the toilet is lifted'),
   P('A wax ring is crushed when the toilet is set and does not reseal if the toilet is lifted again. Any time you pull the toilet — to fix the flange, replace flooring or clear a clog — use a new seal.'),
   H('Repair or replace?'),
   TB(['Problem', 'Usual fix'], [
      ['One broken bolt slot', 'Repair ring or bolt-slot repair plate over the old flange'],
      ['Flange below the new floor', 'Spacer rings or an extender kit'],
      ['Cracked or badly corroded flange', 'Replace the flange'],
      ['Soft, rotted subfloor', 'Repair the floor first, then the flange']]),
  ], faq_add=[
   Q('How much does it cost to replace a toilet flange?', 'Typically $145 to $165 with a plumber, according to Angi; HomeGuide gives $85 to $350 depending on the job (' + C17 + ').'),
   Q('Can I reuse a wax ring?', 'No. Replace it any time the toilet is lifted.')],
  sources_add=['Angi — Toilet flange replacement cost; how to replace a toilet wax ring', 'HomeGuide — Cost to replace a toilet flange', 'This Old House — Cost to replace a toilet flange (Angi and Fixr data)',
               'Bob Vila — Cost to replace a toilet flange']),

 'home-high-efficiency-water-heaters.dc.html': dict(blocks=[
   H('Federal tax credit: ended'),
   P('The federal Energy Efficient Home Improvement Credit (Section 25C), which covered heat pump water heaters, is not allowed for property placed in service after December 31, 2025, under the July 2025 law known as the One Big Beautiful Bill Act, according to the IRS. Utility and state rebates may still be available; ENERGY STAR’s rebate finder is a starting point.'),
   H('What ENERGY STAR requires'),
   TB(['Water heater', 'ENERGY STAR criterion'], [
      ['Integrated heat pump water heater', 'UEF of 3.30 or higher'],
      ['Integrated HPWH on a 120 V / 15 A circuit', 'UEF of 2.20 or higher'],
      ['Split-system HPWH', 'UEF of 2.20 or higher'],
      ['All HPWHs', 'First-hour rating of 45 gallons or more; at least a 6-year warranty on the sealed system']]),
   H('What a heat pump water heater saves'),
   P('ENERGY STAR estimates an ENERGY STAR certified heat pump water heater saves compared with a standard electric resistance water heater:'),
   TB(['Household size', 'Annual savings', 'Payback', 'Lifetime savings'], [
      ['2 people', '$270', '5.5 years', '$2,050'], ['3 people', '$410', '3.7 years', '$3,830'], ['4 people', '$550', '2.7 years', '$5,610']]),
   P('These are national estimates; your savings depend on electricity rates, hot-water use and where the unit sits. Newer ENERGY STAR materials put the four-person figure at about $600 a year. Savings against gas water heaters are different and depend on gas prices.'),
   CO('info', '120-volt models', 'Some heat pump water heaters run on an ordinary 120-volt, 15-amp circuit; ENERGY STAR sets a separate, lower UEF line for them. Ask an electrician whether your home needs a new circuit, and confirm the first-hour rating meets your household’s needs.'),
  ], faq_add=[
   Q('Is there still a tax credit for heat pump water heaters?', 'Not federally. The IRS says the 25C credit is not allowed for property placed in service after December 31, 2025. Check utility and state rebates.'),
   Q('How much does a heat pump water heater save?', 'ENERGY STAR estimates about $550 a year for a family of four versus a standard electric water heater, with about a 2.7-year payback.')],
  sources_add=['IRS — FAQs on modification of sections 25C and others under Public Law 119-21 (Aug 2025)', 'ENERGY STAR — Residential water heaters key product criteria',
               'ENERGY STAR — Heat pump water heater benefits and savings', 'ENERGY STAR — Heat pump water heater contractor guide (2025)']),
}
