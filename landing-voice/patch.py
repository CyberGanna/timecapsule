#!/usr/bin/env python3
"""Home page (signed out): changes from the review Gabriele shared on
2026-12-20.

1. What we promise opens with the sentence from the long read: "A place where
   humans meet through technology, not a place where technology simulates the
   presence of humans." (a quote, so serif italic).
2. The closing invitation: small line "This place needs your voice" above
   "Pull up a chair.", the three sentences about what you may experience under
   it, and the practical line ("The next table is about to start...") moved
   under the buttons.

(The new second sentence of the Conversations section is in
landing-conv/patch.py.)

Marker "tc-landvoice". Idempotent. Run after landing-conv/, before
lang-dormant/ and fouc/, then re-run landing-share/build.py.
Usage: python3 landing-voice/patch.py [files]
"""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = sys.argv[1:] or [
    "landing/body.html", "landing/timecapsule-landing.html",
    "landing/timecapsule-landing-artifact.html"]
QUOTE = ("A place where humans meet through technology, not a place where technology simulates the presence of humans.",
         "Un luogo dove le persone si incontrano attraverso la tecnologia, non un luogo dove la tecnologia simula la presenza delle persone.",
         "Un lugar donde las personas se encuentran a través de la tecnología, no un lugar donde la tecnología simula la presencia de las personas.")
VOICE = ("This place needs your voice", "Questo posto ha bisogno della tua voce", "Este lugar necesita tu voz")
FEEL = ("Meet someone you've never met. Discover an idea you hadn't considered. Find people who make you see the world differently.",
        "Incontra qualcuno che non hai mai incontrato. Scopri un'idea a cui non avevi pensato. Trova persone che ti fanno vedere il mondo in modo diverso.",
        "Conoce a alguien que nunca has conocido. Descubre una idea que no habías considerado. Encuentra personas que te hagan ver el mundo de otra manera.")
NEXT = "The next table is about to start. Joining is free and takes a minute."
CSS = ("<style id=\"tc-landvoice\">"
       ".lp-prq{margin:14px 0 36px;max-width:780px;font-family:Newsreader,Georgia,serif;font-style:italic;"
       "font-size:24px;line-height:1.42;color:#C9CFF0;text-wrap:balance}"
       ".lp-end .lp-evo{margin:0 0 14px;font-family:'JetBrains Mono',ui-monospace,monospace;font-size:11px;"
       "letter-spacing:.2em;text-transform:uppercase;color:#A995FF}"
       ".lp-end .lp-enx{margin:26px 0 0;font-size:14.5px;color:#A9B0D6}"
       "@media(max-width:640px){.lp-prq{font-size:20px;margin-bottom:28px}}"
       "</style>")
PROM = "<h2>What we promise</h2>"
END = re.compile(r'(<h2 id="h-end">[^<]*</h2>)\s*<p class="sub">' + re.escape(NEXT) + r'</p>(\s*<div class="acts">.*?</div>)', re.S)
DICTAT = '"See today\'s tables":['


def js(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


for rel in FILES:
    p = os.path.join(ROOT, rel)
    s = o = open(p, encoding="utf8").read()
    if "tc-landvoice" not in s:
        assert PROM in s and END.search(s), rel
        s = s.replace(PROM, CSS + PROM + '<p class="lp-prq">' + QUOTE[0] + "</p>", 1)
        s = END.sub(lambda m: '<p class="lp-evo">' + VOICE[0] + "</p>" + m.group(1) + '\n  <p class="sub">' + FEEL[0] + "</p>"
                    + m.group(2) + '\n  <p class="lp-enx">' + NEXT + "</p>", s, 1)
        j = s.find(DICTAT)
        if j >= 0:
            s = s[:j] + "".join("%s:[%s,%s,%s]," % (js(e), js(it), js(es), js(e)) for e, it, es in (QUOTE, VOICE, FEEL)) + s[j:]
    if s != o:
        open(p, "w", encoding="utf8").write(s)
    print(rel, "changed" if s != o else "already done")
