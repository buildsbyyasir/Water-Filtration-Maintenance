"""Key sentences of calculators, hubs and hand-built pages, shown in light yellow (.wf-key).

Chosen by hand: page -> beginnings of sentences. mark() wraps each one in ⟦ ⟧. TplCalc and TplHub
turn the marks into <mark class="wf-key">; patch_bespoke writes the tag itself.
A beginning that is not found is printed, so that a text change does not lose a mark unnoticed."""
import re

SPLIT = re.compile(r'(?<=[.!?])\s+(?=[A-Z0-9“$])')
KEYS = {
 'hub-costs': ['Every price range on these pages comes from', 'Do not pay everything in advance', 'The low end means'],
 'hub-maintenance': ['A leak that you find in the first week', 'If the same thing fails twice in a year', 'A folder with dates, receipts'],
 'hub-problems': ['Three facts help every plumber', 'Walk through the house with a glass', 'Before you look at pipes, look at the calendar', 'With city water, call the utility first'],
 'hub-septic': ['EPA recommends inspection at least every three years', 'Never enter or lean into a septic tank', 'State rules differ a lot', 'Before you build anything, look at the reserve area'],
 'hub-treatment': ['Treat one tap for things that matter only if you drink them', 'If you know that you will not do it', 'Protect health first', 'A bad well cap needs a new cap', 'Take a bottle before and a bottle after it'],
 'hub-water-filtration': ['A filter at the kitchen tap does most of the job', 'First the test, then the place'],
 'hub-water-quality': ['A result just above a limit is a reason to act soon', 'Test a well at its worst moment', 'Look for the number, look for the limit'],
 'tool-anode-rod': ['A storage water heater has a sacrificial anode', 'If a new rod every five years gives', 'If a long socket wrench does not move it'],
 'tool-booster-pump': ['Incoming 40 psi, target 60 psi', 'Add the highest street pressure', 'Stay under 80 psi at the lowest fixture'],
 'tool-compare': ['The cheaper unit up front costs $200 more', 'A whole-house filter must pass your peak flow', 'First choose the kind', 'A filter you will not change is the most expensive'],
 'tool-drain-field': ['Many designs start from about 150 gallons', 'The rate must come from your own soil report', 'A running toilet can send 200 gallons', 'No shed, no pool, no parking'],
 'tool-filter-interval': ['If the maker also says 6 months maximum', 'Many makers say to change it when the difference', 'In many kitchens the true number is', 'NSF suggests checking'],
 'tool-hardness-converter': ['Hardness = 2.5', 'Softened water has almost no hardness', 'If your water is softened, use the soft value', 'From ppm to grains'],
 'tool-hardness-map': ['The USGS’s well-known national hardness map', 'Before you order a softener for a well', 'An empty place does not mean soft water'],
 'tool-head-loss': ['Lifting water 20 ft costs', 'Pipe at C = 100 loses about', 'At 6 GPM, 300 feet of 3/4-inch', 'If you size a well pump, take the friction in feet', 'Subtract 0.433 psi for each foot'],
 'tool-iron-filter': ['Notice that backwash flow is more than twice', 'For most homes the answer is every two to four days', 'One backwash sends 100 to 200 gallons', 'Fill a bucket at the well tank for one minute'],
 'tool-lifecycle': ['A $200 system with $50 installation', 'A rental at $40 a month', 'If the totals differ by less than 10 percent', 'Do this sum before anything else'],
 'tool-maint-planner': ['On a well, look at the pressure gauge with all taps closed', 'If it was never flushed in ten years'],
 'tool-peak-flow': ['Adding every tap in the house gives', 'Many designers keep cold water below 8 feet', 'A 3/4-inch PEX tube is only', 'Write the peak flow on paper'],
 'tool-risk': ['Nitrate has no taste or smell', 'Babies who get formula', 'Take the first item, test it'],
 'tool-salt': ['Using the calculator’s resin figures', 'Every pound of salt you buy', 'Softening adds about 7.9 milligrams', 'Next time fill it only to two thirds'],
 'tool-septic-planner': ['EPA recommends inspection at least every three years', 'Press the test button twice a year'],
 'tool-septic-pumping': ['For a 1,000-gallon tank it lists 12 years', 'If 9 inches built up in 3 years', 'EPA says that additives are generally not needed', 'At $450 and four years'],
 'tool-septic-size': ['A 1,000-gallon tank serving two people', 'The code minimum of your state often decides', 'In practice, take the code minimum', 'The tank does not decide the size of the field', 'Bedrooms are only half of the rule'],
 'tool-storage': ['Most low-yield problems are about peak hours', 'For a family of four with normal fixtures', 'If the daily total is higher than the whole-day supply', 'A 300-gallon tank holds 2,500 pounds'],
 'tool-tco': ['Two people drinking 1 gallon each per day', 'The filter does not help in a power cut', 'If you cannot tell them apart', 'A family with three gallons a day'],
 'tool-uv-sizing': ['Water that runs faster gets less time', 'Clear well water often lies between', 'The lamp burns day and night'],
 'tool-water-usage': ['If your daily total runs well above', 'Four guests for a weekend double', 'Fix the toilet first', 'EPA names 82 gallons per person'],
 'tool-well-cost': ['Depth, geology, casing length and pump size', 'No honest driller guarantees water', 'Look the driller up on the website', 'Set aside about a fifth'],
 'tool-well-pump': ['Pumping water level 100 ft', 'Without either, do not size a pump by depth alone', 'Two-wire pumps need no control box', 'The tank must hold enough water'],
 'tool-well-testing': ['CDC recommends testing private wells every year', 'Always follow the lab’s own instructions', 'Do not look at one number', 'Use a lab that your state has certified'],
 'tool-well-yield': ['Pumping 8 gpm, specific capacity', 'A 10-minute faucet test at the inspection', 'If the log says 10 GPM'],
 'SoftenerCalc': ['A household of 4 using 75 gallons', 'If you want to save salt, choose the size', 'A meter counts gallons', 'Above 10, scale in the heater'],
 'ReportAnalyzer': ['Write the unit next to each number', 'If a lab reports arsenic as', 'Nitrate that climbs from 3 to 5 to 7', 'Write four things next to every line'],
 'SystemBuilder': ['Putting UV before iron or hardness treatment', 'You do not have to buy the whole train', 'Every tank needs a bypass', 'For bacteria, arsenic, nitrate or lead'],
 'TankDrawdown': ['If a tank delivers 10 gallons per cycle', 'A common rule is one minute', 'If the pump cannot reach 60 psi', 'If the gallons have halved', 'Two 44-gallon tanks side by side'],
 'ROAnalyzer': ['If feed water reads 300 ppm TDS', 'If you bought the unit for a health reason', 'At 50°F it makes only about 60 percent', 'The membrane goes by its number'],
 'TroubleAssistant': ['Put it back after the test, and never leave', 'Say what you saw, not what you think', 'Look at the free things first', 'Do one step, open the tap'],
 'HubWell': ['You have what is in the pressure tank', 'Look them up on your state page', 'Use less at once, spread it over the day', 'A forgotten well is an open door'],
 'Guide': ['Minnesota is stricter and advises', 'If your well gives 5, the bigger tank'],
}


def mark(sections, page=''):
    out = [dict(s, ps=list(s.get('ps', []))) for s in sections]
    for key in KEYS.get(page, []):
        for s in out:
            hit = next(((j, t) for j, p in enumerate(s['ps']) for t in SPLIT.split(p) if t.startswith(key)), None)
            if hit and '⟦' not in s['ps'][hit[0]]:
                j, t = hit
                s['ps'][j] = s['ps'][j].replace(t, '⟦' + t + '⟧', 1)
                break
        else:
            print('key sentence not found or paragraph already marked:', page, '|', key)
    return out
