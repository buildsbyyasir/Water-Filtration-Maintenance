# Depth pass 12 (Dec 17, 2026). Each addition answers something searchers of the page's keyword look for
# and the page did not yet cover (checked against the top results; see docs/DEPTH-TARGETS.md).
# Product numbers come from maker manuals or retailer listings and are attributed in the text.
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, OL, TB, CO, Q = Z.H, Z.P, Z.UL, Z.OL, Z.TB, Z.CO, Z.Q

C17 = 'checked Dec 17, 2026'
NOTE17 = CO('info', 'About the prices:', 'figures are published by the sources named (' + C17 + '), not quotes we collected. Prices change; use them as a rough guide.')

MORE = {
 'filt-softener-salt.dc.html': dict(blocks=[
   H('Switching to potassium chloride: what makers say'),
   P('Potassium chloride exchanges hardness less efficiently than sodium chloride, so the softener needs a higher setting. The size of the change depends on the maker:'),
   TB(['Maker guidance', 'Adjustment'], [
      ['GE Appliances', 'Set the water hardness 20% higher'],
      ['Kenmore (models without a KCl setting)', 'Raise the hardness setting by 25%'],
      ['Watts', 'Raise the salt setting by about 10%']]),
   P('If your control has a “salt type” or KCl option, use it; otherwise follow your own manual. GE adds that accidentally mixing salt and potassium chloride in the brine tank does no harm.'),
   H('What salt costs (our arithmetic)'),
   P('Home Depot listed a 40-pound bag of Diamond Crystal softener salt pellets at $7.47, or $6.72 each when buying six or more (' + C17 + '). A household using one bag a month spends roughly $80 to $90 a year on salt. Potassium chloride costs noticeably more per bag, according to Lowe’s buying guide.'),
   NOTE17,
   H('Using less salt'),
   UL('The Minnesota Pollution Control Agency suggests that if a softener uses more than one bag of salt a month, you have a water quality professional check its settings.',
      'Set hardness to your tested number, not a guess — an overstated setting wastes salt every regeneration.',
      'Watts recommends very clean salt, about 99.5% pure or higher.',
      'A demand-initiated, efficiency-rated softener uses less salt than a timer model.'),
   P('Minnesota’s health and pollution agencies point out that one teaspoon of salt permanently pollutes five gallons of water, and there is no easy way to remove chloride once it reaches lakes or groundwater.'),
  ], faq_add=[
   Q('Do I need to change settings for potassium chloride?', 'Usually yes. Makers suggest raising the hardness or salt setting by about 10% to 25%; use a KCl setting if your softener has one.'),
   Q('How much salt should a softener use per month?', 'It depends on hardness and water use. Minnesota’s pollution agency suggests having a softener that uses more than one bag a month checked by a professional.'),
   Q('How much does water softener salt cost?', 'Home Depot listed a 40-pound bag of pellets at $7.47 (' + C17 + ').')],
  sources_add=['GE Appliances — Using potassium chloride as a substitute for salt', 'Kenmore 300 Series softener manual (KCl setting)', 'Watts — Water softeners FAQ',
               'Home Depot — Water softener salt listings, ' + C17, 'Lowe’s — Water softener salt vs potassium buying guide',
               'Minnesota DNR / MPCA — Chloride and water softeners', 'Minnesota Department of Health — Home water softening']),

 'soft-portable.dc.html': dict(blocks=[
   H('Published specs for common portable units'),
   TB(['Unit (maker documents or retailer listing)', 'Rated capacity', 'Salt to regenerate'], [
      ['On The Go Standard', '8,000 grains', 'One 26 oz box of table salt'],
      ['On The Go Double Standard', '16,000 grains', 'Two 26 oz boxes'],
      ['On The Go Park Model', 'Larger unit', 'Four 26 oz boxes'],
      ['Camco TastePURE (40655)', '10,000 grains; flow up to 4 gpm', 'Two boxes of table salt'],
      ['Pro+Aqua WS-P-16', '16,000 grains', 'Two boxes of table salt']]),
   P('On The Go’s manual gives its own worked example: 8,000 grains ÷ 11 gpg ≈ 727 gallons before the next regeneration. Camping World listed the Double Standard at a sale price of $286.98 (' + C17 + ').'),
   H('How often you will regenerate (our arithmetic)'),
   P('A 16,000-grain unit on 15 gpg water treats about 1,070 gallons. If a camper uses 40 gallons a day, that is about 27 days between regenerations; at 25 gpg it drops to about 640 gallons, or 16 days.'),
   H('Storing between trips'),
   UL('Pro+Aqua’s manual says to regenerate before storing, drain some water and keep the unit cool and out of the sun.',
      'The same manual warns never to let the unit freeze or dry out.',
      'On The Go’s manual describes sanitizing the unit with a sanitizer packet; follow your own manual’s product and amount.'),
  ], faq_add=[
   Q('How much salt does a portable softener need?', 'Makers list one to four boxes of ordinary table salt per regeneration, depending on size.'),
   Q('Can I store a portable softener dry?', 'No. Manuals say to regenerate it, keep some water in it and never let it freeze or dry out.')],
  sources_add=['On The Go — Portable Double Standard water softener user manual', 'Camping World — On The Go Double Standard listing, ' + C17,
               'Camco TastePURE portable water softener (product listing specs)', 'Pro+Aqua — Travel series portable water softener owner’s manual']),

 'home-portable-water-pumps.dc.html': dict(blocks=[
   H('Carbon monoxide: the main danger with gas pumps'),
   P('CDC says gasoline-, propane- and charcoal-burning devices produce carbon monoxide, an odorless, colorless gas that kills more than 500 Americans each year. Its guidance for gasoline engines, including pressure washers and similar equipment, is to keep them at least 20 feet from any window, door or vent.'),
   UL('CPSC: never run an engine inside a home or garage, even with doors and windows open.',
      'NIOSH has documented hundreds of poisonings from small gasoline engines used inside buildings, including a worker overcome while running an 8-horsepower gasoline water pump in a large room for four hours.',
      'Install battery-powered CO alarms near sleeping areas, and never ignore one that sounds — get outside and call 911.'),
   CO('warn', 'Pumping out a flooded basement?', 'Put the gas pump outside and run only the hoses indoors, or use an electric submersible pump on a GFCI outlet. Never carry a running engine into the basement.'),
   H('Reading a small pump’s rating'),
   UL('Maximum flow is measured with no lift; the real flow at your height is lower — check the pump curve or chart.',
      'Maximum head (or lift) is the height where flow drops to zero; pick a pump rated well above your lift.',
      'Hose size matters: a smaller or longer hose cuts flow.',
      'Duty rating: some small pumps are for short, occasional use only.',
      'Solids handling: “trash” pumps pass small debris; clean-water pumps do not.'),
  ], faq_add=[
   Q('How far from the house should a gas water pump be?', 'CDC advises keeping gasoline engines at least 20 feet from any window, door or vent, and never running them indoors or in a garage.'),
   Q('Why does my small pump move less water than the box says?', 'The box rating is usually at zero lift. Height, long hoses and small hose diameter all reduce flow.')],
  sources_add=['CDC — Avoiding carbon monoxide poisoning', 'CDC — Prevention guidelines: you can prevent carbon monoxide exposure', 'US CPSC — What to know about generators and carbon monoxide',
               'NIOSH — Preventing carbon monoxide poisoning from small gasoline-powered engines and tools (Pub. 96-118)']),

 'home-sump-pump-sizing.dc.html': dict(blocks=[
   H('What a sump pump costs'),
   TB(['Item', 'Published figure', 'Source'], [
      ['Replacement, average range', '$309 – $749 (overall $120 – $1,340)', 'Angi'],
      ['Replacement, typical range', '$645 – $2,102; average $1,353', 'HomeAdvisor'],
      ['Submersible: unit / replacement', '$150 – $1,500+ / $800 – $2,000', 'HomeAdvisor'],
      ['Pedestal: unit / replacement', '$100 – $500+ / $400 – $600', 'HomeAdvisor'],
      ['New sump basin, labor only', '$500 – $1,200, before cutting concrete', 'This Old House (Fixr and Angi data)']]),
   NOTE17,
   H('How long pumps last: repair or replace?'),
   UL('Angi says most pumps last seven to ten years; HomeAdvisor suggests replacing any pump older than ten years.',
      'Minor repairs such as a switch or float run about $100 to $300 (Angi).',
      'When a repair such as a motor replacement nears half the price of a new pump, Angi suggests replacing instead.',
      'New pumps usually carry a one- to three-year maker warranty (Angi).',
      'Bob Vila notes pedestal pumps tend to last longer because the motor sits above the water.'),
   H('Test it before the storm'),
   OL('Pour a bucket of water slowly into the pit.', 'Watch the float rise and the pump start.', 'Confirm water leaves at the discharge outside and the pump shuts off.', 'Test the high-water alarm and battery backup the same way, per their manuals.'),
   P('Keep the pump plugged into a working GFCI outlet and keep hands dry; do not reach into the pit while the pump is plugged in.'),
  ], faq_add=[
   Q('How long does a sump pump last?', 'About seven to ten years, according to Angi.'),
   Q('How much does it cost to replace a sump pump?', 'Angi gives $309 to $749 on average; HomeAdvisor reports a typical $645 to $2,102 (' + C17 + ').'),
   Q('Should I repair or replace my sump pump?', 'Replace it if it is older than about ten years or a repair would cost close to half the price of a new pump.')],
  sources_add=['Angi — Sump pump replacement cost; how long sump pumps last', 'HomeAdvisor — Sump pump replacement cost; sump pump repair cost',
               'This Old House — Sump pump cost (Fixr and Angi data)', 'Bob Vila — How long do sump pumps last']),

 'sep-repair-replacement.dc.html': dict(blocks=[
   H('Signs the system needs a repair'),
   P('EPA lists these common signs of a failing septic system:'),
   UL('Water and sewage from toilets, drains and sinks backing up into the house.', 'Slow drains in tubs, showers and sinks.', 'Gurgling sounds in the plumbing.',
      'Standing water or damp spots over the tank or drain field.', 'Sewage odors near the tank or drain field.',
      'Bright green, spongy grass over the drain field, even in dry weather.', 'High nitrate or coliform in a nearby well.'),
   P('Washington’s Department of Health warns a failing system can contaminate well water and nearby waterbodies, so test your well if you see these signs.'),
   H('What a professional inspection covers'),
   UL('Permit, design, age and pumping records.', 'Opening the tank, pump tank and distribution box from above and checking sludge and scum levels.',
      'The effluent filter, leaks, backup staining and corrosion.', 'Pumps, floats, alarms and electrical connections.',
      'Camera inspection of pipes and lines where needed.', 'The drain field for surfacing water or uneven flow, sometimes by digging test holes.'),
   H('If sewage backs up into the house'),
   UL('Avoid contact — sewage can carry disease-causing germs. Keep children and pets away.',
      'Call your local health department or septic regulator, and a licensed septic service.',
      'EPA says cleanup crews should wear protective gear, disinfect with a mix of 90% water and 10% household bleach, and keep the area closed until it has been dry for at least 24 hours.'),
   P('EPA names two main reasons systems fail: poor design or installation (unsuitable soil, steep slopes, high groundwater) and skipped maintenance, which lets solids escape into the drain field and clog it.'),
  ], faq_add=[
   Q('What are the signs of a failing septic system?', 'EPA lists backups, slow drains, gurgling, damp or spongy ground or bright green grass over the field, sewage odors and contaminated well tests.'),
   Q('Can I fix a septic tank myself?', 'No. Opening or entering tanks is dangerous, and most repairs need a licensed contractor and often a permit. Homeowners can cut water use and keep records.')],
  sources_add=['US EPA — Resolving septic system malfunctions', 'Washington State Department of Health — Septic system failure']),

 'soft-high-efficiency.dc.html': dict(blocks=[
   H('Efficiency versus capacity: one real spec sheet'),
   P('A softener’s efficiency rating applies only at its lowest listed salt dose. The GE GXSF30V owner’s manual shows why:'),
   TB(['Salt per regeneration', 'Rated capacity (manual)', 'Grains per pound (our arithmetic)'], [
      ['2.5 lb', '12,000 grains', '4,800 (manual lists 4,700)'],
      ['7.9 lb', '25,400 grains', 'About 3,215'],
      ['13.3 lb', '30,400 grains', 'About 2,286']]),
   P('More salt buys more capacity, but each extra pound removes less hardness. A high-efficiency setup regenerates more often at a low salt dose; a high salt dose means fewer regenerations but more salt overall.'),
   H('EPA WaterSense guidance (May 2026)'),
   UL('Choose demand-initiated regeneration over a fixed schedule.', 'Choose NSF/ANSI 44 certification.',
      'Look for 4 gallons of water or less per 1,000 grains removed and more than 3,350 grains per pound of salt.', 'Size the unit to your hardness and use.'),
   H('Where local rules push efficiency'),
   P('Some areas limit softener brine because sewer plants cannot remove salt. California law lets certain local sewer agencies regulate residential self-regenerating softeners, including requiring replacement with units that meet the state’s salt-efficiency rating. In Minnesota, state agencies encourage owners to upgrade to high-efficiency, demand-initiated softeners. Ask your sewer utility before you buy.'),
  ], faq_add=[
   Q('Why does my softener’s efficiency rating not match my salt use?', 'The rating applies only at the lowest listed salt dose. Higher salt settings give more capacity but fewer grains per pound.'),
   Q('Are water softeners banned in California?', 'Not statewide, but California law allows some local sewer agencies to restrict or require upgrades of salt-discharging softeners. Check with your local agency.')],
  sources_add=['GE GXSF30V water softener owner’s manual (rated capacity and efficiency)', 'US EPA WaterSense — Water softener fact sheet (May 2026)',
               'California Water Code §13148 and Health and Safety Code §116775 et seq.', 'Minnesota Department of Health / MPCA — Facts about water softeners']),
}
