#!/usr/bin/env python3
"""Phones: conversation cards follow the card rule too (no border, #20264A, one
soft shadow, 12px corners, serif title). No pictures on phones, as before.
Gabriele 2026-12-10 ("On mobile ... I still see old cards").
Conversations, My conversations, Profile conversations.
Idempotent, marker "tc-cardsphone". Run after conv-cover/ and cover-cards/, before fouc/."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SH = "0 14px 28px rgba(4,6,20,.5)"
SERIF = "font-family:var(--serif,'Newsreader','Literata',Georgia,serif)!important;font-weight:400!important;letter-spacing:-.01em;font-size:22px!important;line-height:1.18!important"
BOX = "border:0!important;background:#20264A!important;box-shadow:%s!important;border-radius:12px!important" % SH
JOBS = {
 "help/live-pages/discussions.html": "html .card{%s}\nhtml .card h3{%s}" % (BOX, SERIF),
 "help/live-pages/myconversations.html": "html .mu .grid .card{%s}\nhtml .mu .grid .card h3{%s}" % (BOX, SERIF),
 "profile/timecapsule-profile-v2.html": "html #p-lb .lbc a{%s}\nhtml #p-lb .lbc .ttl{%s}" % (BOX, SERIF),
}
ANCHOR = '<header id="tch"'
for rel, css in JOBS.items():
    p = os.path.join(ROOT, rel)
    s = open(p, encoding="utf8").read()
    if "tc-cardsphone" in s:
        continue
    assert s.count(ANCHOR) == 1, rel
    blk = '<style id="tc-cardsphone">\n@media(max-width:640px){\n%s\n}\n</style>\n' % css
    open(p, "w", encoding="utf8").write(s.replace(ANCHOR, blk + ANCHOR))
    print("patched", rel)
