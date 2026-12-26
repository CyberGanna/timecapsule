#!/usr/bin/env python3
"""Home page (signed out): second review Gabriele shared on 2026-12-20.

1. TimeCoins step: trust instead of "build a reputation".
2. Promise "Your words, your choice": says who decides whether a conversation
   is preserved.
3. The three counters on the globe no longer start at 0 in the page source
   (see below).

Text is replaced only where it is shown (between tags), so the patch is
idempotent. Run after landing-chapters/ and landing-voice/patch_calm.py,
before lang-dormant/ and fouc/, then re-run landing-share/build.py.
Usage: python3 landing-review2/patch.py [files]
"""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = sys.argv[1:] or [
    "landing/body.html", "landing/timecapsule-landing.html",
    "landing/timecapsule-landing-artifact.html"]

# (shown text before, after, Italian, Spanish)
EDITS = [
    ("Appreciate valuable contributions. TimeCoins recognize participation and help build a reputation over time.",
     "Appreciate valuable contributions. TimeCoins recognize them, and trust grows through participation over time.",
     "Apprezza i contributi di valore. I TimeCoins li riconoscono, e la fiducia cresce con la partecipazione nel tempo.",
     "Valora las aportaciones valiosas. Los TimeCoins las reconocen, y la confianza crece con la participación a lo largo del tiempo."),
    ("Choose whether to appear under your name or anonymously. You can change your choice at any time.",
     "Each table decides whether to preserve its conversation. You decide whether to appear under your name or anonymously, and can change that at any time.",
     "Ogni tavolo decide se conservare la propria conversazione. Tu decidi se apparire con il tuo nome o in forma anonima, e puoi cambiare idea in qualsiasi momento.",
     "Cada mesa decide si conserva su conversación. Tú decides si apareces con tu nombre o de forma anónima, y puedes cambiarlo cuando quieras."),
]
QUESTIONS = []
DICTAT = '"See today\'s tables":['


def js(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


new = []
for rel in FILES:
    p = os.path.join(ROOT, rel)
    s = o = open(p, encoding="utf8").read()
    words = []
    for old, en, it, es in EDITS:
        if ">" + en + "<" not in s:
            assert ">" + old + "<" in s, (rel, old[:40])
            s = s.replace(">" + old + "<", ">" + en + "<")
        words.append((en, it, es))
    for h, en, it, es in QUESTIONS:
        q = '<p class="lp-cq">' + en + "</p>"
        if q not in s:
            assert s.count(h) == 1, (rel, h)
            s = s.replace(h, h + q)
        words.append((en, it, es))
    # the globe counters count up to these numbers in a browser; a reader that
    # does not run the page's script (a search engine, a text preview) saw 0
    for k, v in (("np", "650"), ("nt", "89"), ("nc", "42")):
        s = s.replace('<b id="%s">0</b>' % k, '<b id="%s">%s</b>' % (k, v))
    j = s.find(DICTAT)
    if j >= 0:
        s = s[:j] + "".join("%s:[%s,%s,%s]," % (js(e), js(it), js(es), js(e)) for e, it, es in words
                            if (js(e) + ":[") not in s) + s[j:]
    new = words
    if s != o:
        open(p, "w", encoding="utf8").write(s)
    print(rel, "changed" if s != o else "already done")
d = os.path.join(ROOT, "landing/dict-landing.txt")
t = open(d, encoding="utf8").read()
add = "".join("%s|%s|%s\n" % w for w in new if ("\n" + w[0] + "|") not in "\n" + t)
if add:
    open(d, "w", encoding="utf8").write(t.rstrip("\n") + "\n" + add)
