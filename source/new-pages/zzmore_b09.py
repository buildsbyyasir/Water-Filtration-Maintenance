# Depth pass 9 (Dec 17, 2026). Each addition answers something searchers of the page's keyword look for
# and the page did not yet cover (checked against the top results; see docs/DEPTH-TARGETS.md).
# Facts come from the sources named; our own arithmetic is labeled.
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, OL, TB, CO, Q = Z.H, Z.P, Z.UL, Z.OL, Z.TB, Z.CO, Z.Q

C17 = 'checked Dec 17, 2026'
NOTE17 = CO('info', 'About the prices:', 'ranges are national figures published by the cost-data sites named in each row (' + C17 + '), not quotes we collected. Use them to sanity-check two or three itemized local quotes.')

MORE = {
 'filt-rv.dc.html': dict(blocks=[
   H('When to sanitize the fresh-water system'),
   UL('Before first use of a new RV, and when you buy a used one — RVshare recommends both.',
      'After months of storage.',
      'Escapees suggests full-time RVers sanitize every six months.',
      'Any time the water smells, tastes off or a campground source was questionable.'),
   H('Bleach amounts people use — and what to follow'),
   P('Your RV maker’s manual comes first. Common published ratios are about ¼ cup of household bleach per 15 gallons of tank capacity, or 1 ounce per 8 gallons (Camping World). Worked example (our arithmetic): a 40-gallon tank at ¼ cup per 15 gallons needs about ⅔ cup.'),
   UL('Remove filter cartridges and any purification equipment before sanitizing, as San Antonio’s health department advises; put new cartridges in afterward.',
      'Turn off the water heater and use its bypass so bleach water does not sit in the heater.',
      'Escapees warns never to pour undiluted bleach into the tank — mix it with water first.',
      'Clorox notes a bleach solution should be made fresh the day you use it.',
      'Run every faucet until you smell bleach, let it stand for the time your manual gives, then drain and flush until the smell is gone.'),
   CO('info', 'Bleach and RV parts:', 'Camping World’s technicians say bleach at the right dilution is safe for the system, including the pump. Escapees warns that undiluted bleach can damage RV plumbing — another reason to follow the ratio.'),
  ], faq_add=[
   Q('How much bleach do I need to sanitize an RV fresh water tank?', 'Follow your manual. A common ratio is about ¼ cup per 15 gallons of tank capacity (Camping World) — roughly ⅔ cup for 40 gallons.'),
   Q('Should I remove my RV water filter before sanitizing?', 'Yes. Take cartridges out before sanitizing and install new ones afterward.'),
   Q('How often should I sanitize my RV water tank?', 'At least when the RV is new to you and after storage; Escapees suggests every six months for full-timers.')],
  sources_add=['Camping World — How to sanitize your RV fresh water tank', 'Escapees — How to sanitize your RV fresh water tank', 'RVshare — RV fresh water tank basics',
               'San Antonio Metropolitan Health District — Disinfecting your fresh water tank', 'RV Travel — Clorox guidance on fresh bleach solution']),

 'filt-portable.dc.html': dict(blocks=[
   H('The test standards that matter outdoors'),
   P('MSR, a backcountry filter maker, points out that backcountry filters and purifiers are unregulated, and that NSF/ANSI 42 and 53 — the home filter standards — are not suitable tests for backcountry use. The relevant ones are:'),
   TB(['Standard', 'What it tests'], [
      ['NSF Protocol P231', 'Microbiological water purifiers — removal of bacteria, protozoa and, for purifier claims, viruses — across challenging water types'],
      ['EPA Guide Standard and Protocol for Testing Microbiological Water Purifiers', 'The federal protocol P231 is based on'],
      ['NSF Protocol P248', 'Military-style testing for protozoa, bacteria, viruses and sediment']]),
   P('Look for which organisms the claim covers. “Tested to P231 for bacteria and protozoa” is a filter claim; a virus claim makes it a purifier.'),
   H('Pore size, in plain terms'),
   UL('Many hollow-fiber filters are about 0.1 micron — small enough for protozoa and bacteria but not viruses, as Task & Purpose notes.',
      'Some ultrafiltration membranes are about 0.02 micron and are marketed for virus removal — check the test claim, not just the pore size.',
      'Chemical tablets and UV add virus protection to a filter that lacks it.'),
   H('Care in the field'),
   UL('Backflush hollow-fiber filters as the maker directs to keep flow up.',
      'Keep them from freezing — ice can crack the fibers without any visible sign.',
      'Use a pre-filter or let silty water settle first.',
      'Replace the element when it reaches its rated capacity, even if water still flows.'),
  ], faq_add=[
   Q('What is NSF P231?', 'A protocol for testing microbiological water purifiers, based on EPA’s guide standard, used for backcountry filters and purifiers.'),
   Q('Do portable water filters remove viruses?', 'Most 0.1-micron filters do not. Purifiers — finer membranes, chemicals or UV — are needed for viruses.')],
  sources_add=['MSR / Cascade Designs — NSF Protocol P231 and P248 testing standards', 'Task & Purpose — Backpacking water filters (pore size)',
               'Field & Stream — Filter vs. purifier', 'US EPA — Guide Standard and Protocol for Testing Microbiological Water Purifiers']),

 'home-sump-pumps.dc.html': dict(blocks=[
   H('How long a battery backup runs'),
   UL('HomeServe says a battery running a pump continuously may last only about five to six hours, but up to 12 hours or more if the pump cycles on and off.',
      'North Dakota State University tested a backup in a mock basement pit: it started at about 14 gallons per minute at 12.7 volts, and the battery recovered some voltage between pumping events.',
      'Real run time drops with a bigger lift, a hard-working pump and an older battery.',
      'HomeServe recommends replacing backup batteries every three to five years.'),
   H('Backup costs'),
   TB(['Backup type', 'Published installed cost', 'Source'], [
      ['Battery backup (average $900)', '$600 – $1,200', 'Angi'],
      ['Battery-powered backup', '$600 – $2,000+', 'HomeGuide'],
      ['Water-powered backup', '$300 – $1,000', 'HomeGuide'],
      ['Combination primary + battery unit', '$800 – $3,000', 'HomeGuide']]),
   NOTE17,
   H('Testing schedule'),
   UL('Test the primary pump every three to four months by pouring water into the pit, and do a fuller inspection once a year.',
      'Test a battery backup separately: unplug the main pump, then add water and watch the backup start.',
      'HomeServe notes most backups sit in the same pit with their float set slightly higher than the main pump’s.',
      'A pump that rarely runs can fail when finally needed — American Family Insurance suggests keeping a simple log of tests and run times.'),
   H('How long sump pumps last'),
   P('Most sump pumps last about 10 years at most, according to a guide published on AOL, and older pumps deserve more frequent testing. Bob Vila notes water-backup coverage can often be added to a homeowners policy as an endorsement — check your policy before you need it.'),
  ], faq_add=[
   Q('How long will a battery backup sump pump run?', 'About five to six hours of continuous pumping, or 12 hours or more if it cycles, per HomeServe.'),
   Q('How much does a sump pump battery backup cost?', 'Angi’s average is $900, with most jobs $600 to $1,200 installed (' + C17 + ').'),
   Q('How often should I replace a sump pump backup battery?', 'Every three to five years, per HomeServe.')],
  sources_add=['HomeServe — How long does a sump pump battery backup last; battery backup cost', 'North Dakota State University — Sump pump backup testing',
               'Angi — Sump pump battery backup cost, ' + C17, 'HomeGuide — Sump pump battery backup cost, ' + C17,
               'American Family Insurance — How long should a sump pump last', 'Bob Vila — How long do sump pumps last']),

 'home-drain-sewer-pipe-types.dc.html': dict(blocks=[
   H('Identify your pipe in five minutes'),
   TB(['Material', 'What it looks like (Angi)'], [
      ['PVC', 'White plastic'], ['ABS', 'Black plastic'], ['Cast iron', 'Black or rust-colored metal'],
      ['Vitrified clay', 'Smooth, terra-cotta-colored, non-metallic'], ['Orangeburg', 'Looks like a cardboard tube']]),
   P('You can often see the material where the pipe leaves the basement wall or at the cleanout. Underground, a camera inspection is the reliable way to know.'),
   H('Published lifespan estimates'),
   P('Estimates vary widely with soil, installation and use, so treat these as ranges, not promises:'),
   TB(['Material', 'Estimate', 'Source'], [
      ['Cast iron', 'Average 30 – 50 years', 'City of San Luis Obispo'],
      ['Cast iron', 'Can last a century, but most need replacing after 25 – 50 years', 'Roto-Rooter'],
      ['Orangeburg', 'Not used for new piping because of its shorter life', 'Envirosight'],
      ['PVC and ABS', 'Expected to exceed 100 years', 'Engineer Fix']]),
   H('What each material is'),
   UL('Orangeburg is a blend of wood fiber and tar pitch (Angi), named for Orangeburg, New York, where it was made. Envirosight notes its use declined from the late 1960s as PVC entered the market.',
      'PVC is light, affordable and easy to join to older clay or cast iron, but the City of San Luis Obispo notes it cannot carry as much load as cast iron or clay — a concern under heavy traffic.',
      'Clay resists chemicals but is porous at the joints, which invites roots.',
      'Some homes from the 1950s to 1970s have asbestos-cement (“Transite”) sewer pipe. Do not cut or break it yourself — have a licensed contractor handle it under asbestos rules.'),
   P('Rule of thumb from several plumbers: a home built before the 1970s may have clay, cast iron or Orangeburg somewhere in the line; homes built or re-plumbed later usually have PVC or ABS.'),
  ], faq_add=[
   Q('What does Orangeburg pipe look like?', 'Like a black cardboard tube; Angi describes it as wood fiber and tar pitch. It deforms and collapses with age.'),
   Q('How long does cast iron sewer pipe last?', 'Estimates vary: the City of San Luis Obispo cites 30 to 50 years on average; Roto-Rooter says most need replacing after 25 to 50 years.'),
   Q('Is PVC strong enough for a sewer line?', 'Yes for most yards. San Luis Obispo notes it carries less load than cast iron or clay, which matters under heavy traffic.')],
  sources_add=['Angi — Types of sewer pipe', 'City of San Luis Obispo — Sewer lateral pipe material', 'Roto-Rooter — Older pipes and bathroom plumbing problems',
               'Envirosight — A brief history of pipe materials', 'PV Heating & Cooling — What your sewer pipes are made of (Orangeburg origin)', 'Engineer Fix — How long do sewer pipes last']),

 'home-retention-detention-ponds.dc.html': dict(blocks=[
   H('The words mean different things in different places'),
   P('Most townships use the simple test Brownstown Township, Michigan, gives: if the pond is empty except during and shortly after rain, it is a detention pond; if it always holds water, it is a retention pond. But Florida’s Southwest Florida Water Management District uses “retention” for systems that let stormwater soak into the ground without discharging to surface water, and calls the familiar wet ponds “detention” ponds. Greenville County, South Carolina, talks about both “wet” and “dry” detention ponds. Check your local permit or plat to see which term applies.'),
   H('Who maintains it'),
   UL('After construction, the Southwest Florida Water Management District says the permit and legal responsibility usually pass to the homeowners, condominium or property owners association — not the developer or the district.',
      'Greenville County says that in most cases the HOA or commercial owner is solely responsible, and the county inspects to make sure the pond works as designed.',
      'The Mobile Bay National Estuary Program notes the developer should remove sediment before handing the pond over.',
      'Ask your association for its operation and maintenance permit, plans and guidelines — the district says these should be provided at transfer.'),
   H('Signs a pond needs attention'),
   UL('Orlando says ponds should return to their design level after normal rain through evaporation or infiltration — standing water that will not drop suggests a blocked outlet or clogged bottom.',
      'Frisco, Texas, notes sediment buildup reduces storage and the pond can eventually disappear.',
      'Greenville County lists odors, nuisance insects and algae as results of poor maintenance, which it calls the leading cause of pond failure.',
      'Erosion on banks, trash at the outlet and trees growing on the dam or berm.'),
   P('Lexington, Kentucky, does not allow fences, gazebos, pools or sheds inside a detention basin or retention pond area — check before building near one.'),
  ], faq_add=[
   Q('Who is responsible for a retention pond in my neighborhood?', 'Usually the homeowners or property owners association, which takes over the permit from the developer, according to Florida’s Southwest Florida Water Management District and Greenville County.'),
   Q('Can I build a fence or shed in a detention basin?', 'Often not. Lexington, Kentucky, for example, prohibits fences, gazebos, pools and sheds in these areas.')],
  sources_add=['Brownstown Township, Michigan — Detention basins', 'Southwest Florida Water Management District — Stormwater systems in your neighborhood',
               'Greenville County, South Carolina — Detention ponds', 'City of Orlando — Pond compliance', 'City of Frisco, Texas — HOA stormwater management',
               'Lexington-Fayette Urban County Government — Detention basins', 'Mobile Bay National Estuary Program — Maintenance requirements for detention and retention basins']),

 'brand-zerowater.dc.html': dict(blocks=[
   H('Which certifications, from whom'),
   UL('ZeroWater’s product page lists NSF/ANSI 53 for lead, chromium, mercury and PFOA/PFOS, and NSF/ANSI 42 for chlorine taste and odor.',
      'Current packaging names IAPMO as the certifier. Older packaging referred to NSF. Both are accredited certifiers — what matters is that the exact filter appears on the certifier’s own listing.',
      'Culligan publishes average reductions for its “Culligan with ZeroWater Technology” filter (model ZEROF01), including 99.7% for total PFAS and about 99% for lead.'),
   H('Filter life and cost per gallon'),
   P('Retail listings give an estimated filter life of about 15 gallons for the standard filter, and Culligan says the higher your tap water’s TDS, the sooner you will need a new one. Worked example (our arithmetic): Target listed a 4-pack of filters at $59.99 (' + C17 + '), or about $15 per filter. At an estimated 15 gallons each, that is roughly $1 per gallon — more if your water is high in dissolved solids.'),
   UL('Measure your tap water with the included meter before you buy many filters; very hard or high-TDS water uses them up fast.',
      'If your water is high in TDS, an under-sink RO or a different filter type may cost less per gallon.',
      'Change the filter at a reading of 006, as ZeroWater instructs, even if the water still tastes fine.'),
   H('Warranty'),
   P('Culligan describes a 90-day warranty against manufacturing defects in the dispenser, pitcher and TDS meter, excluding the filter. ZeroWater’s warranty states it does not guarantee filter life for any specific period or volume.'),
  ], faq_add=[
   Q('Is ZeroWater NSF certified?', 'ZeroWater lists certification to NSF/ANSI 53 and 42 standards; current packaging names IAPMO as the certifier. Check the exact filter on the certifier’s listing.'),
   Q('How much does ZeroWater cost per gallon?', 'Roughly $1 per gallon at a $59.99 four-pack and 15 gallons per filter (our arithmetic, ' + C17 + '); higher with high-TDS water.'),
   Q('Does the ZeroWater warranty cover filters?', 'No. Culligan’s 90-day defect warranty covers the dispenser, pitcher and meter, not the filter.')],
  sources_add=['ZeroWater — Product page (certifications, warranty note)', 'Culligan — Culligan with ZeroWater Technology filter (average reductions); support page (warranty)',
               'Target — ZeroWater replacement filters 4-pack, ' + C17]),
}
