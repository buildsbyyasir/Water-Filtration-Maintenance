# Extra guide sections for hand-built pages, Dec 15, 2026.
# Inserted by scripts/content-build/patch_bespoke.py inside a wrapper <div data-wfm-guide> using the same
# card, heading and text styles these pages already use (no new visual design). Idempotent.
# Worked-example arithmetic is ours and labeled as such.

def G(h, ps=(), items=()):
    return {"h": h, "ps": list(ps), "items": list(items)}

FAQ = 'Frequently asked questions'

BESPOKE = {
 'SoftenerCalc.dc.html': dict(before='</main>', gap=28, sections=[
   G('Worked example (our arithmetic)', ['A household of 4 using 75 gallons per person per day with 15 gpg hardness needs to remove 4 × 75 × 15 = 4,500 grains a day. Over 7 days between regenerations that is 31,500 grains — so a softener rated around 32,000 grains at its chosen salt setting would fit. The calculator above runs the same steps with your numbers.']),
   G('Before you buy', items=['Use a recent hardness test, and include iron if you have a well.', 'Check the exact model’s NSF/ANSI 44 certification.', 'Confirm peak flow so pressure does not drop when several taps run.', 'Ask about salt dose settings — capacity changes with the salt dose.']),
   G(FAQ, ['<b>What size water softener do I need?</b><br>One whose capacity at your salt setting covers several days of daily grain removal — hardness × people × daily use.', '<b>Does iron change the size?</b><br>Yes. Many dealers add iron compensation; high iron usually needs separate treatment first.'])]),

 'ReportAnalyzer.dc.html': dict(before='<p style="margin: 0; padding: 14px 16px; border-radius: 10px; background: #F1F5F9; font-size: 13.5px; line-height: 1.6; color: #334155"><b>Sources:</b>', gap=26, sections=[
   G('How to read a lab report', items=['Check units first: mg/L, µg/L, ppm or ppb.', 'Note “<” results — the contaminant was below the lab’s reporting limit.', 'Nitrate may be reported “as N” or “as NO₃” — they are not the same number.', 'Compare with EPA MCLs for health and SMCLs for taste and staining.']),
   G('What this tool does not do', ['It compares your numbers with published federal standards and points you to next steps. It does not diagnose illness or declare your water safe — only a certified lab result interpreted with your health department or a professional can support that decision.']),
   G(FAQ, ['<b>What if my result is above the MCL?</b><br>Stop using the water for drinking and cooking, retest with a certified lab, and contact your local health department for advice.', '<b>Is a result just under the limit okay?</b><br>Limits are regulatory lines, not safety guarantees; consider retesting and how often you drink the water.'])]),

 'SystemBuilder.dc.html': dict(before='<p style="margin: 0; padding: 14px 16px; border-radius: 10px; background: #F1F5F9; font-size: 13.5px; line-height: 1.6; color: #334155">Preliminary', gap=24, sections=[
   G('Why the order matters', ['Treatment usually runs from coarse to fine: sediment first, then iron and sulfur removal, then softening, then carbon, with UV last on clear water and reverse osmosis at the drinking tap. Putting UV before iron or hardness treatment, for example, lets stains and scale block the light.']),
   G('Common mistakes', items=['Buying equipment before a lab test.', 'Sizing to pipe size instead of peak flow.', 'No bypass valves for service.', 'Forgetting a drain for backwashing equipment.']),
   G(FAQ, ['<b>Do I need every stage shown?</b><br>No. Only the stages your test results call for.', '<b>Is this a final design?</b><br>No — a licensed installer should confirm sizing, order and certifications for your exact water.'])]),

 'TankDrawdown.dc.html': dict(before='</main>', gap=26, sections=[
   G('Worked example (our arithmetic)', ['Drawdown is the water delivered between cut-out and cut-in. If a tank delivers 10 gallons per cycle and the pump makes 10 GPM, each pump start runs about 1 minute before shutting off. Many pump makers set a minimum run time — compare drawdown ÷ pump GPM with that number.']),
   G('Setting pre-charge', items=['Turn off pump power and drain to zero pressure.', 'Set air about 2 psi below cut-in unless the tank maker says otherwise.', 'Water at the air valve means a failed diaphragm or bladder.']),
   G(FAQ, ['<b>Why does my pump click on and off quickly?</b><br>Often a waterlogged tank or wrong pre-charge; check pre-charge with power off.', '<b>Does a bigger tank help?</b><br>More drawdown means longer pump runs and fewer starts, which most pumps prefer.'])]),

 'ROAnalyzer.dc.html': dict(before='</main>', gap=26, sections=[
   G('Worked example (our arithmetic)', ['If feed water reads 300 ppm TDS and RO water reads 15 ppm, TDS rejection = (300 − 15) ÷ 300 = 95%. A falling rejection over time often means the membrane is wearing or a seal is leaking.']),
   G('Checks before replacing the membrane', items=['Change pre-filters — clogged ones starve the membrane.', 'Check feed pressure against the manual’s minimum.', 'Check tank air pressure with the tank empty.', 'Look for a failed check valve or flow restrictor.']),
   G(FAQ, ['<b>What is a good TDS rejection rate?</b><br>Compare with your system’s data sheet; a drop from its normal rate is the useful warning.', '<b>Why is RO water slow in winter?</b><br>Colder feed water lowers membrane output.'])]),

 'TroubleAssistant.dc.html': dict(before='</main>', gap=24, sections=[
   G('Before you troubleshoot', items=['Note when the problem started and what changed (new filter, power outage, storm).', 'Check whether it affects one fixture or the whole house, hot or cold.', 'Look for simple causes first: valves, breakers, salt level, clogged cartridges.']),
   G('Stop and call a professional if', items=['You smell gas or see water near electrical equipment.', 'Sewage backs up into the home.', 'A bacteria test is positive or a flood reached the wellhead.', 'A fix needs opening a septic tank, live wiring or a gas appliance.'])]),

 'CostGuide.dc.html': dict(before='<section style="padding: 22px; border-radius: 12px; background: #FFFFFF; border: 1px solid #E2E8F0"><h2 style="margin: 0 0 10px; font-size: 18px; font-weight: 800">Cost sources', gap=26, sections=[
   G('What a quote should include', items=['Exact model and capacity.', 'Bypass valve, fittings and drain line to an approved air gap.', 'Permits where your town requires them.', 'Water test results used for sizing.', 'Warranty terms in writing, and who services it.']),
   G('Ways to keep costs reasonable', items=['Get two or three written quotes for the same scope.', 'Size from a real hardness test — oversized units cost more up front.', 'Ask what salt and water use the unit will have; it adds up every year.']),
   G('What other cost surveys report', ['Each cost site measures something slightly different — some quote the unit plus installation, some labor only, some a whole treatment train. All figures below were checked Dec 17, 2026.'], items=[
     '<b>Angi (2026 data):</b> national average $1,500; most jobs $200 to $6,000; up to $11,000 when plumbing or electrical upgrades are needed.',
     '<b>HomeAdvisor:</b> labor-only installation $150 to $1,000, on top of the unit.',
     '<b>Fixr:</b> average $2,500; from $600 for a small basic system in a 1- to 2-bedroom home up to $7,000 for a multi-tank softening and filtration system in a 5- to 6-bedroom home.',
     '<b>Thumbtack:</b> national average $958; most common range $564 to $1,692.',
     '<b>HomeGuide:</b> salt-based softener with installation $1,200 to $3,800; salt-free system $1,500 to $4,500.',
     '<b>HomeServe:</b> $400 to $5,000, with most homeowners spending around $1,400.',
     '<b>Modernize:</b> most homeowners pay $1,000 to $3,000 for the unit plus professional installation.']),
   G('Extra costs that can appear on a quote', ['These are the lines that turn a $1,500 job into a much bigger one. Angi’s 2026 figures (checked Dec 17, 2026):'], items=[
     'New water pipe: $0.50 to $8 per linear foot — needed when the softener cannot sit near the main line.',
     'New electrical wiring: $2 to $4 per square foot — most control valves need a nearby outlet.',
     'Added support framing: about $3,800 on average, where the floor or space needs it.',
     'Drain line to an approved air gap, a bypass valve, and a soft-water loop if the house was not plumbed for one.',
     'Permit and inspection where your town requires them, and removal of an old unit.']),
   G('How the softener type changes the price', ['The unit is usually the biggest line on the quote, and the type you choose sets it (all checked Dec 17, 2026):'], items=[
     'Single-tank ion-exchange softener: $500 to $1,700 installed, per Angi’s 2026 data.',
     'Twin-tank (alternating) softener: $1,000 to $5,000 installed, per Angi — useful for large households or very hard water.',
     'Ion-exchange unit alone $300 to $1,000, with installation $500 to $2,000, according to Hunker.',
     'Salt-free conditioner: $1,500 to $4,500 with installation, per HomeGuide. These systems reduce scale but do not remove hardness minerals, so compare them on what you need, not price alone.']),
   G('On a private well', ['Well water often needs treatment before the softener. Test for hardness and iron together — FreshWater Systems notes a test at the home sizes the system better than a general report. If iron, manganese, sediment or low pH show up, the quote may add a sediment filter, an iron filter or an acid neutralizer ahead of the softener, each with its own cost and upkeep. Ask the installer to list those as separate lines so you can see what the softener itself costs.']),
   G('Questions to ask the installer', items=[
     'Which hardness and iron numbers did you size this from, and from which test?',
     'What salt setting will you program, and what capacity does the unit deliver at that setting?',
     'Where will the drain line discharge, and will it have an air gap?',
     'Who pulls the permit, if one is needed?',
     'Are outdoor hose bibs staying on hard water?',
     'What does the warranty cover — tank, resin, valve, labor — and for how long?']),
   G('Worked example (our arithmetic)', ['Say an installer needs to run 15 feet of new pipe to reach your main line. At Angi’s $0.50 to $8 per foot, that adds $7.50 to $120. Add HomeAdvisor’s labor-only range of $150 to $1,000 and the installation side comes to about $157.50 to $1,120 before the softener, permit or electrical work. Use the estimator above with the real lines from your quote.']),
   G('Costs after installation', items=[
     'Salt refills for salt-based softeners — Angi advises budgeting for them from the start.',
     'Water used to regenerate; demand-initiated (metered) valves use less than timers.',
     'Periodic service, valve parts and eventually resin.',
     'For salt-free systems, media or cartridge replacement on the maker’s schedule.',
     'Ask for the unit’s NSF/ANSI 44 efficiency rating, if it has one, to compare salt and water use between models.']),
   G('If you are buying from an in-home sales visit', ['The FTC’s Cooling-Off Rule gives you three business days to cancel most sales of $25 or more made at your home. Get the full price, model and capacity in writing, compare it with the ranges above, and consider an independent test from a state-certified lab rather than relying only on the seller’s test.']),
   G('DIY installation', ['HomeServe notes that most manufacturers recommend professional installation to keep the warranty in force. Experienced DIYers still need an air gap on the drain line, a bypass valve and any permit your town requires. If the job involves cutting into the main line, new wiring or moving a water heater, hire a licensed plumber.']),
   G(FAQ, ['<b>How much does it cost to install a water softener?</b><br>Most published 2026 figures center around $1,000 to $3,000 installed; Angi puts the national average at $1,500 (checked Dec 17, 2026).',
           '<b>How much is labor alone?</b><br>HomeAdvisor lists labor-only installation at $150 to $1,000, separate from the unit (checked Dec 17, 2026).',
           '<b>Why are some quotes over $5,000?</b><br>Larger or twin-tank systems, added filtration, and plumbing, electrical or framing work. Angi reports complex jobs up to $11,000.',
           '<b>Can I cancel a softener I bought from a salesperson at home?</b><br>Under the FTC Cooling-Off Rule, most at-home sales of $25 or more can be canceled within three business days.'])]),

 'HubWell.dc.html': dict(before='</main>', gap=40, sections=[
   G('A private well owner’s yearly checklist', items=['Test the water every year for coliform bacteria, nitrate, TDS and pH (CDC).', 'Inspect the well cap, casing and the ground around the wellhead.', 'Watch the pressure gauge through a pump cycle.', 'Check pressure tank pre-charge on the maker’s schedule.', 'Service treatment equipment and keep records.']),
   G('Where to find your well records', ['Many states keep searchable well log databases. Your state page lists where yours are kept and who licenses well drillers.']),
   G(FAQ, ['<b>How often should I test my well water?</b><br>At least once a year for the CDC basics, and after floods, repairs or any change in taste, color or smell.', '<b>Who should work on my well pump?</b><br>A licensed well or pump contractor — pressure switches and control boxes carry line voltage.'])]),

 'Guide.dc.html': dict(before='<section id="src" aria-labelledby="sr-h"', gap=0, sections=[
   G('Iron bacteria', ['Iron bacteria feed on dissolved iron and leave reddish-brown slime in toilet tanks and on filters. They are usually a nuisance rather than a health risk, but they can foul treatment equipment. Shock chlorination by a professional and ongoing treatment are common responses.']),
   G(FAQ, ['<b>Is iron in well water harmful?</b><br>EPA treats iron as a secondary (aesthetic) contaminant at 0.3 mg/L; it mainly causes staining and taste.', '<b>Can a water softener remove iron?</b><br>Some softeners handle low levels of dissolved iron; higher levels usually need a dedicated iron filter first.'])]),
}
