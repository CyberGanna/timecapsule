#!/usr/bin/env python3
"""A copy of the signed-out home page to send to a friend, with the
TimeCapsule logo (wordmark "timecapsule", original bubble colours).

  landing/timecapsule-landing.html  ->  landing/timecapsule-home.html

The copy is the home page as it is today with landing-wordmark/patch.py
undone. functions/_middleware.js lets this one page through without the site
password; every other page still asks for it.

Re-run after any change to the home page, as the very last step (after
landing-wordmark/, lang-dormant/ and fouc/):

  python3 landing-share/build.py
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "landing/timecapsule-landing.html")
OUT = os.path.join(ROOT, "landing/timecapsule-home.html")
COLOURS = (("#534BFC", "#7C5CFF"), ("#00B0CB", "#17C3C8"), ("#0046AE", "#3B2A9E"))
LOGO = re.compile(r"<svg[^>]*viewBox=\"0 -6 110 82\"(?:(?!</svg>).)*</svg>(?=<span[^>]*><b>tellorum</b>)", re.S)
STYLE = re.compile(r'<style id="tc-tellorum">.*?</style>', re.S)


def recolour(m):
    svg = m.group(0)
    for new, old in COLOURS:
        svg = svg.replace(new, old)
    return svg


with open(SRC, encoding="utf-8") as f:
    s = f.read()
s, logos = LOGO.subn(recolour, s)
s, styles = STYLE.subn("", s)
# the long-read reader's wordmark had no italic part; header and footer did
s = s.replace('<span class="lwm"><b>tellorum</b>', '<span class="lwm"><b>time</b>capsule')
s, marks = re.subn(r"<b>tellorum</b>", "<b>time</b><i>capsule</i>", s)
assert logos in (2, 3) and styles == 1 and marks == 2 and "tellorum" not in s.lower(), (logos, styles, marks)
with open(OUT, "w", encoding="utf-8") as f:
    f.write(s)
print("landing/timecapsule-home.html written: %d logos, %d wordmarks" % (logos, marks + 1))
