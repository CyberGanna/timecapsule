#!/usr/bin/env python3
"""Home page (signed out): the opening line of the master vision document
sits under the "Go deeper" heading (Gabriele, 2026-12-20):
"When machines can do almost everything, being human together becomes even
more important." Same quote style as the sentence under What we promise
(needs landing-voice/patch.py, which defines .lp-prq).

Marker "tc-landdq". Idempotent. Before lang-dormant/ and fouc/, then re-run
landing-share/build.py.
Usage: python3 landing-deep-line/patch.py [files]
"""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = sys.argv[1:] or [
    "landing/body.html", "landing/timecapsule-landing.html",
    "landing/timecapsule-landing-artifact.html"]
T = ("When machines can do almost everything, being human together becomes even more important.",
     "Quando le macchine sanno fare quasi tutto, essere umani insieme diventa ancora più importante.",
     "Cuando las máquinas pueden hacer casi todo, ser humanos juntos se vuelve aún más importante.")
H = '<h2 id="h-deep">Go deeper</h2>'
ADD = '<style id="tc-landdq">.lp-prq.lp-dq{margin-bottom:0}</style><p class="lp-prq lp-dq">' + T[0] + "</p>"
DICTAT = '"See today\'s tables":['


def js(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


for rel in FILES:
    p = os.path.join(ROOT, rel)
    s = o = open(p, encoding="utf8").read()
    if "tc-landdq" not in s:
        assert s.count(H) == 1 and ".lp-prq{" in s, rel
        s = s.replace(H, H + ADD)
        j = s.find(DICTAT)
        if j >= 0:
            s = s[:j] + "%s:[%s,%s,%s]," % (js(T[0]), js(T[1]), js(T[2]), js(T[0])) + s[j:]
    if s != o:
        open(p, "w", encoding="utf8").write(s)
    print(rel, "changed" if s != o else "already done")
d = os.path.join(ROOT, "landing/dict-landing.txt")
t = open(d, encoding="utf8").read()
if ("\n" + T[0] + "|") not in "\n" + t:
    open(d, "w", encoding="utf8").write(t.rstrip("\n") + "\n" + "|".join(T) + "\n")
