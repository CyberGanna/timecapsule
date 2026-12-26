#!/usr/bin/env python3
"""Conversations page small cards (Gabriele, 2026-12-20: "Do we need avatars
here? Shall we just say the number of participants?" and "if someone has a
long first name would it fit? Shall we move the host and date under the
title?"):
- no faces in the card footer; the footer says "6 people · 4 rounds"
  (one round: "6 people");
- host and date sit on their own quiet line under the title,
  "Host Mia · 17 Nov"; a very long name is cut with "…" and the date stays.
All widths. The big featured box is not touched. Uses words already in the
dictionaries (people, rounds, Host).

Idempotent, marker tc-convcount. Run after card-feedback/, card-quote/ and
conv-faces/, before lang-dormant/ and fouc/.
"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REL = "help/live-pages/discussions.html"
MARK = "/*tc-convcount*/"
OLD_H = """'</h3>'+quote(d)+"""
NEW_H = ("""'</h3>'+""" + MARK + """'<div class="hd8"><span class="hn"><span>Host</span> <span data-noi18n>'+esc(d.host)+'</span></span>"""
         """<span class="hdt">· '+d.day+' <span>'+d.mon+'</span></span></div>'+quote(d)+""")
OLD_F = """'<div class="cf">'+stack(d)+'<span class="mq">'+(d.rounds>1?'<b>'+d.rounds+' <span>rounds</span></b> · ':'')+'<span data-noi18n>'+esc(d.host)+'</span> · '+d.day+' <span>'+d.mon+'</span></span></div>"""
NEW_F = ("""'<div class="cf"><span class="mq">'+((d.people||(d.names||[]).length)?(d.people||d.names.length)+' <span>people</span>':'')+"""
         """(d.rounds>1?' · '+d.rounds+' <span>rounds</span>':'')+'</span></div>"""
         )
CSS = """<style id="tc-convcount">
html .card .hd8{display:flex;gap:5px;min-width:0;max-width:100%;box-sizing:border-box;overflow:hidden;padding:6px 20px 0;font-size:13px;line-height:1.4;color:#A9B0D6}
html .card .hd8 .hn{min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
html .card .hd8 .hdt{flex:none;white-space:nowrap}
html .card .cf .mq{color:#C9CFF0}
@media(max-width:640px){html .card .hd8{padding:6px 0 2px}}
</style>
"""
p = os.path.join(ROOT, REL)
s = open(p, encoding="utf8").read()
if MARK in s:
    print("already done:", REL)
else:
    i = s.find("function card(d){")
    j = s.find("</a>'}", i)
    if i < 0 or j < 0 or j - i > 3000 or OLD_H not in s[i:j] or OLD_F not in s[i:j]:
        raise SystemExit("card() parts not found")
    out = s[:i] + s[i:j].replace(OLD_H, NEW_H, 1).replace(OLD_F, NEW_F, 1) + s[j:]
    k = out.find('<header id="tch"')
    if k < 0:
        raise SystemExit("no place for styles")
    out = out[:k] + CSS + out[k:]
    open(p, "w", encoding="utf8").write(out)
    print("patched:", REL)
