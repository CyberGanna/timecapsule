"""Tables page sample data: one live table is FULL, so the full-table state can be seen
(Gabriele 2026-12-13, "Show me a full table on tables page too"): "Do we still need to own a home?"
has all 6 chairs taken. On it the button is Listen in, and the listening player says
"Enter as listener" instead of "Join table". Idempotent. Run after rebuilding help/live-pages/agenda.html.
  python3 full-table/patch.py
"""
import os
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'help', 'live-pages', 'agenda.html')
OLD = 'live:17,seats:6,people:["Yuki","Tom","Ana","Jonas"],talk:"Tom"'
NEW = 'live:17,seats:6,people:["Yuki","Tom","Ana","Jonas","Priya","Kofi"],talk:"Tom"'
s = open(P, encoding='utf-8').read()
if NEW in s: print('already full')
else:
    assert OLD in s, 'sample table not found'
    out = s.replace(OLD, NEW)
    open(P, 'w', encoding='utf-8').write(out); print('patched agenda.html')
