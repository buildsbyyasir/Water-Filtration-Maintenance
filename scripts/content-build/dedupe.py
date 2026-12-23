"""Last content step: remove tables and questions that repeat another one on the same page.
Runs on every build, after all text files were applied, so repeated runs give the same result."""
import glob
import json, os, re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))

# file -> [(head of the table to remove, first cell of its first row)]
TABLES = {
    'bg-well-pumps': [(['Type', 'Typical use'], 'Shallow-well jet')],
    'bg-well-water-filtration': [(['Test result', 'Stage to consider'], 'Sand / sediment')],
    'filt-apartment': [(['Option', 'Install', 'Notes'], 'Pitcher or dispenser')],
    'filt-birm': [(['Clack requirement', 'Value'], 'pH')],
    'filt-commercial': [(['Use', 'Common treatment'], 'Ice machines')],
    'filt-hard-water-treatment': [(['Option', 'Removes hardness?', 'Best for'], 'Ion-exchange softener', 1)],
    'filt-rainwater-harvesting': [(['Use', 'Typical treatment'], 'Garden irrigation')],
    'filt-softener-salt': [(['Type', 'Notes'], 'Evaporated salt pellets')],
    'filt-treatment-train': [(['Stage', 'Why it goes here'], 'Sediment')],
    'home-drain-sewer-pipe-types': [(['Material', 'Where you see it', 'Typical problems'], 'PVC (white/cream)')],
    'home-gas-water-heaters': [(['Venting type', 'How', 'Notes'], 'Atmospheric')],
    'home-high-efficiency-water-heaters': [(['Type', 'How it saves', 'Consider'], 'Heat pump (hybrid) electric')],
    'home-outdoor-faucets': [(['Type', 'Notes'], 'Standard hose bib')],
    'home-portable-water-pumps': [(['Pump', 'Typical use', 'Watch for'], 'Submersible utility pump')],
    'home-recirculation-pumps': [(['Control', 'How it runs', 'Notes'], 'Continuous')],
    'home-retention-detention-ponds': [(['', 'Retention (wet) pond', 'Detention (dry) pond/basin'], 'Water most of the time')],
    'home-sewage-pumps': [(['Pump', 'Handles', 'Typical use'], 'Effluent pump')],
    'home-sewer-line-replacement': [(['Cost item (HomeAdvisor / Angi, 2025)', 'Range'], 'Sewer line replacement (typical)')],
    'home-wh-maintenance': [(['Heater', 'Hard-water task', 'Who'], 'Tank')],
    'prob-bad-water-taste': [(['Taste', 'Possible cause', 'EPA secondary level'], 'Salty')],
    'prob-water-odor': [(['Odor', 'Likely cause'], 'Rotten egg')],
    'sep-buying-a-tank': [(['Material', 'Pros', 'Cons'], 'Precast concrete')],
    'sep-tank-materials': [(['', 'Concrete', 'Polyethylene', 'Fiberglass'], 'Weight', 0), (['', 'Concrete', 'Polyethylene', 'Fiberglass'], 'Weight', 0)],
    'tr-activated-carbon': [(['Type', 'Typical use'], 'Granular activated carbon (GAC)')],
    'tr-deionization': [(['', 'DI', 'Reverse osmosis', 'Distillation'], 'Removes dissolved ions')],
    'well-2wire-3wire': [(['', '2-wire', '3-wire'], 'Starting components')],
    'well-artesian': [(['', 'Artesian (confined) well', 'Water-table well'], 'Aquifer')],
    'well-contractor': [(['Designation', 'What it shows'], 'Certified Well Driller (CWD)')],
    'well-submersible-vs-jet': [(['', 'Submersible', 'Jet pump'], 'Location')],
    'wq-distilled-di-ro': [(['', 'Distilled', 'Deionized (DI)', 'Reverse osmosis'], 'How')],
    'wq-hard-vs-soft': [(['', 'Hard water', 'Soft water'], 'Minerals')],
    'wq-hardness': [(['WQA class', 'gpg', 'mg/L'], 'Soft')],
    'wq-hardness-test-kits': [(['Method', 'Precision', 'Best for'], 'Test strips')],
    'wq-home-testers': [(['Tester', 'Measures', 'Can’t tell you'], 'TDS meter')],
    'wq-fluoride': [(['Reference', 'Level'], 'EPA MCL')],
}
QUESTIONS = {
    'brand-kinetico': ['Do Kinetico softeners need electricity?'],
    'cost-drain-field': ['How much does drain field replacement cost?'],
    'cost-hydro-jetting': ['Can hydro jetting damage pipes?'],
    'cost-pressure-tank': ['How much does a new well pressure tank cost?', 'How big a pressure tank do I need?'],
    'cost-repipe': ['How long does a whole-house repipe take?'],
    'cost-sump-pump': ['How much does it cost to replace a sump pump?'],
    'cost-tankless-water-heater': ['How much does a tankless water heater installation cost?'],
    'cost-well-inspection': ['How often should a well be inspected?'],
    'filt-acid-neutralizer': ['Will an acid neutralizer make my water hard?'],
    'filt-softener-installation': ['Can I install a softener myself?'],
    'filt-whole-house-ro': ['Does whole-house RO water damage pipes?'],
    'home-drain-cleaning-service': ['How much does drain cleaning cost?'],
    'home-sump-pump-sizing': ['What size sump pump do I need?', 'How much is a sump pump?'],
    'home-wh-expansion': ['How do I know if my expansion tank failed?'],
    'home-wh-sizes': ['Is a 50-gallon electric water heater enough?'],
    'prob-water-softener-problems': ['How long does a water softener last?'],
    'soft-service': ['How often should a softener be serviced?'],
    'tr-deionization': ['Is DI water safe to drink?'],
    'well-pump-repair': ['How much does well pump repair cost?'],
    'wq-fluoride': ['Do carbon filters remove fluoride?'],
    'wq-test-kits-vs-labs': ['How much does a lab test cost?'],
}


def main():
    nt = nq = 0
    for stem in sorted(set(TABLES) | set(QUESTIONS)):
        path = os.path.join(ROOT, 'source', 'canvas', stem + '.dc.html')
        s = open(path, encoding='utf-8').read()
        m = re.search(r'renderVals\(\) \{ return \{ page: (\{[\s\S]*\}) \}; \}', s)
        p = json.loads(m.group(1))
        B = p['blocks']
        for t in TABLES.get(stem, []):
            hit = [i for i, b in enumerate(B) if b['t'] == 'table' and b['head'] == t[0] and str(b['rows'][0][0]) == t[1]]
            k = t[2] if len(t) > 2 else 0
            if len(hit) <= k:
                continue
            i = hit[k]
            del B[i]
            nt += 1
            # a heading that is now empty goes too
            if i and B[i - 1]['t'] == 'h2' and (i == len(B) or B[i]['t'] == 'h2'):
                print('  heading removed:', stem, '|', B[i - 1]['text'])
                del B[i - 1]
        gone = set(QUESTIONS.get(stem, []))
        before = len(p.get('faq', []))
        p['faq'] = [x for x in p.get('faq', []) if x['q'] not in gone]
        nq += before - len(p['faq'])
        js = json.dumps(p, ensure_ascii=False).replace('</', '<\\/')
        open(path, 'w', encoding='utf-8').write(s[:m.start(1)] + js + s[m.end(1):])
    print('repeats removed: tables', nt, 'questions', nq)
    # A box title runs straight into its text, so it must end like a sentence.
    n = 0
    for path in glob.glob(os.path.join(ROOT, 'source', 'canvas', '*.html')):
        s = open(path, encoding='utf-8').read()
        m = re.search(r'renderVals\(\) \{ return \{ page: (\{[\s\S]*\}) \}; \}', s)
        if not m:
            continue
        p, k = json.loads(m.group(1)), 0
        for b in p.get('blocks', []):
            if b['t'] == 'callout' and b.get('title') and b['title'].rstrip()[-1] not in '.:?!':
                b['title'], k = b['title'].rstrip() + '.', k + 1
        if k:
            n += k
            js = json.dumps(p, ensure_ascii=False).replace('</', '<\\/')
            open(path, 'w', encoding='utf-8').write(s[:m.start(1)] + js + s[m.end(1):])
    print('box titles closed:', n)


if __name__ == '__main__':
    main()
