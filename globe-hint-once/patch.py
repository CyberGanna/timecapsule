#!/usr/bin/env python3
"""Globe (World + home page hero), Gabriele 2026-12-20: "The tap a dot to listen line should just
appear once you clicked once and the arrow pointing the dot is no longer on the globe."
The line "Click a dot to listen in" / "Tap a dot to listen in" in the legend (bottom right) said the
same thing as the label with the arrow on the globe, at the same time. Now the legend line is hidden
while the label on the globe is doing that job, and appears once you have listened to a dot for the
first time, which is also when the label and its arrow go for the rest of the visit
(sessionStorage tc-gc-done, set by globe-calm/). The two legend keys stay as they were.
Idempotent, marker "tc-hint-once". Run after globe-calm/, before lang-dormant/ and fouc/, then
landing-share/build.py.
  python3 globe-hint-once/patch.py
"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ['world/timecapsule-world.html', 'landing/world-base.html', 'landing/timecapsule-landing.html',
         'landing/timecapsule-landing-artifact.html']
INIT = 'const GC={T:null,a:0,done:false,side:1};try{GC.done=!!sessionStorage.getItem("tc-gc-done")}catch(e){}'
SET = 'if(typeof LIS!=="undefined"&&LIS.T&&!GC.done){GC.done=true;'
ON = 'document.documentElement.classList.add("gc-done");'
CSS = '<style id="tc-hint-once">html:not(.gc-done) .glg-h{display:none!important}</style>'
for rel in FILES:
    f = os.path.join(ROOT, rel)
    s = open(f, encoding='utf-8').read()
    if 'tc-hint-once' in s:
        print(rel, 'already done')
        continue
    assert s.count(INIT) == 1 and s.count(SET) == 1 and s.count('</head>') >= 1, rel
    s = s.replace(INIT, INIT + '/*tc-hint-once*/if(GC.done)' + ON)
    s = s.replace(SET, SET + ON)
    s = s.replace('</head>', CSS + '</head>', 1)
    open(f, 'w', encoding='utf-8').write(s)
    print(rel, 'changed')
