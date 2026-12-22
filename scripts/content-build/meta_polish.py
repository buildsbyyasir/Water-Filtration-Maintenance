"""Last content step: search titles/descriptions that name the page's topic plainly, and US spelling everywhere."""
import glob, json, os, re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
D = {  # url: description (up to 155 characters)
 '/septic': 'How septic systems work, how often to pump and inspect the septic tank, warning signs, repair options, parts and state rules.',
 '/water-quality': 'Drinking water quality in plain terms: hardness, pH, TDS, iron, arsenic, nitrate, lead and bacteria, with EPA levels and how to test.',
 '/treatment': 'Compare water treatment methods: reverse osmosis, softening, UV, carbon, oxidation and distillation. What each treats and where it stops.',
 '/maintenance': 'Home water filtration and plumbing maintenance: filter changes, softener care, pump and tank checks, septic pumping and checklists.',
 '/problems': 'Troubleshoot a water system from what you notice: low pressure, no water, odors, discolored water, leaks or septic warning signs.',
 '/research': 'Water quality data in one place: public water system records, Consumer Confidence Reports, NSF/ANSI standards, EPA, CDC and USGS sources.',
 '/learn': 'Learn home water system basics: beginner guides, diagrams, glossaries for treatment, wells and septic, and printable checklists.',
 '/problems/bad-water-taste': 'Bad water taste? Metallic, salty, chlorine or earthy flavors each point to a different cause. Match the taste to the source and the test.',
 '/problems/water-odor': 'Find the source of a water odor: rotten egg, bleach, musty, sewage or fuel smells, the quick checks, and when a smell is urgent.',
 '/problems/water-filter-clogging': 'Water filter clogging in weeks, not months? Heavy sediment, iron, a too-fine micron rating or a small housing are the usual causes.',
 '/problems/slow-ro-water-output': 'Low reverse osmosis water output usually means low feed pressure, cold water, clogged pre-filters, wrong tank pressure or a fouled membrane.',
 '/problems/reverse-osmosis-problems': 'Reverse osmosis system running nonstop, leaking, tasting bad or showing high TDS? Match the symptom to the part to check or repair.',
 '/problems/well-pump-problems': 'Well pump problems explained: running nonstop, not starting, short-cycling or sputtering. Safe checks and when to call a pump technician.',
 '/problems/pressure-tank-problems': 'Pressure tank problems make a well pump short-cycle and can burn it out. Learn the signs, safe checks and when to replace the tank.',
 '/problems/septic-drainage-problems': 'Slow drains, gurgling toilets or wet spots on a septic system? Tell a full tank from a clogged filter or a stressed drain field.',
 '/problems/septic-backup': 'Septic backup in the house is a health hazard. Stop water use, protect your household and call a licensed septic professional.',
 '/problems/coliform-e-coli-positive': 'E. coli or coliform in well water needs fast, careful action. Use safe water, call your health department, find the source and retest.',
 '/tools/household-water-usage-calculator': 'Calculate household water usage per day, month and year from showers, toilets, faucets, laundry, dishwasher and irrigation.',
 '/tools/peak-flow-rate-calculator': 'Peak flow rate calculator: add up fixtures used at the same time to get your home’s GPM, check pipe velocity and size equipment.',
 '/tools/water-pressure-head-loss-calculator': 'Water pressure loss calculator for elevation (0.433 psi per foot) and pipe friction (Hazen-Williams) by pipe size, length and flow.',
 '/tools/well-storage-cistern-calculator': 'Cistern size calculator for low-yield wells: find the storage that covers peak demand from well recovery rate and daily use.',
 '/tools/septic-pumping-frequency-calculator': 'How often should a septic tank be emptied? Get a pumping window from tank size, household size and disposal use, then confirm by sludge.',
 '/tools/septic-drain-field-calculator': 'Drain field size calculator: estimate absorption area and trench length from daily flow and your local code’s loading rate. Not a design.',
 '/tools/septic-maintenance-planner': 'Build a septic system maintenance schedule with inspections, pumping reviews, effluent filter and riser checks from your own records.',
 '/tools/water-filter-comparison-tool': 'Water filter comparison tool: put up to four filters or softeners side by side on flow, price, yearly cost and 5-year ownership cost.',
 '/tools/home-water-maintenance-planner': 'One water system maintenance schedule for your well pump, pressure tank, softener, whole-house filter, RO system and septic tank.',
 '/water-quality/how-to-collect-a-water-sample': 'How to collect a water sample: sterile bottles for bacteria, first-draw for lead, timing, chilling and getting it to the lab on time.',
 '/treatment/activated-carbon-filtration': 'How an activated carbon filter works: granular vs carbon block vs catalytic, what carbon removes and misses, and when to replace it.',
 '/treatment/sediment-filtration': 'Choosing a sediment filter for well or city water: nominal vs absolute microns, spin-down screens, staging and avoiding fast clogs.',
 '/well-water': 'Private well water systems explained: pumps, pressure tanks, filters, yearly testing and maintenance, and what to do when a well fails.',
 '/water-quality/iron-and-manganese': 'Iron and manganese in well water cause orange and black stains. See EPA levels, how to test, and which filter fits your result.',
 '/methodology': 'Our water research methodology: how we choose sources, check formulas, compile published costs, date every figure and handle corrections.',
 '/tools/water-softener-sizing-calculator': 'Water softener size calculator: get daily grain load, capacity and resin volume from hardness, iron and household use.',
 '/tools/pressure-tank-drawdown-calculator': 'Pressure tank drawdown calculator: usable gallons per pump cycle and run time from tank volume, switch setting and pre-charge.',
 '/tools/ro-performance-analyzer': 'Check reverse osmosis rejection rate and recovery ratio from your own TDS and flow readings, then compare with the maker’s specification.',
 '/tools/water-report-analyzer': 'Water test report analyzer: enter lab results, convert units and compare with EPA reference levels in plain language. Not a diagnosis.',
 '/tools/water-treatment-system-builder': 'Plan a whole-house water treatment system from your test results: an explained order of equipment for well or city water.',
 '/tools/filter-compatibility-finder': 'Find a replacement water filter cartridge: housing sizes (2.5×10, 4.5×10, 4.5×20), part numbers, micron ratings and change intervals.',
 '/tools/troubleshooting-assistant': 'Diagnose a water problem: pick your equipment and symptom to see safe checks, likely causes and the point to call a professional.',
 '/tools/water-hardness-map': 'U.S. water hardness map and directory by state, using verified utility, state or USGS sources, with the area each value describes.',
 '/tools/uv-sterilizer-sizing-calculator': 'Size a UV water treatment system by peak flow, and check iron, manganese, hardness, turbidity and UVT against typical limits.',
 '/tools/water-pressure-booster-pump-calculator': 'Size a water pressure booster pump: find the boost you need from incoming pressure, target pressure, elevation and flow.',
 '/tools/water-heater-anode-rod-advisor': 'Should you inspect or change your water heater anode rod? Use odor, softened water and heater age to decide.',
 '/septic/septic-safe-products': 'Septic-safe products list: toilet paper, cleaners and detergents that are fine in normal amounts, and what should never go down a drain.',
 '/well-water/constant-pressure-vfd-systems': 'How a constant pressure well pump works: variable frequency drive, pressure sensor, smaller tank, trade-offs, surge protection and service.',
 '/well-water/air-in-water-lines': 'Air in water lines on a well: low water level, drop pipe leaks, failed check valves, gases such as methane, and what to do about each.',
 '/well-water/annual-well-inspection-checklist': 'Yearly well inspection checklist: wellhead and cap, surroundings, pump cycling, pressure tank, treatment equipment, water tests, records.',
 '/water-filtration/filter-housing-sizes': 'Standard and Big Blue filter housing sizes compared: 2.5 vs 4.5 inch diameter, 10 and 20 inch lengths, ports, flow and pressure drop.',
 '/water-filtration/replace-filter-cartridges': 'Whole house water filter replacement, step by step: shut off, release pressure, use the wrench, clean the O-ring, flush, check for leaks.',
 '/about': 'An independent, free reference for US homeowners on household water, private wells and septic systems. Who runs it and how it is funded.',
 '/editorial-policy': 'How pages on WaterFiltrationMaintenance.com are written, sourced, checked, dated and updated, and how we keep them free from sellers.',
 '/corrections': 'Found a mistake? How to report an error to WaterFiltrationMaintenance.com, how we prioritize it and where corrections are shown.',
 '/terms': 'Terms of use for WaterFiltrationMaintenance.com: acceptable use, the nature of our estimates, external links and limitations.',
 '/costs/septic-tank-replacement-cost': 'Septic tank repair costs from $150 (lid) to $4,250 (lateral line). A new tank costs about $3,000–$10,000. See costs by part and problem.',
}
T = {
 '/costs/well-pump-replacement-cost': 'Well Pump Replacement Cost: Published Price Ranges',
 '/maintenance/outdoor-faucets-hose-bibs': 'Outdoor Faucet (Spigot) Repair & Frost-Free Hose Bibbs',
 '/problems/reverse-osmosis-problems': 'Reverse Osmosis Problems: Symptoms, Repair & Fixes',
 '/problems/water-softener-problems': 'Water Softener Problems: Causes, Checks & Fixes',
 '/well-water/low-yield-well-solutions': 'Low-Yield Well Solutions: Storage Tanks & Booster Pumps',
 '/maintenance/water-heater-size-guide': 'Water Heater Size Guide: First-Hour Rating by Household',
 '/water-filtration/refrigerator-water-filter-by-brand': 'Refrigerator Water Filter by Brand: Find the Right Number',
 '/water-filtration/rent-vs-buy-water-softener': 'Water Softener Rental vs Buying: Cost Comparison',
 '/treatment/sediment-filtration': 'Sediment Filters for Well & City Water: Micron Guide',
}
_L = 'Semrush US — All Keywords Final (2,230), supplied by owner'
K = {  # url: (main keyword, volume, KD). Two pages must not chase the same phrase. None = not in the supplied keyword list
 '/well-water/low-yield-well-solutions': ('low yield well', None, None),
 '/maintenance/water-heater-size-guide': ('40 gallon hot water heater', 3600, 24),
 '/water-filtration/faucet-mount-water-filters': ('water faucet filter', 1000, 29),
 '/water-quality/arsenic-in-water': ('arsenic in well water', None, None),
 '/problems/water-softener-problems': ('water softener problems', None, None),
 '/water-filtration/refrigerator-water-filter-by-brand': ('refrigerator water filter', 12100, 6),
 '/reviews': ('water filter buying guide', None, None),
}
US = {'enquiries': 'inquiries', 'enquiry': 'inquiry', 'licence': 'license', 'discoloured': 'discolored', 'discolouration': 'discoloration', 'colour': 'color', 'coloured': 'colored', 'colours': 'colors', 'neighbours': 'neighbors', 'neighbour': 'neighbor', 'judgement': 'judgment', 'behaviour': 'behavior',
      'organisations': 'organizations', 'mould': 'mold', 'tyre': 'tire', 'programme': 'program', 'labelled': 'labeled'}


def main():
    p = os.path.join(ROOT, 'source', 'seo-manifest.json')
    man = json.load(open(p))
    seen = set()
    for m in man.values():
        u = m.get('url')
        if u in D:
            assert len(D[u]) <= 156, (u, len(D[u]))
            m['meta_description'] = D[u]
            seen.add(u)
        if u in T:
            assert len(T[u]) <= 62
            m['meta_title'] = T[u]
            seen.add(u)
        if u in K:
            m['primary_keyword'], m['volume'], m['kd'] = K[u]
            m['metric_source'] = _L if K[u][1] else 'not in supplied files — unverified'
    assert seen == set(D) | set(T), (set(D) | set(T)) - seen
    rx = re.compile(r'\b(' + '|'.join(sorted(US, key=len, reverse=True)) + r')\b', re.I)

    def fix(m):
        w = US[m[1].lower()]
        return w.capitalize() if m[1][0].isupper() else w
    for m in man.values():  # titles, headings and descriptions too
        for k in ('meta_title', 'meta_description', 'h1'):
            if m.get(k):
                m[k] = rx.sub(fix, m[k])
    json.dump(man, open(p, 'w'), ensure_ascii=False, indent=1)
    n = 0
    for f in glob.glob(os.path.join(ROOT, 'source', 'canvas', '*.dc.html')):
        s = open(f, encoding='utf-8').read()
        t = rx.sub(fix, s)
        if t != s:
            open(f, 'w', encoding='utf-8').write(t)
            n += 1
    print('descriptions', len(D), 'titles', len(T), 'spelling fixed in', n, 'pages')


if __name__ == '__main__':
    main()
