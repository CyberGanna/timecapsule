#!/usr/bin/env python3
"""Card feedback (2026-12-13), marker tc-cardfb. Idempotent.

Conversations page (help/live-pages/discussions.html):
  - section title "Conversations that continue" (was "Most picked up this month")
  - card footer is one quiet line "4 rounds · Mia · 17 Nov"
    (no "Round 4" top right, no "Hosted by"); one round = "Mia · 17 Nov"
  - no short line under the card title
  - card titles 25px on wide screens
My conversations and Profile (Conversations tab): no short line under the title.

Run after conv-cover/, cover-cards/, cards-phone/, picture-edge/ and before fouc/.
"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MARK = "<!--tc-cardfb-->"

CSS_CONV = MARK + """<style>
html .card h3::after{display:none!important}
@media(min-width:1101px){html .card h3{font-size:25px!important;line-height:1.16!important;padding-top:10px}}
html .card .cf .mq{font-size:13px;color:#A9B0D6;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}
html .card .cf .mq b{font-weight:500;color:#D9DDF5}
</style>
"""
CSS_MINE = MARK + """<style>
html .mu .grid .card h3::after{display:none!important}
</style>
"""
CSS_PROF = MARK + """<style>
html #p-lb .lbc .ttl::after{display:none!important}
</style>
"""

OLD_RN = """'<span class="rn">'+(d.rounds>1?'<span>Round</span> '+d.rounds:'')+'</span></div><h3"""
NEW_RN = "'</div><h3"
OLD_FOOT = """'<span class="who"><span>Hosted by</span> <b data-noi18n>'+esc(d.host)+'</b></span><span class="dt">'+d.day+' <span>'+d.mon+'</span></span>"""
NEW_FOOT = """'<span class="mq">'+(d.rounds>1?'<b>'+d.rounds+' <span>rounds</span></b> · ':'')+'<span data-noi18n>'+esc(d.host)+'</span> · '+d.day+' <span>'+d.mon+'</span></span>"""
OLD_H = '<h2 class="sh2">Most picked up this month</h2>'
NEW_H = '<h2 class="sh2">Conversations that continue</h2>'
DICT_AT = '"Most picked up this month":['
DICT_NEW = '"Conversations that continue":["Conversazioni che continuano","Conversaciones que continúan","Conversations that continue"],'


def add_css(s, css):
    for anchor in ("</head>", '<header id="tch"', "<script"):
        i = s.find(anchor)
        if i >= 0:
            return s[:i] + css + s[i:]
    raise SystemExit("no place for styles")


def conv(s):
    i = s.find("function card(d){")
    if i < 0:
        raise SystemExit("card() not found")
    j = s.find("</a>'}", i)
    if j < 0 or j - i > 3000:
        raise SystemExit("end of card() not found")
    body = s[i:j]
    for old, new in ((OLD_RN, NEW_RN), (OLD_FOOT, NEW_FOOT)):
        if old not in body:
            raise SystemExit("card() part not found: " + old[:40])
        body = body.replace(old, new, 1)
    s = s[:i] + body + s[j:]
    if OLD_H not in s:
        raise SystemExit("section heading not found")
    s = s.replace(OLD_H, NEW_H, 1)
    k = s.find(DICT_AT)
    if k < 0:
        raise SystemExit("dictionary not found")
    s = s[:k] + DICT_NEW + s[k:]
    return add_css(s, CSS_CONV)


JOBS = (
    ("help/live-pages/discussions.html", conv),
    ("help/live-pages/myconversations.html", lambda s: add_css(s, CSS_MINE)),
    ("profile/timecapsule-profile-v2.html", lambda s: add_css(s, CSS_PROF)),
)

for rel, fn in JOBS:
    p = os.path.join(ROOT, rel)
    s = open(p, encoding="utf8").read()
    if MARK in s:
        print("already done:", rel)
        continue
    out = fn(s)
    open(p, "w", encoding="utf8").write(out)
    print("patched:", rel)
