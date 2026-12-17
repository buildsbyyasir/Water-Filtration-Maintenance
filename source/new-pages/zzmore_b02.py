# Depth pass 2 (Dec 17, 2026). Targets set per page from the top search results for each keyword
# (see docs/DEPTH-TARGETS.md). Facts come from the sources named; our own arithmetic is labeled.
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, OL, TB, CO, Q = Z.H, Z.P, Z.UL, Z.OL, Z.TB, Z.CO, Z.Q

C17 = 'checked Dec 17, 2026'
NOTE17 = CO('info', 'About the prices:', 'ranges are national figures published by the cost-data sites named in each row (' + C17 + '), not quotes we collected. Use them to sanity-check two or three itemized local quotes.')

MORE = {
 'sep-cleaning-service.dc.html': dict(blocks=[
   H('Cost by tank size'),
   P('Bigger tanks hold more septage, so the bill rises with tank size. Fixr publishes these national ranges for a routine cleaning:'),
   TB(['Tank size', 'Cleaning cost (Fixr)'], [
      ['750 gallons', '$175 – $300'], ['1,000 gallons', '$225 – $400'], ['1,250 gallons', '$300 – $600'],
      ['1,500 gallons', '$345 – $600'], ['1,750 gallons', '$400 – $700']]),
   P('Fixr puts most jobs at $0.30 to $0.40 per gallon. For a 1,000-gallon tank that works out to $300 to $400 (our arithmetic) — a quick way to check a per-gallon quote.'),
   H('Add-ons that can appear on the bill'),
   TB(['Add-on', 'Published range (Fixr)', 'When it applies'], [
      ['Riser installation', '$100 – $200', 'Lid is buried; a riser brings it to ground level for future visits'],
      ['Effluent filter cleaning', '$100 – $200', 'Only if not already included in the pumping price'],
      ['Filter replacement', '$200 – $300', 'Filter is damaged or the tank never had one'],
      ['Lid replacement', '$150 – $500', 'Cracked or unsecured lid'],
      ['Hydro jetting tank walls', '$250 – $300', 'Heavy buildup the pump hose cannot remove'],
      ['Inspection (separate visit)', '$100 – $300', 'You want a check when the tank is not due for pumping']]),
   NOTE17,
   H('How often, by tank size and household'),
   P('New Mexico State University Extension estimates these pumping intervals for homes lived in year-round. Use them as a starting point; your measured sludge and scum levels are the better guide.'),
   TB(['Tank size', '1 person', '2 people', '3 people', '4 people', '5 people'], [
      ['750 gal', '9 yrs', '4 yrs', '3 yrs', '2 yrs', '1 yr'],
      ['1,000 gal', '12 yrs', '6 yrs', '4 yrs', '3 yrs', '2 yrs'],
      ['1,250 gal', '16 yrs', '8 yrs', '5 yrs', '3 yrs', '3 yrs'],
      ['1,500 gal', '19 yrs', '9 yrs', '6 yrs', '4 yrs', '3 yrs'],
      ['1,750 gal', '22 yrs', '11 yrs', '7 yrs', '5 yrs', '4 yrs']]),
   CO('info', 'Garbage disposal?', 'NMSU notes that tanks need pumping more often when a garbage disposal is used. Oregon State University Extension also recommends keeping pumping records — they make the next interval easier to set.'),
   H('Getting ready for the visit'),
   UL('Find the tank. The company can usually locate it, or you can ask your county for the system’s as-built drawing or permit record.',
      'Ask whether the price changes if the lid is already uncovered. Some companies charge less — but if you dig, stop at the top of the lid and never lift or open it.',
      'Clear a path for the truck and hose, and keep children and pets away from the open tank.',
      'Have the date of the last pumping and any warning signs ready: slow drains, gurgling, odors, wet spots or an alarm.',
      'Plan to be home so you can see the measurements and get the written receipt.'),
   H('Additives are not a substitute for cleaning'),
   P('NMSU Extension says there is no scientific evidence that septic additives — yeasts, bacteria, enzymes or chemicals — work. Some can stir settled solids back into the liquid and carry them toward the drain field. You also do not need to “restart” the tank after pumping: the sludge left behind already holds active microorganisms.'),
   H('Cleaning is not an inspection'),
   P('Island County, Washington, points out that pumping removes what is in the tank; an inspection checks how the whole system is working. A good pumper still notices problems — Oregon State Extension notes pumpers judge sludge depth and may use a camera to check baffles and the distribution box — but a full inspection is a separate service, often needed when you sell a home.'),
  ], faq_add=[
   Q('Should I add bacteria or enzymes after the tank is pumped?', 'No. NMSU Extension says additives are not proven to work and are not needed after pumping, because the remaining sludge already contains active microorganisms.'),
   Q('How often does a family of four with a 1,000-gallon tank need cleaning?', 'About every 3 years, according to NMSU Extension’s pumping table — sooner with a garbage disposal. Measured sludge and scum levels should fine-tune it.'),
   Q('How much does septic cleaning cost per gallon?', 'Fixr reports most jobs at $0.30 to $0.40 per gallon (' + C17 + ').')],
  sources_add=['Fixr — Septic tank cleaning cost by tank size and add-ons, ' + C17,
               'New Mexico State University Extension — Guide M-113, Septic Tank Maintenance',
               'Oregon State University Extension — When should I pump my septic tank?',
               'Island County, Washington — Septic system pumping guide']),

 'home-sewer-cleaning.dc.html': dict(blocks=[
   H('What other cost surveys report'),
   P('Published figures differ because some measure one cleaning visit and others include a camera inspection or harder clogs. Compare quotes with the same scope.'),
   TB(['Source', 'Figure', 'What it covers'], [
      ['HomeAdvisor', '$187 – $569 (average $376)', 'Main sewer line clog repair'],
      ['HomeAdvisor', '$100 – $250', 'Snaking or rodding, about an hour of labor'],
      ['HomeAdvisor', '$350 – $600', 'Hydro jetting through a cleanout'],
      ['HomeAdvisor', '$200 – $1,300+', 'Camera inspection, by line and camera type'],
      ['Fixr', '$200 – $600 (average $250)', 'Main line cleaning with minimal or no digging to reach the cleanout'],
      ['Fixr', '$250 – $800', 'Clearing a clogged sewer line'],
      ['HomeTips', '$150 – $400 / $300 – $800 / $150 – $500', 'Snaking / hydro jetting / camera inspection']]),
   P('HomeAdvisor also lists plumber labor at $45 to $200 an hour, often with a minimum service fee around $200, and says an average clog takes 1 to 2 hours — tough ones can double that.'),
   NOTE17,
   H('What a professional visit usually looks like'),
   OL('The plumber finds the cleanout — outdoors near the foundation, in the basement or crawlspace, or, as a last resort, a roof vent.',
      'Where a camera is available, many companies look first so they know whether they are facing grease, roots or a broken pipe.',
      'They clear the line with a cable machine (snake) or a water jet, sized to the pipe.',
      'They run water through several fixtures to confirm flow is back.',
      'A camera pass afterward shows whether the pipe is sound or the clog will return. Ask for a copy of the video.'),
   H('Who owns which part of the line'),
   P('The pipe from your house to the public sewer — often called the building sewer or lateral — is usually the owner’s responsibility, while the public main is the city’s. Where your part ends varies by town, so ask your sewer utility before you pay for work near the street. Some cities also run their own cleaning or repair programs.'),
   H('Questions to ask before you pay'),
   UL('Is the price for a cable clearing, hydro jetting or both?',
      'Is a camera inspection included, and will I get the video?',
      'What happens — and what do I pay — if the line cannot be cleared?',
      'Is there a charge to reach the line through a roof vent or to install a cleanout?',
      'Does the price include a follow-up visit if the clog returns within a set period?'),
  ], faq_add=[
   Q('How long does main sewer line cleaning take?', 'HomeAdvisor says an average clog takes 1 to 2 hours of labor; tough clogs can take about twice as long.'),
   Q('Who pays to clean the sewer line between my house and the street?', 'Usually the homeowner, up to the point where the line meets the public sewer. That point varies by town — check with your sewer utility.')],
  sources_add=['HomeAdvisor — Main sewer line clog repair cost, ' + C17,
               'Fixr — Sewer line cleaning cost, ' + C17,
               'HomeTips — Sewer line repair cost, ' + C17]),

 'home-french-drain.dc.html': dict(blocks=[
   H('French drain, curtain drain, trench drain or drain tile?'),
   P('These names are often mixed up. They solve different problems:'),
   TB(['Type', 'What it is', 'What it handles'], [
      ['French drain', 'Gravel trench, usually with a perforated pipe, below ground', 'Groundwater and water soaking into the soil'],
      ['Curtain drain', 'A French drain on the uphill side of the area you want dry', 'Water flowing downhill toward a yard or house'],
      ['Trench (channel) drain', 'A grated channel set flush with the surface', 'Surface water on driveways, patios and walkways'],
      ['Interior drain tile', 'Perforated pipe around the inside of the basement floor, draining to a sump', 'Water entering a basement through walls or floor'],
      ['Footing drain', 'Perforated pipe beside the footing outside the foundation, usually laid during construction', 'Groundwater around the foundation']]),
   P('The French drain is named after Henry French of Massachusetts, who described it in his 1859 book Farm Drainage — not after France.'),
   H('Keeping a French drain working'),
   UL('Soil and debris are the main cause of failure. Fabric around the gravel and a clean outlet help keep them out.',
      'A cleanout or inspection riser at the upper end lets you flush the pipe with a garden hose.',
      'Keep the outlet clear of leaves, mulch and ice, and check it during a heavy rain — water should be flowing out.',
      'Keep trees and shrubs with aggressive roots away from the trench.'),
   H('Signs a French drain is failing'),
   UL('Wet spots or puddles return over or beside the trench.',
      'The outlet stays dry while the yard is soaked.',
      'Soft or sunken soil along the trench line.',
      'Mud or silt washing out of the outlet.'),
   P('A clogged pipe can sometimes be flushed or cleaned with a drain camera and jetter. If the gravel itself is full of silt, the trench usually has to be dug up and rebuilt with new fabric and stone.'),
  ], faq_add=[
   Q('What is the difference between a French drain and a trench drain?', 'A French drain catches water below ground in a gravel trench; a trench drain is a grated channel that catches surface water.'),
   Q('Why is it called a French drain?', 'It is named after Henry French, a Massachusetts author who described the method in his 1859 book Farm Drainage.'),
   Q('Do French drains need maintenance?', 'Yes. Keep the outlet clear and flush the pipe through a cleanout if water stops flowing out during rain.')],
  sources_add=['Wikipedia — French drain (history and terms)', 'Lowe’s — French drain vs. trench drain',
               'This Old House — French drain installation (curtain drains)', 'HouseLogic — interior French drains and footing drains']),

 'bg-septic-components.dc.html': dict(blocks=[
   H('How the parts work together'),
   OL('The building sewer carries wastewater from the house to the tank.',
      'In the tank, solids settle into sludge, grease floats as scum, and bacteria break down part of the solids.',
      'The outlet baffle and effluent filter let only the clearer middle layer leave.',
      'A distribution box splits the flow between trenches — or, on many sloped or poor-soil sites, a pump chamber sends it to a mound or uphill field.',
      'In the drain field, soil filters the effluent and microbes in the soil finish the treatment.'),
   P('Penn State Extension and the Virginia Department of Health describe the conventional system this way: a conveyance line, a septic tank, a distribution box and a drain field.'),
   H('Which part is likely failing?'),
   TB(['What you notice', 'Part to check first'], [
      ['Slow drains throughout the house soon after pumping', 'Clogged effluent filter or outlet'],
      ['Backup at the lowest drain, gurgling toilets', 'Building sewer or inlet baffle'],
      ['Alarm sounding', 'Pump, float switch or power to the pump chamber'],
      ['Wet, smelly ground over one trench only', 'Distribution box that has tilted or settled'],
      ['Odor at the tank with no backup', 'Lid or riser seal'],
      ['Soggy ground over the whole field', 'Drain field saturation or clogging']]),
   P('These are starting points for a conversation with a licensed septic professional — not a diagnosis.'),
   H('Finding your system’s parts'),
   UL('Ask your county or state health department for the permit and as-built drawing; it shows where the tank, box and field were placed.',
      'Look for risers, green or black lids, inspection pipes in the yard and an alarm panel on the house.',
      'Keep every pumping receipt — pumpers often note the tank size, baffles and filter.'),
   CO('info', 'Mechanical parts need yearly checks:', 'This Old House recommends inspecting pumps and switches every year. Pump chambers, floats and alarms fail without warning, so test the alarm and note how long it has been since the last service.'),
  ], faq_add=[
   Q('What are the four basic parts of a septic system?', 'A pipe from the house, the septic tank, a distribution box or pump chamber, and the drain field.'),
   Q('How do I find my septic tank and drain field?', 'Ask your county or state health department for the permit and as-built drawing, and look for lids, risers and inspection pipes.')],
  sources_add=['Penn State Extension — Septic system basics', 'Virginia Department of Health — How onsite sewage systems work',
               'This Old House — Septic tanks (maintenance of pumps and switches)']),
}
