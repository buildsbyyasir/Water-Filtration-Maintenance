"""Batch 22 diagrams: one bar chart for each page in zzmore_b48a/b/c, Dec 24, 2026."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'source', 'new-pages'))
from reg import SLOTS, REG
from specs_b07 import bars
from specs_b16 import LOW, MID, TOP
from b48_charts import CH

for name, _, title, alt, _, note, rows in CH.values():
    big = max(r[1] for r in rows)
    rr = [(l, v, s, TOP if v == big else (LOW if v < big * .3 else MID)) for l, v, s in rows]
    SLOTS[name] = {'name': name, 'alt': alt}
    REG[name] = (title, None, lambda d, rr=rr, big=big, note=note: bars(d, rr, big, note))
