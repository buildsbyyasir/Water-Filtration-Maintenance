# Depth pass 32 (Dec 17, 2026) — 30 content pages at 730–768 words (second pass).
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, OL, TB, CO, Q = Z.H, Z.P, Z.UL, Z.OL, Z.TB, Z.CO, Z.Q

C17 = 'checked Dec 17, 2026'
SEPTIC_SAFETY = CO('warn', 'Safety:', 'never enter or lean into a septic tank. Sewer gases can kill within minutes.')
ELEC = CO('danger', 'Electrical safety:', 'turn off the breaker before opening a pressure switch or control box, or leave electrical work to a licensed pump installer.')

MORE = {
 'well-records-lookup.dc.html': dict(blocks=[
   H('Start your own file now'),
   P('NGWA and Mississippi’s environmental agency both advise keeping the construction report and later water test results somewhere safe. Minnesota requires unused wells to be sealed or kept under a yearly maintenance permit, so records also matter when you sell.'),
   UL('Construction report or well log, with depth and casing length.', 'Pump model, setting depth and installer.', 'Every water test, with lab name and date.', 'Service invoices, including pressure tank and pressure switch settings.'),
  ], faq_add=[
   Q('What well records should I keep?', 'The construction report, water tests and service records, according to NGWA and Mississippi DEQ.')],
  sources_add=['Mississippi DEQ — Homeowner’s water well checklist', 'Hennepin County — Well sealing cost-share (Minnesota rules)']),

 'well-tank-replacement.dc.html': dict(blocks=[
   H('Size the new tank, do not just copy the old one'),
   P('Pentair’s WellMate sheet sizes a tank from pump flow: pump gpm × minimum run time ÷ drawdown multiplier. Our arithmetic: a 10 gpm pump with a one-minute minimum run needs about 10 gallons of drawdown, which takes a larger tank than the drawdown number itself.'),
   UL('Check the pump’s flow on the invoice or nameplate.', 'Set precharge with the tank empty, 2 psi below cut-in (Amtrol, Pentair).', 'If the old tank was too small, the pump may have short-cycled for years — ask for an amp reading.'),
   ELEC,
  ], faq_add=[
   Q('Should I replace a pressure tank with the same size?', 'Not automatically. Size it from pump flow and run time, as Pentair’s formula does.')],
  sources_add=['Pentair WellMate — In-line pressure tank data sheet', 'Amtrol — Well tank FAQs']),

 'wq-find-lab.dc.html': dict(blocks=[
   H('Holding times labs must meet'),
   TB(['Test', 'Time from sampling to analysis'], [['Total coliform / E. coli', '30 hours'], ['Nitrate or nitrite (unpreserved)', '48 hours'], ['Radium, uranium, gross alpha', '6 months'], ['Most other chemicals', '7 to 180 days, depending on the test']]),
   P('These come from EPA Region 8 and state guidance. Louisiana’s lab, for example, rejects drinking water samples more than 30 hours old. Collect early in the week and avoid shipping on Fridays.'),
  ], faq_add=[
   Q('How fast must a bacteria sample reach the lab?', 'Analysis must start within 30 hours of collection.')],
  sources_add=['US EPA Region 8 — Sample integrity and reporting', 'Wisconsin DNR — Sample hold times', 'Louisiana Department of Health — Coliform testing client manual']),

 'wq-hardness.dc.html': dict(blocks=[
   H('Two scales you will see'),
   TB(['Label', 'USGS (mg/L)', 'Water Quality Association (gpg)'], [['Soft', '0–60', 'Under 1'], ['Slightly hard', '—', '1–3.5'], ['Moderately hard', '61–120', '3.5–7'], ['Hard', '121–180', '7–10.5'], ['Very hard', 'Over 180', 'Over 10.5']]),
   P('One grain per gallon equals about 17.1 mg/L. The scales overlap but split “soft” differently, which is why two reports can label the same water differently. Use the number, not the label, when sizing a softener.'),
  ], faq_add=[
   Q('Why does one report call my water soft and another slightly hard?', 'USGS and the Water Quality Association split the low end differently; compare the numbers.')],
  sources_add=['US Geological Survey — Hardness of water', 'University of Nebraska–Lincoln Extension — G1274', 'Culligan — How water hardness is measured']),

 'wq-arsenic.dc.html': dict(blocks=[
   H('Shock chlorination and arsenic'),
   P('University of Georgia Extension warns that chlorine is a strong oxidant that can release arsenic from sediments, and recommends testing drinking water for arsenic after shock chlorination to confirm it is below 10 ppb.'),
   UL('Test arsenic before and after any well disinfection in areas where arsenic is common.', 'Treated water should be retested on the schedule the installer or state suggests.', 'Ask for total arsenic; speciation helps choose treatment.'),
  ], faq_add=[
   Q('Can shocking a well raise arsenic?', 'It can, according to UGA Extension; retest arsenic afterward.')],
  sources_add=['University of Georgia Extension — Disinfecting your well water: shock chlorination (C 858-4)']),

 'wq-sample-collection.dc.html': dict(blocks=[
   H('Get it there in time'),
   P('Bacteria analysis must start within 30 hours of collection (Wisconsin DNR, Minnesota Department of Health). Montana State University advises confirming with the shipper that the sample will arrive in under 30 hours; Iowa’s State Hygienic Lab says to avoid Friday, weekend and holiday mailings.'),
   UL('Keep samples cool but not frozen; Louisiana rejects frozen samples.', 'Fill in the collection date and time on the label.', 'Nitrate samples generally have 48 hours.'),
  ], faq_add=[
   Q('Can I mail a bacteria sample on Friday?', 'Iowa’s State Hygienic Lab advises against it; the sample may exceed the 30-hour limit.')],
  sources_add=['Wisconsin DNR — Collecting a coliform sample', 'Minnesota Department of Health — Total coliform sampling procedure', 'Montana State University — Testing drinking water for bacteria', 'University of Iowa State Hygienic Lab — Coliform collection instructions']),

 'prob-water-heater-leaking.dc.html': dict(blocks=[
   H('A dripping relief valve is a symptom'),
   P('An A. O. Smith manual says the temperature and pressure relief valve must be operated manually at least once a year, and A. O. Smith’s training manager has said that if water does not flow freely when tested, the valve should be replaced. A valve that drips on its own can mean high pressure or overheating — not just a bad valve.'),
   UL('Check house pressure; above 80 psi, code calls for a pressure-reducing valve (IPC 604.8).', 'A closed system may need an expansion tank.', 'Never cap or plug the relief valve outlet.'),
   CO('danger', 'Safety:', 'water from a relief valve can scald. Turn off gas or power and let the heater cool before any work.'),
  ], faq_add=[
   Q('Why is my water heater relief valve dripping?', 'Possible causes include high pressure, overheating or a worn valve; have pressure checked before replacing it.')],
  sources_add=['A. O. Smith 185762-000 user manual — Periodic maintenance', 'ACHR News — A. O. Smith water heater maintenance', 'International Plumbing Code 604.8 (ICC)']),

 'filt-pitcher-filters.dc.html': dict(blocks=[
   H('Capacity is the real replacement trigger'),
   P('NSF/ANSI 53 requires makers to state filter capacity, and NSF says to replace the filter at that point. EPA’s filter guide adds that without an indicator light, you need to track days or gallons yourself.'),
   UL('Mark the start date on the pitcher.', 'For lead, NSF says lead must be listed on the package as a reduced contaminant.', 'Wash the reservoir when you change the cartridge.'),
  ], faq_add=[
   Q('How do I know when a pitcher filter is used up?', 'Track gallons against the stated capacity, or use the indicator; EPA says to track days or gallons if there is none.')],
  sources_add=['NSF — Certified product listings for lead reduction', 'US EPA — Learn how to maintain your water filter']),

 'prob-brown-water.dc.html': dict(blocks=[
   H('Iron, manganese and what a softener can handle'),
   P('Illinois’s health department notes as little as 0.3 mg/L of iron can turn water reddish brown, and EPA lists manganese above 0.05 mg/L as causing black to brown color and staining. Minnesota’s health department says some softeners are claimed to remove up to 10 mg/L of clear-water iron, but 2–5 mg/L is a more common limit.'),
   UL('Ask the lab for iron, manganese, pH and hardness together.', 'Note whether water is brown at the tap or turns brown after standing.', 'On city water, ask the utility about main flushing or work nearby.'),
  ], faq_add=[
   Q('How much iron makes water brown?', 'As little as 0.3 mg/L, according to Illinois DPH.')],
  sources_add=['Illinois DPH — Iron in drinking water', 'Minnesota Department of Health — Iron in well water', 'US EPA — Secondary drinking water standards']),

 'wq-nitrate.dc.html': dict(blocks=[
   H('What health departments advise'),
   UL('EPA’s standard is 10 mg/L as nitrogen, equal to 45 mg/L as nitrate (Illinois DPH, California).', 'Minnesota says levels above 3 mg/L suggest more testing, since other contaminants such as pesticides may also be present.', 'Minnesota advises testing your well before bringing a new baby home.', 'California says bathing in water above the limit is fine; it does not recommend using it for cooking.'),
   P('Boiling does not remove nitrate; it concentrates it as water evaporates. Use another source for infant formula when levels are high.'),
  ], faq_add=[
   Q('Can I boil water to remove nitrate?', 'No. Boiling concentrates nitrate.')],
  sources_add=['Minnesota Department of Health — Nitrate in well water', 'Illinois DPH — Nitrates in drinking water', 'California Department of Public Health — Nitrate fact sheet']),

 'home-outdoor-faucets.dc.html': dict(blocks=[
   H('Backflow and frost-free rules'),
   P('The International Plumbing Code (608.15.4.2) and the IRC require hose connections to be protected by an atmospheric or pressure vacuum breaker, or a permanently attached hose connection vacuum breaker. The ICC notes hose bibs are among the most common places for cross-connections.'),
   UL('Hose connection vacuum breakers are made to ASSE 1011.', 'Minnesota’s plumbing code requires a listed self-draining frost-proof hose bibb.', 'Remove the hose before freezing weather so a frost-free valve can drain.'),
  ], faq_add=[
   Q('Do outdoor faucets need a vacuum breaker?', 'Yes, under IPC 608.15.4.2 and the IRC, hose connections need backflow protection.')],
  sources_add=['ICC — CodeNotes: Backflow preventers', 'ASSE Standard 1011 — Hose connection vacuum breakers', 'Star Tribune — Frost-free faucets required in Minnesota']),

 'sep-drain-field-anatomy.dc.html': dict(blocks=[
   H('How resting and alternating help'),
   P('An EPA technical fact sheet reports several studies showing that resting a field restores some of its ability to accept water. The National Small Flows Clearinghouse explains the idea behind alternating fields: while one is in use, the biomat on the other is deprived of food and breaks down.'),
   UL('A diverter valve switches between fields.', 'Some designers recommend two full-sized fields.', 'Missouri lists resting, aeration and soil amendment as remedies for long-term biomat buildup.'),
   SEPTIC_SAFETY,
  ], faq_add=[
   Q('What is an alternating drain field?', 'Two fields used in turn, so one can rest while the other works.')],
  sources_add=['National Small Flows Clearinghouse — Alternating drainfields', 'US EPA — SWIS technology fact sheet', 'Missouri DHSS — Malfunction corrective options']),

 'well-anatomy.dc.html': dict(blocks=[
   H('Parts inside the casing'),
   UL('Drop pipe carries water up from the pump; cable is taped or clamped to it every 10 feet (Franklin).', 'A torque arrestor just above the pump keeps the cable from chafing at startup (Franklin).', 'A check valve within about 20–25 feet of the pump holds water in the pipe (Iowa rule, Franklin).', 'A safety rope or cable helps prevent losing the pump down the well.'),
   P('Ask the installer for a sketch with pump depth and check valve locations; it saves time on the next service call.'),
  ], faq_add=[
   Q('What is a torque arrestor?', 'A device just above a submersible pump that limits twisting at startup so the cable does not chafe.')],
  sources_add=['Franklin Electric — Submersible pumps owner’s manual', 'Iowa Administrative Code 567-49.15']),

 'sep-aerators.dc.html': dict(blocks=[
   H('Common faults owners can watch for'),
   P('NC State Extension lists a clogged air intake hose or a malfunctioning air pump among the most common aerobic-unit problems. EPA says systems with pumps, floats or mechanical parts should generally be inspected once a year and covered by a service contract.'),
   UL('Keep the air intake clear of grass, leaves and snow.', 'Listen for the blower; silence or a change in sound is a reason to call.', 'Never turn off the alarm without finding the cause.'),
   SEPTIC_SAFETY,
  ], faq_add=[
   Q('What usually goes wrong with an aerobic septic unit?', 'NC State lists a clogged air intake hose or a malfunctioning air pump among common problems.')],
  sources_add=['NC State Extension — Operation and maintenance of alternative systems', 'US EPA — How to care for your septic system']),

 'soft-shower.dc.html': dict(blocks=[
   H('What a shower filter can and cannot change'),
   P('NSF/ANSI 177 tests shower filters for free available chlorine reduction, plus material safety and flow. It does not test hardness removal. Removing calcium and magnesium takes ion exchange — a whole-house softener — not a shower cartridge.'),
   UL('Check the claim: “reduces chlorine” is testable under 177; “softens water” is not.', 'Pentair lists its 177-tested filter life as about 6 months, or 750 ten-minute showers (maker data).', 'If your utility uses chloramine, ask the maker for test data on chloramine.'),
  ], faq_add=[
   Q('Does a shower filter soften water?', 'No. NSF/ANSI 177 covers chlorine reduction, not hardness.')],
  sources_add=['NSF — NSF/ANSI 177 shower filter certification', 'Pentair — Shower filters (maker data)']),

 'filt-emergency-storage.dc.html': dict(blocks=[
   H('CDC’s numbers'),
   TB(['Guideline', 'CDC / Ready.gov'], [['Amount', 'At least 1 gallon per person per day'], ['Duration', 'At least 3 days; 2 weeks if possible'], ['Replace home-filled water', 'Every 6 months'], ['Storage temperature', '50–70°F, out of sunlight'], ['Disinfecting clear water', '8 drops (about 1/8 tsp) unscented 5–9% bleach per gallon; 16 drops if cloudy (Utah DHHS)']]),
   P('CDC suggests storing more for hot climates, pregnant women and people who are sick. Alaska’s environmental agency notes dogs and cats typically need about 1 gallon each per day.'),
  ], faq_add=[
   Q('How much emergency water should I store?', 'CDC says at least 1 gallon per person per day for 3 days, and 2 weeks if possible.')],
  sources_add=['CDC — How to create an emergency water supply', 'Ready.gov — Water', 'Utah DHHS — Emergency water safety', 'Alaska DEC — Emergency water supply']),

 'prob-pressure-tank-problems.dc.html': dict(blocks=[
   H('Quick math to confirm the tank'),
   P('Our arithmetic: time how long a faucet runs before the pump starts, and how fast the faucet flows. At 5 gpm, 12 seconds of run time means only about 1 gallon of drawdown — a sign the tank has lost its air or is too small.'),
   UL('InspectAPedia lists loss of air in the tank as the most common cause of short cycling.', 'Pentair sizes tanks for at least one minute of pump run time.', 'A tank that feels full and heavy near the top is usually waterlogged.'),
   ELEC,
  ], faq_add=[
   Q('How can I tell if my pressure tank is too small?', 'If drawdown is far less than your pump’s gpm, the pump runs under a minute per cycle; Pentair sizes for at least one minute.')],
  sources_add=['InspectAPedia — Water pump short cycling causes', 'Pentair WellMate — In-line pressure tank data sheet']),

 'sep-is-tank-full.dc.html': dict(blocks=[
   H('The three triggers EPA uses'),
   UL('The bottom of the scum layer is within 6 inches of the bottom of the outlet.', 'The top of the sludge layer is within 12 inches of the outlet.', 'Sludge and scum together take up more than 25% of the liquid depth.'),
   P('Minnesota’s pollution agency uses the same 12-inch and 25% markers. A pumper or inspector measures these; homeowners should not open or probe the tank themselves.'),
   SEPTIC_SAFETY,
  ], faq_add=[
   Q('How do I know when my septic tank needs pumping?', 'EPA uses three markers: scum within 6 inches of the outlet bottom, sludge within 12 inches, or more than 25% of the depth.')],
  sources_add=['US EPA — How to care for your septic system', 'MPCA — Don’t let your septic system freeze']),

 'home-tankless-repair.dc.html': dict(blocks=[
   H('Before you call: what the makers check first'),
   UL('Descaling history — Rheem suggests about every six months in hard water.', 'The inlet water screen, which can clog with sediment.', 'Gas supply and venting on gas models.', 'Error code on the display, which the service manual decodes.'),
   CO('danger', 'Safety:', 'turn off gas and power before opening the unit. If you smell gas, leave the house and call the gas utility.'),
  ], faq_add=[
   Q('Why does my tankless heater lose hot water in hard-water areas?', 'Scale in the heat exchanger is a common cause; makers recommend regular descaling.')],
  sources_add=['Rheem — How often to flush your water heater']),

 'home-plumbing-diagrams.dc.html': dict(blocks=[
   H('Numbers worth adding to your own diagram'),
   UL('Static water pressure; above 80 psi, IPC 604.8 requires a pressure-reducing valve.', 'Where the main shutoff and water heater shutoff are.', 'Location of any sewage ejector or macerating unit; Minnesota allows a macerator only where gravity drainage is not possible.', 'Where hose bibs are and whether they have vacuum breakers (IPC 608.15.4.2).'),
  ], faq_add=[], sources_add=['International Plumbing Code 604.8 (ICC)', 'Minnesota Rules 4715.2450', 'ICC — CodeNotes: Backflow preventers']),

 'filt-countertop.dc.html': dict(blocks=[
   H('Read the data sheet before buying'),
   P('A performance data sheet lists the standards, the reduced contaminants, the rated capacity and the rated service flow. NSF/ANSI 53 requires the capacity to be stated, and NSF says to replace the cartridge when it is reached.'),
   UL('Check that each contaminant you care about is listed, not just the standard number.', 'Compare cost per gallon, not just the unit price.', 'Confirm the faucet adapter fits before ordering.'),
  ], faq_add=[
   Q('What should I look for on a countertop filter box?', 'The exact contaminants it is certified to reduce and its rated capacity in gallons.')],
  sources_add=['NSF — Certified product listings for lead reduction']),

 'wq-signs-hard-water.dc.html': dict(blocks=[
   H('Hard water and health'),
   P('A St. Lawrence County public health sheet notes hard water has no known adverse health effects and can contribute a little calcium and magnesium to the diet. The concerns are practical: scale, soap use and appliance wear.'),
   UL('USGS calls 121–180 mg/L hard and above 180 mg/L very hard.', 'One grain per gallon is about 17.1 mg/L.', 'Test kit strips give a range; a lab gives a number.'),
  ], faq_add=[
   Q('Is hard water bad for you?', 'Public health sources describe it as a nuisance with no known adverse health effects.')],
  sources_add=['St. Lawrence County Public Health — Hard water and iron', 'US Geological Survey — Hardness of water']),

 'well-sand-point-shallow.dc.html': dict(blocks=[
   H('Shallow wells near surface water'),
   P('Washington’s health department flags wells less than 50 feet deep and within 200 feet of surface water as potentially under the influence of surface water, which puts them at higher risk of microbial contamination. InspectAPedia notes a single-line jet pump usually signals a shallow well, probably under about 27 feet.'),
   UL('Test for bacteria after heavy rain or flooding.', 'Watch for cloudiness or temperature swings after storms.', 'Keep the wellhead above grade and away from runoff.'),
  ], faq_add=[
   Q('Are shallow wells near a lake riskier?', 'Yes. Washington flags wells under 50 feet within 200 feet of surface water for closer review.')],
  sources_add=['Washington DOH — Groundwater under the direct influence of surface water', 'InspectAPedia — Pump runs on']),

 'filt-commercial.dc.html': dict(blocks=[
   H('Legionella water management programs'),
   P('CDC says many buildings need a Legionella water management program, and that hospitals and long-term care facilities need one for the whole building. CDC’s toolkit includes a yes/no worksheet to decide whether a building or specific devices need one; ASHRAE Standard 188 is the industry standard behind it.'),
   UL('Include treatment equipment — softeners, filters, storage tanks — in the program.', 'Log maintenance and water tests so changes are visible.', 'Vermont’s health department notes Legionella can grow during low-use periods in seasonal buildings.'),
  ], faq_add=[
   Q('Does my building need a Legionella plan?', 'Use CDC’s yes/no worksheet; healthcare facilities need one for the whole building.')],
  sources_add=['CDC — Toolkit: Developing a Legionella water management program', 'CDC — Overview of water management programs', 'Vermont Department of Health — Legionella in building water systems']),

 'prob-cloudy-water.dc.html': dict(blocks=[
   H('Particles: the glass test again'),
   P('If cloudiness settles to the bottom of a glass within a few minutes, it is likely sand or grit. LAKOS, a separator maker, notes particles that settle in under about 3 minutes can usually be removed by a centrifugal separator. Fine cloudiness that does not settle needs a cartridge filter and a turbidity test.'),
   UL('Cloudiness that clears from the bottom up is usually air.', 'Cloudiness that settles is sediment.', 'Cloudiness that persists after settling needs a lab test.'),
  ], faq_add=[
   Q('How do I tell air from sediment in cloudy water?', 'Air clears from the bottom up within minutes; sediment settles to the bottom.')],
  sources_add=['LAKOS — Residential filtration (maker data)']),

 'wq-cryptosporidium.dc.html': dict(blocks=[
   H('Certifications that cover cysts'),
   UL('NSF/ANSI 53 includes cyst reduction; Pentair’s Everpure H-54 sheet, for example, lists reduction of cysts such as Cryptosporidium and Giardia by mechanical means.', 'NSF/ANSI 55 Class A UV systems (40 mJ/cm²) may claim to disinfect water that could contain Cryptosporidium or Giardia.', 'Class B UV systems may not make cyst claims.'),
   P('ANSI notes Cryptosporidium oocysts are highly tolerant of chlorine, which is why filtration or UV matters for this parasite.'),
  ], faq_add=[
   Q('Does chlorine kill Cryptosporidium?', 'It is highly chlorine-tolerant; certified cyst filters or Class A UV are the usual home barriers.')],
  sources_add=['Pentair Everpure H-54 specification sheet', 'ANSI Blog — NSF/ANSI 55 UV water treatment']),

 'wq-distilled-di-ro.dc.html': dict(blocks=[
   H('How to check what you made'),
   UL('RO: compare tap and RO readings on a TDS meter; many makers replace the membrane when rejection drops below about 80%.', 'DI: water leaving fresh resin should read 0 TDS; any rise means the resin is exhausted (Bulk Reef Supply).', 'Purified bottled water must meet the USP definition under 21 CFR 165.110.'),
  ], faq_add=[
   Q('How do I know my DI resin is used up?', 'Output TDS rises above 0.')],
  sources_add=['Bulk Reef Supply — RO/DI FAQs', '21 CFR 165.110 — Bottled water']),

 'wq-ph.dc.html': dict(blocks=[
   H('Reading pH with the saturation index'),
   P('pH alone does not tell you whether water will corrode or scale. University of Georgia Extension uses a saturation index built from pH, hardness, alkalinity, dissolved solids and temperature: negative values lean corrosive, positive values lean toward scale.'),
   UL('EPA’s secondary range for pH is 6.5–8.5.', 'Soda ash feed can raise pH to 8 or higher (UMass Extension), so dosing needs checking.', 'Test copper if pH is low and plumbing is copper.'),
  ], faq_add=[
   Q('Is pH enough to know if water is corrosive?', 'Not alone; UGA uses a saturation index that also includes hardness and alkalinity.')],
  sources_add=['University of Georgia Extension — Corrosive or scaling water (C 858-9)', 'UMass Extension — pH/acidity of private wells']),

 'filt-choose-company.dc.html': dict(blocks=[
   H('Verify the claims yourself'),
   UL('Look up the exact model on NSF’s, WQA’s or IAPMO’s certification listing.', 'Ask for a certified lab test, not only an in-home dip test, before buying expensive equipment.', 'Get the rated capacity, service flow and replacement part prices in writing.', 'Ask which licensed trades will do any plumbing or electrical work.'),
  ], faq_add=[], sources_add=['NSF — Certified product listings']),

 'home-main-sewer-clog.dc.html': dict(blocks=[
   H('If there is no cleanout'),
   P('HomeAdvisor and HomeGuide list camera inspections at $125–$500 with a cleanout and $175–$750 without one, because a toilet must be pulled for access (' + C17 + '). An iBuyer.com 2026 breakdown, citing Angi data, puts a new cleanout plus a scope at about $700–$2,000 or more.'),
   UL('Ask whether the quote includes pulling and resetting a toilet.', 'Ask for the camera video after clearing.', 'Ask for a written price before any digging.'),
  ], faq_add=[
   Q('Why does sewer work cost more without a cleanout?', 'The plumber has to pull a toilet for access; published camera prices are higher without a cleanout.')],
  sources_add=['HomeAdvisor — Sewer line camera inspection cost', 'HomeGuide — Sewer camera inspection cost', 'iBuyer.com — Sewer line inspection cost (2026)']),
}
