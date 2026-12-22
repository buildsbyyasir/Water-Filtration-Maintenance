"""Draw one data infographic per contaminant page: source -> EPA limit -> treatment that works."""
import os, textwrap, html
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'source', 'diagrams')
NAVY, BLUE, TEAL, INK, MUTED, LINE, OK, NO = '#0C2C55', '#1F6FB2', '#1F4E5F', '#1E293B', '#475569', '#CBD5E1', '#15803D', '#B91C1C'

def lines(t, n): return textwrap.wrap(t, n)
def esc(t): return html.escape(t, quote=False)

ICON = {
 'source': '<path d="M0,-34 C14,-14 24,0 24,12 A24,24 0 0 1 -24,12 C-24,0 -14,-14 0,-34Z" fill="none" stroke="{c}" stroke-width="4"/><path d="M-10,10 a10,10 0 0 0 10,10" fill="none" stroke="{c}" stroke-width="3"/>',
 'limit': '<circle r="30" fill="none" stroke="{c}" stroke-width="4"/><path d="M-20,12 A24,24 0 1 1 20,12" fill="none" stroke="{c}" stroke-width="3"/><line x1="0" y1="4" x2="14" y2="-14" stroke="{c}" stroke-width="4" stroke-linecap="round"/><circle r="4" cy="4" fill="{c}"/>',
 'treat': '<rect x="-18" y="-32" width="36" height="58" rx="8" fill="none" stroke="{c}" stroke-width="4"/><line x1="-18" y1="-14" x2="18" y2="-14" stroke="{c}" stroke-width="3"/><line x1="-18" y1="8" x2="18" y2="8" stroke="{c}" stroke-width="3"/><line x1="0" y1="26" x2="0" y2="38" stroke="{c}" stroke-width="4"/>',
}

def card(x, title, icon, color, body):
    s = [f'<g transform="translate({x},120)">',
         f'<rect width="352" height="396" rx="18" fill="#FFFFFF" stroke="{LINE}" stroke-width="2"/>',
         f'<g transform="translate(52,62)">{ICON[icon].format(c=color)}</g>',
         f'<text x="100" y="70" font-size="21.5" font-weight="800" fill="{INK}">{esc(title)}</text>']
    s += body
    s.append('</g>')
    return s

def draw(slug, title, source, limit_big, limit_small, works, notwork):
    W, H = 1200, 546
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t" font-family="Inter, Arial, sans-serif">',
         f'<title id="t">{esc(title)}: where it comes from, the EPA limit and treatment that works</title>',
         f'<rect width="{W}" height="{H}" fill="#F4F8FB"/>',
         f'<rect width="{W}" height="92" fill="{NAVY}"/>',
         f'<text x="40" y="58" font-size="32" font-weight="800" fill="#FFFFFF">{esc(title)}</text>',
         f'<text x="{W-40}" y="58" font-size="18" text-anchor="end" fill="#BAE6FD">Source: US EPA, CDC, NSF/ANSI</text>']
    body = [f'<text x="32" y="{140+i*34}" font-size="22" fill="{MUTED}">{esc(l)}</text>' for i, l in enumerate(lines(source, 26))]
    s += card(36, 'Where it comes from', 'source', TEAL, body)
    bl = lines(limit_big, 14)
    body = [f'<text x="176" y="{168+i*50}" text-anchor="middle" font-size="{42 if len(bl)==1 else 34}" font-weight="800" fill="{BLUE}">{esc(l)}</text>' for i, l in enumerate(bl)]
    y0 = 168 + len(bl) * 50 + 10
    body += [f'<text x="176" y="{y0+i*30}" text-anchor="middle" font-size="20" fill="{MUTED}">{esc(l)}</text>' for i, l in enumerate(lines(limit_small, 28))]
    s += card(424, 'Federal limit', 'limit', BLUE, body)
    body, y = [], 132
    for w in works:
        for j, l in enumerate(lines(w, 26)):
            if j == 0: body.append(f'<path d="M32,{y-8} l8,8 l14,-16" fill="none" stroke="{OK}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
            body.append(f'<text x="66" y="{y}" font-size="21" fill="{INK}">{esc(l)}</text>'); y += 28
        y += 10
    for w in notwork:
        for j, l in enumerate(lines(w, 26)):
            if j == 0: body.append(f'<path d="M34,{y-14} l14,14 M48,{y-14} l-14,14" stroke="{NO}" stroke-width="4" stroke-linecap="round"/>')
            body.append(f'<text x="66" y="{y}" font-size="21" fill="{MUTED}">{esc(l)}</text>'); y += 28
        y += 10
    s += card(812, 'What reduces it', 'treat', OK, body)
    for x in (392, 780):
        s.append(f'<path d="M{x},310 l24,0 m-10,-10 l10,10 l-10,10" fill="none" stroke="{MUTED}" stroke-width="3"/>')
    s.append('</svg>')
    open(os.path.join(OUT, slug + '.svg'), 'w').write('\n'.join(s))

DATA = [
 ('info-trihalomethanes', 'Trihalomethanes (TTHM) & HAA5', 'Chlorine reacting with natural organic matter in treated river, lake and reservoir water', 'TTHM 80 µg/L', 'HAA5 60 µg/L · running annual averages', ['Carbon filter certified NSF/ANSI 53 for VOCs', 'RO system with carbon stages', 'Whole-house carbon'], ['Boiling']),
 ('info-uranium', 'Uranium in Well Water', 'Granite and other uranium-bearing rock dissolving into groundwater', '30 µg/L', 'Health goal: zero', ['Reverse osmosis', 'Strong-base anion exchange'], ['Standard carbon filter', 'Boiling']),
 ('info-radium', 'Radium & Gross Alpha', 'Natural decay of uranium and thorium in deep aquifers', '5 pCi/L', 'Radium-226 + 228 combined · gross alpha 15 pCi/L', ['Ion-exchange softener (NSF/ANSI 44 radium claim)', 'Reverse osmosis (NSF/ANSI 58)'], ['Boiling']),
 ('info-copper', 'Copper in Drinking Water', 'Corroding copper pipe and brass fittings, worst with acidic or soft water', '1.3 mg/L', 'Action level · taste guideline 1.0 mg/L', ['Raise pH (acid neutralizer on wells)', 'Flush standing water', 'Reverse osmosis for drinking water'], ['Boiling']),
 ('info-legionella', 'Legionella in Home Plumbing', 'Bacteria multiplying in warm, still water (about 77–113 °F) and breathed in as mist', 'Treatment technique', 'Health goal: zero', ['Store hot water hot, with anti-scald valves', 'Flush unused taps and showers weekly', 'Descale showerheads and aerators'], ['Relying on a filter alone']),
 ('info-chromium', 'Chromium-6 (Hexavalent Chromium)', 'Natural volcanic rock in some aquifers; plating, tanning and industry', '100 µg/L', 'Total chromium (federal) · California chromium-6 limit 10 µg/L', ['Reverse osmosis (NSF/ANSI 58 chromium claim)', 'Strong-base anion exchange'], ['Basic pitcher carbon']),
 ('info-heavy-metals', 'Mercury, Cadmium, Barium & Selenium', 'Natural rock, mining and refining, coal ash, galvanized pipe', 'Hg 0.002 mg/L', 'Cd 0.005 · Se 0.05 · Ba 2 mg/L', ['Reverse osmosis (NSF/ANSI 58)', 'Distillation (NSF/ANSI 62)', 'Softener for barium'], ['Boiling']),
 ('info-pesticides', 'Atrazine & Farm Pesticides', 'Runoff and spills from nearby fields reaching shallow or damaged wells', '3 µg/L', 'Atrazine · simazine 4 µg/L · 2,4-D 70 µg/L', ['Carbon certified NSF/ANSI 53 for the pesticide', 'RO with carbon stages'], ['Water softener', 'Sediment filter']),
 ('info-fuel-solvents', 'Benzene, TCE & PCE', 'Leaking fuel tanks, metal degreasers and dry-cleaning fluids', '5 µg/L', 'Benzene, TCE and PCE each · vinyl chloride 2 µg/L', ['Whole-house activated carbon', 'Aeration (air stripping)', 'Point-of-use carbon (NSF/ANSI 53)'], ['Sediment filter']),
 ('info-cryptosporidium', 'Cryptosporidium & Giardia', 'Human and animal waste reaching lakes, rivers and shallow wells', 'Treatment technique', 'Health goal: zero', ['Rolling boil for 1 minute', 'Filter: absolute 1 micron or NSF 53/58 cyst', 'UV certified NSF/ANSI 55 Class A'], ['Normal chlorine levels']),
 ('info-pfas', 'PFAS: PFOA & PFOS', 'Industrial releases, firefighting foam and consumer products', '4.0 ppt', 'PFOA and PFOS each · compliance 2029 (extension to 2031 proposed)', ['Reverse osmosis (NSF/ANSI 58 PFOA/PFOS)', 'Carbon block (NSF/ANSI 53 PFOA/PFOS)'], ['Boiling', 'Unlisted pitcher filters']),
 ('info-sodium', 'Sodium & Chloride', 'Water softeners, road de-icing salt and natural deposits', '20 mg/L', 'Sodium advisory for restricted diets · chloride 250 mg/L', ['Reverse osmosis', 'Unsoftened kitchen cold tap', 'Potassium chloride in the softener'], ['Boiling']),
 ('info-sulfate', 'Sulfate in Well Water', 'Gypsum and other natural minerals; mine drainage', '250 mg/L', 'Taste guideline · health advisory 500 mg/L', ['Reverse osmosis', 'Distillation', 'Anion exchange'], ['Water softener']),
 ('info-asbestos', 'Asbestos in Drinking Water', 'Aging asbestos-cement water mains shedding fibers', '7 MFL', 'Million fibers per liter, fibers longer than 10 µm', ['Carbon block (NSF/ANSI 53 asbestos claim)', 'Reverse osmosis (NSF/ANSI 58)'], ['Boiling']),
]
for d in DATA: draw(*d)
print(len(DATA))
