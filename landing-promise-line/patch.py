#!/usr/bin/env python3
"""Home page (signed out): the sentence that opens What we promise is the
opening line of the master vision document (Gabriele, 2026-12-20: "replacing
the phrase that is there now"):
"When machines can do almost everything, being human together becomes even
more important."
It replaces "A place where humans meet through technology, not a place where
technology simulates the presence of humans.", which stays in the long read
(chapter Why TimeCapsule).

The line is a reason, not a promise (Gabriele, 2026-12-20: "Maybe this is
not a promise though?"), so it stands ABOVE the heading "What we promise" and
leads into it, instead of sitting under it.

Text is replaced only where it is shown, so the patch is idempotent. Run
after landing-voice/patch.py, before lang-dormant/ and fouc/, then re-run
landing-share/build.py.
Usage: python3 landing-promise-line/patch.py [files]
"""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = sys.argv[1:] or [
    "landing/body.html", "landing/timecapsule-landing.html",
    "landing/timecapsule-landing-artifact.html"]
OLD = "A place where humans meet through technology, not a place where technology simulates the presence of humans."
T = ("When machines can do almost everything, being human together becomes even more important.",
     "Quando le macchine sanno fare quasi tutto, essere umani insieme diventa ancora più importante.",
     "Cuando las máquinas pueden hacer casi todo, ser humanos juntos se vuelve aún más importante.")
DICTAT = '"See today\'s tables":['


def js(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


for rel in FILES:
    p = os.path.join(ROOT, rel)
    s = o = open(p, encoding="utf8").read()
    new = '<p class="lp-prq">' + T[0] + "</p>"
    if new not in s and 'lp-prq-top' not in s:
        old = '<p class="lp-prq">' + OLD + "</p>"
        assert s.count(old) == 1, rel
        s = s.replace(old, new)
        j = s.find(DICTAT)
        if j >= 0 and (js(T[0]) + ":[") not in s:
            s = s[:j] + "%s:[%s,%s,%s]," % (js(T[0]), js(T[1]), js(T[2]), js(T[0])) + s[j:]
    under = "<h2>What we promise</h2>" + new
    if under in s:
        s = s.replace(under, '<p class="lp-prq lp-prq-top">' + T[0] + "</p><h2>What we promise</h2>")
        s = s.replace('<style id="tc-landvoice">', '<style id="tc-landvoice">.lp-prq.lp-prq-top{margin:0 0 30px}@media(max-width:640px){.lp-prq.lp-prq-top{margin-bottom:22px}}', 1)
    # a step larger (Gabriele, 2026-12-20: "Increase the font a bit of the italic")
    if "tc-prq-big" not in s:
        s = s.replace('<style id="tc-landvoice">', '<style id="tc-prq-big">.lp-prq.lp-prq-top{font-size:29px;line-height:1.38;max-width:860px}@media(max-width:640px){.lp-prq.lp-prq-top{font-size:23.5px}}</style><style id="tc-landvoice">', 1)
    if s != o:
        open(p, "w", encoding="utf8").write(s)
    print(rel, "changed" if s != o else "already done")
d = os.path.join(ROOT, "landing/dict-landing.txt")
t = open(d, encoding="utf8").read()
if ("\n" + T[0] + "|") not in "\n" + t:
    open(d, "w", encoding="utf8").write(t.rstrip("\n") + "\n" + "|".join(T) + "\n")
