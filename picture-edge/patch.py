#!/usr/bin/env python3
"""Pictures on cards are shown a few pixels larger than their frame, so a light
line on the very edge of a photo (several sample photos have one, and uploads
can too) never shows on the card's edge.
Gabriele 2026-12-10 ("still see wrong edges on pictures on tables").
Tables cards, Conversations, My conversations, Profile conversations.
Idempotent, marker "tc-picedge". Run after table-card-shadow/, conv-cover/ and
cover-cards/, before fouc/."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ["help/live-pages/agenda.html", "invite/pages/agenda.html", "help/live-pages/discussions.html",
         "help/live-pages/myconversations.html", "profile/timecapsule-profile-v2.html"]
CSS = """<style id="tc-picedge">
html .cc-hd,html .cvr{overflow:hidden!important}
html .cc-hd img,html .cvr img,html a.feat .cvr img{width:calc(100% + 8px)!important;height:calc(100% + 8px)!important;max-width:none!important;margin:-4px 0 0 -4px!important}
html #p-lb .lbc a .cvr{width:calc(100% + 8px)!important;max-width:none!important;margin:-4px 0 0 -4px!important;height:calc(50% + 4px)!important}
</style>
"""
ANCHOR = '<header id="tch"'
for rel in FILES:
    p = os.path.join(ROOT, rel)
    s = open(p, encoding="utf8").read()
    if "tc-picedge" in s:
        continue
    assert s.count(ANCHOR) == 1, (rel, s.count(ANCHOR))
    open(p, "w", encoding="utf8").write(s.replace(ANCHOR, CSS + ANCHOR))
    print("patched", rel)
