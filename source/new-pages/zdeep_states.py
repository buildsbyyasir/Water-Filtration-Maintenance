# Deep content for state pages, Dec 15, 2026.
# Facts live in state_facts/*.json; each fact carries its own official source. Nothing here is invented:
# a state only gets the sections its researched facts support.
import importlib.util, os, json, glob
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, TB, SLOT, Q = Z.H, Z.P, Z.UL, Z.TB, Z.SLOT, Z.Q
CHECKED = 'checked Dec 15, 2026'
SPLIT = 'Applies in every state'

FACTS = {}
for f in sorted(glob.glob(os.path.join(os.path.dirname(__file__), 'state_facts', '*.json'))):
    FACTS.update(json.load(open(f)))


def title(slug):
    return ' '.join(w if w in ('of',) else w.capitalize() for w in slug.split('-'))


def build(slug, d):
    name = title(slug)
    src = []
    def add(label, url):
        s = f'{label} — {url} ({CHECKED})'
        if s not in src:
            src.append(s)
    blocks = [{"t": "orig_part", "split": SPLIT, "part": 0, "sub": [[", hardness or groundwater figures and contractor listings", " and contractor listings"]]}]
    if d.get('testing'):
        blocks += [H(f'Private well testing in {name}'),
                   TB(['Topic', f'What {name} sources say', 'Source'], [[t, txt, lab] for t, txt, lab, _ in d['testing']])]
        for _, _, lab, url in d['testing']:
            add(lab, url)
        blocks.append(SLOT('diagram', f'{slug}-private-well-testing-steps',
                           f'How to get a private well tested in {name}: who to contact, what is tested, where to send the sample, and what to do with results',
                           f'Step flow specific to {name} using only the facts in the testing table on this page (agency names, kit pickup, what is tested). Mobile vertical.'))
    if d.get('records'):
        blocks += [H(f'Well records and rules in {name}'),
                   TB(['Topic', 'Details', 'Source'], [[t, txt, lab] for t, txt, lab, _ in d['records']])]
        for _, _, lab, url in d['records']:
            add(lab, url)
    if d.get('local'):
        blocks += [H(f'{name} well water: what to know'), UL(*d['local'])]
        for lab, url in d.get('local_src', []):
            add(lab, url)
        blocks.append(SLOT('image', f'{slug}-rural-home-private-well',
                           f'Rural home with a private well in a typical {name} landscape',
                           f'Real-looking photo: home with visible wellhead in a landscape typical of {name}. No people, no logos, no recognizable addresses.'))
    blocks.append({"t": "orig_part", "split": SPLIT, "part": 1})
    faq = []
    if d.get('testing'):
        t = d['testing'][0]
        faq.append(Q(f'Who tests private well water in {name}?', t[1]))
    if d.get('records'):
        r = d['records'][0]
        faq.append(Q(f'Where are well records kept in {name}?', r[1]))
    return dict(blocks=blocks, faq_add=faq, sources_add=src)


REWRITE = {f'state-{slug}.dc.html': build(slug, d) for slug, d in FACTS.items()}
