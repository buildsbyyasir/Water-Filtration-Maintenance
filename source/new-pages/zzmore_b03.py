# Depth pass 3 (Dec 17, 2026). Each addition answers something searchers of the page's keyword look for
# and the page did not yet cover (checked against the top results; see docs/DEPTH-TARGETS.md).
# Facts come from the sources named; our own arithmetic is labeled.
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, OL, TB, CO, Q = Z.H, Z.P, Z.UL, Z.OL, Z.TB, Z.CO, Z.Q

C17 = 'checked Dec 17, 2026'
NOTE17 = CO('info', 'About the prices:', 'ranges are national figures published by the cost-data sites named in each row (' + C17 + '), not quotes we collected. Use them to sanity-check two or three itemized local quotes.')

MORE = {
 'cost-septic-tank-replacement.dc.html': dict(blocks=[
   H('Repair cost by the problem you are seeing'),
   P('Most people search for repair cost before they know which part failed. Fixr groups typical bills by symptom — the wide ranges show why a diagnosis comes first:'),
   TB(['Problem', 'Typical cost (Fixr)'], [
      ['Backing up into the house', '$250 – $1,000'], ['Clog', '$350 – $1,000'], ['Septic smell', '$250 – $5,000'],
      ['Water not draining', '$250 – $10,000'], ['Tank overflow', '$250 – $10,000'], ['Ground sinking around the tank', '$1,000 – $10,000'],
      ['Crack in the tank', '$2,000 – $10,000'], ['Collapsed tank', '$2,000 – $10,000'], ['Leak', '$1,500 – $20,000']]),
   H('Repair cost by tank material'),
   P('Fixr and HomeAdvisor publish the same ranges, labor included:'),
   TB(['Tank material', 'Repair range'], [['Plastic (polyethylene)', '$150 – $2,000'], ['Concrete', '$500 – $5,000'], ['Fiberglass', '$750 – $7,500']]),
   H('Labor, call-out and emergency fees'),
   TB(['Charge', 'Published figure', 'Source'], [
      ['Diagnostic or service call', '$100 – $300', 'HomeAdvisor'],
      ['Inspection call-out fee', 'About $100 flat at many companies', 'Fixr'],
      ['Hourly repair rate', '$125 – $250 per hour', 'Fixr'],
      ['Emergency or after-hours premium', '25% – 50% extra', 'Fixr'],
      ['Septic system inspection', '$250 – $400', 'HomeAdvisor'],
      ['Camera inspection', 'About $900', 'HomeAdvisor'],
      ['Old tank removal', '$3,000 – $10,000', 'HomeAdvisor'],
      ['Pump replacement when beyond repair', '$1,000 or more', 'HomeAdvisor']]),
   P('Fixr gives an example of the emergency premium: a $200 lid repair becomes $250 to $300. It also notes that many companies take 10% to 20% off the repair when you hire the same company that did the inspection.'),
   NOTE17,
   CO('warning', 'Bacteria additives are not a repair.', 'Fixr lists “add bacteria” at $50 to $500 as a solution some companies sell. New Mexico State University Extension says there is no scientific evidence that septic additives work, and some can push solids toward the drain field. Ask what part has failed instead.'),
   H('Repair or replace: how to decide'),
   UL('One failed part (lid, filter, baffle, pump, float, distribution box) is almost always a repair.',
      'A tank that is structurally sound but leaking at a joint or inlet can often be sealed — ask for photos or camera video of the leak.',
      'A cracked, collapsing or rusted-through tank, or one too small for the house, points to replacement.',
      'If the drain field has failed, a new tank alone will not fix the problem — price the field before deciding.',
      'Old systems near the end of their life may be worth replacing when the repair is a large share of a new system’s price; get both quotes in writing.'),
   H('Signs your septic tank needs repair'),
   UL('Puddles, wet areas or a sunken spot above the tank.', 'Sewage odor near the tank or from drains.', 'Grass over the tank that is greener or thicker than the rest of the yard.',
      'Drains that are slow or back up, and gurgling in other drains when one fixture runs.'),
   P('Fixr lists these as the common warning signs. Pumping is the first step either way: the company can see the baffles, filter and tank walls only when the tank is empty.'),
  ], faq_add=[
   Q('How much does it cost to fix a septic tank that is backing up?', 'Fixr’s typical range for a backup is $250 to $1,000 (' + C17 + '). It rises if the cause is a failed drain field rather than a clog or full tank.'),
   Q('Do septic companies charge more for emergency repairs?', 'Usually. Fixr reports emergency premiums of 25% to 50% — a $200 lid repair becomes $250 to $300.'),
   Q('Is it cheaper to repair a plastic or a concrete septic tank?', 'Published ranges start lower for plastic ($150 to $2,000) than concrete ($500 to $5,000) or fiberglass ($750 to $7,500), per Fixr and HomeAdvisor.'),
   Q('Should I pay for bacteria treatment to fix my septic tank?', 'No. Extension services say additives are not proven to work and do not replace pumping or repairing a failed part.')],
  sources_add=['Fixr — Septic tank repair cost (by problem, material, labor and emergency fees), ' + C17,
               'HomeAdvisor — Septic tank repair cost (service call, inspection, removal), ' + C17,
               'New Mexico State University Extension — Guide M-113, Septic Tank Maintenance (additives)']),

 'prob-water-softener-problems.dc.html': dict(blocks=[
   H('Repair or replace the softener?'),
   P('Angi says water softeners last 10 to 25 years on average and suggests weighing replacement for an older system when the repair bill is high. A practical way to decide:'),
   UL('Under about 10 years old with a single failed part (motor, injector, float, brine tank): repair.',
      'Resin worn out but the valve and tank are fine: re-bedding the resin is usually cheaper than a new unit.',
      'Older unit needing a new control valve or tank, or a model whose parts are no longer sold: get a replacement quote too.',
      'Your water changed — new well, more iron, higher hardness: the old unit may simply be the wrong size or type now.'),
   H('What a service visit costs'),
   TB(['Item', 'Published range', 'Source'], [
      ['Service call and inspection', '$40 – $100 (parts extra)', 'HomeGuide'],
      ['Annual service or maintenance plan', '$100 – $250', 'HomeGuide'],
      ['Typical repair', '$150 – $975 (average $550)', 'Angi'],
      ['High-end repairs (resin tank, motor, major parts)', '$800 – $1,000+', 'Modernize']]),
   P('Thumbtack says a professional typically takes 1 to 3 hours for normal repairs.'),
   NOTE17,
   H('Who to call'),
   UL('Water treatment dealers who sell and service your brand usually stock its parts.',
      'Plumbers can repair softeners, but HomeAdvisor notes not all of them do — confirm experience with your brand and model before booking.',
      'For a unit under warranty, call the dealer or manufacturer first; outside repairs can affect coverage.'),
   H('Have this ready before you call'),
   UL('Brand, model and serial number from the label on the control valve.',
      'A recent hardness test (and iron, if you are on a well).',
      'The salt type you use and how full the brine tank is.',
      'What you noticed and when it started, plus any error code on the display.',
      'Regeneration settings — time, hardness and capacity — or a photo of the settings screen.'),
   P('Parts are matched by model number. Appliance parts retailers such as Sears PartsDirect let you search by model to find the exact motor, injector or seal kit.'),
  ], faq_add=[
   Q('How long do water softeners last?', 'Angi puts the average at 10 to 25 years. Resin and moving parts wear sooner with chlorine, iron or very hard water.'),
   Q('How much does a water softener service call cost?', 'HomeGuide lists $40 to $100 for a service call and inspection, before parts (' + C17 + ').'),
   Q('Can any plumber fix a water softener?', 'Not always. HomeAdvisor notes that not all plumbers repair softeners; ask about experience with your brand and model.')],
  sources_add=['Angi — Who repairs water softeners (lifespan, average repair cost), ' + C17,
               'HomeGuide — Water softener repair and service cost, ' + C17,
               'Modernize — Water softener repair cost, ' + C17, 'Thumbtack — Water softener repair (typical repair time)',
               'HomeAdvisor — Who to hire for water softener repair']),

 'well-pump-repair.dc.html': dict(blocks=[
   H('What other cost surveys report'),
   TB(['Source', 'Figure', 'Note'], [
      ['Angi', '$100 – $2,900 (average $950)', 'Most well pump repairs'],
      ['HomeAdvisor', '$373 – $1,622 (average $973)', 'Depends on location, pump size and parts'],
      ['Modernize', '$200 – $500 parts', 'Shallow-well jet pump'],
      ['Modernize', '$400 – $800 parts', 'Deep-well jet pump'],
      ['Modernize', '$250 – $1,000+ parts', 'Submersible pump']]),
   P('Modernize notes that labor is often about half the bill, and that submersible pumps cost more to repair because the pump may have to be pulled out of the well.'),
   NOTE17,
   H('Jet pump or submersible? Why it matters'),
   TB(['Pump type', 'Where it sits', 'What that means for repairs'], [
      ['Shallow-well jet pump', 'Above ground, in a basement or pump house', 'Easier to reach; a foot valve sits down in the well'],
      ['Deep-well jet pump', 'Above ground, with two pipes into the well', 'Parts above ground are reachable; the jet assembly is down the well'],
      ['Submersible pump', 'Deep inside the well casing', 'Needs a pump hoist or truck to pull; most costly labor']]),
   H('Why most fixes are professional work'),
   P('Hunker notes that most problems inside the pump itself — a broken seal, a worn impeller or a stuck foot valve — are beyond a homeowner’s ability to repair. Angi adds that some states and towns allow only licensed plumbers or well technicians to repair or replace well pumps, and that mistakes can contaminate the water supply.'),
   H('After the repair: test the water'),
   P('EPA says to test a private well immediately after any part of the well system is replaced or repaired. Pulling a pump and its pipe out of the well can carry bacteria in. Ask the contractor whether they disinfect the well after the work, and send a sample to a state-certified lab for coliform bacteria once the system has been flushed.'),
  ], faq_add=[
   Q('How much does it cost to repair a well pump?', 'Angi’s average is $950 (most $100 to $2,900); HomeAdvisor’s is $973 ($373 to $1,622), ' + C17 + '.'),
   Q('Why does a submersible pump repair cost more?', 'The pump sits down in the well, so it usually has to be pulled with special equipment, which adds labor.'),
   Q('Do I need to test my water after a well pump repair?', 'Yes. EPA recommends testing immediately after any part of the well system is replaced or repaired.')],
  sources_add=['Angi — Well pump repair cost, ' + C17, 'HomeAdvisor — Well pump repair cost, ' + C17,
               'Modernize — Well pump repair cost by pump type, ' + C17, 'Hunker — DIY well pump repair',
               'US EPA — Protect your home’s water (when to test)']),

 'sep-emergency-pumping.dc.html': dict(blocks=[
   H('After a flood or heavy rain: wait to pump'),
   P('If the backup happened because the yard is flooded or waterlogged, pumping right away can make things worse. EPA advises against opening the tank for pumping while the soil is still saturated: mud and silt can get into the tank and then the drain field, and an emptied tank in soggy soil can “pop out” of the ground.'),
   UL('Use as little water as possible until the ground dries out.',
      'Do not drive or park over the tank or drain field.',
      'Tell the septic company the ground is saturated when you call — they can judge when it is safe to pump.'),
   H('What an emergency call adds to the bill'),
   P('Fixr reports that emergency service usually costs 25% to 50% more — its example is a $200 repair becoming $250 to $300. Ask for the after-hours or weekend fee before the truck is sent, and ask whether it applies to pumping only or to any repairs found during the visit.'),
   NOTE17,
  ], faq_add=[
   Q('Should I pump my septic tank after a flood?', 'Not while the soil is still saturated. EPA warns that silt can enter the tank and drain field and the tank can float out of the ground.'),
   Q('How much more does emergency septic service cost?', 'Fixr reports a premium of about 25% to 50% over the normal price (' + C17 + ').')],
  sources_add=['US EPA — Septic systems: what to do after a flood', 'Fixr — Septic tank repair cost (emergency premium), ' + C17]),

 'home-sewer-line-replacement.dc.html': dict(blocks=[
   H('Cost by length of line'),
   P('Length is the biggest driver. HomeGuide publishes $50 to $250 per linear foot and these totals:'),
   TB(['Line length', 'Replacement cost (HomeGuide)'], [['40 feet', '$2,000 – $10,000'], ['60 feet', '$3,000 – $15,000'], ['80 feet', '$4,000 – $20,000']]),
   P('HomeGuide puts the national average at $6,000, with a minimum near $500 and a maximum around $20,000.'),
   H('Cost by where the pipe runs'),
   TB(['Location', 'Published figure', 'Source'], [
      ['In a basement, no ground digging', '$60 – $250 per foot', 'Bob Vila'],
      ['Under a concrete slab', '$300 – $350 per foot', 'Bob Vila'],
      ['Section that runs into the street', '$530 – $2,270', 'Bob Vila, HomeAdvisor'],
      ['PVC pipe, material only, 48 feet', '$73 – $376', 'Bob Vila']]),
   P('Worked example (our arithmetic): 50 feet at HomeGuide’s $50 to $250 per foot is $2,500 to $12,500 before restoring a driveway, lawn or sidewalk.'),
   NOTE17,
   H('How long it takes'),
   P('This Old House says a full sewer line replacement can take 3 to 5 days because of excavation, pipe installation and backfilling. Trenchless methods usually need less digging, so restoration takes less time. Plan for no or limited water use while the line is open, and ask whether the contractor provides a temporary bypass.'),
   H('Insurance and protection plans'),
   P('Coverage for the sewer line between your house and the street varies widely between homeowners policies, and some utilities and private companies sell separate service-line plans. Read the exclusions — some plans exclude or limit tree-root damage — and call your insurer before work starts, not after.'),
  ], faq_add=[
   Q('How much does it cost to replace a 40-foot sewer line?', 'HomeGuide lists $2,000 to $10,000 for 40 linear feet (' + C17 + ').'),
   Q('How long does sewer line replacement take?', 'This Old House says a full replacement can take 3 to 5 days; trenchless jobs often go faster.'),
   Q('Why does replacing a sewer line under a slab cost more?', 'The concrete has to be broken out and replaced. Bob Vila lists $300 to $350 per foot.')],
  sources_add=['HomeGuide — Sewer line repair and replacement cost, ' + C17, 'Bob Vila — Sewer line replacement cost, ' + C17,
               'This Old House — Sewer line repair (project timeline)']),
}
