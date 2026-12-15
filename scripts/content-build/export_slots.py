#!/usr/bin/env python3
"""Write docs/image-diagram-slots.csv from source/new-pages/_slots.json (run after gen_pages.py).
status = done when the file exists, else todo."""
import csv, json, os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
slots = json.load(open(os.path.join(ROOT, 'source', 'new-pages', '_slots.json')))
with open(os.path.join(ROOT, 'docs', 'image-diagram-slots.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['#', 'status', 'kind', 'file_name', 'save_to', 'page_url', 'source_file', 'place_after_heading', 'alt_text', 'brief'])
    for i, s in enumerate(slots, 1):
        ext, folder = ('.svg', 'source/diagrams/') if s['kind'] == 'diagram' else ('.webp', 'source/images/')
        w.writerow([i, 'done' if s.get('filled') else 'todo', s['kind'], s['name'] + ext, folder, s['url'], s['page'], s['after'], s['alt'], s['brief']])
print(len(slots), 'slots;', sum(1 for s in slots if s.get('filled')), 'done')
