#!/usr/bin/env python3
"""Our own drop-down menus look like the Chats menu in the header (Gabriele 2026-12-29: "make it
same as chat"): navy panel, thin line border, 14px corners, the same shadow.
Covers the three dots on books and films (My universe) and the three dots on a person in the video
room. Send a link takes the same look in invite-picker/picker.py. Topic and filter menus stay the
device's own list; Suggestions on Host a table stays as it is.
Idempotent, marker tc-menucard. Run after book-menu/ and the Live Table patches, before lang-dormant/ and fouc/."""
import os
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CARD = "background:#20264A;border:1px solid #3A4175;border-radius:14px;box-shadow:0 18px 44px rgba(0,0,0,.5)"
CSS = '<style id="tc-menucard">html body .bkm,html body .mu .bkm,html body .rpm{%s}</style>\n' % CARD
for f in ["help/live-pages/myuniverse.html", "live-table/timecapsule-live-table.html", "live-table/timecapsule-live-table-real.html"]:
    p = os.path.join(root, f)
    s = open(p, encoding="utf8").read()
    if 'id="tc-menucard"' in s: continue
    i = s.rindex("</body>")
    open(p, "w", encoding="utf8").write(s[:i] + CSS + s[i:]); print("patched", f)
