# Extra sections appended to existing thin pages that sit in the header menus.
# Facts from: EPA NPDWR table and rule pages, EPA SepticSmart, USGS Water Science School, CDC, NSF listings, WQA.
# gen_pages.py appends each block list once (skips if the first heading is already on the page).

EXPAND = {
    'wq-nitrate.dc.html': dict(blocks=[
        {"t": "h2", "text": "Nitrate as N vs nitrate as NO₃"},
        {"t": "p", "text": "Labs report nitrate two ways. EPA’s limit of 10 mg/L is written “as nitrogen” (nitrate-N). The same amount reported “as nitrate” (NO₃) is about 44–45 mg/L. Check the units line on your report before comparing — a result of 30 mg/L as NO₃ is under the limit, while 30 mg/L as N is three times over it. Nitrite has its own, lower limit of 1 mg/L as N."},
        {"t": "h2", "text": "Why infants are the main concern"},
        {"t": "p", "text": "EPA lists the health effect of nitrate above the limit as “blue-baby syndrome” (methemoglobinemia) in infants under six months, which can be fatal if untreated. Babies’ digestive systems convert nitrate to nitrite, which reduces the blood’s ability to carry oxygen. Formula mixed with well water is the usual exposure, so homes with an infant or a pregnant person should have the well tested before the baby arrives."},
        {"t": "callout", "tone": "danger", "title": "Do not boil to remove nitrate:", "text": "boiling evaporates water and leaves the nitrate behind, so the level goes up. Use bottled water or certified treatment for infant formula until a test shows the water is below the limit."},
        {"t": "h2", "text": "Treatment that works"},
        {"t": "table", "head": ["Method", "Scale", "What to check"], "rows": [
            ["Reverse osmosis", "Kitchen tap", "NSF/ANSI 58 listing that includes nitrate/nitrite reduction; RO removes less nitrate as the membrane ages"],
            ["Anion exchange", "Whole house", "Nitrate-selective resin is preferred where sulfate is high"],
            ["Distillation", "Kitchen counter", "NSF/ANSI 62 listing; slow output"],
            ["Carbon, sediment or softener", "—", "Do not remove nitrate"],
        ]},
        {"t": "h2", "text": "Lowering nitrate at the source"},
        {"t": "ul", "items": ["Keep fertilizer, manure and pet waste away from the wellhead.", "Have the septic system inspected — a failing drain field near a shallow well is a common nitrate source.", "Check that the well casing and cap are intact so surface water cannot run in.", "Retest every year, and after changes in nearby land use."]},
    ], faq=[{"q": "How often should I test a well for nitrate?", "a": "At least once a year, and more often if an infant lives in the home or a previous result was near the limit."}]),

    'wq-arsenic.dc.html': dict(blocks=[
        {"t": "h2", "text": "Where arsenic is common"},
        {"t": "p", "text": "USGS sampling has found naturally occurring arsenic above 10 µg/L most often in wells in parts of New England, the Upper Midwest, the Southwest and the Great Basin, but high-arsenic wells occur in many other states. Levels can vary a lot between neighboring wells, so a neighbor’s result is a reason to test, not a substitute for your own test."},
        {"t": "h2", "text": "Arsenic III vs arsenic V matters for treatment"},
        {"t": "p", "text": "Groundwater can contain arsenic in two forms. Arsenic V (arsenate) is removed well by reverse osmosis and adsorptive media. Arsenic III (arsenite), common in low-oxygen wells, passes through many systems unless it is first oxidized to arsenic V — often with a chlorine feed or manganese-dioxide media. Ask the lab for speciation if you are designing whole-house treatment."},
        {"t": "table", "head": ["Treatment", "Use", "Notes"], "rows": [
            ["Reverse osmosis (NSF/ANSI 58)", "Drinking and cooking water", "Listings state pentavalent arsenic reduction; pre-oxidize if arsenic III is present"],
            ["Adsorptive media (iron-based)", "Whole house", "Media capacity depends on pH, phosphate and silica; replace on schedule"],
            ["Oxidation + filtration", "Whole house, with iron present", "Arsenic attaches to iron particles that are then filtered out"],
            ["Distillation (NSF/ANSI 62)", "Drinking water", "Effective, slow"],
        ]},
        {"t": "callout", "tone": "info", "title": "Federal limit history:", "text": "EPA lowered the arsenic MCL from 50 µg/L to 10 µg/L in 2001, with public systems required to comply by January 2006. Older well reports may compare results to the old 50 µg/L standard."},
        {"t": "h2", "text": "After treatment"},
        {"t": "ul", "items": ["Test treated water a few weeks after installation and then at least yearly.", "Keep a log of media or membrane changes with the date and gallons treated.", "Arsenic is not absorbed through skin in meaningful amounts, so point-of-use treatment for drinking and cooking water is usually enough."]},
    ], faq=[{"q": "Does boiling remove arsenic?", "a": "No. Boiling concentrates arsenic as water evaporates."}]),

    'wq-lead.dc.html': dict(blocks=[
        {"t": "h2", "text": "What changes in 2027"},
        {"t": "p", "text": "EPA’s Lead and Copper Rule Improvements, finalized in 2024, lower the lead action level for public water systems from 15 µg/L (0.015 mg/L) to 10 µg/L (0.010 mg/L) starting in November 2027 and require most systems to replace lead service lines within 10 years. Utilities must publish an inventory of service line materials, so you can look up whether your address has a lead, galvanized or unknown line."},
        {"t": "h2", "text": "Where lead comes from in a home"},
        {"t": "ul", "items": ["Lead service lines — common in homes built before about 1986", "Lead solder on copper pipe, banned for drinking-water plumbing in 1986", "Older brass faucets and fittings; since January 2014 federal law limits wetted surfaces of plumbing products to a weighted average of 0.25% lead", "Galvanized pipe that sat downstream of a lead line and collected lead in its scale"]},
        {"t": "h2", "text": "Reduce exposure today"},
        {"t": "ol", "items": ["Use only cold water for drinking, cooking and baby formula — hot water dissolves more lead.", "Run the tap for several minutes, or until it is cold, after water has sat for hours; a shower or laundry load also flushes the line.", "Clean faucet aerators, which can trap lead particles.", "Use a filter certified to NSF/ANSI 53 for lead (or NSF/ANSI 58 for RO) and change the cartridge on schedule.", "Boiling does not remove lead."]},
        {"t": "h2", "text": "Testing for lead correctly"},
        {"t": "p", "text": "Lead varies from sample to sample. A first-draw sample (the first liter after at least six hours of no use) shows the worst case from your faucet and plumbing; a flushed sample shows what comes from the service line and main. Many utilities offer free lead testing — call them first. CDC states that no safe blood lead level in children has been identified, so any detectable lead in a home with children or a pregnant person is worth acting on."},
    ], faq=[{"q": "Will a pitcher filter remove lead?", "a": "Only if it is certified to NSF/ANSI 53 for lead reduction. Check the listing — not all pitcher filters carry that claim."}]),

    'wq-hardness.dc.html': dict(blocks=[
        {"t": "h2", "text": "Hardness scales and conversions"},
        {"t": "table", "head": ["Classification (USGS)", "mg/L as CaCO₃", "Grains per gallon (approx.)"], "rows": [
            ["Soft", "0–60", "0–3.5"], ["Moderately hard", "61–120", "3.6–7.0"], ["Hard", "121–180", "7.1–10.5"], ["Very hard", "More than 180", "More than 10.5"]]},
        {"t": "p", "text": "1 grain per gallon = 17.1 mg/L (ppm) as calcium carbonate. Water-treatment dealers usually talk in gpg; city water reports and labs usually report mg/L. Use the hardness converter to switch between them before sizing a softener."},
        {"t": "h2", "text": "What hardness costs you"},
        {"t": "ul", "items": ["Scale in water heaters reduces heat transfer and shortens tank life; tankless heaters need regular descaling in hard-water areas.", "Spots and film on glassware and shower doors.", "More soap and detergent needed to lather.", "Scale on faucet aerators and showerheads that reduces flow."]},
        {"t": "h2", "text": "Is hard water a health problem?"},
        {"t": "p", "text": "No federal health limit applies to hardness. Calcium and magnesium are nutrients, and EPA treats hardness as an aesthetic issue. Treatment decisions are about plumbing, appliances and comfort — and about sodium if you choose a salt-based softener."},
        {"t": "h2", "text": "Options to treat it"},
        {"t": "cards", "items": [
            {"h": "Ion-exchange softener", "t": "Removes hardness; size it with our calculator and look for NSF/ANSI 44."},
            {"h": "Salt-free conditioner", "t": "Reduces scale formation without removing minerals."},
            {"h": "Point-of-use only", "t": "RO at the kitchen sink for drinking water; descale fixtures periodically."}]},
    ], faq=[{"q": "What hardness level needs a softener?", "a": "Many households consider softening above about 7 gpg (120 mg/L), where scale and soap problems become noticeable. It is a comfort and appliance decision, not a health requirement."}]),

    'well-pressure-tanks.dc.html': dict(blocks=[
        {"t": "h2", "text": "How a pressure tank protects the pump"},
        {"t": "p", "text": "A bladder or diaphragm tank stores water under air pressure so the pump does not start every time a tap opens. The tank’s drawdown — the water delivered between the pump’s cut-out and cut-in pressures — sets how long the pump rests and how long it runs. Many pump manufacturers recommend at least one minute of run time per start to limit motor heat and wear."},
        {"t": "h2", "text": "Signs the tank is failing"},
        {"t": "ul", "items": ["The pump clicks on and off rapidly (short cycling) when a single tap runs", "Pressure swings quickly between cut-in and cut-out", "Water sprays from the air valve on top of the tank when the stem is pressed — the bladder has ruptured", "The tank sounds or feels completely full of water when tapped (waterlogged)"]},
        {"t": "h2", "text": "Checking the pre-charge"},
        {"t": "ol", "items": ["Turn off power to the pump at the breaker.", "Open a faucet and drain the system until no water flows and the gauge reads zero.", "Check air pressure at the tank’s Schrader valve with a tire gauge.", "The pre-charge is commonly set about 2 psi below the cut-in pressure (38 psi on a 40/60 switch); follow the tank manufacturer’s instructions.", "Add or release air, close the faucet and restore power."]},
        {"t": "callout", "tone": "warn", "title": "Electrical safety:", "text": "work on the pressure switch and pump wiring should be done by a licensed electrician or well contractor. Never open the pressure switch cover with power on."},
        {"t": "cta", "title": "Size or check your tank", "text": "Calculate drawdown and pump run time for your tank size and switch setting.", "links": [{"label": "Pressure tank drawdown calculator", "href": "TankDrawdown.dc.html"}, {"label": "Well pump sizing", "href": "tool-well-pump.dc.html"}]},
    ], faq=[{"q": "How long does a well pressure tank last?", "a": "Bladder tanks commonly last many years; corrosion, a ruptured bladder or a wrong pre-charge shorten that. Checking the pre-charge yearly helps both the tank and the pump."}]),

    'sep-pumping.dc.html': dict(blocks=[
        {"t": "h2", "text": "How often to pump"},
        {"t": "p", "text": "EPA advises having a household septic system inspected at least every three years by a septic service professional, and says household tanks are typically pumped every three to five years. Alternative systems with pumps, floats or mechanical parts should be inspected more often — generally once a year. The right interval depends on tank size, household size, water use and whether you use a garbage disposal."},
        {"t": "h2", "text": "The measurement that decides it"},
        {"t": "p", "text": "A service provider measures the scum layer floating on top and the sludge layer on the bottom. EPA’s SepticSmart guidance says the tank needs pumping if the bottom of the scum layer is within six inches of the bottom of the outlet, or if the top of the sludge layer is within 12 inches of the outlet. Ask for both numbers in writing at every visit."},
        {"t": "h2", "text": "What a good pumping visit includes"},
        {"t": "ul", "items": ["Pumping through the manhole or riser, not just the inspection port", "Checking inlet and outlet baffles or tees", "Cleaning the effluent filter if one is installed", "Noting signs of leaks, backflow from the drain field or roots", "A written record of gallons removed and tank condition"]},
        {"t": "callout", "tone": "danger", "title": "Never enter a septic tank:", "text": "septic tanks contain toxic gases that can kill within minutes. Pumping and inspection are jobs for licensed septic professionals."},
        {"t": "cta", "title": "Plan your schedule", "text": "Estimate a pumping interval from tank size and household size, then keep the record in one place.", "links": [{"label": "Septic tank size calculator", "href": "tool-septic-size.dc.html"}, {"label": "Septic maintenance planner", "href": "tool-septic-planner.dc.html"}]},
    ], faq=[{"q": "Do septic additives replace pumping?", "a": "No. EPA notes that additives are not needed for a properly working system and do not eliminate the need for regular pumping."}]),

    'wq-read-lab-report.dc.html': dict(blocks=[
        {"t": "h2", "text": "The columns on a typical report"},
        {"t": "table", "head": ["Column", "What it means"], "rows": [
            ["Analyte", "The substance measured, such as nitrate-N or lead"],
            ["Result", "The amount found, in the units shown"],
            ["Units", "mg/L (ppm), µg/L (ppb), ng/L (ppt), pCi/L or CFU/100 mL"],
            ["RL / MRL / PQL", "Reporting limit — the lowest level the lab reports with confidence"],
            ["ND or <RL", "Not detected at or above the reporting limit — not proof of zero"],
            ["MCL or limit", "The EPA (or state) limit some labs print for comparison"],
            ["Qualifier", "Flags such as J (estimated value) or H (holding time exceeded)"],
            ["Method", "The EPA method number used, such as 200.8 for metals"]]},
        {"t": "h2", "text": "Common mistakes"},
        {"t": "ul", "items": ["Comparing mg/L to a limit written in µg/L — a factor of 1,000.", "Reading nitrate “as NO₃” against the limit written “as N”.", "Treating “ND” as zero when the reporting limit is above the health limit.", "Using a bacteria result from a sample that arrived after the lab’s holding time."]},
        {"t": "h2", "text": "Bacteria results"},
        {"t": "p", "text": "Total coliform and E. coli are usually reported as present/absent or as a count per 100 mL. Any E. coli is a reason to stop drinking the water untreated and follow your health department’s guidance; total coliform without E. coli points to a pathway for surface contamination, such as a damaged well cap."},
        {"t": "cta", "title": "Check your whole report at once", "text": "Enter results in any unit; the analyzer converts them and compares each one with the EPA limit.", "links": [{"label": "Water test report analyzer", "href": "ReportAnalyzer.dc.html"}, {"label": "EPA drinking water standards", "href": "wq-epa-standards.dc.html"}]},
    ], faq=[{"q": "What does ND mean on a water test?", "a": "Not detected: the analyte was below the lab’s reporting limit. Check that the reporting limit is lower than the health limit you care about."}]),
}
