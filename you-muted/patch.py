"""Live Table People tab (host): the red line under a muted person reads "You muted" and never breaks onto
two lines (Gabriele 2026-12-27 9:24 PM ET, on a picture of "Muted by / you": "can we avoid to go on two lines?
Maybe You muted."). The lines under a name stay on one line; a long name is cut with three dots rather than
pushing the buttons.
Idempotent, marker "tc-youmuted". Both live-table/*.html, after the people-* patches and chat-font/,
before lang-dormant/ and fouc/.
  python3 you-muted/patch.py
"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS = ('<style id="tc-youmuted">/* you-muted: one line under a name, long names cut with dots */\n'
       'html .panel #p-pp .pp .i small{display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}\n'
       'html .panel #p-pp .pp .i div{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}\n'
       '</style>')
RX = re.compile(r'<style id="tc-youmuted">.*?</style>', re.S)
OLD = '(S.role==="mod"?"Muted by you":"Muted")'
NEW = '(S.role==="mod"?"You muted":"Muted")'
for name in ("timecapsule-live-table.html", "timecapsule-live-table-real.html"):
    p = os.path.join(ROOT, "live-table", name); t = open(p, encoding="utf8").read(); o = t
    t = t.replace(OLD, NEW)
    if '"You muted":[' not in t: t = t.replace('"Muted by you":[', '"You muted":["Hai silenziato","Silenciaste","Σε σίγαση από εσένα"],"Muted by you":[', 1)
    if RX.search(t): t = RX.sub(lambda m: CSS, t, 1)
    else: i = t.rfind("</body>"); assert i > 0; t = t[:i] + CSS + "\n" + t[i:]
    assert NEW in t or name.endswith("real.html"), name
    if t != o: open(p, "w", encoding="utf8").write(t); print(name, "patched")
    else: print(name, "already patched")
d = os.path.join(ROOT, "i18n", "dict3.txt"); s = open(d, encoding="utf8").read()
if "You muted|" not in s: open(d, "w", encoding="utf8").write(s.rstrip("\n") + "\nYou muted|Hai silenziato|Silenciaste\n")
