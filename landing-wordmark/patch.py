#!/usr/bin/env python3
"""Home page (signed out) only: the logo is the tellorum logo.

1. The wordmark beside the logo reads "tellorum" (header, footer, long-read
   reader).
2. The wordmark is set in Quicksand 600 with open spacing, and the two bubbles
   take the colours of the tellorum logo picture (violet #534BFC, teal #00B0CB,
   overlap #0046AE). The eight letters of the font are embedded in the page
   (quicksand-tellorum.b64), so nothing extra is loaded.

No other page is touched. Idempotent.
Re-run after rebuilding the landing (build.py brings the old logo back),
after landing-now/, before lang-dormant/ and fouc/.

  python3 landing-wordmark/patch.py            # the three landing files
  python3 landing-wordmark/patch.py <file>...  # given files
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FILES = [
    "landing/body.html",
    "landing/timecapsule-landing.html",
    "landing/timecapsule-landing-artifact.html",
]
OLD = ("<b>time</b><i>capsule</i>", "<b>time</b>capsule")
NEW = "<b>tellorum</b>"
COLOURS = (("#7C5CFF", "#534BFC"), ("#17C3C8", "#00B0CB"), ("#3B2A9E", "#0046AE"))
MARK = "tc-tellorum"
LOGO = re.compile(r"<svg[^>]*viewBox=\"0 -6 110 82\"(?:(?!</svg>).)*</svg>(?=<span[^>]*><b>tellorum</b>)", re.S)

with open(os.path.join(HERE, "quicksand-tellorum.b64")) as f:
    FONT = f.read().strip()

STYLE = (
    '<style id="' + MARK + '">'
    "@font-face{font-family:'Tellorum Mark';font-style:normal;font-weight:300 700;font-display:block;"
    "src:url(data:font/woff2;base64," + FONT + ") format('woff2')}"
    "#tch .tch-logo .tch-wm b,.tcf-logo span b,.lwm b{font-family:'Tellorum Mark',Sora,ui-sans-serif,sans-serif;"
    "font-weight:600;font-size:1.19em;line-height:1;letter-spacing:.07em}"
    "</style>"
)


def recolour(m):
    svg = m.group(0)
    for old, new in COLOURS:
        svg = svg.replace(old, new)
    return svg


def patch(path):
    with open(path, encoding="utf-8") as f:
        src = f.read()
    s = src
    for old in OLD:
        s = s.replace(old, NEW)
    s, logos = LOGO.subn(recolour, s)
    if MARK not in s:
        first = s.find(NEW)
        # the style goes just before the first logo link, so it works in body.html too
        at = s.rfind("<a ", 0, first)
        s = s[:at] + STYLE + s[at:]
    if s != src:
        with open(path, "w", encoding="utf-8") as f:
            f.write(s)
    print("%s: %s, %d logo(s)" % (path, "changed" if s != src else "already done", logos))


if __name__ == "__main__":
    for p in sys.argv[1:] or [os.path.join(ROOT, f) for f in FILES]:
        patch(p)
