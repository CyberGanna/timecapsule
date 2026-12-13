#!/usr/bin/env python3
"""Edit table: Day and Time boxes stay inside the pop-up on iPhone.

On iOS a date or time field has its own minimum width, so in a two-column
grid of "1fr 1fr" the Day box grew past its column and slid under the Time
box, which was then cut off at the right edge. The columns may now shrink
(minmax(0,1fr)), the fields have no minimum width and no native iOS look, and
the value sits at the left like every other field.

Idempotent, marker "tc-etfit". Run after edit-table/patch_zoom.py, before fouc/.
"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ["help/live-pages/mytables.html", "invite/pages/mytables.html", "table-detail/timecapsule-table.html"]
ANCHOR = 'p.et-drag{margin-top:4px}'
CSS = ('/*tc-etfit*/'
       '.sheet .g2,.sheet .te-g2{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}'
       '.sheet .g2>label,.sheet .te-g2>label{min-width:0}'
       '.sheet input[type=date],.sheet input[type=time]{display:block;box-sizing:border-box;width:100%;min-width:0;max-width:100%;'
       'min-height:46px;line-height:normal;text-align:left;-webkit-appearance:none;appearance:none}'
       '.sheet input::-webkit-date-and-time-value{text-align:left;margin:0}')
for rel in FILES:
    p = os.path.join(ROOT, rel)
    s = open(p, encoding="utf8").read()
    if "tc-etfit" in s:
        continue
    assert s.count(ANCHOR) == 1, (rel, s.count(ANCHOR))
    s = s.replace(ANCHOR, ANCHOR + CSS)
    open(p, "w", encoding="utf8").write(s)
    print("patched", rel)
