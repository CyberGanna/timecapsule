#!/usr/bin/env python3
"""TRIAL ONLY (2026-12-30): three ways to make "there is more below the globe" obvious on phones and iPads.
Builds landing/globe-scroll-test.html, a copy of the home page that reads ?v=a, ?v=b or ?v=c
(no ?v = the page as it is today). Nothing here touches the real home page.
  a  the page always scrolls; a sideways drag turns the globe; a small South / North switch tilts it
  b  the whole globe is on screen (smaller); the page always scrolls; a sideways drag turns it
  d  like a, without the button: turning the globe sideways spirals it south (3 turns), then back north
  c  today's drag kept (planet tilts, then scrolls), iPad gets it too; next section peeks in + scroll cue
  python3 globe-scroll/build.py
"""
import os
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
s = open(os.path.join(ROOT, 'landing/timecapsule-landing.html'), encoding='utf8').read()
OLD = 'if(!matchMedia("(max-width:760px)").matches||e.touches.length!==1'
assert s.count(OLD) == 1
s = s.replace(OLD, 'if(window.__gsOff||!(window.__gsWide||matchMedia("(max-width:760px)").matches)||e.touches.length!==1')
L = '<a class="lp-down" href="#what"><span>What it is</span>'
assert s.count(L) == 1
s = s.replace(L, L.replace('What it is', 'Learn more'))      # Gabriele 2026-12-30: "Learn more" instead of "What it is"
# Gabriele 2026-12-30: "increase 22% size of learn more" (10.5px -> 12.8px, arrow 18 -> 22)
BIG = '<style id="tc-learn-more-size">.lp-down{font-size:12.8px!important;gap:7px!important}.lp-down svg{width:22px!important;height:22px!important}</style>'
assert s.count('</head>') == 1
s = s.replace('</head>', BIG + '</head>')
# Gabriele 2026-12-31: "center tap a dot to listen in" (phones): words and arrow above the top of the globe,
# and the globe starts a little lower so they have their own line under Join
for a, n in [('const th=Math.min(35*rad,', 'const th=(window.__gsCentre&&W<760)?0:Math.min(35*rad,'), ('var GAP=30,', 'var GAP=window.__gsCentre?78:30,')]:
    assert s.count(a) == 1, a
    s = s.replace(a, n)
s = s.replace('<script id="tc-globe-lower">', '<script>try{if(/^[abcd]$/i.test(new URLSearchParams(location.search).get("v")||"")&&matchMedia("(pointer:coarse)").matches)window.__gsCentre=true}catch(e){}</script><script id="tc-globe-lower">', 1)
JS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'trial.js'), encoding='utf8').read()
assert s.count('</body>') == 1
s = s.replace('</body>', '<script id="tc-globe-scroll-trial">' + JS + '</script></body>')
open(os.path.join(ROOT, 'landing/globe-scroll-test.html'), 'w', encoding='utf8').write(s)
print('built landing/globe-scroll-test.html')
