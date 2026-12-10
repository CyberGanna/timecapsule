#!/usr/bin/env python3
"""Tables page cards: same border and shadow rules as the Conversations cover
cards: no border at all, one soft drop shadow. The card has no border width
either, so the picture on top reaches the card's edge. The preview card on
Host a table follows the same rule. So the picture reaches the edge (a 1px transparent
border used to leave a thin ring of card colour around it).

Idempotent, marker "tc-tblshadow" (an older block is replaced). Run after
card-v2/, card-hover/ and the other Tables card patches, before fouc/.
"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ["help/live-pages/agenda.html", "help/live-pages/create.html",
         "invite/pages/agenda.html", "invite/pages/create.html"]
CSS = """<style id="tc-tblshadow">
html main .live article.tbl.cc::after,html main .live article.tbl.cc:hover::after{border:0!important;display:none!important}
html main .live article.tbl.cc,html main .live article.tbl.cc:hover{border:0!important;box-shadow:0 14px 28px rgba(4,6,20,.5)!important}
html main .live article.tbl.cc .cc-hd,html main .live article.tbl.cc .cc-hour{border-radius:0!important}
/* the Host a table preview card follows the same rule */
html .pcard .pvc::after{display:none!important}
html .pcard .pvc{box-shadow:0 14px 28px rgba(4,6,20,.5)!important}
</style>
"""
ANCHOR = '<header id="tch"'
OLD = re.compile(r'<style id="tc-tblshadow">.*?</style>\n?', re.S)
for rel in FILES:
    p = os.path.join(ROOT, rel)
    s = open(p, encoding="utf8").read()
    if CSS in s:
        continue
    if OLD.search(s):
        s = OLD.sub(lambda m: CSS, s, count=1)
    else:
        assert s.count(ANCHOR) == 1, (rel, s.count(ANCHOR))
        s = s.replace(ANCHOR, CSS + ANCHOR)
    open(p, "w", encoding="utf8").write(s)
    print("patched", rel)
