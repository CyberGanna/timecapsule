#!/usr/bin/env python3
"""Our own drop-down menus look like the Chats menu in the header (Gabriele 2026-12-29: "make it
same as chat"): navy panel, thin line border, 14px corners, the same shadow.
Covers the three dots on books and films (My universe) and the three dots on a person in the video
room. Send a link takes the same look in invite-picker/picker.py. Topic and filter menus stay the
device's own list; Suggestions on Host a table stays as it is.
Idempotent, marker tc-menucard. Run after book-menu/ and the Live Table patches, before lang-dormant/ and fouc/."""
import os, re
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CARD = "background:#20264A;border:1px solid #3A4175;border-radius:14px;box-shadow:0 18px 44px rgba(0,0,0,.5)"
# the same thin line between choices as the video room menu (Gabriele 8:21 PM: "put a line like in the report menu")
LINE = "html body .mu .bkm button+button{border-top:1px solid rgba(255,255,255,.07);border-radius:0 0 9px 9px}"
CSS = '<style id="tc-menucard">html body .bkm,html body .mu .bkm,html body .rpm{%s}%s</style>\n' % (CARD, LINE)
for f in ["help/live-pages/myuniverse.html", "live-table/timecapsule-live-table.html", "live-table/timecapsule-live-table-real.html"]:
    p = os.path.join(root, f)
    s = open(p, encoding="utf8").read()
    new = re.sub(r'<style id="tc-menucard">.*?</style>\n', "", s, flags=re.S)
    i = new.rindex("</body>")
    new = new[:i] + CSS + new[i:]
    if new != s:
        open(p, "w", encoding="utf8").write(new); print("patched", f)
