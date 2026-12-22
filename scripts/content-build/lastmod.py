"""source/lastmod.json: the day each page's own content last changed. Used by the sitemap and by dateModified.
Run after gen_pages.py. A date only moves when the content of that page is different from the last run."""
import datetime, hashlib, json, os, subprocess

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.join(ROOT, 'source', 'lastmod.json')


def main():
    man = json.load(open(os.path.join(ROOT, 'source', 'seo-manifest.json'), encoding='utf-8'))
    old = json.load(open(OUT)) if os.path.exists(OUT) else {}
    dirty = set(subprocess.run(['git', 'status', '--porcelain', '--', 'source/canvas'], cwd=ROOT, capture_output=True, text=True).stdout.split())
    today = datetime.date.today().isoformat()
    new, moved = {}, 0
    for f, m in man.items():
        path = os.path.join(ROOT, 'source', 'canvas', f)
        if not m.get('url') or not os.path.exists(path):
            continue
        h = hashlib.sha256(open(path, 'rb').read()).hexdigest()[:16]
        o = old.get(m['url'])
        if o and o['h'] == h:
            new[m['url']] = o
            continue
        if o or 'source/canvas/' + f in dirty:
            d = today
        else:
            d = subprocess.run(['git', 'log', '-1', '--format=%cs', '--', 'source/canvas/' + f], cwd=ROOT, capture_output=True, text=True).stdout.strip() or today
        new[m['url']] = {'d': d, 'h': h}
        moved += 1
    json.dump(dict(sorted(new.items())), open(OUT, 'w'), indent=0)
    import collections
    print('lastmod', len(new), 'pages, changed', moved, dict(collections.Counter(v['d'] for v in new.values())))


if __name__ == '__main__':
    main()
