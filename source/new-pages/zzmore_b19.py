# Depth pass 19 (Dec 17, 2026). Each addition answers something searchers of the page's keyword look for
# and the page did not yet cover (checked against the top results; see docs/DEPTH-TARGETS.md).
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, OL, TB, CO, Q = Z.H, Z.P, Z.UL, Z.OL, Z.TB, Z.CO, Z.Q

C17 = 'checked Dec 17, 2026'
NOTE17 = CO('info', 'About the prices:', 'figures are published by the sources named (' + C17 + '), not quotes we collected. Venting, gas line and permit work change the total.')

MORE = {
 'home-sewage-pumps.dc.html': dict(blocks=[
   H('Grinder pumps and power outages'),
   P('A grinder or ejector pump cannot run without electricity, and its basin holds only a limited amount. Utility guidance is consistent:'),
   UL('Upper Providence Township, PA, says its grinder tanks have roughly 38 to 46 gallons of storage available when an outage begins.',
      'Groton, CT, puts typical holding capacity at about six toilet flushes — and less if the tank was about to pump when the power went out.',
      'Severely limit water use until power returns; once the basin fills, more use can back sewage into the house.',
      'Some utilities provide pump-outs during long outages or explain how to connect a portable generator to the control panel; ask yours before you need it.'),
   H('What grinder pumps cannot handle'),
   UL('Grease and cooking oil, and seafood shells (Oakland County, MI).', 'Wipes, even “flushable” ones, and other non-dissolving items.', 'Flammable or explosive materials and lubricating oil.',
      'A connected sump pump — Fort Wayne and other utilities say never to connect one to the grinder.'),
   P('Oakland County notes its grinder pumps handle about 11 gallons per minute; running many fixtures at once can exceed that and cause a backup.'),
   H('Going away'),
   P('Utilities suggest running an inside tap until the pump starts, then letting it pump down, so the basin holds clean water rather than wastewater while you are gone. Leave the power on.'),
  ], faq_add=[
   Q('Can I use water when the power is out if I have a grinder pump?', 'Only very little. Most basins hold a few dozen gallons at most; utilities ask owners to severely limit use until power returns.'),
   Q('Can I connect my sump pump to a grinder pump?', 'No. Utilities say never to connect a sump pump to a grinder system.')],
  sources_add=['Upper Providence Township, PA — Grinder pump storage capacity', 'Town of Groton, CT — Grinder pump brochure; sewer users’ guide for power outages',
               'Oakland County, MI — Grinder pump operating guidelines', 'City of Fort Wayne Utilities — Grinder pumps', 'Martin County, FL Utilities — Residential grinder pump generator FAQs']),

 'home-drain-cleaners.dc.html': dict(blocks=[
   H('How often drain cleaners injure people'),
   UL('The Utah Poison Control Center reports more than 8,000 exposures to caustic drain and toilet cleaners were reported to U.S. poison centers in 2019, mostly in young children.',
      'In a study of 17 years of eye exposures to household cleaners reported to poison centers, drain cleaners had the highest share of serious medical outcomes.',
      'Poison Control notes caustic products do their damage instantly; injury cannot be reversed, only treated.'),
   H('Safe storage and use'),
   UL('Keep drain cleaners in their original containers — Poison Control describes a woman who swallowed drain opener that had been poured into a water bottle.',
      'Store them up high and locked, away from children.',
      'Wear gloves and eye protection; pour slowly and stand back.',
      'Never plunge, snake or use a second product after a chemical is in the drain — tell the plumber what you used.'),
   P('If a drain cleaner gets on skin or in eyes, rinse with plenty of water and call Poison Help at 1-800-222-1222. If it is swallowed, call right away; do not try to neutralize it.'),
  ], faq_add=[
   Q('Are chemical drain cleaners dangerous?', 'Yes. They cause severe burns; poison centers received more than 8,000 reports involving caustic drain and toilet cleaners in 2019, mostly young children.'),
   Q('What should I do if drain cleaner splashes in my eye?', 'Rinse with running water right away and call Poison Help at 1-800-222-1222.')],
  sources_add=['Utah Poison Control Center — Case files: pediatric caustic exposures', 'Poison Control (poison.org) — Caution with caustics',
               'Ocular exposures to household cleaning products reported to US poison centers, 2000–2016 (Eye, 2019)']),

 'home-gas-water-heaters.dc.html': dict(blocks=[
   H('What replacement costs and how long they last'),
   TB(['Item', 'Published figure', 'Source'], [
      ['Gas water heater, replaced', '$1,000 – $2,700; average $1,900', 'Fixr (2026 data)'],
      ['Permit for water heater replacement', '$25 – $300', 'Angi'],
      ['Gas valve replacement', '$150 – $550', 'Angi'],
      ['Typical lifespan, gas tank', '8 – 12 years, sometimes 15 with good upkeep', 'Angi']]),
   NOTE17,
   H('2029 federal standards: what changes for gas tanks'),
   UL('DOE’s 2024 rule applies to residential water heaters made on and after May 6, 2029.',
      'For gas storage tanks of 20 to 55 gallons, the minimum efficiency rises modestly; A. O. Smith says atmospheric gas units will need a damper added. It does not require condensing gas tanks.',
      'Gas tanks over 55 and up to 100 gallons see no change, according to A. O. Smith.',
      'The separate rule for gas tankless heaters was withdrawn in May 2025, according to DOE.'),
   P('Heaters already installed are not affected, and units made before the deadline can still be sold and installed.'),
   H('Signs it is time to replace'),
   UL('Age past about 10 to 12 years.', 'Rusty water from the hot side only, or water around the base.', 'Rumbling that flushing does not cure.', 'Repairs that cost a large share of a new heater.'),
  ], faq_add=[
   Q('How long does a gas water heater last?', 'Angi says eight to 12 years, sometimes 15 with good maintenance.'),
   Q('Will gas water heaters be banned in 2029?', 'No. DOE’s rule raises efficiency for 20 – 55 gallon gas tanks modestly; A. O. Smith says atmospheric models will need a damper, not condensing technology.')],
  sources_add=['Fixr — Gas water heater cost (2026)', 'Angi — How long does a gas water heater last; how to replace a gas water heater; water heater installation cost',
               'Federal Register — Energy conservation standards for consumer water heaters, final rule (May 6, 2024)', 'A. O. Smith — DOE residential regulations (NAECA 4) summary',
               'US DOE — Consumer water heaters rulemaking page (gas instantaneous rule withdrawn)']),

 'sep-buying-a-tank.dc.html': dict(blocks=[
   H('What tanks cost, before installation'),
   TB(['Material', 'Tank only', 'Source'], [
      ['Plastic (polyethylene)', '$500 – $2,500', 'This Old House'], ['Concrete', '$700 – $2,000', 'This Old House'], ['Fiberglass', '$1,200 – $2,000', 'This Old House / HomeAdvisor'],
      ['1,000-gallon tank for a 3-bedroom home', 'Up to about $1,500', 'This Old House']]),
   P('HomeAdvisor notes labor usually makes up 50% to 70% of a septic installation, so installing the tank often costs more than the tank itself. Excavation, the drain field and permits are separate.'),
   CO('info', 'About the prices:', 'figures are published by the sources named (' + C17 + '), not quotes we collected.'),
   H('What the code may require of the tank'),
   UL('Two compartments: the 2024 International Private Sewage Disposal Code requires at least two, with the inlet compartment at least two-thirds of total capacity.',
      'Access: risers to grade and secured lids in many jurisdictions.', 'An effluent filter or screen at the outlet, where your state requires one.',
      'A tank model approved or listed in your state — ask the permitting office for its list before you buy.'),
   H('Questions for the supplier'),
   UL('Is this model approved for use in my state and county?', 'What is the liquid capacity below the outlet, not just the total volume?', 'Does it include baffles, an effluent filter and riser adapters?',
      'What anchoring is required in high groundwater (plastic and fiberglass)?', 'Can you deliver to my site, and what equipment is needed to set it?'),
  ], faq_add=[
   Q('How much does a septic tank cost to buy?', 'Roughly $500 to $2,500 for the tank alone depending on material and size (' + C17 + '); installation costs more.'),
   Q('Can I buy a septic tank online?', 'Only buy a model your state or county approves, and only after you have a permit and design; an unapproved tank may have to be dug up.')],
  sources_add=['This Old House — Septic tank installation cost (by material and size)', 'HomeAdvisor — Septic system cost (labor share; fiberglass)', 'International Code Council — 2024 IPSDC Chapter 8, Tanks']),

 'well-poly-tanks.dc.html': dict(blocks=[
   H('Drinking-water tanks: what to look for'),
   UL('NSF/ANSI/CAN 61 listing — the health-effects standard for products that touch drinking water. Tank makers such as Assmann and Poly Processing publish NSF/ANSI 61 certifications for their potable lines, with temperature limits such as 100 °F or 140 °F.',
      'FDA-compliant resin is a minimum; one tank seller states only tanks from FDA-approved food-grade virgin polyethylene that are NSF 61 certified should be used for drinking water.',
      'Check that the certification covers potable water, not just chemical storage — Poly Processing notes the two are separate listings.'),
   H('Reading a tank listing'),
   TB(['Spec', 'What it tells you'], [
      ['Specific gravity rating (for example 1.0)', 'A 1.0 rating means the tank is designed for water only, not heavier liquids'],
      ['UV rating', 'How long it is rated for direct sun; some listings say up to 20 years'],
      ['Above-ground vs underground', 'Above-ground tanks are not built to be buried; use cistern-rated tanks underground'],
      ['Fittings and lid size', 'Bulkhead fittings for plumbing; a large lid makes cleaning possible']]),
   H('Placement'),
   UL('A full 1,000-gallon tank weighs over 8,300 pounds (8.34 lb per gallon, our arithmetic); build a level, compacted pad.', 'Shade or opaque tanks limit algae.', 'Keep it away from septic systems and runoff, and lock the lid.'),
  ], faq_add=[
   Q('Can I drink water stored in a plastic tank?', 'Use a tank listed to NSF/ANSI 61 for potable water and keep it covered and clean; test the water if it feeds drinking taps.'),
   Q('Can I bury an above-ground water tank?', 'No. Above-ground tanks are not designed for soil loads; use a tank rated as an underground cistern.')],
  sources_add=['Assmann — Linear polyethylene tanks NSF/ANSI 61 certification', 'Poly Processing — NSF/ANSI 61 potable water vs chemical certification', 'US Plastic — Vertical water tank listings (specific gravity, UV rating)',
               'NTO Tank — Water tank FAQs']),

 'filt-emergency-storage.dc.html': dict(blocks=[
   H('Sanitizing containers and treating stored water'),
   TB(['Task', 'Amount', 'Source'], [
      ['Sanitize a clean container', '1 teaspoon unscented household bleach per quart of water; swirl to touch all surfaces, then rinse', 'Ready.gov'],
      ['Treat tap water for storage or disinfect clear water', '1/8 teaspoon (about 8 drops) unscented bleach per gallon; wait 30 minutes', 'Ready.gov'],
      ['Cloudy water', 'Double the bleach — 16 drops per gallon', 'UF/IFAS Extension']]),
   UL('Use regular unscented bleach; Utah State University Extension notes bleach can lose up to half its strength after six months, so use fresh bleach.',
      'After 30 minutes, treated water should have a slight bleach smell; if not, Ready.gov says repeat the dose and wait 15 more minutes.'),
   H('How long stored water lasts'),
   P('Extension services note that properly stored public-supply water has an indefinite shelf life, but they recommend replacing it every 6 to 12 months for the best taste. Unopened commercial bottled water is the simplest supply; check any date on the label.'),
   H('Pets and special needs'),
   UL('Plan a quart to a gallon per pet per day, depending on size (UF/IFAS).', 'Store more for children, nursing mothers, people who are sick, and hot weather.'),
  ], faq_add=[
   Q('How much bleach do I add to store water?', 'Ready.gov says 1/8 teaspoon (about 8 drops) of unscented household bleach per gallon, then wait 30 minutes.'),
   Q('Does stored water go bad?', 'Properly stored tap water keeps indefinitely, but extension services recommend replacing it every 6 to 12 months for taste.')],
  sources_add=['Ready.gov — Water; storing water in plastic soda bottles', 'CDC — How to create an emergency water supply', 'UF/IFAS Extension — Emergency drinking water supplies (SS439)',
               'Utah State University Extension — Water: storage and emergency use']),
}
