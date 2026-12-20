#!/usr/bin/env python3
"""Conversations page small cards (Gabriele, 2026-12-20: "Do we need avatars
here? Shall we just say the number of participants?"): no faces in the card
footer; the footer line starts with the number of people instead:
"6 people · 4 rounds · Mia · 17 Nov". All widths. The big featured box is not
touched. Uses words already in the dictionaries (people, rounds).

Idempotent, marker tc-convcount. Run after card-feedback/, card-quote/ and
conv-faces/, before lang-dormant/ and fouc/.
"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REL = "help/live-pages/discussions.html"
MARK = "/*tc-convcount*/"
OLD = """'<div class="cf">'+stack(d)+'<span class="mq">'+"""
NEW = ("""'<div class="cf">'+""" + MARK + """'<span class="mq">'+"""
       """((d.people||(d.names||[]).length)?'<b>'+(d.people||d.names.length)+' <span>people</span></b> · ':'')+""")
p = os.path.join(ROOT, REL)
s = open(p, encoding="utf8").read()
if MARK in s:
    print("already done:", REL)
else:
    i = s.find("function card(d){")
    j = s.find("</a>'}", i)
    if i < 0 or j < 0 or j - i > 3000 or OLD not in s[i:j]:
        raise SystemExit("card() footer not found")
    out = s[:i] + s[i:j].replace(OLD, NEW, 1) + s[j:]
    open(p, "w", encoding="utf8").write(out)
    print("patched:", REL)
