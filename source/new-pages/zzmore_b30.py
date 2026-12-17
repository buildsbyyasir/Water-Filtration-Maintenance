# Depth pass 30 (Dec 17, 2026) — next 30 content pages (644–719 words).
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, OL, TB, CO, Q = Z.H, Z.P, Z.UL, Z.OL, Z.TB, Z.CO, Z.Q

C17 = 'checked Dec 17, 2026'
SEPTIC_SAFETY = CO('warn', 'Safety:', 'never enter or lean into a septic tank. Sewer gases can kill within minutes.')

MORE = {
 'filt-apartment.dc.html': dict(blocks=[
   H('Keeping a renter’s filter working'),
   P('EPA’s filter guide says lead-certified filters (NSF/ANSI 53) only protect you if they are installed, maintained and used properly. Where a filter has no indicator light, EPA says to track days or gallons yourself.'),
   UL('Check that lead is listed on the package as a reduced contaminant — NSF says that is what to look for.', 'Write the install date on the filter or housing.', 'Replace at the stated capacity; NSF/ANSI 53 requires makers to state it.', 'Keep the original faucet aerator so you can restore it when you move.'),
  ], faq_add=[
   Q('How do I know when to change a faucet or pitcher filter?', 'Use the indicator if it has one; otherwise track days or gallons against the stated capacity, as EPA advises.')],
  sources_add=['US EPA — Learn how to maintain your water filter', 'NSF — Certified product listings for lead reduction']),

 'sep-rv-septic.dc.html': dict(blocks=[
   H('Tank chemicals and a home septic system'),
   P('EPA’s 2024 septic additives fact sheet notes that products sold as septic cleaners, deodorizers, digesters or enhancers may have only limited third-party research behind their claims, and that some states keep lists of approved additives.'),
   UL('Check your state health or environmental department before dumping treated RV waste into a home septic tank.', 'Avoid formaldehyde-based or strong chemical holding-tank products if the waste will reach a septic tank.', 'Never dump into a storm drain or onto the ground.'),
   SEPTIC_SAFETY,
  ], faq_add=[
   Q('Are RV tank chemicals safe for my septic system?', 'Many are not tested for septic use; EPA notes limited third-party research. Check your state’s guidance.')],
  sources_add=['US EPA — Septic tank additives fact sheet (830-F-24-003)']),

 'tr-uv-disinfection.dc.html': dict(blocks=[
   H('What the standard assumes about your water'),
   P('NSF/ANSI 55 Class A systems deliver 40 mJ/cm² and may claim to disinfect water that could contain bacteria, viruses, Cryptosporidium or Giardia. Class B systems deliver 16 mJ/cm² and are for supplemental treatment of water already judged acceptable; they may not make cyst claims.'),
   P('The standard also says these units are meant for visually clear water — not colored, cloudy or turbid — and not for water with obvious contamination such as raw sewage. That is why pretreatment comes first.'),
   UL('Check the dose class on the certification, not the box.', 'Keep a sediment filter ahead of the lamp.', 'Fix the source of contamination as well as treating it.'),
  ], faq_add=[
   Q('What is the difference between Class A and Class B UV?', 'Class A delivers 40 mJ/cm² for potentially contaminated water; Class B delivers 16 mJ/cm² for water already deemed acceptable.')],
  sources_add=['ANSI Blog — NSF/ANSI 55-2024 UV water treatment', 'NSF/ANSI 55-2004 scope (ANSI Webstore)', 'Fresh Water Systems — NSF Class A and Class B (seller guide)']),

 'sep-effluent-filter.dc.html': dict(blocks=[
   H('What extension services say'),
   TB(['Source', 'Guidance'], [
      ['Ohio State Extension (AEX-740)', 'Remove and clean every 6–12 months depending on use; hose solids back into the tank'],
      ['Branchburg Township, NJ health department', 'Inspect every year; clean at least whenever the tank is pumped'],
      ['Missouri DHSS', 'If the liquid level is high, it must be lowered before the filter is pulled'],
      ['Penn State Extension', 'A filter is not a substitute for routine inspections and pumping']]),
   P('NC State Extension notes effluent filters have been required on North Carolina systems installed since 1999, and recommends risers where the tank is buried 6 inches or deeper so the filter is easy to reach.'),
   SEPTIC_SAFETY,
  ], faq_add=[
   Q('How often should a septic effluent filter be cleaned?', 'Ohio State suggests every 6–12 months depending on use; at minimum clean it at each pumping.')],
  sources_add=['Ohio State University Extension — AEX-740', 'Branchburg Township — How to clean a septic effluent filter', 'Missouri DHSS — Effluent screens', 'Penn State Extension — Septic tank effluent filters', 'NC State Extension — Septic system owner’s guide']),

 'well-annual-inspection.dc.html': dict(blocks=[
   H('Timing and cost examples'),
   UL('Indiana DNR, citing NGWA, suggests spring — before peak water use — for the yearly checkup.', 'Vermont’s health department sells a total coliform and E. coli test kit for $14 (' + C17 + ').', 'Maine CDC recommends a standard water test every 3 to 5 years, plus testing when water changes.', 'Minnesota recommends a coliform test every year even if nothing seems different.'),
   P('Put the checkup and the test on the same calendar month each year so results are easy to compare.'),
  ], faq_add=[
   Q('When is the best time for a well checkup?', 'Spring, before peak water use, according to Indiana DNR citing NGWA.')],
  sources_add=['Indiana DNR — Schedule your annual water well checkup', 'Vermont Department of Health — Coliform bacteria', 'Maine CDC — Manganese and well testing', 'Minnesota Department of Health — Bacterial safety of well water']),

 'wq-surface-water.dc.html': dict(blocks=[
   H('How regulators decide a well is “under the influence”'),
   P('Washington’s health department explains that groundwater close enough to a river or lake to get direct surface recharge is treated like surface water. Sources most likely to qualify are infiltration galleries near surface water, poorly built springs and shallow wells near surface water.'),
   UL('Washington flags as “potential” sources wells under 50 feet deep within 200 feet of surface water.', 'One test method uses a year of weekly readings such as temperature to look for links to surface conditions.', 'Microscopic particulate analysis looks for algae, insects or Giardia; Washington lists about $250–$950 per sample event (' + C17 + ').'),
   P('These rules apply to public systems, but the same warning signs — cloudiness or temperature swings after rain — matter for a private well.'),
  ], faq_add=[
   Q('What is groundwater under the influence of surface water?', 'Groundwater close enough to surface water to receive direct recharge from it; regulators then require surface-water-style treatment.')],
  sources_add=['Washington DOH — Groundwater sources under the direct influence of surface water']),

 'home-basement-toilet-pumps.dc.html': dict(blocks=[
   H('What codes say about macerating toilets'),
   UL('Minnesota allows a macerating toilet system only in one- or two-family dwellings when gravity flow is not possible.', 'Minnesota limits it to one bathroom group: a toilet, a lavatory and a shower or bathtub.', 'The discharge line may not be smaller than 3/4 inch, and the unit must meet ASME A112.3.4 (Minnesota rule 4715.2450).', 'New York City lets listed macerating systems discharge to a horizontal drain or stack when installed to the maker’s instructions.'),
   P('Sewage ejector sumps must be watertight, gastight and vented. Ask your plumber which code edition your town uses before buying.'),
  ], faq_add=[
   Q('Can a macerating toilet serve a whole basement bathroom?', 'Minnesota allows one bathroom group — toilet, sink and shower or tub — on one macerating system.')],
  sources_add=['Minnesota Rules 4715.2450 — Macerating toilet systems', 'Minnesota Rules 4714.0710', 'New York City Plumbing Code 712.4']),

 'home-sewer-bills.dc.html': dict(blocks=[
   H('How a winter average works'),
   P('Many cities bill sewer from winter water use, when little water goes to lawns. Portland charges the lower of your winter average or actual use; Seattle bases summer sewer on your winter average if summer use is higher.'),
   TB(['City', 'Winter period used (as published)'], [['Richmond, TX', 'January–March; takes effect on April bills'], ['Leon Valley, TX', 'November 15 – February 15'], ['Boise, ID', 'October–April']]),
   P('Arlington, Texas gives the math: with a 6,000-gallon winter average and 15,000 gallons used in a month, you are billed for 6,000 gallons of sewer. Not every city does this — Toledo switched to actual use. Fix leaks before your winter period starts.'),
  ], faq_add=[
   Q('Why is my sewer bill based on winter?', 'Winter use approximates water that actually reaches the sewer, since little goes to irrigation.')],
  sources_add=['Portland Water Bureau — Winter average', 'Seattle Public Utilities — Understanding your sewer bill', 'City of Arlington, TX — Winter water consumption', 'City of Richmond, TX — Winter sewer average', 'City of Boise — Water renewal rates', 'City of Toledo — Winter sewer average']),

 'sep-additives.dc.html': dict(blocks=[
   H('What the research reviews say'),
   UL('Purdue Extension: biological additives do not significantly enhance normal decomposition, though some break down scum and sludge.', 'Kansas State: most research indicates additives have no effect, and some could harm the system.', 'Georgia DPH: asked whether additives can reduce or eliminate pumping, its answer is “Positively not!”', 'EPA (2024): many products have only limited third-party research behind their claims.'),
   P('The money is better spent on measured pumping and fixing leaks.'),
  ], faq_add=[
   Q('Can additives replace septic pumping?', 'No. Georgia DPH and EPA both say pumping is still needed.')],
  sources_add=['Purdue Extension — Septic system additives', 'Kansas State Research and Extension — Onsite wastewater treatment system additives (MF2877)', 'Georgia DPH — Septic additives advisory', 'US EPA — Septic tank additives fact sheet (2024)']),

 'soft-iron-manganese.dc.html': dict(blocks=[
   H('How much iron a softener can handle'),
   P('Minnesota’s health department notes manufacturers report some softeners can remove up to 10 mg/L of clear-water iron, but 2–5 mg/L is a more common limit. Above that, an iron filter such as manganese greensand is usually needed.'),
   UL('Softeners only handle dissolved (ferrous) iron; red-water iron plugs the resin.', 'Alberta Agriculture says sensor-based demand models are not recommended where water has iron or iron bacteria, because iron fouls the sensors.', 'Iron bacteria call for well treatment, not just softening.'),
  ], faq_add=[
   Q('How much iron can a water softener remove?', 'Makers claim up to 10 mg/L for some models; Minnesota says 2–5 mg/L is more typical.')],
  sources_add=['Minnesota Department of Health — Iron in well water', 'Alberta Agriculture — Water softening (Agdex 9354)']),

 'sep-drain-field-failure.dc.html': dict(blocks=[
   H('The biomat: why most fields slow down'),
   P('Minnesota’s pollution agency describes the biomat — a biological layer that forms where effluent meets soil — as a major cause of malfunction. Some clogging is normal, but severe clogging cuts infiltration until effluent ponds or backs up.'),
   UL('EPA’s technical fact sheet reports several studies showing resting restores infiltration capacity.', 'Missouri DHSS lists resting, aeration and soil amendment as common remedies for long-term biomat buildup.', 'Alternating fields let one rest while the other works; some designers recommend two full-sized fields.'),
   P('A licensed professional should confirm the cause first — overloading, roots or a broken pipe need different fixes.'),
  ], faq_add=[
   Q('Can a clogged drain field recover?', 'Sometimes. Resting has been shown to restore some capacity, but the cause must be fixed.')],
  sources_add=['Minnesota PCA — Soil treatment system remediation (wq-wwists4-46)', 'US EPA — SWIS technology fact sheet (via Miami County, IN)', 'Missouri DHSS — Malfunction corrective options', 'National Small Flows Clearinghouse — Alternating drainfields']),

 'soft-lifespan.dc.html': dict(blocks=[
   H('Resin is often the first thing to wear'),
   P('WaterWorld reports that some resin makers expect standard 8% gel softening resin to last 10–15 years, and that about 2 ppm residual chlorine can halve that. Iron fouling shortens it too.'),
   UL('On chlorinated water, a carbon filter ahead of the softener protects resin.', 'Replacing resin alone can cost far less than a new softener if the valve is sound.', 'Ask whether parts for your control valve are still sold before deciding.'),
  ], faq_add=[
   Q('What usually wears out first on a softener?', 'Often the resin, especially on chlorinated or iron-bearing water; seals and the injector also wear.')],
  sources_add=['WaterWorld — Extending the life of resin for water softeners']),

 'home-tub-bathroom-drains.dc.html': dict(blocks=[
   H('Pick the tool for the clog'),
   TB(['Tool', 'Best for', 'Watch out for'], [
      ['Plastic barbed strip', 'Hair just below the stopper', 'Pull slowly so it does not snap'],
      ['Cup plunger', 'Soft clogs; seal the overflow first', 'Do not plunge after using chemicals'],
      ['Small hand auger', 'Clogs past the trap', 'Feed gently to avoid scratching finishes'],
      ['Hair catcher', 'Prevention', 'Clean it weekly']]),
   P('If several fixtures drain slowly at once, the problem is farther down the line and needs a plumber.'),
  ], faq_add=[], sources_add=[]),

 'filt-inline.dc.html': dict(blocks=[
   H('Read the data sheet numbers'),
   P('A real performance data sheet lists the rated service flow and connection size. EcoWater’s under-sink sheet, for example, lists a rated service flow of 2.2 gpm with 3/8-inch quick-connect fittings and certification to NSF/ANSI 42, 53 and 401.'),
   UL('Match the fitting size to your supply line.', 'Check the rated service flow against the fixture you are feeding.', 'Note the capacity and replace at that point; NSF/ANSI 53 requires makers to state it.'),
  ], faq_add=[
   Q('Will an inline filter reduce my flow?', 'It can if the fixture needs more than the filter’s rated service flow; check the data sheet.')],
  sources_add=['EcoWater — Under-sink filter performance data sheet', 'NSF — Certified product listings for lead reduction']),

 'wq-alkaline.dc.html': dict(blocks=[
   H('pH numbers worth knowing'),
   TB(['Number', 'What it means'], [['6.5–8.5', 'EPA’s secondary (non-enforceable) range for drinking water pH'], ['Below about 6.5', 'Water is more likely to corrode copper and lead plumbing'], ['8 or higher', 'UMass Extension notes soda ash feed can raise pH this high']]),
   P('For most homes the useful question is whether pH is low enough to corrode pipes, not whether it is “alkaline enough”. A lab test of pH, alkalinity and copper answers that.'),
  ], faq_add=[
   Q('What pH should tap water have?', 'EPA’s secondary guideline range is 6.5–8.5.')],
  sources_add=['US EPA — Secondary drinking water standards', 'UMass Extension — pH/acidity of private drinking water wells']),

 'home-wh-maintenance.dc.html': dict(blocks=[
   H('What the makers actually say about the anode'),
   UL('An A. O. Smith manual: inspect the anode after a maximum of three years, then yearly until it needs replacing.', 'The same manual: softened water requires yearly anode inspection.', 'Signs of a depleted rod: most of its diameter under 3/8 inch, or about a third or more of the core wire showing.', 'Rheem: in hard-water areas, flush or descale about every six months.'),
   CO('warn', 'Safety:', 'turn off gas or power and let water cool before draining or pulling an anode; follow the maker’s manual.'),
  ], faq_add=[
   Q('How often should I check a water heater anode?', 'One A. O. Smith manual says within three years, then yearly; yearly from the start with softened water.')],
  sources_add=['A. O. Smith 185762-000 user manual — Periodic maintenance', 'Rheem — How to keep water heaters running at peak performance']),

 'filt-housing-sizes.dc.html': dict(blocks=[
   H('Two numbers on every housing'),
   P('A Boshart housing guide lists a maximum pressure of 100 psi for blue housings and 60 psi for clear ones, and a temperature range of 39–125°F. Clear housings show dirt but take less pressure, so check your house pressure first.'),
   P('Bigger cartridges also mean lower pressure loss. A Pentek data sheet lists a 20-inch big blue carbon cartridge at 4.0 psi initial drop at 4 gpm, with chlorine capacity above 30,000 gallons at that flow.'),
  ], faq_add=[
   Q('Can I use a clear filter housing on city water?', 'Only if your pressure stays under its rating; one guide lists 60 psi for clear versus 100 psi for blue.')],
  sources_add=['Boshart — Filter housing selection guide', 'Pentek — Filter cartridge catalog']),

 'wq-purified-vs-tap.dc.html': dict(blocks=[
   H('What the federal rule says'),
   P('Under 21 CFR 165.110, “purified water” is water produced by distillation, deionization, reverse osmosis or another suitable process that meets the U.S. Pharmacopeia definition. Bottled water may contain no added ingredients except safe antimicrobial agents and, within limits, fluoride.'),
   UL('“Ground water” on a label must not be under the direct influence of surface water.', 'Bottled water plants follow FDA processing rules in 21 CFR part 129.', 'Tap water follows EPA rules instead; your utility’s Consumer Confidence Report lists results.'),
  ], faq_add=[
   Q('What makes bottled water “purified”?', 'It must be made by distillation, deionization, reverse osmosis or a similar process and meet the USP definition (21 CFR 165.110).')],
  sources_add=['21 CFR 165.110 — Bottled water (eCFR)']),

 'filt-faucet-mount.dc.html': dict(blocks=[
   H('Capacity, not months, is the real limit'),
   P('NSF/ANSI 53 certification requires the maker to state filter capacity — how much water can pass before the cartridge must be changed — and NSF says to replace it at that point. Months on the box assume average use.'),
   UL('A busy kitchen can reach capacity well before the month count.', 'Run only cold water through the filter.', 'For lead, NSF says lead must be listed on the packaging as a reduced contaminant.'),
  ], faq_add=[
   Q('Why does my faucet filter need changing sooner than the box says?', 'The real limit is gallons; heavy use reaches capacity sooner than the month estimate.')],
  sources_add=['NSF — Certified product listings for lead reduction', 'NSF — Changing water filters']),

 'wq-radon-voc.dc.html': dict(blocks=[
   H('Risk numbers from state programs'),
   P('Wisconsin’s health department estimates the lifetime inhalation risk from 10,000 pCi/L in water at about 2 in 1,000 for never-smokers and about 9 in 1,000 for smokers. Maine has adopted 4,000 pCi/L as its maximum exposure guideline for well water.'),
   P('A CDC-hosted North Carolina study of 358 private bedrock wells in high-radon areas found 99% above 300 pCi/L, 57% above 4,000 and 19% above 10,000. Local geology matters, so check your state’s radon program.'),
  ], faq_add=[
   Q('What radon level in well water is a concern?', 'There is no federal limit for private wells; Maine uses 4,000 pCi/L as its guideline.')],
  sources_add=['Wisconsin DHS — Radon in water', 'Maine CDC — 4,000 pCi/L MEG for radon in well water', 'CDC Stacks — Radon in North Carolina private wells']),

 'home-leaking-pipes.dc.html': dict(blocks=[
   H('How much a small leak wastes'),
   TB(['Leak', 'EPA WaterSense estimate'], [['Average household leaks', 'Nearly 10,000 gallons a year'], ['One in ten homes', 'Leaks wasting 90 gallons or more a day'], ['Faucet dripping once a second', 'More than 3,000 gallons a year'], ['Showerhead at 10 drips a minute', 'More than 500 gallons a year']]),
   P('WaterSense says fixing easy household leaks can save about 10% on water bills. If your sewer charge uses a winter average, fixing leaks before winter also lowers sewer charges for the year.'),
  ], faq_add=[
   Q('How much water does a dripping faucet waste?', 'EPA WaterSense says one drip per second wastes more than 3,000 gallons a year.')],
  sources_add=['US EPA WaterSense — Fix a Leak Week', 'Portland Water Bureau — Winter average']),

 'prob-yellow-water.dc.html': dict(blocks=[
   H('Yellow after the softener?'),
   P('University of Nevada, Reno Extension lists a yellowish tint after softening or filtering as a sign of tannins from peaty soil or decaying vegetation, treated with anion exchange, reverse osmosis or distillation. A softener alone does not remove tannins.'),
   P('Illinois’s health department notes as little as 0.3 mg/L of iron can turn water reddish brown, so an iron test helps tell the two apart.'),
  ], faq_add=[
   Q('Why is my water yellow after the softener?', 'Tannins pass through a softener; UNR Extension lists anion exchange, RO or distillation as treatments.')],
  sources_add=['University of Nevada, Reno Extension — SP-00-19', 'Illinois DPH — Iron in drinking water']),

 'sep-lifespan.dc.html': dict(blocks=[
   H('What usually fails first'),
   P('InspectAPedia describes soil clogging — the drain field no longer accepting water — as the most common and most expensive failure of private systems. Minnesota’s pollution agency explains it as the biomat thickening until effluent ponds or backs up.'),
   UL('Pump on a measured schedule so solids do not reach the field.', 'Spread out laundry and fix leaks to avoid overloading.', 'Do not count on additives — Georgia DPH says they do not eliminate pumping.'),
  ], faq_add=[
   Q('What part of a septic system wears out first?', 'Most often the drain field, through soil clogging.')],
  sources_add=['InspectAPedia — Septic biomat formation', 'Minnesota PCA — Soil treatment system remediation', 'Georgia DPH — Septic additives advisory']),

 'well-submersible-vs-jet.dc.html': dict(blocks=[
   H('Depth decides more than price'),
   P('InspectAPedia notes that a single-line jet pump usually means a shallow well, probably under about 27 feet. Deeper water needs a two-line deep-well jet or, more often, a submersible pump in the well.'),
   UL('Know your static and pumping water levels before choosing.', 'Jet pumps sit above ground and are easier to reach for service.', 'Submersibles suit deeper wells and can pair with constant-pressure drives.'),
  ], faq_add=[
   Q('How deep can a shallow-well jet pump lift?', 'A single-line jet usually indicates a well under about 27 feet, per InspectAPedia.')],
  sources_add=['InspectAPedia — Pump runs on (jet pump note)']),

 'filt-resin.dc.html': dict(blocks=[
   H('Chlorine and resin life'),
   P('A Purolite resin note says there is little loss of resin life at 0.3 mg/L free chlorine in cold water, but cites estimates that 1 mg/L at 15°C can shorten softening resin life to under two years. WaterWorld reports about 2 ppm can halve the life of standard resin.'),
   UL('On city water, ask about a carbon prefilter.', 'Higher-crosslink resin is sold as more chlorine-tolerant (dealer literature).', 'Bypass the softener during well shock chlorination.'),
  ], faq_add=[
   Q('Does chlorine damage softener resin?', 'Yes, at higher levels; Purolite and WaterWorld report much shorter life above about 1–2 mg/L.')],
  sources_add=['Purolite — Factors that affect softening resin life', 'WaterWorld — Extending the life of resin for water softeners']),

 'well-air-in-lines.dc.html': dict(blocks=[
   H('When air points to the well itself'),
   P('InspectAPedia notes that if the water level falls too low, the well recovers too slowly, or the pump is too large for the well’s flow, the pump may run continuously and push air out at fixtures. That pattern — air after long use — is different from a one-time burst after repairs.'),
   UL('Note whether air appears only after heavy use.', 'Ask a contractor to measure the water level during pumping.', 'A yield test shows whether the pump outruns the well.'),
  ], faq_add=[
   Q('Why do I get air in my taps after long showers?', 'The pump may be drawing the water level down too far; have the yield and pump size checked.')],
  sources_add=['InspectAPedia — Pump runs on']),

 'wq-ccr.dc.html': dict(blocks=[
   H('Two limits you will see listed'),
   TB(['Item', 'Federal number'], [['Chlorine or chloramine (MRDL)', '4.0 mg/L'], ['Turbidity, conventional filtration', '0.3 NTU in 95% of monthly readings; never above 1 NTU']]),
   P('If your report lists a disinfectant level, compare it with 4.0 mg/L. Turbidity appears only for systems using surface water or groundwater under its influence.'),
  ], faq_add=[
   Q('What is an MRDL in my water report?', 'The highest disinfectant level allowed; for chlorine and chloramine it is 4.0 mg/L.')],
  sources_add=['Water Quality Association — Chloramine fact sheet', 'eCFR — 40 CFR 141.551']),

 'filt-pfas.dc.html': dict(blocks=[
   H('Where the 2026 proposals stand'),
   P('EPA proposed two rules on May 18, 2026: one to rescind limits for PFHxS, PFNA, GenX and the Hazard Index mixture, and one to let eligible systems take until 2031 for PFOA and PFOS. Public comment closed July 20, 2026 (Harvard EELP tracker). The 4.0 ppt limits for PFOA and PFOS stay in both proposals.'),
   UL('Check EPA’s PFAS page for whether the proposals are final.', 'Your filter choice does not depend on the deadline — look for PFOA/PFOS on the NSF/ANSI 53 or 58 listing.', 'Replace cartridges at stated capacity; PFAS removal falls as media is used up.'),
  ], faq_add=[
   Q('Did EPA change the PFOA and PFOS limits?', 'No. The 2026 proposals keep 4.0 ppt; they would extend compliance for eligible systems to 2031.')],
  sources_add=['Harvard EELP — PFAS in drinking water regulatory tracker', 'Federal Register — 2026-10085 proposed rescission', 'US EPA — PFAS NPDWR']),

 'well-cap-wellhead.dc.html': dict(blocks=[
   H('A quick look each season'),
   UL('Check the cap for cracks and make sure it seals (NGWA, via Hobby Farms).', 'Check the casing above ground for damage (Nebraska DEE).', 'Keep fuel, pesticides and fertilizer away from the wellhead.', 'Keep the construction report and test results somewhere safe (Mississippi DEQ).'),
   P('Any damage to the cap or casing is a reason to test for bacteria and call a licensed contractor.'),
  ], faq_add=[
   Q('How often should I check my well cap?', 'Look at it regularly — each season is a simple habit — and after storms or yard work.')],
  sources_add=['Hobby Farms — Perform an annual well inspection (NGWA)', 'Nebraska DEE — Proper water well construction and maintenance', 'Mississippi DEQ — Homeowner’s water well checklist']),

 'home-booster-pumps.dc.html': dict(blocks=[
   H('Height costs pressure (our arithmetic)'),
   P('Water loses about 1 psi for every 2.31 feet it rises. A shower 20 feet above the meter starts about 8.7 psi lower than the basement before any pipe friction. Check this before deciding pressure is “too low”.'),
   P('If a booster cycles on and off, the tank may be too small. Pentair’s sizing for well tanks uses pump gpm × minimum run time ÷ drawdown multiplier; the same idea applies to booster tanks.'),
  ], faq_add=[
   Q('How much pressure do I lose going upstairs?', 'About 1 psi per 2.31 feet of height — roughly 8.7 psi for 20 feet, by our arithmetic.')],
  sources_add=['Pentair WellMate — In-line pressure tank data sheet']),
}
