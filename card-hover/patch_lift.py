#!/usr/bin/env python3
"""Gabriele 2026-12-12: "cards in conversations they move when hover. On tables they don't."
Tables page cards lift 3px on hover, like the Conversations cards. Only where a
real pointer hovers (not on touch screens, where :hover sticks after a tap).
Idempotent, marker "tc-cclift". Run after card-v2/ and card-hover/patch.py, before fouc/."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ["help/live-pages/agenda.html"]
CSS = ('<style id="tc-cclift">@media (hover:hover) and (min-width:641px){'
       'main .live article.tbl.cc{transition:border-color .2s,transform .2s!important}'
       'main .live article.tbl.cc:hover{transform:translateY(-3px)}}'
       '@media (prefers-reduced-motion:reduce){main .live article.tbl.cc:hover{transform:none}}</style>')
for rel in FILES:
    p = os.path.join(ROOT, rel)
    s = open(p, encoding="utf8").read()
    if "tc-cclift" in s or "article" not in s:
        continue
    k = s.rfind("</body>")
    s = s[:k] + CSS + s[k:] if k >= 0 else s + CSS
    open(p, "w", encoding="utf8").write(s)
    print("patched", rel)
