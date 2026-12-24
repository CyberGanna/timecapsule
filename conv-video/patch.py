#!/usr/bin/env python3
"""Conversations page (Gabriele, 2026-12-20: "add some video icons on small
cards"): one in five of the sample conversations is marked as having video,
so the Video mark shows on some small cards (before, only three written
conversations had it and none of them was among the first cards).
The saved conversation page shows the video player for those samples too, so
the mark never promises a video that is not there.

Idempotent, marker tc-convvid. Run after video-record/patch_conv.py,
conv-fix/ and conv-count/, before lang-dormant/ and fouc/.
"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MARK = "/*tc-convvid*/"
JOBS = [
 ("help/live-pages/discussions.html", [
  ('D.forEach(d=>{if(["free-will", "where-home", "wind"].includes(d.id))d.video=1});',
   'D.forEach(d=>{if(["free-will", "where-home", "wind"].includes(d.id))d.video=1});' + MARK +
   'D.filter(d=>d.gen).forEach((d,i)=>{if(i%5===2)d.video=1});'),
  ('day:d.day,mon:d.mon,quote:d.quote})', 'day:d.day,mon:d.mon,quote:d.quote,video:d.video?1:0})'),
 ]),
 ("library/timecapsule-library.html", [
  ('"where-home": {}, "wind": {}};',
   '"where-home": {}, "wind": {}};' + MARK +
   'try{var cvm=location.hash.match(/[#&]cv=([\\w-]+)/);if(cvm&&JSON.parse(decodeURIComponent(escape(atob('
   'cvm[1].replace(/-/g,"+").replace(/_/g,"/"))))).video)VID.g={}}catch(e){}'),
 ]),
]
for rel, reps in JOBS:
    p = os.path.join(ROOT, rel)
    s = open(p, encoding="utf8").read()
    if MARK in s:
        print("already done:", rel); continue
    out = s
    for a, b in reps:
        if out.count(a) != 1:
            raise SystemExit("anchor %d times in %s: %s" % (out.count(a), rel, a[:60]))
        out = out.replace(a, b)
    open(p, "w", encoding="utf8").write(out)
    print("patched:", rel)
