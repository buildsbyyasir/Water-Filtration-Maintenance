# Depth pass 6 (Dec 17, 2026). Each addition answers something searchers of the page's keyword look for
# and the page did not yet cover (checked against the top results; see docs/DEPTH-TARGETS.md).
# Product and compatibility statements come only from manufacturer documents or named certifiers/agencies.
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, OL, TB, CO, Q = Z.H, Z.P, Z.UL, Z.OL, Z.TB, Z.CO, Z.Q

C17 = 'checked Dec 17, 2026'
NOTE17 = CO('info', 'About the prices:', 'ranges are national figures published by the cost-data sites named in each row (' + C17 + '), not quotes we collected. Use them to sanity-check two or three itemized local quotes.')

MORE = {
 'filt-refrigerator-filters.dc.html': dict(blocks=[
   H('What GE says about its refrigerator filters'),
   UL('Replace the filter every six months or usually after 170 to 200 gallons of dispensed water, depending on the model (GE Appliances support).',
      'Most models have a replacement indicator light on the dispenser or control panel; the light differs by model.',
      'If you remove the filter, install the filter bypass plug made for your model — GE notes the dispenser and icemaker will not work without a filter or plug in place.',
      'Since mid-2016, GE filter labels include replacement instructions.',
      'GE recommends only genuine GE Appliances filters, which it says are certified to NSF/ANSI drinking water treatment standards.'),
   H('Counterfeit filters: what testing found'),
   P('Fake filters copy the brand name, the packaging and even the NSF mark. Testing and enforcement records show why that matters:'),
   TB(['Finding', 'Source'], [
      ['Only 2 of 18 counterfeit filters reduced lead for the full six-month life the labels claimed', 'AHAM test report (2018)'],
      ['No counterfeit filter removed live cysts to the NSF/ANSI 53 standard, even with the pass mark lowered from 99.95% to 90%', 'AHAM (2018)'],
      ['Counterfeits added ten compounds above allowable limits to clean test water', 'AHAM (2018)'],
      ['5,202 fake filters seized, infringing Brita, GE, Frigidaire, PUR and NSF marks', 'U.S. Customs and Border Protection (2019)'],
      ['3,940 filters with counterfeit NSF logos seized at the LA/Long Beach seaport', 'U.S. Customs and Border Protection (May 2023)']]),
   H('How to avoid a fake'),
   UL('Buy from the refrigerator maker or a retailer the maker lists as authorized.',
      'Look the exact cartridge model up on the certifier’s own website — NSF, WQA or IAPMO.',
      'Be wary of prices far below the brand’s own price.',
      'Whirlpool lists warning signs: packaging that arrives unsealed, low-quality cardboard and poorly applied stickers.',
      'Check the fit and the seal; a leak from a poorly fitted filter can damage the refrigerator and floor.'),
   CO('info', 'A fridge filter is not disinfection.', 'Refrigerator filters are designed for water that is already safe to drink. If you are on a private well with a bacteria problem, fix the well and disinfect at the point of entry first.'),
  ], faq_add=[
   Q('How often should I replace a GE refrigerator water filter?', 'GE says every six months or usually after 170 to 200 gallons, depending on the model.'),
   Q('Can I run my GE refrigerator without a water filter?', 'Only with the bypass plug designed for your model; GE says the dispenser and icemaker will not work without a filter or plug.'),
   Q('Are cheap refrigerator water filters safe?', 'Some are counterfeit. AHAM testing found most counterfeit filters failed to reduce lead for their claimed life, and some added contaminants. Check the certifier’s listing.')],
  sources_add=['GE Appliances — Refrigerator: replacing the water filter; Genuine vs counterfeit filter',
               'Association of Home Appliance Manufacturers (AHAM) — Counterfeit filter test report, 2018',
               'U.S. Customs and Border Protection — Seizures of counterfeit refrigerator water filters (2019, 2023)',
               'Whirlpool — How to avoid purchasing counterfeit filters']),

 'filt-fridge-brands.dc.html': dict(blocks=[
   H('GE refrigerators: what GE documents'),
   UL('Filter type and location vary by model — GE’s support pages say to check by model number, not by fridge style alone.',
      'Replace every six months or usually after 170 to 200 gallons, depending on the model.',
      'Without a filter, the dispenser and icemaker need GE’s model-specific bypass plug.',
      'GE’s water filter finder on geappliances.com checks a filter against your model number.'),
   H('What each brand says about non-genuine filters'),
   TB(['Brand', 'What the manufacturer states'], [
      ['GE Appliances', 'Recommends genuine GE filters; says counterfeits may not meet NSF/ANSI standards, may add contaminants and can damage the refrigerator’s filtration system'],
      ['Samsung', 'Warns that unapproved filters can lead to leaks and refrigerator damage, which may result in electric shock'],
      ['Whirlpool (everydrop)', 'Says damage caused by counterfeit filters may not be covered by the refrigerator warranty, and lists packaging warning signs']]),
   P('The industry group AHAM runs filteritout.org with more on spotting counterfeits. Its 2018 testing found most counterfeit filters failed to reduce lead for their labeled life.'),
   H('Where to find the refrigerator model number'),
   UL('On a label inside the fresh-food compartment, often on a side wall or near the top.',
      'On the original receipt, the use-and-care manual or the registration card.',
      'If the label is gone, the old filter’s part number is a second route — then confirm it in the brand’s finder.'),
  ], faq_add=[
   Q('Do all GE refrigerators use the same water filter?', 'No. GE says the filter type and location vary by model; use your model number in GE’s filter finder.'),
   Q('Will a non-brand filter void my refrigerator warranty?', 'Whirlpool says damage caused by counterfeit filters may not be covered; check your brand’s warranty terms.')],
  sources_add=['GE Appliances — Refrigerator water filter support articles', 'Samsung — Support alert on counterfeit refrigerator water filters',
               'Whirlpool — How to avoid purchasing counterfeit filters', 'AHAM — filteritout.org']),

 'brand-aquasana.dc.html': dict(blocks=[
   H('HealthShield whole-house system: documented claims'),
   UL('Aquasana states HealthShield is certified to NSF/ANSI 53 and 401 to reduce PFAS (PFOA, PFOS, PFNA, PFHxS and PFHpA).',
      'Flow rate 5.7 gallons per minute; Aquasana notes true flow varies with water pressure and that most homes use 2 to 3 GPM most of the time.',
      'An optional UV add-on is listed as NSF/ANSI Class B — a supplemental treatment, not disinfection of contaminated water.'),
   H('Rhino whole-house: what the manuals say'),
   UL('The EQ-300 and EQ-600 include a 10-inch pre-filter; the EQ-1000 does not, according to the owner’s manual.',
      'The manual describes the system as reducing 97% of chlorine.',
      'Use only NSF-certified plumber’s tape on threaded fittings — the manual says not to use pipe dope or PVC primer or glue on threads.',
      'Flush the filtration tank before running water into the house.'),
   H('Installation limits (OptimH2O manual)'),
   TB(['Item', 'Documented limit'], [
      ['Operating pressure', '20 – 125 psi'], ['Water temperature', '34 – 120 °F'], ['Water line', 'Cold water only'],
      ['Replacement parts', 'Parts from other manufacturers void the warranty']]),
   P('Limits differ between product lines — the AQ-5300 under-sink system, for example, lists 20 to 80 psi. Always use the manual for your exact model.'),
   H('Warranty: read the document for your model'),
   UL('Warranty length differs by product and by document version — one Rhino warranty runs 36 months, while Modernize reports a 10-year limited warranty on the WH-1000. Check the warranty card that came with your system.',
      'Pre- and post-filter housings carry a 12-month warranty in the Rhino documents.',
      'Coverage applies only to products bought from authorized Aquasana resellers.',
      'Filter cartridges are not covered, nor are systems not installed per the instructions.',
      'Registration is not required for coverage; Aquasana asks retail buyers to register online.'),
   H('What it costs'),
   P('Modernize reports Rhino whole-house systems at about $1,000 to $3,000 or more installed, with professional installation adding about $200 to $600 or more, and the Claryum 3-stage under-sink system at about $149 at retail (' + C17 + '). Prices change often — check the manufacturer and two retailers.'),
  ], faq_add=[
   Q('Is Aquasana HealthShield certified for PFAS?', 'Aquasana states it is certified to NSF/ANSI 53 and 401 for PFOA, PFOS, PFNA, PFHxS and PFHpA. Confirm on the certifier’s listing.'),
   Q('Can I install an Aquasana whole-house filter on hot water lines?', 'No. Aquasana’s manuals specify cold water only.'),
   Q('How long is the Aquasana Rhino warranty?', 'It varies by model and document version — check your system’s warranty card. Cartridges are not covered.')],
  sources_add=['Aquasana — HealthShield whole-house product page', 'Aquasana — Rhino EQ-300/600/1000 and WH-1000 owner’s manuals and limited warranty',
               'Aquasana — OptimH2O EQ-OPTM owner’s manual', 'Modernize — Aquasana review (pricing, warranty), ' + C17]),

 'wq-test-kits-vs-labs.dc.html': dict(blocks=[
   H('What a university study found about home kits'),
   P('Researchers at UMass Amherst compared eight home test kits with laboratory results for iron, copper, manganese and fluoride (Journal of Water & Health, volume 23, issue 3):'),
   UL('Single-parameter kits — one test per contaminant — were more consistently accurate than multi-parameter strips that claim about a dozen results.',
      'No multi-parameter kit detected low levels of iron. Three of four single-parameter kits did, though often over- or underestimating it.',
      'At high iron levels the strips did better, but most still underestimated the real concentration.',
      'Single tests often include a preparation step — such as adjusting pH for iron — that improves accuracy.'),
   P('Lead and nitrate were not part of that study. The researchers call kits “a good first cut” and point people to state environmental or public health websites for certified labs.'),
   H('First-draw or flushed sample?'),
   TB(['Sample', 'How to take it', 'What it tells you'], [
      ['First draw', 'Water that sat in the pipes overnight, collected first thing', 'Metals picked up from your home’s plumbing, such as lead or copper'],
      ['Flushed', 'Run the tap a few minutes first', 'The water coming from the well or the utility']]),
   P('The UMass team recommends matching the sample to the question. Always follow the lab’s own instructions when they differ.'),
   H('Mail-in kits'),
   P('Some kits are really a lab test: you collect the sample at home and mail it to a laboratory. Before buying one, check that the lab is certified by your state for each contaminant on the list — a lab’s certification for one test does not cover another.'),
  ], faq_add=[
   Q('Are home water test strips accurate?', 'Only roughly. A UMass Amherst study found single-parameter kits more reliable than multi-parameter strips, and no strip kit detected low iron.'),
   Q('What is a first-draw water sample?', 'Water that has sat in the pipes overnight, collected first thing — it shows metals picked up from household plumbing.')],
  sources_add=['UMass Amherst — Are home water tests worth it? (Kumpel et al., Journal of Water & Health 23(3))']),

 'cost-well-pump.dc.html': dict(blocks=[
   H('What other cost surveys report'),
   TB(['Source', 'Published range', 'Note'], [
      ['Angi', 'Average $1,897', 'Pump type, size and well depth drive the total'],
      ['Angi (repair guide)', '$950 – $2,650 (average $1,800)', 'Replacement estimate'],
      ['This Old House', '$900 – $2,500', 'Average replacement'],
      ['LawnStarter', '$975 – $2,575 (average $1,775)', 'Extremes $200 hand pump to $5,000 constant-pressure system'],
      ['ConsumerAffairs', '$975 – $2,769 (average $1,853)', 'Overall replacement']]),
   NOTE17,
   H('Cost by part of the job'),
   TB(['Item', 'Published figure', 'Source'], [
      ['Shallow-well jet pump (unit)', 'About $200', 'This Old House'],
      ['Deep-well jet pump (unit)', 'About $300', 'This Old House, from Home Depot prices'],
      ['Submersible pump (unit)', 'About $500', 'This Old House, from Home Depot prices'],
      ['Pump motor replacement', 'From about $400', 'This Old House'],
      ['New pressure tank', '$300 – $500, plus $125 – $200 to install', 'This Old House'],
      ['Electrician', '$162 – $525', 'Bob Vila'],
      ['Pump professional labor', '$45 – $150 per hour', 'LawnStarter']]),
   P('Worked example (our arithmetic): replacing the pressure tank at the same visit adds roughly $425 to $700 using This Old House’s tank and installation figures.'),
   H('Check the cheaper fixes first'),
   P('Many “dead pump” calls turn out to be a part above ground. HomeAdvisor’s repair figures (' + C17 + '):'),
   TB(['Repair', 'Typical cost'], [
      ['Pressure switch', '$120 – $180'], ['Circuit breaker', '$100 – $250'], ['Leaky pipe', '$150 – $300'],
      ['Pressure tank replacement', '$500 – $1,000'], ['Individual pump parts with labor', 'About $100 – $800']]),
   P('Ask the technician to check the breaker, switch, control box (on 3-wire pumps) and pressure tank before quoting a new pump.'),
   H('Signs the pump itself is failing'),
   UL('The pump cycles on and off far more often than it used to.', 'Faucets sputter or spit air.', 'Water turns dirty or sandy.',
      'Your electric bill climbs with no other explanation — the pump may be running longer to keep up.'),
   P('This Old House lists these as common signs; any of them is worth a technician’s visit before the pump stops completely.'),
   H('Why deep wells cost more'),
   UL('A submersible pump has to be pulled up with its pipe and wire; a New Jersey well driller quoted by Thumbtack notes a pump hoist is used for wells more than 200 feet deep.',
      'This Old House notes check valves are standard on submersible installs and add to the cost.',
      'Long wire runs may need replacing, and corroded pipe is often replaced while the pump is out.'),
   H('How long pumps last and when to replace'),
   P('HomeServe says most well pumps last at least a decade unless the water carries a lot of sediment. Angi notes that existing piping can often be reused, which saves money. If the pump is old and the repair is a large share of a new pump’s price, get both quotes before deciding — and after any pump work, EPA advises testing the water right away.'),
  ], faq_add=[
   Q('How much does it cost to replace a well pump?', 'Most published 2026 averages sit around $1,775 to $1,900; Angi reports $1,897 (' + C17 + ').'),
   Q('Should I replace the pressure tank with the pump?', 'Only if it has failed. If it has, This Old House lists $300 to $500 for the tank plus $125 to $200 to install.'),
   Q('How long does a well pump last?', 'HomeServe says at least a decade for most pumps, less with sandy or sediment-heavy water.')],
  sources_add=['Angi — Well pump replacement cost, ' + C17, 'This Old House — Well pump cost, ' + C17, 'LawnStarter — Well pump replacement cost, ' + C17,
               'ConsumerAffairs — Cost to replace a well pump, ' + C17, 'Bob Vila — Well pump cost (electrician), ' + C17,
               'HomeAdvisor — Well pump repair cost (part repairs), ' + C17, 'Thumbtack — Water pump replacement cost', 'HomeServe — Well pump cost guide (lifespan)', 'US EPA — Protect your home’s water']),

 'well-pressure-switch.dc.html': dict(blocks=[
   H('What the switch makers document'),
   UL('Pentair sells well pressure switches in 20/40, 30/50 and 40/60, with or without a low-pressure cut-off, and says all ship with a 20 psi differential and are adjustable.',
      'Pentair’s adjustment instructions pair cut-on pressures with tank pre-charge: 20 psi with 18, 30 with 28, and 40 with 38.',
      'Angi notes most homes run 30/50 or 40/60 — both keep the same 20 psi gap.'),
   H('How the two adjustment nuts differ'),
   P('Most switches have a large range nut and a small differential nut. Turning the range nut raises or lowers both numbers together — InspectAPedia notes that on a common Square D switch, 3½ turns moves a 20/40 setting to 30/50. The differential nut changes only the cut-out, widening or narrowing the gap. This is done with power off by a licensed pump technician, because the terminals inside carry line voltage.'),
   H('Before you ask for a higher setting'),
   UL('The pump must be able to build more than the new cut-out pressure; a pump that struggles to reach cut-out will run longer and wear faster.',
      'The tank pre-charge has to be reset to match — pump supplier RC Worst stresses this whenever switch settings change.',
      'Very high pressure strains plumbing; the International Plumbing Code requires a pressure-reducing valve above 80 psi static.',
      'Low pressure at only some taps usually means a clogged aerator, filter or pipe, not a switch problem.'),
   H('Low-pressure cut-off switches'),
   P('A low-pressure cut-off switch has a lever and an extra contact that shuts the pump off if pressure falls well below cut-in — a sign the well is pumping dry or a pipe has burst. It protects the pump from running dry. Restarting follows the switch maker’s instructions on the cover; if it keeps tripping, call a well contractor to find out why.'),
   H('What replacement costs'),
   P('HomeAdvisor breaks the typical $120 to $180 job into about $20 to $40 for the switch and $100 to $140 in labor (' + C17 + ').'),
  ], faq_add=[
   Q('What is the difference between a 30/50 and a 40/60 pressure switch?', 'The pump starts at 30 and stops at 50 psi, versus 40 and 60. Both have a 20 psi gap; 40/60 gives stronger pressure if the pump can reach it.'),
   Q('Do I need to change the tank pressure if I change the switch setting?', 'Yes. Set the pre-charge about 2 psi below the new cut-in — Pentair pairs 40 psi cut-on with 38 psi pre-charge.'),
   Q('What does a low-pressure cut-off do?', 'It shuts the pump off if pressure drops far below cut-in, protecting it from running dry.')],
  sources_add=['Pentair — Well system pressure switches; Adjusting well pump pressure switches (instructions)', 'Angi — How much pressure should a well pump have',
               'InspectAPedia — Pressure switch adjustment (Square D example)', 'RC Worst — 30/50 or 40/60 psi: what pressure to set your system to',
               'HomeAdvisor — Well pump repair cost (pressure switch), ' + C17, 'International Code Council — International Plumbing Code, section 604.8']),
}

# The well pump cost page is a hand-placed page JSON (not in PAGES); a pass-through rewrite keeps every
# original block and lets the MORE blocks above be appended.
REWRITE = {'cost-well-pump.dc.html': dict(blocks=[Z.ORIG()])}
