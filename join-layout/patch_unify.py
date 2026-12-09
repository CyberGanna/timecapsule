"""Gabriele 2026-12-09: "this portion looks like a card within a card ... the image and title are in a box,
then the avatars are out and the call to action is another element. I think we should unify."

In the join pop-up (camera check) the table summary loses its box: picture, title, topic, the people at the
table and the two buttons now sit directly on the pop-up as one piece, on one left edge.
Same day ("should title be before the live?"): the heading ("Welcome back" / "Ready to join?") comes first and the
green LIVE line sits under it, right above the table it describes (marker "tc-jointitle", added to pages that
already have tc-joinunify too).
Run after join-layout/patch.py (needs its tc-jv class), before fouc/. Idempotent, marker "tc-joinunify".
"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ['help/live-pages/agenda.html', 'help/live-pages/create.html', 'help/live-pages/table.html',
         'invite/pages/agenda.html', 'invite/pages/create.html', 'invite/pages/table.html',
         'table-detail/timecapsule-table.html']
CSS = '''<style id="tc-joinunify">
#sheet .tc-jv .sum{background:none!important;border:0!important;border-radius:0!important;padding:0!important;margin-top:20px;gap:16px}
#sheet .tc-jv .sum .sth{width:72px;height:72px}
#sheet .tc-jv .who{margin-top:18px!important}
@media (min-width:761px){#sheet .tc-jv .jr .shd h2{margin-bottom:0}}
@media (max-width:760px){.sheet.join .jg.tc-jv .jr>.sum{margin-top:18px}}
</style>'''
CSS2 = '''<style id="tc-jointitle">
#sheet .tc-jv .jr .shd{display:flex;flex-direction:column;align-items:flex-start}
#sheet .tc-jv .jr .shd h2{order:0;margin:0}
#sheet .tc-jv .jr .shd .shlive{order:1;margin:16px 0 0}
#sheet .tc-jv .sum{margin-top:12px}
@media (max-width:760px){.sheet.join .jg.tc-jv .jr>.sum{margin-top:16px}.sheet.join .jg.tc-jv .jl{margin-top:14px}}
</style>'''
for rel in FILES:
    p = os.path.join(ROOT, rel); s = open(p, encoding='utf8').read()
    assert 'tc-jv' in s, rel + ': run join-layout/patch.py first'
    add = ''.join(c for m, c in (('tc-joinunify', CSS), ('tc-jointitle', CSS2)) if m not in s)
    if not add: print('already', rel); continue
    k = s.rfind('</body>'); s = s[:k] + add + s[k:]
    open(p, 'w', encoding='utf8').write(s); print(rel)
