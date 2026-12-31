#!/usr/bin/env python3
"""Home page on phones and iPads: testers could not tell they can scroll past the globe
(Gabriele 2026-12-30: "Most can't understand they can scroll down to see the rest of the home page...
the scrolling of the globe and the scrolling of the page is the same").
Measured before: on a phone a normal swipe on the planet moved the page by nothing (it tilted the
globe first); on an iPad no swipe on the first screen scrolled at all.

Now, on touch screens (script.js, marker tc-globe-scroll):
- a swipe up or down ALWAYS scrolls the page, wherever the finger starts (the hand-made scroll of
  globe-touch/ and globe-steady/ is switched off);
- a sideways drag turns the globe and carries it south little by little: three full turns reach the
  far south, turning on brings the north back (his idea, so the southern dots stay reachable);
- a flick sets the globe spinning; it slows down by itself until it stops; a tap stops it at once
  and does not start listening;
- the first screen is 86% of the height, so the next section shows; a "Learn more" pill sits on
  its top edge and goes after the first scroll;
- phones: no statistics; the teal "Tap a dot to listen in" line is centred.
Every screen: the cue under the globe says "Learn more" (was "What it is") and is 22% larger.
The header keeps "How it works" (his decision).

Idempotent. ORDER: after globe-touch/ and globe-steady/ and the other landing patches; before
lang-dormant/ and fouc/; then landing-share/build.py.
  python3 globe-scroll/patch.py
"""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..')
FILES = ['landing/body.html', 'landing/timecapsule-landing.html', 'landing/timecapsule-landing-artifact.html']
JS = open(os.path.join(HERE, 'script.js'), encoding='utf8').read()
OLD = 'if(!matchMedia("(max-width:760px)").matches||e.touches.length!==1'
LAB = '<a class="lp-down" href="#what"><span>What it is</span>'
BIG = '<style id="tc-learn-more-size">.lp-down{font-size:12.8px!important;gap:7px!important}.lp-down svg{width:22px!important;height:22px!important}</style>'
DICT = '"What it is":['
for rel in FILES:
    p = os.path.join(ROOT, rel)
    s = o = open(p, encoding='utf8').read()
    s = s.replace(LAB, LAB.replace('What it is', 'Learn more'))
    assert '<span>Learn more</span>' in s, rel
    if '<canvas id="c"' in s:          # the full pages; body.html is only the sections and gets the label alone
        s = s.replace(OLD, 'if(window.__gsOff||' + OLD[3:])
        assert 'if(window.__gsOff||!matchMedia' in s, rel
        if 'tc-learn-more-size' not in s:
            assert s.count('</head>') == 1, rel
            s = s.replace('</head>', BIG + '</head>')
        if '"Learn more":[' not in s and DICT in s:      # IT / ES for the dormant languages (Greek paused: English kept)
            s = s.replace(DICT, '"Learn more":["Scopri di più","Más información","Learn more"],' + DICT, 1)
        s = re.sub(r'<script id="tc-globe-scroll">.*?</script>', '', s, flags=re.S)
        assert s.count('</body>') == 1, rel
        s = s.replace('</body>', '<script id="tc-globe-scroll">' + JS + '</script></body>')
    if s != o: open(p, 'w', encoding='utf8').write(s)
    print(rel, 'changed' if s != o else 'already done')
