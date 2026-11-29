"""Create a table: 6 chairs by default, up to 8 (Gabriele 2026-11-29). 9 to 12 only by buying extra chairs
with TimeCoins on the table page. Applies to create.html and the create flow inside agenda.html. Idempotent.
"""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for rel in ['help/live-pages/create.html', 'help/live-pages/agenda.html']:
    f = os.path.join(ROOT, rel); h = open(f, encoding='utf8').read(); o = h
    h = h.replace('rep:"none",dur:60,seats:8,lang:"English"', 'rep:"none",dur:60,seats:6,lang:"English"')
    h = h.replace('nt.seats=Math.min(10,Math.max(3,nt.seats+ +b.dataset.ns))', 'nt.seats=Math.min(8,Math.max(3,nt.seats+ +b.dataset.ns))')
    h = h.replace('if(s>=3&&s<=10) nt.seats=s;', 'if(s>=3&&s<=8) nt.seats=s;')
    if h != o: open(f, 'w', encoding='utf8').write(h); print('patched', rel)
