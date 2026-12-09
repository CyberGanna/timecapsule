#!/usr/bin/env python3
"""Tables page cards: same border and shadow rules as the Conversations cover
cards: no border line, one soft drop shadow.

Idempotent, marker "tc-tblshadow". Run after card-v2/, card-hover/ and the
other Tables card patches, before fouc/.
"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ["help/live-pages/agenda.html"]  # invite/pages/agenda.html has no card view
CSS = """<style id="tc-tblshadow">
html main .live article.tbl.cc::after,html main .live article.tbl.cc:hover::after{border:0!important}
html main .live article.tbl.cc,html main .live article.tbl.cc:hover{border-color:transparent!important;box-shadow:0 14px 28px rgba(4,6,20,.5)!important}
</style>
"""
ANCHOR = '<header id="tch"'
for rel in FILES:
    p = os.path.join(ROOT, rel)
    s = open(p, encoding="utf8").read()
    if "tc-tblshadow" in s:
        continue
    assert s.count(ANCHOR) == 1, (rel, s.count(ANCHOR))
    s = s.replace(ANCHOR, CSS + ANCHOR)
    open(p, "w", encoding="utf8").write(s)
    print("patched", rel)
