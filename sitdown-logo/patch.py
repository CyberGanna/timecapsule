#!/usr/bin/env python3
"""Every page: the logo is the one of the signed-out home page (Gabriele, 2026-12-23:
"Replace all the timecapsule logos with the new sitdownsociety that is currently on the
signed out home pages").

1. The wordmark beside the mark reads "sitdown" with "society" under it, the stacked
   wordmark of landing-sitdown/patch.py: "sitdown" in Sora 600, "society" in Sora 300 at
   .413 of its size, letter-spaced so the ink of both lines is equally wide.
2. The two bubbles take the home page colours (violet #534BFC, teal #00B0CB, overlap
   #0046AE).

Only the logo changes: the name in running text, titles and emails is left as it is.
The home pages (landing/) are done by landing-sitdown/patch.py and are not touched here;
PDFs, slides and old mock-ups (manifesto/, presentations/, profile-options/, logo/,
conv-calm/) keep their logo.

Idempotent. Re-run after rebuilding any page, after logo-world/ and the other header
patches, before lang-dormant/ and fouc/.
  python3 sitdown-logo/patch.py            # every page in the repository
  python3 sitdown-logo/patch.py <file>...  # given files
"""
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = ("landing", "manifesto", "presentations", "profile-options", "logo", "conv-calm",
        "sitdownsociety", "node_modules")
OLD = ("<b>time</b><i>capsule</i>", "<b>time</b>capsule")
NEW = '<span class="sds"><b>sitdown</b><i>society</i></span>'
COLOURS = (("#7C5CFF", "#534BFC"), ("#17C3C8", "#00B0CB"), ("#3B2A9E", "#0046AE"))
LOGO = re.compile(r"<svg[^>]*viewBox=\"0 -6 110 82\"(?:(?!</svg>).)*</svg>", re.S)
MARK = "tc-sitdown-logo"
STYLE = (
    '<style id="' + MARK + '">'
    ".sds{display:inline-flex;flex-direction:column;align-items:flex-start;line-height:1;"
    "font-family:Sora,ui-sans-serif,system-ui,sans-serif;font-size:1.2em;vertical-align:middle}"
    "html body .sds b{font:inherit!important;font-weight:600!important;letter-spacing:-.024em!important;line-height:1!important}"
    "html body .sds i{font:inherit!important;font-style:normal!important;font-weight:300!important;font-size:.413em!important;"
    "line-height:1!important;margin:-.1em -.9678em 0 .1573em!important;letter-spacing:.9678em!important;white-space:nowrap}"
    "#tch .tch-logo .tch-wm .sds{font-size:23px}"
    "</style>"
)
OLDSTYLE = re.compile(r'<style id="' + MARK + r'">.*?</style>', re.S)


def recolour(m):
    svg = m.group(0)
    for old, new in COLOURS:
        svg = svg.replace(old, new)
    return svg


def patch(rel):
    p = os.path.join(ROOT, rel)
    with open(p, encoding="utf8") as f:
        s = o = f.read()
    for old in OLD:
        s = s.replace(old, NEW)
    if NEW not in s:
        return
    s = LOGO.sub(recolour, s)
    s = OLDSTYLE.sub("", s)
    m = re.search(r"<head[^>]*>", s)
    if m:  # first thing in the head: some pages close their head late, after the header
        at = m.end()
    else:  # a fragment: the style goes just before the first logo
        first = s.find(NEW)
        at = max(s.rfind("<a ", 0, first), s.rfind("<div", 0, first))
        if at < 0:
            at = first
    s = s[:at] + STYLE + s[at:]
    if s != o:
        with open(p, "w", encoding="utf8") as f:
            f.write(s)
    print(rel, "changed" if s != o else "already done", s.count(NEW), "wordmark(s)")


if __name__ == "__main__":
    files = sys.argv[1:]
    if not files:
        os.chdir(ROOT)
        files = sorted(f for f in glob.glob("**/*.html", recursive=True)
                       if f.split(os.sep)[0] not in SKIP)
    for rel in files:
        patch(rel)
