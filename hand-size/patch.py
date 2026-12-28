"""Live Table: the raised hand on a video frame is 22% larger (Gabriele 2026-12-27 9:07 PM ET:
"Increase 22% the size of the raised hand"). The whole mark is scaled from its top left corner, so it
keeps its place in the frame on both pages and on phones; the mark below it moves down to make room.
Idempotent, marker "tc-handsize". Both live-table/*.html, after hands-order/ and host-gold/,
before lang-dormant/ and fouc/.
  python3 hand-size/patch.py
"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS = ('<style id="tc-handsize">/* hand-size: raised hand 22% larger */\n'
       'html body .tile .hand{transform:scale(1.22);transform-origin:0 0}\n'
       'html body .tile .hand~.tc-hb{top:47px}\n'
       '</style>')
RX = re.compile(r'<style id="tc-handsize">.*?</style>', re.S)
for name in ("timecapsule-live-table.html", "timecapsule-live-table-real.html"):
    p = os.path.join(ROOT, "live-table", name); t = open(p, encoding="utf8").read(); o = t
    if RX.search(t): t = RX.sub(lambda m: CSS, t, 1)
    else: i = t.rfind("</body>"); assert i > 0; t = t[:i] + CSS + "\n" + t[i:]
    if t != o: open(p, "w", encoding="utf8").write(t); print(name, "patched")
    else: print(name, "already patched")
