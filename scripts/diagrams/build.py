#!/usr/bin/env python3
"""Render diagram specs to source/diagrams/<slot name>.svg.

Usage: python3 scripts/diagrams/build.py [specs_b01 ...] [--png /tmp/dprev]
Each specs module registers functions with @diagram('<slot name>', 'Title'); the function gets a Doc whose
description is the slot's alt text, and draws into it.
"""
import importlib, json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE)
import lib  # noqa: E402
import art  # noqa: E402,F401  (sets pattern defs)

from reg import SLOTS, REG, ROOT, MAIN  # noqa: E402


def main():
    args = sys.argv[1:]
    png = None
    if '--png' in args:
        png = args[args.index('--png') + 1]
        args = args[:args.index('--png')]
        os.makedirs(png, exist_ok=True)
    mods = args or sorted(f[:-3] for f in os.listdir(HERE) if f.startswith('specs_') and f.endswith('.py'))
    for m in mods:
        importlib.import_module(m)
    for name, (title, sub, fn) in REG.items():
        d = lib.Doc(title, SLOTS[name]['alt'], sub)
        fn(d)
        out = os.path.join(ROOT, 'source', 'diagrams', name + '.svg')
        lib.save(d, out)
        if png:
            subprocess.run(['rsvg-convert', '-w', '800', '-o', os.path.join(png, name + '.png'), out], check=True)
    titles = {n: {'title': t, 'subtitle': sub or ''} for n, (t, sub, _) in REG.items() if n not in MAIN}
    tp = os.path.join(ROOT, 'source', 'diagrams', '_titles.json')
    old = json.load(open(tp)) if os.path.exists(tp) else {}
    old.update(titles)
    json.dump(old, open(tp, 'w'), indent=1, ensure_ascii=False)
    print('rendered', len(REG), 'diagrams')


if __name__ == '__main__':
    main()
