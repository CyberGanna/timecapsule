#!/usr/bin/env python3
"""Home page (signed out) only: the two-chairs mark replaces the two-bubble mark beside the
"sitdown society" wordmark, in the header and the footer (Gabriele, 2026-12-31, with a
picture of the lockup: "put this logo (decrease the size of the chairs first 22%) into the
signed out homepage"). A trial: no other page is touched, page A of the A/B test
(landing/timecapsule-home.html) keeps the bubbles.

The mark is the one of the brand identity document: two identical chairs, teal and violet
mirrored, the violet back in front of the teal back, the teal seat in front of the violet
one. The two dots are real holes, so the page shows through on any background.
Size: first 22% smaller than in his picture, then fitted to the height of the words, with
"society" two points bigger (see STYLE).

Idempotent. Run after landing-sitdown/patch.py, before lang-dormant/ and fouc/ on a
rebuilt page, then landing-share/build.py.
  python3 landing-chairs/patch.py
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = sys.argv[1:] or ["landing/timecapsule-landing.html", "landing/timecapsule-landing-artifact.html"]
OLD = re.compile(r"<svg[^>]*viewBox=\"0 -6 110 82\"(?:(?!</svg>).)*</svg>", re.S)
CHAIR = ("M0 141C0 63.1 63.1 0 141 0C218.9 0 282 63.1 282 141L282 222C325.1 222 360 256.9 360 300"
         "L360 420L284 420L284 294L76 294L76 420L0 420Z")
HOLE = "M185 141a44 44 0 1 0-88 0a44 44 0 1 0 88 0Z"
NEW = (
    '<svg class="sdc" viewBox="0 0 502 420" aria-hidden="true" fill-rule="evenodd">'
    '<path fill="#534BFC" transform="translate(502 0) scale(-1 1)" d="' + CHAIR + HOLE + '"/>'
    '<path fill="#00B0CB" d="' + CHAIR + HOLE + '"/>'
    '<path fill="#534BFC" d="M245.59 222A141 141 0 1 1 476.41 222ZM405 141a44 44 0 1 0-88 0a44 44 0 1 0 88 0Z"/>'
    "</svg>"
)
STYLE = (
    '<style id="tc-chairs">'
    # "society" two points bigger (Gabriele, 2026-12-31: "society 1 point bigger", "1 more point"):
    # half the size of "sitdown" (11.5px beside 23px, was 9.5px), its letters a little closer so
    # that its ink is still exactly as wide as "sitdown".
    "html body span.sds i{font-size:.5em!important;letter-spacing:.7251em!important;"
    "margin:-.1907em -.7251em 0 .0163em!important}"
    # The chairs fit the height of the words (Gabriele: "make the logo smaller to perfectly fit
    # in the height of the words"): from the top of sitdown's tall letters down to the line
    # society stands on. 1.2437 x the size of "sitdown" high; gap = .135 of sitdown's width.
    "#tch .tch-logo{gap:12.3px}"
    "#tch .tch-logo svg.sdc{width:34.19px;height:28.6px}"
    ".tcf-logo{gap:9.6px}"
    ".tcf-logo svg.sdc{width:26.76px;height:22.39px}"
    "</style>"
)

for rel in FILES:
    p = os.path.join(ROOT, rel)
    s = o = open(p, encoding="utf8").read()
    s = OLD.sub(NEW, s)
    s = re.sub(r'<style id="tc-chairs">.*?</style>', "", s, flags=re.S)
    at = s.find('<style id="tc-sitdown">')
    assert at > 0, rel + ": run landing-sitdown/patch.py first"
    s = s[:at] + STYLE + s[at:]
    if s != o:
        open(p, "w", encoding="utf8").write(s)
    print(rel, "changed" if s != o else "already done", s.count('class="sdc"'), "mark(s)")
