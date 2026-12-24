#!/usr/bin/env python3
"""Home page (signed out): the type rule (Gabriele, 2026-12-20, "Adjust type
font rules home page"; the rule itself is in serif-rule/patch.py).

Sans (Sora) is the live product and the page's own copy: table titles on the
Find a table cards, the Go deeper list, the Our roots paragraph, the chapter
numbers, and the two product pictures (they named Manrope, which the page
never loads, so they fell back to the device font). Serif stays only for
words to read at length: the long-read chapters (manifesto).

One style block, marker "tc-landtype" (an older block is replaced), placed
before </body>, or appended when the file has none. Idempotent. Run after
landing-now/ and landing-wordmark/, before lang-dormant/ and fouc/, then
re-run landing-share/build.py.
Usage: python3 landing-type/patch.py [files]
"""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = sys.argv[1:] or [
    "landing/body.html", "landing/timecapsule-landing.html",
    "landing/timecapsule-landing-artifact.html"]
SANS = "'Sora',ui-sans-serif,system-ui,sans-serif"
CSS = """<style id="tc-landtype">
/* table titles on the Find a table cards: same as the Tables page cards */
html body .lf-cc h4{font-family:%(s)s!important;font-weight:500!important;font-size:19.5px!important;line-height:1.32!important;letter-spacing:-.012em!important}
@media(max-width:1100px){html body .lf-cc h4{font-size:18px!important}}
/* Go deeper list and reader tabs: numbers and one-line descriptions */
html body .lp-chl i{font-family:%(s)s!important;font-weight:300!important;font-size:22px!important}
html body .lp-chl span{font-family:%(s)s!important;font-weight:300!important;font-size:16px!important;line-height:1.5!important}
@media(max-width:760px){html body .lp-chl span{font-size:15px!important}}
html body .rd-tabs button i{font-family:%(s)s!important;font-size:14px!important}
/* Our roots paragraph */
html body .lp-rt p{font-family:%(s)s!important;font-weight:300!important;font-size:19px!important;line-height:1.62!important}
@media(max-width:640px){html body .lp-rt p{font-size:17px!important}}
/* product pictures */
html body .lp-cards,html body .lcall{font-family:%(s)s!important}
</style>""" % {"s": SANS}
OLD = re.compile(r'<style id="tc-landtype">.*?</style>', re.S)
for rel in FILES:
    p = os.path.join(ROOT, rel)
    s = o = open(p, encoding="utf8").read()
    s = OLD.sub("", s)
    i = s.rfind("</body>")
    s = s[:i] + CSS + s[i:] if i >= 0 else s.rstrip("\n") + "\n" + CSS + "\n"
    if s != o:
        open(p, "w", encoding="utf8").write(s)
    print(rel, "changed" if s != o else "already done")
