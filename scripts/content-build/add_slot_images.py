#!/usr/bin/env python3
"""Add photos for image slots.

Usage:  python3 scripts/content-build/add_slot_images.py <folder>

Each file in <folder> (jpg, jpeg, png or webp) must be named after its slot, e.g.
  softener-brine-tank-salt-level.jpg   ->  source/images/softener-brine-tank-salt-level.webp (+ -768.webp)
Slot names are the file_name column of docs/image-diagram-slots.csv (without .webp).
Files that do not match a slot are skipped and listed. Then run the normal build:
  python3 scripts/content-build/gen_pages.py && npm run content && node scripts/content-build/compile-react.js
"""
import json, os, sys
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.join(ROOT, 'source', 'images')


def main():
    if len(sys.argv) != 2 or not os.path.isdir(sys.argv[1]):
        sys.exit(__doc__)
    slots = json.load(open(os.path.join(ROOT, 'source', 'new-pages', '_slots.json')))
    names = {s['name'] for s in slots if s.get('kind') == 'image'}
    added, skipped = [], []
    for f in sorted(os.listdir(sys.argv[1])):
        stem, ext = os.path.splitext(f)
        if ext.lower() not in ('.jpg', '.jpeg', '.png', '.webp'):
            continue
        if stem not in names:
            skipped.append(f)
            continue
        im = Image.open(os.path.join(sys.argv[1], f)).convert('RGB')
        w = min(1536, im.width)
        big = im.resize((w, round(w * im.height / im.width)), Image.LANCZOS) if im.width != w else im
        big.save(os.path.join(OUT, stem + '.webp'), 'WEBP', quality=82, method=6)
        sm = im.resize((768, round(768 * im.height / im.width)), Image.LANCZOS)
        sm.save(os.path.join(OUT, stem + '-768.webp'), 'WEBP', quality=80, method=6)
        added.append(stem)
    print('added', len(added), 'photos')
    if skipped:
        print('skipped (name does not match an image slot):', ', '.join(skipped))


if __name__ == '__main__':
    main()
