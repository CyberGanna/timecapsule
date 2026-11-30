"""Tables page, list view on phones (<=640px): no avatar row; the "N of 8 chairs free"
line, host name and button stay (Gabriele 2026-11-30). Cards and desktop unchanged.
Usage: python3 list-noav/patch.py  (re-run after rebuilding help/live-pages/agenda.html)"""
import pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
CSS = '<style id="tc-list-noav">@media (max-width:640px){article.ev .chairs .fc{display:none!important}article.ev .chairs .lf{gap:0}}</style>'
for rel in ["help/live-pages/agenda.html", "invite/pages/agenda.html"]:
    f = root / rel
    if not f.exists(): continue
    s = re.sub(r'<style id="tc-list-noav">.*?</style>', '', f.read_text(), flags=re.S)
    i = s.rindex("</body>"); f.write_text(s[:i] + CSS + s[i:]); print("patched", rel)
