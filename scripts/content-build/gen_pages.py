"""Generate TplTopic pages from data files in source/new-pages/*.py.

Each data module defines PAGES = [ {file, url, title, desc, h1, crumb, parent_label, parent_file,
active, lead, answer, blocks, faq, sources, tools, guides, proTitle, proCta, chips} ].
Writes source/canvas/<file> and upserts source/seo-manifest.json.
"""
import glob, importlib.util, json, os, html, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
SITE = 'https://waterfiltrationmaintenance.com'

WRAP = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<style>
body{{margin:0;background:#F8FAFC}}
*{{box-sizing:border-box}}
a{{color:#1F4E5F}}a:hover{{color:#0F2F3A}}
input,select,button{{font:inherit}}
</style>
</helmet>
<div style="font-family: Inter, system-ui, sans-serif; color: #1E293B; background: #F8FAFC; min-height: 100vh">
<dc-import name="SiteHeader" crumbs="Home=Main.dc.html|{parent_label}={parent_file}|{crumb}" active="{active}" hint-size="100%,160px"></dc-import>
<dc-import name="TplTopic" page="{{{{ page }}}}" hint-size="100%,2800px"></dc-import>
<dc-import name="SiteFooter" hint-size="100%,420px"></dc-import>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":3400}}}}'>
class Component extends DCLogic {{
  renderVals() {{ return {{ page: {page} }}; }}
}}
</script>
</body>
</html>
'''


def esc_attr(s):
    return html.escape(s, quote=True)


def expand(target, ex):
    import re
    path = os.path.join(ROOT, 'source', 'canvas', target)
    s = open(path, encoding='utf-8').read()
    m = re.search(r'renderVals\(\) \{ return \{ page: (\{[\s\S]*\}) \}; \}', s)
    page = json.loads(m.group(1))
    first = ex['blocks'][0].get('text')
    if any(b.get('text') == first for b in page['blocks']):
        return
    page['blocks'].extend(ex['blocks'])
    page['faq'] = page.get('faq', []) + ex.get('faq', [])
    page['sources'] = page.get('sources', []) + [x for x in ex.get('sources', []) if x not in page.get('sources', [])]
    js = json.dumps(page, ensure_ascii=False).replace('</', '<\\/')
    s = s[:m.start(1)] + js + s[m.end(1):]
    open(path, 'w', encoding='utf-8').write(s)
    print('expanded', target)


def add_image(target, img):
    import re
    path = os.path.join(ROOT, 'source', 'canvas', target)
    s = open(path, encoding='utf-8').read()
    m = re.search(r'renderVals\(\) \{ return \{ page: (\{[\s\S]*\}) \}; \}', s)
    if not m:
        print('skip (not a topic page)', target)
        return
    page = json.loads(m.group(1))
    if any(b.get('src') == img['src'] for b in page['blocks']):
        return
    h2 = [i for i, b in enumerate(page['blocks']) if b['t'] == 'h2']
    page['blocks'].insert(h2[1] if len(h2) > 1 else (h2[0] if h2 else 0), img)
    js = json.dumps(page, ensure_ascii=False).replace('</', '<\\/')
    open(path, 'w', encoding='utf-8').write(s[:m.start(1)] + js + s[m.end(1):])
    print('image', target)


def place_after(target, heading, name, alt, caption):
    """Insert an image in the section it explains: after the given h2 and the block that follows it
    (FINAL lists in source/new-pages/*.py). Re-running moves it, never duplicates it."""
    import re
    from PIL import Image
    path = os.path.join(ROOT, 'source', 'canvas', target)
    s = open(path, encoding='utf-8').read()
    m = re.search(r'renderVals\(\) \{ return \{ page: (\{[\s\S]*\}) \}; \}', s)
    page = json.loads(m.group(1))
    src = '/images/' + name + '.webp'
    page['blocks'] = [b for b in page['blocks'] if b.get('src') != src]  # re-place on every run
    idx = next((i for i, b in enumerate(page['blocks']) if b['t'] == 'h2' and b['text'] == heading), None)
    if idx is None:
        sys.exit('FINAL image: heading not found on ' + target + ': ' + heading)
    B = page['blocks']
    nxt = B[idx + 1]['t'] if idx + 1 < len(B) else 'h2'
    at = idx + 1 if nxt in ('h2', 'cta') else idx + 2
    if nxt == 'p' and B[idx + 1]['text'].rstrip().endswith(':') and at < len(B) and B[at]['t'] not in ('h2', 'cta'):
        at += 1  # keep an introducing sentence next to the list or table it introduces
    w, h = Image.open(os.path.join(ROOT, 'source', 'images', name + '.webp')).size
    page['blocks'].insert(at, {"t": "image", "src": src, "alt": alt, "caption": caption, "w": w, "h": h})
    js = json.dumps(page, ensure_ascii=False).replace('</', '<\\/')
    open(path, 'w', encoding='utf-8').write(s[:m.start(1)] + js + s[m.end(1):])


SNAP = os.path.join(ROOT, 'source', 'new-pages', '_media_snapshot.json')
SLOTS_OUT = os.path.join(ROOT, 'source', 'new-pages', '_slots.json')



def slot_block(b):
    """Image block for a slot whose file has been added; None while the file is missing."""
    if b.get('kind') == 'diagram':
        fp = os.path.join(ROOT, 'source', 'diagrams', b['name'] + '.svg')
        if not os.path.exists(fp):
            return None
        svg = open(fp, encoding='utf-8').read(4000)
        m = re.search(r'viewBox="\s*[-\d.]+[\s,]+[-\d.]+[\s,]+([\d.]+)[\s,]+([\d.]+)', svg)
        w, h = (round(float(m.group(1))), round(float(m.group(2)))) if m else (1200, 800)
        src = '/diagrams/' + b['name'] + '.svg'
        tp = os.path.join(ROOT, 'source', 'diagrams', '_titles.json')
        t = (json.load(open(tp)) if os.path.exists(tp) else {}).get(b['name'], {})
        if t.get('title'):
            return {"t": "image", "src": src, "alt": b['alt'], "caption": b.get('caption') or b['alt'], "w": w, "h": h, "title": t['title'], "subtitle": t.get('subtitle', '')}
    else:
        fp = os.path.join(ROOT, 'source', 'images', b['name'] + '.webp')
        if not os.path.exists(fp):
            return None
        from PIL import Image
        w, h = Image.open(fp).size
        src = '/images/' + b['name'] + '.webp'
    return {"t": "image", "src": src, "alt": b['alt'], "caption": b.get('caption') or b['alt'], "w": w, "h": h}


MORE = {}  # target -> {'blocks': [...], 'faq_add': [...], 'sources_add': [...]}, from source/new-pages/zzmore_*.py


def add_more(target, blocks, page, man, slots, last_h2):
    mo = MORE.get(target)
    if not mo:
        return blocks
    for a, b in mo.get('fix', []):  # corrected wording for text already on the page
        swap = lambda v: json.loads(json.dumps(v, ensure_ascii=False).replace(a, b))
        blocks = swap(blocks)
        page.update({k: swap(v) for k, v in page.items()})
    extra = []
    for b in mo.get('blocks', []):
        if b['t'] == 'slot':
            filled = slot_block(b)
            slots.append(dict(page=target, url=man[target]['url'], after=last_h2, filled=bool(filled), **{k: v for k, v in b.items() if k != 't'}))
            if filled:
                extra.append(filled)
            continue
        if b['t'] == 'h2':
            last_h2 = b['text']
        extra.append(b)
    cut = len(blocks)
    while cut and blocks[cut - 1]['t'] == 'cta':
        cut -= 1
    blocks = blocks[:cut] + extra + blocks[cut:]
    drop = set(mo.get('faq_drop', []))  # questions that repeat another one on the page
    if drop:
        page['faq'] = [x for x in page.get('faq', []) if x['q'] not in drop]
    for k in ('faq', 'sources'):
        add = [x for x in mo.get(k + '_add', []) if x not in page.get(k, [])]
        if k == 'faq':  # the same question added twice: keep the newest answer
            last = {x['q']: i for i, x in enumerate(add)}
            add = [x for i, x in enumerate(add) if last[x['q']] == i]
        if add:
            page[k] = page.get(k, []) + add
    last = {x['q'].lower(): i for i, x in enumerate(page.get('faq', []))}  # one answer per question: keep the newest
    page['faq'] = [x for i, x in enumerate(page.get('faq', [])) if last[x['q'].lower()] == i]
    return blocks


def rewrite(target, rw, man, slots):
    """Replace a topic page's content with a deeper version (source/new-pages/deep_*.py REWRITE).
    {"t": "media", "i": n} re-uses the page's original image/diagram n (snapshotted on first run).
    {"t": "slot", ...} marks where a new image or diagram will go; slots are never rendered,
    they are exported to _slots.json for the image brief."""
    import re
    path = os.path.join(ROOT, 'source', 'canvas', target)
    s = open(path, encoding='utf-8').read()
    m = re.search(r'renderVals\(\) \{ return \{ page: (\{[\s\S]*\}) \}; \}', s)
    page = json.loads(m.group(1))
    snap = json.load(open(SNAP)) if os.path.exists(SNAP) else {}
    if target not in snap:
        snap[target] = [b for b in page['blocks'] if b['t'] in ('image', 'diagram', 'photo')]
        json.dump(snap, open(SNAP, 'w'), ensure_ascii=False, indent=1)
    origf = os.path.join(ROOT, 'source', 'new-pages', '_orig_snapshot.json')
    orig = json.load(open(origf)) if os.path.exists(origf) else {}
    if target not in orig:
        orig[target] = page
        json.dump(orig, open(origf, 'w'), ensure_ascii=False, indent=1)
    o = orig[target]
    blocks, last_h2 = [], ''
    for b in rw['blocks']:
        if b['t'] == 'orig_all':
            for ob in o['blocks']:
                if ob['t'] == 'h2':
                    last_h2 = ob['text']
                blocks.append(ob)
            continue
        if b['t'] == 'orig_part':
            # original blocks before (part 0) or from (part 1) the first h2 whose text equals b['split']
            idx = next((i for i, ob in enumerate(o['blocks']) if ob['t'] == 'h2' and ob['text'] == b['split']), len(o['blocks']))
            for ob in (o['blocks'][:idx] if b['part'] == 0 else o['blocks'][idx:]):
                if b.get('sub') and ob.get('text'):
                    ob = dict(ob)
                    for old, new in b['sub']:
                        ob['text'] = ob['text'].replace(old, new)
                if ob['t'] == 'h2':
                    last_h2 = ob['text']
                blocks.append(ob)
            continue
        if b['t'] == 'media':
            if b['i'] < len(snap[target]):
                blocks.append(snap[target][b['i']])
            continue
        if b['t'] == 'slot':
            # A slot stays hidden until its file exists: source/images/<name>.webp (photo) or source/diagrams/<name>.svg (diagram).
            filled = slot_block(b)
            slots.append(dict(page=target, url=man[target]['url'], after=last_h2, filled=bool(filled), **{k: v for k, v in b.items() if k != 't'}))
            if filled:
                blocks.append(filled)
            continue
        if b['t'] == 'h2':
            last_h2 = b['text']
        blocks.append(b)
    for k in ('h1', 'lead', 'answer', 'faq', 'sources', 'tools', 'guides', 'chips', 'proTitle', 'proCta'):
        if k in rw:
            page[k] = rw[k]
    for k in ('faq', 'sources', 'guides', 'tools'):
        if k + '_add' in rw:
            page[k] = o.get(k, []) + [x for x in rw[k + '_add'] if x not in o.get(k, [])]
    page['blocks'] = add_more(target, blocks, page, man, slots, last_h2)
    js = json.dumps(page, ensure_ascii=False).replace('</', '<\\/')
    s = s[:m.start(1)] + js + s[m.end(1):]
    if rw.get('title'):
        s = re.sub(r'<title>[^<]*</title>', '<title>' + html.escape(rw['title']) + '</title>', s, 1)
    open(path, 'w', encoding='utf-8').write(s)
    e = man[target]
    if rw.get('title'): e['meta_title'] = rw['title']
    if rw.get('desc'): e['meta_description'] = rw['desc']
    if rw.get('h1'): e['h1'] = rw['h1']
    if page.get('faq'):
        sc = e.get('schema') or 'Article, BreadcrumbList'
        e['schema'] = sc if 'FAQPage' in sc else sc + ', FAQPage'


def add_links(mod):
    """Hub cards and related-guide links for new pages. Safe to run again: existing links are left alone."""
    import re
    def edit(target, fn):
        path = os.path.join(ROOT, 'source', 'canvas', target)
        s = open(path, encoding='utf-8').read()
        m = re.search(r'renderVals\(\) \{ return \{ (?:page|hub): (\{[\s\S]*\}) \}; \}', s)
        page = json.loads(m.group(1))
        if fn(page):
            js = json.dumps(page, ensure_ascii=False).replace('</', '<\\/')
            open(path, 'w', encoding='utf-8').write(s[:m.start(1)] + js + s[m.end(1):])
            print('links', target)
    def add(lst, links):
        new = [x for x in links if x['href'] not in {y['href'] for y in lst}]
        lst.extend(new)
        return bool(new)
    for target, c in getattr(mod, 'HUB_CLUSTERS', {}).items():
        def f(p, c=c):
            if any(x['h'] == c['h'] for x in p['clusters']):
                return False
            p['clusters'].append(c)
            return True
        edit(target, f)
    for target, (h, links) in getattr(mod, 'HUB_LINKS', {}).items():
        edit(target, lambda p, h=h, links=links: add(next(x for x in p['clusters'] if x['h'] == h)['links'], links))
    for target, links in getattr(mod, 'GUIDE_LINKS', {}).items():
        edit(target, lambda p, links=links: add(p.setdefault('guides', []), links))


def main():
    man_path = os.path.join(ROOT, 'source', 'seo-manifest.json')
    man = json.load(open(man_path))
    n = 0
    slots = []
    mods = []
    for f in sorted(glob.glob(os.path.join(ROOT, 'source', 'new-pages', '*.py'))):
        spec = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        mods.append(mod)
        for t, mo in getattr(mod, 'MORE', {}).items():
            MORE.setdefault(t, {'blocks': [], 'faq_add': [], 'sources_add': [], 'fix': [], 'faq_drop': []})
            gone = set(mo.get('faq_drop', []))  # also drops questions that an earlier file added
            MORE[t]['faq_add'] = [x for x in MORE[t]['faq_add'] if x['q'] not in gone]
            for k in ('blocks', 'faq_add', 'sources_add', 'fix', 'faq_drop'):
                MORE[t][k] += mo.get(k, [])
    for mod in mods:
        for target, img in getattr(mod, 'IMAGES', {}).items():
            add_image(target, img)
        for target, ex in getattr(mod, 'EXPAND', {}).items():
            expand(target, ex)
        for target, rw in getattr(mod, 'REWRITE', {}).items():
            rewrite(target, rw, man, slots)
        for p in getattr(mod, 'PAGES', []):
            page = {
                'h1': p['h1'], 'lead': p['lead'], 'answer': p['answer'],
                'chips': p.get('chips', [['info', 'Water quality guide']]), 'emergency': p.get('emergency'),
                'blocks': p['blocks'], 'faq': list(p.get('faq', [])), 'sources': list(p['sources']),
                'tools': p.get('tools', []), 'guides': p.get('guides', []),
                'proTitle': p.get('proTitle', 'Find a state-certified laboratory'),
                'proCta': p.get('proCta', 'Find a certified lab'),
            }
            man.setdefault(p['file'], {'url': p['url']})
            page['blocks'] = add_more(p['file'], list(page['blocks']), page, man, slots, '')
            js = json.dumps(page, ensure_ascii=False).replace('</', '<\\/')
            out = WRAP.format(title=html.escape(p['title']), parent_label=esc_attr(p['parent_label']),
                              parent_file=p['parent_file'], crumb=esc_attr(p['crumb']), active=p.get('active', 'quality'),
                              page=js)
            open(os.path.join(ROOT, 'source', 'canvas', p['file']), 'w', encoding='utf-8').write(out)
            man[p['file']] = {
                'url': p['url'], 'meta_title': p['title'], 'meta_description': p['desc'], 'h1': p['h1'],
                'primary_keyword': p.get('keyword', ''), 'template': p.get('template', 'Article'),
                'parent': p.get('parent_url', ''), 'schema': 'Article, BreadcrumbList, FAQPage' if p.get('faq') else 'Article, BreadcrumbList',
                'robots': 'index, follow', 'canonical': SITE + p['url'],
            }
            n += 1
    for mod in mods:
        for target, heading, name, alt, caption in getattr(mod, 'FINAL', []):
            place_after(target, heading, name, alt, caption)
    for mod in mods:
        add_links(mod)
    json.dump(man, open(man_path, 'w'), ensure_ascii=False, indent=1)
    json.dump(slots, open(SLOTS_OUT, 'w'), ensure_ascii=False, indent=1)
    print('generated', n, 'slots', len(slots))
    import subprocess
    subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), 'brief50.py'), '--place'], check=True)
    subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), 'blob_text.py')], check=True)
    subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), 'meta_polish.py')], check=True)
    subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), 'dedupe.py')], check=True)


if __name__ == '__main__':
    main()
