"""Tables page and My tables on phones: the lines between tables are slightly whiter, so each table
reads as its own row (Gabriele 2026-12-09, "make the lines between tables more visible on mobile.
Try slightly whiter", then "Also on my tables").
Phones only (max-width 640px); desktop and tablet unchanged. Colour only: #3A4175 -> #FFFFFF,
same 1px, same position.
- agenda.html: the line above the first row and the line under every row, in every list section.
- mytables.html: the line under every row, Upcoming and Past.
Idempotent. ORDER after a rebuild: agenda.html after tables-phone-v2/, mytables.html after
mytables-rows/; both before fouc/.
  python3 row-lines/patch.py
"""
import os, re
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'help', 'live-pages')
RULES = {
 'agenda.html': "body main#main .agenda{border-top-color:#FFFFFF}\nbody main#main .agenda .ev{border-bottom-color:#FFFFFF}",
 'mytables.html': "body .row{border-bottom-color:#FFFFFF}",
}
for name, rules in RULES.items():
    P = os.path.join(D, name)
    s = open(P, encoding='utf-8').read()
    s = re.sub(r'<style id="tc-rowlines">.*?</style>', '', s, flags=re.S)
    i = s.rfind('</body>'); assert i > 0
    css = '<style id="tc-rowlines">@media (max-width:640px){\n' + rules + '\n}</style>'
    open(P, 'w', encoding='utf-8').write(s[:i] + css + s[i:]); print('patched', name)
