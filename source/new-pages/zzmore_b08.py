# Depth pass 8 (Dec 17, 2026). Each addition answers something searchers of the page's keyword look for
# and the page did not yet cover (checked against the top results; see docs/DEPTH-TARGETS.md).
# The fluoride section reports official actions and the positions of named groups; it takes no side.
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, OL, TB, CO, Q = Z.H, Z.P, Z.UL, Z.OL, Z.TB, Z.CO, Z.Q

MORE = {
 'tr-activated-carbon.dc.html': dict(blocks=[
   H('Not all carbon is the same'),
   P('University of Nebraska–Lincoln Extension notes that different carbons remove different contaminants, and no one type removes everything at maximum efficiency — the carbon that best removes lead comes from a different source and activation method than the carbon that best removes chlorine. That is why two carbon filters that look alike can carry very different certified claims.'),
   H('What affects how well it works'),
   UL('Contact time: slower flow through more carbon removes more, which is why a slow under-sink filter generally outperforms a fast pour-through pitcher.',
      'Load: life depends on how much contamination the water carries, how much water passes through and the carbon’s quality.',
      'Temperature: carbon is meant for cold water. FreshWater Systems notes hot water can release contaminants the carbon has already trapped — one reason most shower filters use other media.',
      'Particles: a sediment pre-filter keeps fine dirt from clogging the carbon early.'),
   H('Reading the certification'),
   TB(['Standard', 'What it covers', 'Typical carbon claim'], [
      ['NSF/ANSI 42', 'Aesthetic effects', 'Chlorine taste and odor, particulates'],
      ['NSF/ANSI 53', 'Health-related contaminants', 'Lead, cysts, some VOCs — listed one by one'],
      ['NSF/ANSI 401', 'Emerging contaminants', 'Selected pharmaceuticals and chemicals'],
      ['NSF P473', 'PFOA and PFOS', 'Specific PFAS claims on some products']]),
   P('CDC advises checking the label for certification and looking up the exact product, and notes most home filters — including pitcher and refrigerator filters — are not designed to remove germs.'),
  ], faq_add=[
   Q('Does activated carbon remove lead?', 'Only filters certified to NSF/ANSI 53 for lead. University of Nebraska Extension notes the carbon best for lead differs from the carbon best for chlorine.'),
   Q('Can I use a carbon filter on hot water?', 'Carbon is meant for cold water; hot water can release trapped contaminants.')],
  sources_add=['University of Nebraska–Lincoln Extension — G1489, Drinking water treatment: activated carbon filtration', 'CDC — Choosing home water filters and other water treatment systems',
               'FreshWater Systems — What is a shower filter (carbon and hot water)']),

 'filt-treatment-train.dc.html': dict(blocks=[
   H('Example trains for common test results'),
   P('These show the logic, not a prescription — your lab report decides:'),
   TB(['Test results', 'A typical train'], [
      ['City water, chlorine taste only', 'Sediment → whole-house carbon'],
      ['City water with chloramine', 'Sediment → catalytic carbon (sized for the longer contact time chloramine needs)'],
      ['Well: hard water and some iron', 'Sediment → iron filter → softener'],
      ['Well: coliform bacteria, otherwise clear', 'Fix the well first → sediment → UV'],
      ['Well: hardness, iron and bacteria', 'Sediment → iron filter → softener → UV'],
      ['Nitrate, arsenic or PFAS in drinking water', 'Point-of-use RO at the kitchen tap, plus anything above']]),
   H('The standard to look for at each stage'),
   TB(['Stage', 'NSF/ANSI standard'], [
      ['Softener', 'NSF/ANSI 44'], ['Carbon and other filters', 'NSF/ANSI 42 (taste, odor) and 53 (health claims)'],
      ['UV', 'NSF/ANSI 55 — Class A for disinfection; Class B is supplemental only'],
      ['Reverse osmosis', 'NSF/ANSI 58'], ['Tanks, valves, fittings', 'NSF/ANSI 61 for drinking water contact']]),
   H('Sizing for peak flow'),
   P('Every stage must pass your busiest-minute flow without a big pressure drop. Add the fixtures that run together — DOE uses 0.75 gpm for a faucet and 2.5 gpm for a shower. Worked example (our arithmetic): two showers and a kitchen faucet at once is 2.5 + 2.5 + 0.75 = 5.75 gpm, so every stage in the train should be rated for at least that.'),
   UL('Backwashing filters and softeners need a drain and enough well flow to backwash — check the maker’s backwash rate against your pump.',
      'Put a bypass valve on each stage so one can be serviced without shutting off the house.',
      'Leave room and a nearby outlet for valves and UV.'),
  ], faq_add=[
   Q('What order should whole-house water treatment go in?', 'Usually sediment first, then iron and sulfur removal, then softening, then carbon, with UV last on clear water and RO at the drinking tap.'),
   Q('What UV class do I need for a well with bacteria?', 'NSF/ANSI 55 Class A is the disinfection class; Class B is supplemental only.')],
  sources_add=['NSF International — Standards for residential drinking water treatment (42, 44, 53, 55, 58, 61)', 'U.S. Department of Energy — Sizing a new water heater (fixture flow rates)']),

 'wq-fluoride.dc.html': dict(blocks=[
   H('How the federal review works'),
   UL('EPA set the 4.0 mg/L maximum in 1986 and most recently reviewed it in 2024, according to EPA.',
      'A 2024 federal court ruling directed EPA to look again at fluoride’s potential risks, including effects on children’s IQ, as reported by the ADA and others.',
      'EPA released a preliminary assessment plan and literature survey on January 22, 2026, and a toxicity-assessment protocol on August 3, 2026. A draft toxicity assessment will go to peer review and public comment before any change to the standard.',
      'EPA says it does not make recommendations on adding fluoride; those decisions are made at the state or local level.'),
   H('What each side argues'),
   P('Supporters, including the American Dental Association, point to roughly 80 years of community fluoridation and say it is safe and effective at the 0.7 mg/L level. Health groups note more than 200 million Americans receive fluoridated water, and CDC has credited fluoridation with reducing tooth decay by about 25%.'),
   P('Critics point to a 2024 National Toxicology Program report that linked higher fluoride levels to lower IQ in children. Florida officials cited risks to children’s intellectual development, and Utah’s governor compared fluoridation to being medicated by the government. The ADA responds that the NTP report did not address fluoridation at the low levels used in the United States.'),
   P('We do not take a side. For your own water, what matters is the measured level: check your utility’s report or test your well.'),
   H('Private wells: natural fluoride'),
   P('Fluoride occurs naturally in some groundwater, sometimes above EPA’s limits — parts of West Texas are one example reported by Planet Detroit. If you are on a well, a certified lab test is the only way to know. If the level is high, point-of-use reverse osmosis or activated alumina certified for fluoride can reduce it at the drinking tap; whole-house treatment is rarely needed.'),
  ], faq_add=[
   Q('Is EPA changing the fluoride limit?', 'EPA is reviewing it. It released an assessment protocol in August 2026; any change would follow a draft assessment, peer review and public comment.'),
   Q('Who decides whether my city adds fluoride?', 'States and local governments. EPA says it does not make fluoridation recommendations; it sets the maximum level.'),
   Q('Which states have banned community water fluoridation?', 'Utah and Florida enacted statewide bans in 2025; other states have considered bills.')],
  sources_add=['US EPA — Fluoride in drinking water (review timeline, Jan. and Aug. 2026)', 'ADA News — Utah and Florida fluoridation bans; EPA review coverage',
               'Associated Press via Fortune — Utah fluoride ban (200 million Americans)', 'Planet Detroit — EPA expedites fluoride review (NTP report, natural fluoride)',
               'Powers Health — Study on fluoride bans (CDC 25% figure)']),

 'well-storage-tanks.dc.html': dict(blocks=[
   H('What the regulators require of tanks'),
   UL('Agriculture and Agri-Food Canada and Manitoba guidance say drinking water tanks should be built of materials meeting NSF/ANSI 61, be watertight and have an access hatch.',
      'Texas’s environmental agency bars using any tank or container for potable water that was previously used for a non-potable purpose.',
      'Fill a storage tank only with water that is already treated and disinfected, per Agriculture and Agri-Food Canada.',
      'Connecticut’s public health rules say no storage drain may connect directly to a sewer or storm drain.'),
   H('Cleaning and disinfecting a non-pressurized tank'),
   P('Minnesota’s Department of Health publishes a step-by-step method for small systems. The parts that apply to homeowners:'),
   UL('Inspect for cracks or deterioration first; older concrete or steel tanks can be damaged by cleaning.',
      'Disable the float or fill control so the tank does not refill while you work.',
      'Never send chlorinated cleaning water into your septic system.',
      'Manitoba suggests scheduling cleaning at the end of a use period, just before a refill — and arranging a water delivery for that day if the tank is your only supply.',
      'Restore the float, refill from a safe source, and test for coliform bacteria before drinking.'),
   CO('danger', 'Do not climb into the tank.', 'A storage tank is a confined space. Cleaning inside it is professional work with ventilation and safety equipment.'),
   H('How much storage'),
   P('For a low-yield well, New York’s health department publishes a storage table by well yield and bedrooms — see our low-yield well guide. For emergency storage, CDC suggests at least 1 gallon per person per day.'),
  ], faq_add=[
   Q('Can I use a used food or chemical tank to store drinking water?', 'Not one that held a non-potable product. Texas rules bar it, and tanks should be certified to NSF/ANSI 61.'),
   Q('How often should a water storage tank be cleaned?', 'Periodically and after any contamination; inspect yearly, and disinfect after repairs, following your health department.')],
  sources_add=['Agriculture and Agri-Food Canada — Water storage tanks guide', 'Manitoba — Cisterns fact sheet', 'Texas Commission on Environmental Quality — Ground storage tank construction notes',
               'Connecticut Department of Public Health — Potable water storage facilities', 'Minnesota Department of Health — Cleaning and disinfecting non-pressurized water storage tanks']),

 'filt-shower-filters.dc.html': dict(blocks=[
   H('How long shower media last'),
   UL('KDF: Water & Wastes Digest reports a KDF shower filter typically lasts a year and a half or more for a family of three, and that its life depends on the water’s particle load rather than gallons alone.',
      'Vitamin C cartridges are consumed as they work, so they need replacing more often — follow the maker’s interval.',
      'Carbon-only shower filters wear out fastest in hot water.'),
   H('Claims to be careful with'),
   UL('“Removes chemicals”: Water & Wastes Digest notes KDF does not remove organic contaminants despite some manufacturers’ claims.',
      '“Softens water”: FreshWater Systems says shower filters cannot soften water, despite many product claims.',
      '“Removes chloramine”: vitamin C media is the type usually cited for chloramine; confirm with the product’s test data.',
      '“Tested to” NSF/ANSI 177 is not the same as certified — look the model up on the certifier’s listing.'),
   H('Flow and fit'),
   P('Aquasana suggests choosing a filter that works with standard 2.5 gallons-per-minute showerheads so pressure does not drop. Check that the filter fits a standard ½-inch shower arm, and that any built-in restrictor does not cut your flow more than you want.'),
  ], faq_add=[
   Q('How long does a KDF shower filter last?', 'Water & Wastes Digest reports about a year and a half or more for a family of three; particle load matters more than gallons.'),
   Q('Do shower filters soften water?', 'No. FreshWater Systems notes they cannot soften water; hardness needs a softener.')],
  sources_add=['Water & Wastes Digest — Media is the big thing, but not the only thing (KDF life and limits)', 'FreshWater Systems — What is a shower filter',
               'Aquasana — Shower filters (flow rate)', 'Pentair — Learn about shower filters (NSF/ANSI 177 testing)']),
}
