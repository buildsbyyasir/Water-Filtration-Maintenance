"""Batch 21 diagrams: one bar chart per state page, Dec 24, 2026. Placed by source/new-pages/zzmore_states.py."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'source', 'new-pages'))
from reg import SLOTS, REG
from specs_b07 import bars
from specs_b16 import LOW, MID, TOP
from zzmore_states import MORE, NEI, nm
from state_numbers import USE

for s in NEI:
    name = s + '-private-water-share'
    alt = next(b['alt'] for b in MORE['state-%s.dc.html' % s]['blocks'] if b.get('name') == name)
    rows = [(nm(s), USE[s][1], '%d%%' % USE[s][1], TOP)] + [(nm(x), USE[x][1], '%d%%' % USE[x][1], MID) for x in NEI[s]] + [('United States', 13, '13%', LOW)]
    SLOTS[name] = {'name': name, 'alt': alt}
    REG[name] = ('People with their own water supply', None, lambda d, rows=rows: bars(d, rows, max(r[1] for r in rows), 'U.S. Geological Survey, 2015. Nearly all of these supplies are wells.'))
