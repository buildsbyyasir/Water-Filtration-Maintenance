# Guide + FAQ content for hub pages (TplHub), Dec 15, 2026. Patched by scripts/content-build/patch_tools.py.
def G(h, ps=(), items=()):
    return {"h": h, "ps": list(ps), "items": list(items)}

def Q(q, a):
    return {"q": q, "a": a}

HUBS = {
 'hub-costs.dc.html': dict(guide=[
   G('How our cost guides work', ['Every price range on these pages comes from a named source, with the date we checked it. Where we do arithmetic — like a monthly cost or a break-even — we label it as ours. We never publish local quotes or invented averages.']),
   G('Getting a fair quote', items=['Get two or three written quotes for the same scope.', 'Ask what is included: permits, disposal, haul-away, restoration.', 'Check licensing where your state requires it.', 'Compare warranty terms, not just price.'])],
  faq=[Q('Why do cost ranges vary so much?', 'Region, access, materials, permits and the size of the job all change the price. Use ranges to plan, then get written quotes.'),
       Q('Are these prices for my ZIP code?', 'No. They are national ranges from the sources listed on each page.')]),

 'hub-learn.dc.html': dict(guide=[
   G('Where to start', items=['New to a private well? Start with how a well works and yearly testing.', 'On city water? Start with your utility’s Consumer Confidence Report.', 'On septic? Start with how a septic system works and the pumping schedule.', 'Buying a home? Read the well and septic inspection guides.'])],
  faq=[Q('I just moved into a home with a well and septic. What first?', 'Find your records, test the well water, and schedule a septic inspection if one has not been done recently.')]),

 'hub-maintenance.dc.html': dict(guide=[
   G('A simple yearly routine', items=['Test private well water (CDC recommends yearly coliform, nitrate, TDS and pH).', 'Change filters on the maker’s schedule.', 'Check softener salt monthly.', 'Flush the water heater as the manual directs.', 'Have the septic system inspected about every three years (EPA).']),
   G('DIY or professional?', ['Filter changes, salt and visual checks are usually owner tasks. Anything involving electrical parts of a well pump, opening a septic tank, gas appliances or roof work is a job for a licensed professional.'])],
  faq=[Q('What home water maintenance can I do myself?', 'Filter changes, softener salt, checking for leaks and keeping records are typical owner tasks.')]),

 'hub-problems.dc.html': dict(guide=[
   G('Start with what you notice', items=['Pressure problems: one fixture or the whole house?', 'Color, taste or smell: hot water only, or hot and cold?', 'Equipment: when was the filter or salt last changed?', 'Septic: one slow drain, or many?']),
   G('When to stop and call for help', ['Sewage backups, a smell of gas, water near electrical equipment, a positive bacteria test or a sudden change after flooding call for professional help or your health department right away.'])],
  faq=[Q('Why does only my hot water smell like rotten eggs?', 'Usually a reaction in the water heater involving the anode rod; see our rotten egg smell guide.'),
       Q('Is cloudy water safe?', 'Cloudiness that clears from the bottom up is usually air. If particles settle or it persists, test the water.')]),

 'hub-products.dc.html': dict(guide=[
   G('How we cover products', ['We do not test or rank products. Brand pages list what manufacturers document — capacities, replacement intervals and certifications — and show you how to verify a certification claim in the NSF, WQA or IAPMO listings.']),
   G('Before you buy any system', items=['Test your water first.', 'Match certified claims to your contaminants.', 'Size for peak flow.', 'Price a full year of replacement parts.'])],
  faq=[Q('Which water filter is best?', 'The one certified to reduce the contaminants in your water test, sized for your flow and budget.')]),

 'hub-research.dc.html': dict(guide=[
   G('Primary sources we rely on', items=['US EPA drinking water standards and guidance.', 'CDC private well guidance.', 'USGS groundwater data.', 'State drinking water, health and well programs.', 'NSF, WQA and IAPMO certification listings.'])],
  faq=[Q('Where do your numbers come from?', 'From the public agencies and certification bodies named on each page, with the date we checked them.')]),

 'hub-septic.dc.html': dict(guide=[
   G('Septic basics in one minute', ['Wastewater settles in the tank, clearer effluent flows to the drain field, and soil finishes the treatment. EPA recommends inspection at least every three years and pumping typically every three to five years.']),
   G('Protect the system', items=['Spread out laundry and fix leaks.', 'Keep grease, wipes and chemicals out of drains.', 'Keep vehicles and buildings off the drain field.', 'Know where your tank and field are.']),
   G('Safety', ['Never enter or lean into a septic tank — gases can kill quickly. Opening, pumping and repairing tanks is professional work.'])],
  faq=[Q('How often should a septic tank be pumped?', 'EPA says typically every three to five years; an inspection decides.'),
       Q('What are signs of septic trouble?', 'Slow drains throughout the house, gurgling, odors, soggy ground or lush strips over the drain field.')]),

 'hub-states.dc.html': dict(guide=[
   G('What each state page covers', ['Each state page lists the official drinking water, lab certification and septic programs, plus sourced notes on private well testing, well records and local issues — each with a link and the date we checked it.']),
   G('Rules that differ by state', items=['Whether well testing is required when a home is sold (for example New Jersey, Oregon and Rhode Island).', 'Free or low-cost testing programs.', 'Where well logs are kept and how to search them.', 'Who licenses drillers and who issues septic permits.'])],
  faq=[Q('Does my state require well testing when I sell a house?', 'A few do; check your state page. Lenders and counties may require testing even where the state does not.')]),

 'hub-treatment.dc.html': dict(guide=[
   G('Match the technology to the problem', items=['Particles: sediment filtration.', 'Chlorine, taste, many chemicals: activated carbon.', 'Hardness: ion exchange (softening).', 'Iron, manganese, sulfur: oxidation and filtration.', 'Microbes: UV or chlorination on clear water.', 'Dissolved contaminants like nitrate or arsenic: reverse osmosis or specialty media.']),
   G('Order matters', ['Treatment usually runs from coarse to fine: sediment, then iron and sulfur removal, then softening, then carbon, with UV last on clear water and RO at the drinking tap.'])],
  faq=[Q('What water treatment do I need?', 'Start with a lab test; the results decide which technologies apply.')]),

 'hub-water-filtration.dc.html': dict(guide=[
   G('Point of entry or point of use?', ['Whole-house (point-of-entry) systems treat all water coming into the home — useful for sediment, iron, hardness or chlorine. Point-of-use filters treat water at one tap — usually the best value for drinking-water contaminants like lead, PFAS or nitrate.']),
   G('Checklist before buying', items=['Test your water.', 'Look up the exact model’s certified claims.', 'Size whole-house systems for peak flow.', 'Plan for filter changes and their cost.'])],
  faq=[Q('Do I need a whole-house filter or an under-sink filter?', 'It depends on the contaminant: aesthetic and equipment issues often need whole-house treatment; health contaminants in drinking water are usually handled at the tap.')]),

 'hub-water-quality.dc.html': dict(guide=[
   G('Public water or private well?', ['If you pay a water bill, your utility tests the water and publishes a yearly Consumer Confidence Report. If you have a private well, testing is your responsibility.']),
   G('Reading results', items=['Check units (mg/L, µg/L, ppm, ppb).', 'Compare with EPA MCLs for health and SMCLs for taste and staining.', 'Note results reported as “<” a detection limit.', 'Retest anything surprising with a certified lab.'])],
  faq=[Q('What should I test my well water for?', 'At least yearly coliform bacteria, nitrate, TDS and pH (CDC), plus contaminants common in your area.'),
       Q('What is the difference between an MCL and an SMCL?', 'MCLs are enforceable health limits for public water; SMCLs are non-enforceable guidelines for taste, odor and staining.')]),
}
