"""Writes the 50 brief images as SEO-named WebP files (1536 px and 768 px) and places them on their pages.
Run once after adding new brief images:  python3 scripts/content-build/brief50.py <folder-with-jpgs>
After gen_pages.py regenerates pages, re-place them:  python3 scripts/content-build/brief50.py --place"""
import importlib.util, json, os, re, sys
from PIL import Image, ImageChops

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
spec = importlib.util.spec_from_file_location('b', os.path.join(ROOT, 'source', 'new-pages', 'brief50_images.py'))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
SRC = sys.argv[1]
OUT = os.path.join(ROOT, 'source', 'images')
sizes = {}

def trim(im):
    """Crop wide white margins from flat diagrams, keeping a small border."""
    bg = Image.new('RGB', im.size, (255, 255, 255))
    bbox = ImageChops.difference(im, bg).point(lambda x: 255 if x > 18 else 0).convert('L').getbbox()
    if not bbox: return im
    pad = int(0.04 * im.width)
    box = (max(0, bbox[0] - pad), max(0, bbox[1] - pad), min(im.width, bbox[2] + pad), min(im.height, bbox[3] + pad))
    return im.crop(box) if (box[2]-box[0])*(box[3]-box[1]) < 0.9 * im.width * im.height else im

for brief, slug, *_ in m.B + m.HUBS:
    if slug in sizes: continue
    if SRC == '--place':  # files already written: only re-place them on the pages
        sizes[slug] = Image.open(os.path.join(OUT, slug + '.webp')).size; continue
    im = Image.open(os.path.join(SRC, brief + '.jpg')).convert('RGB')
    if brief.startswith('b'): im = trim(im)
    w = min(1536, im.width); big = im.resize((w, round(w * im.height / im.width)), Image.LANCZOS) if im.width != w else im
    big.save(os.path.join(OUT, slug + '.webp'), 'WEBP', quality=82, method=6)
    sm = im.resize((768, round(768 * im.height / im.width)), Image.LANCZOS)
    sm.save(os.path.join(OUT, slug + '-768.webp'), 'WEBP', quality=80, method=6)
    sizes[slug] = big.size

RX = r'renderVals\(\) \{ return \{ (page|hub): (\{[\s\S]*\}) \}; \}'
done, skipped = [], []
for brief, slug, alt, cap, files in m.B:
    w, h = sizes[slug]
    block = {"t": "image", "src": f"/images/{slug}.webp", "alt": alt, "caption": cap, "w": w, "h": h}
    for f in files:
        p = os.path.join(ROOT, 'source', 'canvas', f); s = open(p, encoding='utf-8').read()
        mm = re.search(RX, s)
        if not mm or mm.group(1) != 'page': skipped.append(f); continue
        page = json.loads(mm.group(2))
        if any(b.get('src') == block['src'] for b in page['blocks']): continue
        h2 = [i for i, b in enumerate(page['blocks']) if b['t'] == 'h2']
        page['blocks'].insert(h2[0] if h2 else 0, block)
        js = json.dumps(page, ensure_ascii=False).replace('</', '<\\/')
        open(p, 'w', encoding='utf-8').write(s[:mm.start(2)] + js + s[mm.end(2):]); done.append(f)
for brief, slug, alt, cap, files in m.HUBS:
    for f in files:
        p = os.path.join(ROOT, 'source', 'canvas', f); s = open(p, encoding='utf-8').read()
        mm = re.search(RX, s)
        if not mm or mm.group(1) != 'hub': skipped.append(f); continue
        hub = json.loads(mm.group(2))
        hub['diagram'] = {"title": "At a glance", "src": f"/images/{slug}.webp", "alt": alt, "caption": cap}
        js = json.dumps(hub, ensure_ascii=False).replace('</', '<\\/')
        open(p, 'w', encoding='utf-8').write(s[:mm.start(2)] + js + s[mm.end(2):]); done.append(f)
print(json.dumps({'images': len(sizes), 'pages_updated': len(done), 'skipped': skipped}))
