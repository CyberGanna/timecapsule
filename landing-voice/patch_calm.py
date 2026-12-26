#!/usr/bin/env python3
"""Home page (signed out): calmer closing section (Gabriele, 2026-12-20:
"The title is not readable and it is important. Too much going on. Your eye
doesn't know what to read.").

Run after landing-voice/patch.py. The small spaced line becomes part of the
title: one heading in two lines, "This place needs your voice." (light) and
"Pull up a chair." (bold). Under it only the three sentences and the two
buttons; the line under the buttons is gone.

Marker "tc-landcalm". Idempotent. Before lang-dormant/ and fouc/, then re-run
landing-share/build.py.
Usage: python3 landing-voice/patch_calm.py [files]
"""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = sys.argv[1:] or [
    "landing/body.html", "landing/timecapsule-landing.html",
    "landing/timecapsule-landing-artifact.html"]
T = ("This place needs your voice.", "Questo posto ha bisogno della tua voce.", "Este lugar necesita tu voz.")
CSS = ('<style id="tc-landcalm">'
       ".lp-end h2.lp-eh span{display:block}"
       ".lp-end h2.lp-eh span+span{font-weight:600;margin-top:.12em}"
       ".lp-end h2.lp-eh+.sub{margin-top:26px;text-wrap:balance}"
       ".lp-end .acts{margin-top:36px}"
       "</style>")
HEAD = re.compile(r'<p class="lp-evo">[^<]*</p><h2 id="h-end">([^<]*)</h2>')
NEXT = re.compile(r'\s*<p class="lp-enx">[^<]*</p>')
DICTAT = '"See today\'s tables":['


def js(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


for rel in FILES:
    p = os.path.join(ROOT, rel)
    s = o = open(p, encoding="utf8").read()
    if "tc-landcalm" not in s:
        assert HEAD.search(s) and NEXT.search(s), rel
        s = HEAD.sub(lambda m: CSS + '<h2 id="h-end" class="lp-eh"><span>' + T[0] + "</span><span>" + m.group(1) + "</span></h2>", s, 1)
        s = NEXT.sub("", s, 1)
        j = s.find(DICTAT)
        if j >= 0 and (js(T[0]) + ":[") not in s:
            s = s[:j] + "%s:[%s,%s,%s]," % (js(T[0]), js(T[1]), js(T[2]), js(T[0])) + s[j:]
    if s != o:
        open(p, "w", encoding="utf8").write(s)
    print(rel, "changed" if s != o else "already done")
d = os.path.join(ROOT, "landing/dict-landing.txt")
t = open(d, encoding="utf8").read()
if ("\n" + T[0] + "|") not in "\n" + t:
    open(d, "w", encoding="utf8").write(t.rstrip("\n") + "\n" + "|".join(T) + "\n")
