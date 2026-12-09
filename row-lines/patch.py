"""Tables page on phones: the lines between tables are slightly whiter, so each table reads as its
own row (Gabriele 2026-12-09, "make the lines between tables more visible on mobile. Try slightly whiter").
Phones only (max-width 640px); desktop and tablet unchanged. Colour only: #3A4175 -> #666EA6,
same 1px, same position. Covers the line above the first row and the line under every row,
in every list section (Happening now, Starting soon, later days).
Idempotent. ORDER after a rebuild of agenda.html: after tables-phone-v2/, before fouc/.
  python3 row-lines/patch.py
"""
import os, re
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'help', 'live-pages', 'agenda.html')
CSS = """<style id="tc-rowlines">@media (max-width:640px){
body main#main .agenda{border-top-color:#666EA6}
body main#main .agenda .ev{border-bottom-color:#666EA6}
}</style>"""
s = open(P, encoding='utf-8').read()
s = re.sub(r'<style id="tc-rowlines">.*?</style>', '', s, flags=re.S)
i = s.rfind('</body>'); assert i > 0
open(P, 'w', encoding='utf-8').write(s[:i] + CSS + s[i:]); print('patched agenda.html')
