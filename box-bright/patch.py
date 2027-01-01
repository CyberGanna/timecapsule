"""Slightly brighter table boxes on the Tables page on phones (Gabriele 2027-01-01:
"make the mobile boxes on tables slightly brighter. Minimal change").
Phones only (max-width 640px), help/live-pages/agenda.html only. One colour changes:
the raised blue of the boxes goes from #20264A to #242A52 on
- the live table cards (and the faces panel that opens under one),
- the list sections (Starting soon, Tomorrow, the days),
- the "Tables people are asking for" cards.
The Save box is lifted by the same step so it still stands out. Nothing else changes.
Idempotent. ORDER after a rebuild: after live-cards/, tables-calm/ and calm-rows/; before
lang-dormant/ and fouc/.
  python3 box-bright/patch.py
"""
import os, re
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
BOX = '#242A52'
A = 'html body.tp2 main#main .agenda'
CSS = f"""@media (max-width:640px){{
{A} .ev.lc:not(.tp2-sw){{background:{BOX}!important}}
{A} .ev.lc.tp2-sw:before{{background:{BOX}!important}}
{A} .ev.lc+.tp2-faces{{background:{BOX}!important}}
{A} .ev.lc .lc-faces .f.sp{{box-shadow:0 0 0 1.5px {BOX},0 0 0 3px #3DDC84!important}}
html body.tp2 main#main .sec .agenda:has(> .ev):not(:has(.lc)){{background:{BOX}!important}}
html body.tp2 main#main .sec .agenda:has(> .ev):not(:has(.lc)) .jbtn.ghost{{background:#2E345F!important;border-color:#3F4776!important}}
html body.tp2 #tc-ideas .tci-c:not(.ask){{background:{BOX}!important}}
}}"""
TAG = f'<style id="tc-boxbright">{CSS}</style>\n'
p = os.path.join(ROOT, 'help/live-pages/agenda.html')
s = open(p, encoding='utf-8').read()
s = re.sub(r'<style id="tc-boxbright">.*?</style>\n?', '', s, flags=re.S)
i = s.find('</body>')
assert i > 0
s = s[:i] + TAG + s[i:]
open(p, 'w', encoding='utf-8').write(s)
print('ok')
