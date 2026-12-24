# Dec 24, 2026: all 51 state pages made deeper with published numbers, aquifers, septic rules and one section written per state.
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gap25_a import D, H, P, U, T, N, Q
from state_numbers import USE, SEP, ASN, AQ, LAW, SCHEDULE
from state_angles import A

MORE = {}
AQ_TEXT = {
 'ada': ('Ada-Vamoosa aquifer', 'Sandstone. Good water near the outcrop, saltier with depth. Do not let the driller go deeper than needed.'),
 'alaska': ('Unconsolidated-deposit aquifers', 'Sand and gravel left by rivers and ice. Good yields near rivers; permafrost can block the water. Test arsenic, iron and manganese.'),
 'bisc': ('Biscayne aquifer', 'Very open limestone close to the surface. Water moves fast, and so does pollution. Salt water pushes in from the coast.'),
 'brcarb': ('Basin and Range carbonate-rock aquifers', 'Deep limestone and dolomite under the desert ranges. Hard water, and few household wells reach it.'),
 'brfill': ('Basin and Range basin-fill aquifers', 'Sand and gravel in the valleys between dry mountains. Old water: test arsenic, fluoride, uranium and hardness.'),
 'calco': ('California Coastal Basin aquifers', 'Sand and gravel in valleys near the ocean. Watch chloride near the shore and nitrate near fields.'),
 'camb': ('Cambrian-Ordovician aquifer system', 'Deep layers of sandstone and dolomite. Steady yields, hard water, and in places radium or arsenic.'),
 'castle': ('Castle Hayne aquifer', 'Productive limestone below the coastal plain. Hard water, sometimes iron and hydrogen sulfide.'),
 'cenok': ('Central Oklahoma aquifer', 'Sandstone below the middle of the state. Deep parts can carry arsenic, chromium, selenium and uranium.'),
 'cenval': ('Central Valley aquifer system', 'Thick sand and clay below farm land. Nitrate, arsenic, uranium and old pesticides are the tests to order; the water level falls in dry years.'),
 'coast': ('Coastal lowlands aquifer system', 'Sand and clay layers toward the Gulf. Soft to moderate water, often with iron; salt comes in near the coast.'),
 'colbas': ('Columbia Plateau basaltic-rock aquifers', 'Stacked lava flows. Water sits between the flows, so depth and yield can change from lot to lot.'),
 'colfill': ('Columbia Plateau basin-fill aquifers', 'Sand and gravel on top of the lava. Easy to reach, and open to nitrate from fields.'),
 'cplat': ('Colorado Plateaus aquifers', 'Sandstone layers in dry country. Wells are often deep. Test salts, sulfate, arsenic and uranium.'),
 'denver': ('Denver Basin aquifer system', 'Four sandstone layers below the Front Range. The water is hardly refilled, so levels fall. Ask which layer your well uses.'),
 'edtr': ('Edwards-Trinity aquifer system', 'Limestone over sandstone. Hard water, and in the limestone rain and pollution travel quickly.'),
 'embay': ('Mississippi embayment aquifer system', 'Sand layers between clay. Often soft water of good quality, with iron or a low pH in places.'),
 'flor': ('Floridan aquifer system', 'Thick limestone, one of the most productive in the world. Hard water, a smell of sulfur in places, sinkholes where it is shallow.'),
 'glac': ('Glacial sand and gravel aquifers', 'Left by the ice. Good yields at small depth. Iron, manganese and hardness are common; nitrate where no clay lies on top.'),
 'hawaii': ('Volcanic-rock aquifers', 'Lava that takes in rain like a sponge. A lens of fresh water floats on salt water, so pumping too hard brings chloride.'),
 'hip': ('High Plains aquifer (Ogallala)', 'Sand and gravel below farm country. Hard water. Test nitrate every year; watch the falling level where many fields are irrigated.'),
 'inter': ('Intermediate aquifer system', 'Layers between the surface sand and the deep limestone. Used in the southwest of the state; test radium, sulfate and hardness.'),
 'jacob': ('Jacobsville aquifer', 'Old red sandstone. Small yields, and salty water in some deeper wells.'),
 'lcret': ('Lower Cretaceous aquifers (Dakota sandstone)', 'Sandstone, often deep. Water can be soft but rich in sodium, sulfate or iron.'),
 'ltert': ('Lower Tertiary aquifers', 'Sandstone and coal beds of the northern plains. Expect sodium, sulfate and iron; coal beds can add methane.'),
 'marsh': ('Marshall aquifer', 'Sandstone below glacial cover. Good yields in the south; arsenic is known in parts of the southeast.'),
 'meso': ('Early Mesozoic basin aquifers', 'Red sandstone and shale. Water in cracks, moderate yields, hard; arsenic and uranium in places.'),
 'miss': ('Mississippian aquifers', 'Limestone with some sandstone. In cave country rain reaches wells fast. Test bacteria after storms, and hardness.'),
 'mrva': ('Mississippi River Valley alluvial aquifer', 'Shallow river sand, very productive. High iron, manganese and hardness, sometimes arsenic.'),
 'nacp': ('Northern Atlantic Coastal Plain aquifer system', 'Sand layers with clay between them. Shallow sand is acid and open to nitrate; deeper layers carry iron, and salt near the shore.'),
 'necarb': ('Carbonate-rock aquifers of New York and New England', 'Marble and limestone in valleys. Better yields than granite, and hard water.'),
 'necry': ('Crystalline-rock aquifers of New York and New England', 'Granite and similar rock. All water comes through cracks. Test arsenic, uranium, radon and pH.'),
 'nrm': ('Northern Rocky Mountains basin aquifers', 'Sand and gravel in mountain valleys. Good yields. Test nitrate near septic systems and arsenic near old mines.'),
 'nysand': ('New York sandstone aquifers', 'Sandstone near the northern border and Lake Ontario. Moderate yields; hardness and iron vary.'),
 'ordo': ('Ordovician aquifers', 'Limestone with shale. Shallow wells, small yields; deeper water can be salty or smell of sulfur.'),
 'ozark': ('Ozark Plateaus aquifer system', 'Dolomite and limestone with caves and springs. Hard water. Shallow wells react to rain, deep cased wells far less.'),
 'paleo': ('Paleozoic aquifers', 'Limestone around the mountains. Large yields where it is broken, hard water, very deep out on the plains.'),
 'pecos': ('Pecos River Basin alluvial aquifer', 'River sand and gravel in dry country. Salty in many places: test dissolved solids and sulfate.'),
 'penn': ('Pennsylvanian aquifers', 'Sandstone, shale and coal. Small yields. Iron, manganese, sulfur smell and methane are the things to check.'),
 'pied': ('Piedmont and Blue Ridge crystalline-rock aquifers', 'Hard rock below red clay. Yield depends on cracks. Soft, acid water that can take copper and lead from pipes; radon and uranium in places.'),
 'pnfill': ('Pacific Northwest basin-fill aquifers', 'Sand, gravel and volcanic sediment in valleys. Test arsenic, and nitrate where the ground is farmed.'),
 'pnvol': ('Pacific Northwest volcanic-rock aquifers', 'Lava and ash. Yields run from very small to very large within a few miles. Look at the logs of neighbors.'),
 'puget': ('Puget Sound aquifer system', 'Glacial sand and gravel around the Sound. Good water in general; iron and manganese, and salt on islands and shores.'),
 'riog': ('Rio Grande aquifer system', 'Deep basin sand along the river. Arsenic and fluoride are well known here; salts rise toward the south.'),
 'roswell': ('Roswell Basin aquifer system', 'Limestone below river sediment, with artesian wells. Hard water, and salt on the east side.'),
 'rush': ('Rush Springs aquifer', 'Sandstone. Good yields; hardness, and nitrate in farm areas.'),
 'secp': ('Southeastern Coastal Plain aquifer system', 'Sand layers from the fall line to the coast. Often soft and acid near the top, which attacks copper pipe; iron in places.'),
 'sildev': ('Silurian-Devonian aquifers', 'Limestone and dolomite. Good yields and very hard water. Thin soil on top means a risk of bacteria and nitrate.'),
 'snbas': ('Snake River Plain basaltic-rock aquifers', 'Young lava with large yields. Water travels quickly, so test nitrate and bacteria.'),
 'snfill': ('Snake River Plain basin-fill aquifers', 'Sand and clay in the western plain. Arsenic, uranium and nitrate are the tests to order.'),
 'snvol': ('Southern Nevada volcanic-rock aquifers', 'Ash and lava, mostly deep and below land without homes.'),
 'surf': ('Surficial aquifer system', 'Shallow sand, a few steps below the lawn. Easy to reach and easy to pollute. Iron stains, low pH, bacteria.'),
 'txup': ('Texas coastal uplands aquifer system', 'Sand layers such as the Carrizo-Wilcox. Good yields, often with iron; sodium rises with depth.'),
 'ucret': ('Upper Cretaceous aquifers', 'Sandstone of the northern plains. Small yields; sodium and dissolved solids are often high.'),
 'upcarb': ('Upper carbonate aquifer', 'Limestone near the surface in the southeast, with sinkholes. Nitrate and bacteria after rain.'),
 'valley': ('Valley and Ridge aquifers', 'Folded limestone, sandstone and shale. Limestone valleys give much hard water, the ridges little.'),
 'willam': ('Willamette Lowland basin-fill aquifers', 'Valley sand and gravel. Good yields; nitrate, arsenic and iron in places.'),
}
AQ_TEXT['mrva_'] = AQ_TEXT['mrva']
ROCK = {'necry', 'pied', 'meso'}
COAL = {'penn', 'ltert'}
LIME = {'miss', 'sildev', 'flor', 'ozark', 'edtr', 'valley', 'necarb', 'castle', 'bisc', 'ordo', 'upcarb', 'paleo', 'camb'}
SAND = {'glac', 'surf', 'hip', 'colfill', 'nacp', 'cenval', 'mrva', 'nrm', 'willam', 'calco'}
SALT = {'coast', 'nacp', 'calco', 'hawaii', 'bisc', 'puget'}
ACID = {'pied', 'secp', 'necry', 'surf', 'nacp'}
NEI = {}
for l in '''alabama:mississippi,tennessee,georgia,florida
alaska:washington,oregon,idaho,montana
arizona:california,nevada,utah,new-mexico
arkansas:missouri,tennessee,louisiana,oklahoma
california:oregon,nevada,arizona
colorado:wyoming,nebraska,kansas,new-mexico
connecticut:massachusetts,rhode-island,new-york
delaware:maryland,pennsylvania,new-jersey
district-of-columbia:maryland,virginia
florida:georgia,alabama,south-carolina
georgia:florida,alabama,tennessee,south-carolina
hawaii:california,oregon,washington
idaho:montana,wyoming,utah,oregon
illinois:wisconsin,indiana,missouri,iowa
indiana:michigan,ohio,kentucky,illinois
iowa:minnesota,wisconsin,missouri,nebraska
kansas:nebraska,missouri,oklahoma,colorado
kentucky:ohio,west-virginia,tennessee,indiana
louisiana:texas,arkansas,mississippi
maine:new-hampshire,vermont,massachusetts
maryland:pennsylvania,delaware,virginia,west-virginia
massachusetts:new-hampshire,vermont,connecticut,rhode-island
michigan:wisconsin,indiana,ohio
minnesota:wisconsin,iowa,north-dakota,south-dakota
mississippi:alabama,tennessee,louisiana,arkansas
missouri:iowa,illinois,arkansas,kansas
montana:idaho,wyoming,north-dakota,south-dakota
nebraska:south-dakota,iowa,kansas,colorado
nevada:california,utah,arizona,idaho
new-hampshire:maine,vermont,massachusetts
new-jersey:new-york,pennsylvania,delaware
new-mexico:arizona,colorado,texas,oklahoma
new-york:vermont,pennsylvania,new-jersey,connecticut
north-carolina:virginia,tennessee,south-carolina,georgia
north-dakota:minnesota,south-dakota,montana
ohio:michigan,pennsylvania,west-virginia,indiana
oklahoma:kansas,arkansas,texas,new-mexico
oregon:washington,idaho,california,nevada
pennsylvania:new-york,new-jersey,ohio,west-virginia
rhode-island:connecticut,massachusetts,new-hampshire
south-carolina:north-carolina,georgia,florida
south-dakota:north-dakota,nebraska,minnesota,montana
tennessee:kentucky,north-carolina,alabama,georgia
texas:oklahoma,louisiana,new-mexico,arkansas
utah:nevada,idaho,wyoming,colorado
vermont:new-hampshire,new-york,massachusetts
virginia:west-virginia,north-carolina,maryland,tennessee
washington:oregon,idaho,montana
west-virginia:virginia,ohio,pennsylvania,kentucky
wisconsin:minnesota,michigan,iowa,illinois
wyoming:montana,colorado,south-dakota,utah'''.split('\n'):
    a, b = l.split(':'); NEI[a] = b.split(',')


def pick(s, i, *opts): return opts[(sorted(A).index(s) * 7 + i * 3) % len(opts)]


def nm(s): return ' '.join(w if w == 'of' else w.capitalize() for w in s.split('-'))
def the(s): return 'the District' if s == 'district-of-columbia' else nm(s)


def people(k):
    if k >= 1000: return f'{k / 1000:.2f}'.rstrip('0').rstrip('.') + ' million'
    return f'{round(k):,},000'


def r1000(n): return f'{int(round(n, -3)):,}' if n >= 1000 else 'under 1,000'


def rank(d, s, f):
    order = sorted((k for k in d if k != 'district-of-columbia'), key=lambda k: -f(d[k]))
    v = f(d[s]); return 1 + sum(1 for k in order if f(d[k]) > v)


def nth(n): return {1: 'first', 2: 'second', 3: 'third', 4: 'fourth', 5: 'fifth'}.get(n, f'{n}th' if n % 10 not in (1, 2, 3) or n in (11, 12, 13) else f'{n}{["st", "nd", "rd"][n % 10 - 1]}')


def pc(x): return f'{x:g} percent'


def numbers(s):
    n = the(s); k, share, gal = USE[s]; h, sp = SEP[s]
    rows = [['People on their own supply', f'About {people(k)} ({share} percent)' if k else 'None counted', 'About 42.5 million (13 percent)'],
            ['Water used at home, per person a day', f'About {gal} gallons', 'About 82 gallons'],
            ['Homes on a septic tank or cesspool, 1990', f'About {r1000(h) if h >= 1000 else h} ({sp:g} percent)', 'About 24.7 million (24.1 percent)']]
    if s in ASN: rows.append(['People on domestic wells likely above the arsenic limit', f'About {r1000(ASN[s][1])} ({ASN[s][0]:g} percent of them)', 'About 2.1 million'])
    o = [H(f'{n[0].upper() + n[1:]} in numbers' if s == 'district-of-columbia' else f'{n} well and septic numbers'), T(['What was counted', n if s != 'district-of-columbia' else 'District', 'United States'], *rows)]
    if s == 'district-of-columbia':
        o.append(P(f'The average resident uses {gal} gallons a day at home, less than in the country as a whole, because most homes are apartments and row houses without large lawns.'))
        return o
    r = rank(USE, s, lambda v: v[1]); rs = rank(SEP, s, lambda v: v[1])
    a = (f'Own wells and springs are part of daily life in {n}: ' if share >= 24 else f'In {n} most people get a water bill, yet ' if share <= 9 else f'{n} sits near the middle. ')
    b = (f'about one person in {round(100 / share)} has a private supply. ' if share <= 40 else 'about half of the people have a private supply. ')
    if a.endswith('. '): b = b[0].upper() + b[1:]
    t = a + b + f'By share, the state ranks {nth(r)} among the 50 states. '
    t += (f'For septic systems it ranks {nth(rs)}. ' if abs(r - rs) > 3 else f'For septic systems the rank is similar, {nth(rs)}. ')
    if gal >= 120: t += f'Home use is high, {gal} gallons a day per person, and in dry states most of the extra goes to lawns and gardens. '
    elif gal <= 60: t += f'Home use is low, only {gal} gallons a day per person, so a well with a small yield is enough for many families. '
    o.append(P(t + pick(s, 1, 'The numbers for water are from 2015. The septic count is from 1990, because the census has not asked every home since then.',
        'Mind the dates: 2015 for water, 1990 for septic systems. After 1990 the census stopped asking every home about sewage.',
        'USGS published the water figures for 2015. For septic systems there is nothing newer than 1990 that covers every state in the same way.',
        'Both counts have a date. Water use is for 2015, and the septic question was last asked of every home in 1990.')))
    return o


def neighbors(s):
    n = the(s); L = [s] + NEI[s]
    rows = [[nm(x), f'{USE[x][1]}%', f'{SEP[x][1]:g}%', f'{ASN[x][0]:g}%' if x in ASN else 'Not modeled'] for x in L]
    best = max(L, key=lambda x: USE[x][1])
    if s in ('alaska', 'hawaii'): lead = f'{n} has no neighbor on the map, so here are states on the Pacific side for comparison.'
    elif s == 'district-of-columbia': lead = 'A few miles away the picture changes. Many homes in the suburbs of Maryland and Virginia have a well and a septic system.'
    elif best == s: lead = f'{n} has the largest share of private supplies in its neighborhood. If you move in from next door, a well may be new to you.'
    else: lead = f'{pick(s, 5, 'Rules and water change at the state line.', 'It helps to look over the border.', 'Next door the picture can be different.')} {nm(best)} has the largest share of private supplies in this group, {USE[best][1]} percent.'
    return [H(f'{nm(s)} and its neighbors' if s not in ('alaska', 'hawaii') else f'{n} compared with other states'), P(lead),
            D(f'{s}-private-water-share', f'Bar chart of the share of people with their own water supply in {nm(s)}, nearby states and the United States', f'Share of people with their own water supply, 2015. Source: U.S. Geological Survey.'),
            T(['State', 'Own water supply, 2015', 'Septic or cesspool, 1990', 'Wells: arsenic above limit'], *rows)]


def ground(s):
    n = the(s); aq = AQ[s][:5]
    lead = {1: f'USGS maps one main aquifer here.'}.get(len(aq), pick(s, 2, f'An aquifer is rock or sand that holds water. USGS maps these large ones in {n}. Yours decides how deep the well is and what is in the water.',
        f'The layer that feeds a well decides about yield, hardness and most natural problems. These are the largest ones that USGS maps in {n}.',
        f'Two wells in {n} can give very different water, because they stand in different layers. USGS lists these as the largest.',
        f'Before you order a test or a filter, find out which layer your well uses. In {n} it is probably one of these.'))
    o = [H(f'What is under your well in {n}?' if s != 'district-of-columbia' else 'What is under the District?'), P(lead),
         T(['Aquifer', 'Square miles', 'What it usually means for a well'], *[[AQ_TEXT[k][0], f'{a:,}', AQ_TEXT[k][1]] for k, a in aq])]
    big = AQ_TEXT[aq[0][0]][0]
    if len(aq) > 1:
        low = big[0].lower() + big[1:] if big.split()[0] in ('Glacial', 'Crystalline-rock', 'Carbonate-rock', 'Volcanic-rock') else big
        if s == 'district-of-columbia': o.append(P('The line between the two runs through the city. East of it lie sand and clay, west of it hard rock. For city water this does not matter. For a geothermal well or a wet basement it does.'))
        else: o.append(P(f'By mapped area, the {low} come{"" if "aquifers" in low else "s"} first. ' + pick(s, 3, 'Layers can lie on top of each other, so the areas can add up to more than the state. Your well log names the one that your well really uses.',
            'The areas overlap, because one layer can lie above another. A deep well may pass two of them. The log shows where yours takes its water.',
            'Large parts of a state can also have small local aquifers only, and these are not in the table. Look at your well log for the layer and the depth.',
            'A map cannot tell you which layer your own well reaches, since they are stacked. The driller wrote it on the well log.')))
    return o


def tests(s):
    n = the(s); ks = [k for k, _ in AQ[s]]; rows = []
    if s == 'district-of-columbia':
        return [H('Which tests make sense in the District?'), T(['Test', 'Why here', 'EPA number'], ['Lead', 'Old service lines, solder and brass faucets', 'Goal is zero'], ['Copper', 'New or corroded copper pipe', 'Action level 1.3 mg/L'], ['Chlorine and chloramine', 'Taste, fish tanks, home dialysis', 'Limit 4 mg/L'], ['Bacteria', 'Only after work on the pipes or a boil notice', 'No E. coli'])]
    rows.append(['Coliform and E. coli, every year', 'Every well. They show that surface water finds a way in', 'None'])
    rows.append(['Nitrate, every year', {'nebraska': '24 percent of tested private wells were above the limit', 'hawaii': 'Farm land and cesspools'}.get(s, 'Shallow sand and gravel is open to fertilizer and septic water' if set(ks) & SAND else 'Fertilizer, animals and septic systems nearby'), '10 mg/L'])
    if s in ASN:
        p, c = ASN[s]
        rows.append(['Arsenic', f'{"High share" if p >= 7 else "Medium share" if p >= 3 else "Low share, but not zero"}: about {r1000(c)} people in the national model', '10 µg/L' if s not in ('new-hampshire', 'new-jersey') else '10 µg/L; the state limit is 5'])
    else: rows.append(['Arsenic', 'Naturally high in parts of the state' if s == 'alaska' else 'At least once, for a first look', '10 µg/L'])
    if set(ks) & ROCK: rows.append(['Uranium and radon', 'Wells in granite and similar rock', 'Uranium 30 µg/L; radon has no federal limit in water'])
    elif set(ks) & {'brfill', 'cplat', 'riog', 'cenval', 'snfill', 'hip', 'cenok'}: rows.append(['Uranium', 'Known in dry western basins and sandstone', '30 µg/L'])
    if set(ks) & COAL: rows.append(['Iron, manganese, sulfate, methane', 'Wells in layers with coal and shale', 'Iron 0.3, manganese 0.05 mg/L (taste and stains)'])
    elif set(ks) & {'glac', 'mrva', 'embay', 'surf', 'alaska', 'coast', 'puget'}: rows.append(['Iron and manganese', 'Common in sand and gravel wells', '0.3 and 0.05 mg/L (taste and stains)'])
    if set(ks) & LIME: rows.append(['Hardness', 'Limestone and dolomite make hard water', 'No limit; softeners are set by it'])
    if set(ks) & SALT and s not in ('pennsylvania', 'alabama', 'mississippi'): rows.append(['Chloride and sodium', 'Salt water near the coast', 'Chloride 250 mg/L (taste)'])
    if set(ks) & ACID: rows.append(['pH, lead and copper', 'Soft, acid water takes metal from pipes', 'Lead goal is zero; copper 1.3 mg/L'])
    return [H(f'Which tests make sense in {n}?'), T(['Test', 'Why here', 'EPA number'], *rows)]


def law(s):
    n = the(s)
    if s not in LAW: return []
    k, txt, office, cite = LAW[s]
    title = {'R': f'A septic inspection is part of the sale in {n}', 'F': f'{n} will ask for a septic inspection at the sale', 'C': f'Cesspools and home sales in {n}', 'X': f'Septic systems and home sales in {n}'}.get(k, f'Selling a house with a septic system in {n}')
    rows = [['Inspection at the sale?', txt], ['Who to call', office], ['Rule to look up', cite]]
    if s in SCHEDULE: rows.append(['Between sales', 'The state sets a schedule for inspection or pumping. Ask the office which one fits your system'])
    note = {'R': N('Order it early.', 'If the system fails, the repair has to be planned, permitted and paid for. That takes weeks. An inspection before you list the house keeps the closing date safe.', 'warn'),
            'F': N('Use the time.', 'An inspection now, without pressure, costs the same and leaves you a season for repairs.', 'info'),
            'X': N('You may still agree on one.', 'The law limits what a county can order. A buyer can always make an inspection a condition of the offer.', 'info')}.get(k, pick(s, 4, N('No order does not mean no need.', 'Make a septic inspection a condition of the offer, with pumping, and ask for the permit drawing. It is the cheapest look into the ground you will get.', 'info'),
        N('Write it into the offer.', 'Ask for an inspection by someone the seller did not choose, with the tank open and pumped. Ask for the permit and the last pumping receipt.', 'info'),
        N('Buyer, ask three things.', 'Where are the tank and the field? When was it pumped last? Is there a permit for the number of bedrooms? If one answer is missing, order an inspection.', 'info'),
        N('A new tank and field cost far more than an inspection.', 'Have the system checked before you sign, or keep the right to step back if it fails.', 'info')))
    return [H(title), T(['Question', f'{n}'], *rows), note]


KEY = {'arkansas': 'It does not look for minerals', 'new-york': 'Yet more than a million homes', 'hawaii': 'Roof, gutters, first water', 'maryland': 'On the Eastern Shore', 'new-hampshire': 'The state reports about one well in five',
       'nevada': 'That is one reason why arsenic', 'district-of-columbia': 'If the building is old, test', 'idaho': 'If arsenic or nitrate stands out', 'north-carolina': 'An older well may never', 'texas': 'Then look in the Submitted Drillers Reports'}


def key(t, start=None):
    """Marks the first full sentence of a paragraph that says something on its own; TplTopic shows it in yellow."""
    for x in re.split(r'(?<=[.!?])\s+(?=[A-Z0-9“$])', t):
        if start and x.startswith(start): return t.replace(x, '⟦' + x + '⟧', 1)
        if not start and 45 <= len(x) <= 190 and x[-1] == '.' and not re.match(r'(So|This|That|These|They|It|Both|If you do|Put|Ask|Then) ', x): return t.replace(x, '⟦' + x + '⟧', 1)
    return t


def angle(s):
    h, ps = A[s][0], [A[s][1], *A[s][2:]]
    i = next((i for i, x in enumerate(ps) if s in KEY and KEY[s] in x), 0)
    ps[i] = key(ps[i], KEY.get(s))
    return [H(h), *[P(x) for x in ps]]


SALEWELL = {'louisiana': 'Private wells do not have to be tested at a sale; lenders may ask for it.', 'minnesota': 'The seller must disclose the location and status of wells (Minn. Stat. § 103I.235), and some counties order a test.',
 'new-jersey': 'The well has to be tested under the Private Well Testing Act.', 'oregon': 'The seller must test the well for arsenic, nitrate and total coliform after accepting an offer (ORS 448.271).',
 'rhode-island': 'A private well has to be tested, and the buyer gets a ten-day test period.', 'virginia': 'The state does not order a well test; localities and lenders may.', 'wisconsin': 'The state does not order a well inspection or water test.',
 'florida': 'The state does not order a well test.', 'oklahoma': 'No state rule orders a well test, though most lenders want one.', 'tennessee': 'The state does not order a well test; a lender may.',
 'new-hampshire': 'There is no statewide well test rule; some towns have one.', 'massachusetts': 'Well tests are set by the local Board of Health.', 'nevada': 'If a lender wants a well test, a lab certified by the state must do it.', 'washington': 'The county or the lender may ask for a well test.'}


def faq(s):
    n = the(s); N_ = nm(s); k, share, gal = USE[s]; h, sp = SEP[s]; ks = AQ[s]
    if s == 'district-of-columbia':
        return Q(('Do any homes in Washington, DC have a private well?', 'USGS counted no household on its own supply in 2015. Homes get city water from DC Water.'), ('How do I know if my DC home has a lead pipe?', 'Look up the address in the service line map of DC Water, or have a plumber look where the pipe enters the house. Test the first water of the morning.'), ('Are there septic systems in Washington, DC?', 'Hardly any. The 1990 census found about 575 homes on a septic tank or cesspool, 0.2 percent.'))
    q = [(f'How many people in {N_} have a private well?', f'About {people(k)} people, or {share} percent, had their own water supply in 2015, nearly all of them from wells. The number comes from the U.S. Geological Survey.')]
    if s == 'hawaii': q[0] = (q[0][0], 'About 56,000 people, or 4 percent, had their own water supply in 2015. In Hawaii that includes homes that catch rain from the roof.')
    if s in ASN:
        p, c = ASN[s]
        q.append((f'Is there arsenic in {N_} well water?', f'In some wells, yes. A national model by USGS and CDC puts about {p:g} percent of the people on domestic wells in {N_} above 10 µg/L, some {r1000(c)} people. Only a lab test shows whether your well is one of them.'))
    q.append((f'How many homes in {N_} have a septic system?', f'The last full count, in 1990, found {r1000(h)} homes with a septic tank or cesspool, {sp:g} percent. The census no longer asks every home, so newer state numbers are estimates.'))
    b = AQ_TEXT[ks[0][0]][0]
    names = [AQ_TEXT[x][0] for x, _ in ks[:3]]
    q.append((f'Where does well water in {N_} come from?', ('From the volcanic rock of the islands.' if s == 'hawaii' else 'From sand and gravel along rivers and in basins, and from cracks in the rock.' if s == 'alaska' else f'The largest mapped sources are the {names[0]}' + (f', the {names[1]}' if len(names) > 2 else '') + f' and the {names[-1]}. Many wells use smaller local layers.')))
    kd, txt, office, cite = LAW[s]
    q.append((f'Is a well test or septic inspection required when selling a home in {N_}?', ('Septic: ' + txt + ' ' + ('Well: ' + SALEWELL[s] if s in SALEWELL else 'Well: we found no statewide test rule for sales. Ask the lender and the county.'))))
    return Q(*q)


SRC = ['U.S. Geological Survey — Circular 1441, Domestic water withdrawals and deliveries by state, 2015 (checked Dec 24, 2026)',
       'U.S. Census Bureau — Historical Census of Housing Tables: Sewage Disposal, 1990 (checked Dec 24, 2026)',
       'U.S. Geological Survey — National Ground-Water Monitoring Network, principal aquifers by state, 2027 table (checked Dec 24, 2026)']
ASRC = 'Ayotte and others, 2017 — Estimating the High-Arsenic Domestic-Well Population in the Conterminous United States, Environmental Science & Technology (USGS, CDC)'
EXTRA = {
 'hawaii': [H('Cesspool, septic tank or sewer?'), P('Ask this before you buy, because a cesspool gives untreated waste to the ground. In 2026 the state created a loan fund for owners who replace one (Act 204). The island office of the Department of Health can tell you what is on file for the address, and what a new system would need on a small or rocky lot.')],
 'alaska': [H('Cold ground, long roads'), P('Plan a sample like a trip. Bacteria bottles must stay cool, must not freeze, and have to reach the lab in time. Call the lab first and ask for its hours and the last flight or mail day. For the well itself, ask how the pipe is kept from freezing, and what happens in a long power cut.')],
 'district-of-columbia': [H('A yearly routine for a city home'), U('Read the water quality report of DC Water once a year.', 'Clean the screens of all faucets. Bits of lead solder collect there.', 'Use cold water for cooking and drinking.', 'After work in the street, let the cold tap run until it is clear.', 'Change the filter by date.')],
}
for s in A:
    a, nu, nb, g, t, l = angle(s), numbers(s), neighbors(s), ground(s), tests(s), law(s)
    kind = LAW[s][0] if s in LAW else ''
    order = [nu, a, l, g, t, nb] if kind in ('R', 'F', 'C') else [a, nu, g, t, nb, l] if USE[s][1] >= 20 else [nu, g, a, t, l, nb] if USE[s][1] <= 9 else [a, g, t, nu, l, nb]
    old = f'Is a well test or septic inspection required when selling a home in {nm(s)}?'
    MORE[f'state-{s}.dc.html'] = {'blocks': [b for part in order for b in part] + EXTRA.get(s, []), 'faq_add': faq(s), 'faq_drop': [old] if s in LAW else [],
                                  'sources_add': SRC + ([ASRC] if s in ASN else []) + ([f'{LAW[s][3]} — rule for {nm(s)}; summary in Septic Fixes, Septic Laws by State, 2026 (checked Dec 24, 2026)'] if s in LAW else [])}
