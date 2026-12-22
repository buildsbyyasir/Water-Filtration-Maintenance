import json, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SLOTS = {s['name']: s for s in json.load(open(os.path.join(ROOT, 'source', 'new-pages', '_slots.json'))) if s['kind'] == 'diagram'}
REG = {}


MAIN = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'main_titles.json')))  # site-wide diagrams that are not page slots


def diagram(name, title, subtitle=None):
    def deco(fn):
        if name not in SLOTS:
            raise SystemExit('unknown diagram slot: ' + name)
        REG[name] = (title, subtitle, fn)
        return fn
    return deco


def main_diagram(name):
    def deco(fn):
        SLOTS[name] = {'name': name, 'alt': MAIN[name]['desc']}
        REG[name] = (MAIN[name]['title'], None, fn)
        return fn
    return deco
