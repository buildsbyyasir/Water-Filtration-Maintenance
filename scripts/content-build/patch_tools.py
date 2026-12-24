# Inserts guide/faq from source/new-pages/tools_guide.py into each tool's META (idempotent).
import re, json, os, importlib, importlib.util
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from keypoints import mark
spec = importlib.util.spec_from_file_location('tg', os.path.join(ROOT, 'source/new-pages/tools_guide.py'))
tg = importlib.util.module_from_spec(spec); spec.loader.exec_module(tg)
def more():
    """Deeper sections from source/new-pages/tools_more_*.py: tools, hubs."""
    import glob, sys
    sys.path.insert(0, os.path.join(ROOT, 'source/new-pages'))
    T, H = {}, {}
    for f in sorted(glob.glob(os.path.join(ROOT, 'source/new-pages/tools_more_*.py'))):
        mod = importlib.import_module(os.path.basename(f)[:-3])
        for src, dst in ((getattr(mod, 'MORE', {}), T), (getattr(mod, 'HUBS', {}), H)):
            for k, v in src.items():
                d = dst.setdefault(k, dict(guide=[], faq=[], sources=[]))
                for kk in d: d[kk] = d[kk] + v.get(kk, [])
    return T, H


def merged(d, m, page=""):
    """Old sections first, then the deeper ones; one answer per question, the newest."""
    faq = d.get('faq', []) + m.get('faq', [])
    last = {q['q'].lower(): i for i, q in enumerate(faq)}
    return mark(d.get("guide", []) + m.get("guide", []), page), [q for i, q in enumerate(faq) if last[q['q'].lower()] == i]


MT, MH = more()
n = 0
for f, d in tg.TOOLS.items():
    p = os.path.join(ROOT, 'source/canvas', f)
    s = open(p).read()
    m = re.search(r'const META = (\{.*?\});\n', s)
    M = json.loads(m.group(1))
    M['guide'], M['faq'] = merged(d, MT.get(f, {}), f[:-8])
    M['sources'] = M.get('sources', []) + [x for x in MT.get(f, {}).get('sources', []) if x not in M.get('sources', [])]
    s = s[:m.start(1)] + json.dumps(M, ensure_ascii=False) + s[m.end(1):]
    open(p, 'w').write(s); n += 1
print('patched', n)

# Hubs: patch guide/faq into renderVals hub JSON
spec = importlib.util.spec_from_file_location('hg', os.path.join(ROOT, 'source/new-pages/hubs_guide.py'))
hg = importlib.util.module_from_spec(spec); spec.loader.exec_module(hg)
k = 0
for f, d in hg.HUBS.items():
    p = os.path.join(ROOT, 'source/canvas', f)
    s = open(p).read()
    m = re.search(r'renderVals\(\) \{ return \{ hub: (\{.*\}) \}; \}', s, re.S)
    H = json.loads(m.group(1))
    H['guide'], H['faq'] = merged(d, MH.get(f, {}), f[:-8])
    s = s[:m.start(1)] + json.dumps(H, ensure_ascii=False) + s[m.end(1):]
    open(p, 'w').write(s); k += 1
print('hubs patched', k)
