# Inserts guide/faq from source/new-pages/tools_guide.py into each tool's META (idempotent).
import re, json, os, importlib.util
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
spec = importlib.util.spec_from_file_location('tg', os.path.join(ROOT, 'source/new-pages/tools_guide.py'))
tg = importlib.util.module_from_spec(spec); spec.loader.exec_module(tg)
n = 0
for f, d in tg.TOOLS.items():
    p = os.path.join(ROOT, 'source/canvas', f)
    s = open(p).read()
    m = re.search(r'const META = (\{.*?\});\n', s)
    M = json.loads(m.group(1))
    M['guide'], M['faq'] = d.get('guide', []), d.get('faq', [])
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
    H['guide'], H['faq'] = d.get('guide', []), d.get('faq', [])
    s = s[:m.start(1)] + json.dumps(H, ensure_ascii=False) + s[m.end(1):]
    open(p, 'w').write(s); k += 1
print('hubs patched', k)
