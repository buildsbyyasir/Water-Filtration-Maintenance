import json, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SLOTS = {s['name']: s for s in json.load(open(os.path.join(ROOT, 'source', 'new-pages', '_slots.json'))) if s['kind'] == 'diagram'}
REG = {}


def diagram(name, title, subtitle=None):
    def deco(fn):
        if name not in SLOTS:
            raise SystemExit('unknown diagram slot: ' + name)
        REG[name] = (title, subtitle, fn)
        return fn
    return deco
