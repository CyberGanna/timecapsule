#!/usr/bin/env python3
"""Home page (signed out) only: the wordmark beside the logo reads "sitdown" with "society"
under it (Gabriele, 2026-12-22: "change tellorum with this logo", with a picture of the
stacked wordmark). It replaces the "tellorum" wordmark of landing-wordmark/ in the header,
the footer and the long-read reader.

The wordmark is the one agreed on the SitDownSociety mock-ups: "sitdown" in Sora 600, and
"society" in Sora 300 at .413 of its size, letter-spaced so that the INK of both lines is
equally wide (lined up by ink, not by text box). The two-bubble mark and its colours stay.
The page copy still says TimeCapsule; no other page is touched.

Idempotent. Run after landing-wordmark/patch.py (and after landing-123/), before
lang-dormant/ and fouc/ on a rebuilt page, then landing-share/build.py (which makes the
open page B, landing/sitdown-home.html).
  python3 landing-sitdown/patch.py
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = sys.argv[1:] or ["landing/body.html", "landing/timecapsule-landing.html",
                         "landing/timecapsule-landing-artifact.html"]
OLD = "<b>tellorum</b>"
NEW = '<span class="sds"><b>sitdown</b><i>society</i></span>'
STYLE = (
    '<style id="tc-sitdown">'
    ".sds{display:inline-flex;flex-direction:column;align-items:flex-start;line-height:1;"
    "font-family:Sora,ui-sans-serif,system-ui,sans-serif;font-size:1.2em;vertical-align:middle}"
    "html body .sds b{font:inherit!important;font-weight:600!important;letter-spacing:-.024em!important;line-height:1!important}"
    "html body .sds i{font:inherit!important;font-style:normal!important;font-weight:300!important;font-size:.413em!important;"
    "line-height:1!important;margin:.26em -.9678em 0 .1573em!important;letter-spacing:.9678em!important;white-space:nowrap}"
    "#tch .tch-logo .tch-wm .sds{font-size:23px}"
    "</style>"
)
OLDSTYLE = re.compile(r'<style id="tc-tellorum">.*?</style>', re.S)

for rel in FILES:
    p = os.path.join(ROOT, rel)
    s = o = open(p, encoding="utf8").read()
    s = s.replace(OLD, NEW)
    s = OLDSTYLE.sub("", s)
    s = re.sub(r'<style id="tc-sitdown">.*?</style>', "", s, flags=re.S)
    if NEW in s:
        at = s.rfind("<a ", 0, s.find(NEW))
        if at < 0:
            at = s.find(NEW)
        s = s[:at] + STYLE + s[at:]
    if s != o:
        open(p, "w", encoding="utf8").write(s)
    print(rel, "changed" if s != o else "already done", s.count(NEW), "wordmark(s)")
