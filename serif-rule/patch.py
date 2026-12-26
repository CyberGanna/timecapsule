#!/usr/bin/env python3
"""The serif rule (Gabriele, 2026-12-20, chose "Sans tables, serif once saved").

Sans (Sora) is the live product: table titles on Tables cards, the table page,
the Host a table preview and step heading, the join sheet, and the phone
heading of the Tables page. Serif is kept only for words that were said and
kept: quotes, transcripts and the titles of saved conversations (those pages
are not touched here).

One style block, marker "tc-serifrule" (an older block is replaced), placed
before </body>. Idempotent. Run after every other patch of these pages,
before lang-dormant/ and fouc/.
Usage: python3 serif-rule/patch.py [files]
"""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = sys.argv[1:] or [
    "help/live-pages/agenda.html", "help/live-pages/create.html", "help/live-pages/table.html",
    "invite/pages/agenda.html", "invite/pages/create.html", "invite/pages/table.html",
    "table-detail/timecapsule-table.html"]
SANS = "'Sora',ui-sans-serif,system-ui,sans-serif"
CSS = """<style id="tc-serifrule">
/* table titles on Tables cards */
html body main .live .tbl.cc h3,html body main .live .tbl.cc h3 a,html body .tbl.cc h3{font-family:%(s)s!important;font-weight:500!important;font-size:19.5px!important;line-height:1.32!important;letter-spacing:-.012em!important}
@media(max-width:1100px){html body main .live .tbl.cc h3,html body main .live .tbl.cc h3 a,html body .tbl.cc h3{font-size:18px!important}}
/* table page title */
html body .tdm h1,html body .e-td h1{font-family:%(s)s!important;font-weight:500!important;font-size:30px!important;line-height:1.22!important;letter-spacing:-.02em!important}
@media(max-width:640px){html body .tdm h1,html body .e-td h1{font-size:22px!important;line-height:1.26!important}}
/* preview card, made-it title, summary, pop-up and join sheet titles */
html body .pvc h3,html body .cok .cktitle,html body .sum b,html body #tclb .lbtt,html body #sheet .tc-jv .jc-t{font-family:%(s)s!important;font-weight:500!important;letter-spacing:-.012em!important}
html body .pvc h3{font-size:19px!important;line-height:1.32!important}
/* page headings */
html body.tp2 .wrap>.hero h1{font-family:%(s)s!important;font-weight:400!important;font-size:32px!important;line-height:1.12!important;letter-spacing:-.03em!important}
html.tcsteps body #cpage .hs-title{font-family:%(s)s!important;font-weight:400!important;font-size:24px!important;line-height:1.2!important;letter-spacing:-.025em!important}
</style>""" % {"s": SANS}
OLD = re.compile(r'<style id="tc-serifrule">.*?</style>', re.S)
for rel in FILES:
    p = os.path.join(ROOT, rel)
    s = o = open(p, encoding="utf8").read()
    s = OLD.sub("", s)
    k = s.rfind("</body>")
    new = s[:k] + CSS + s[k:] if k >= 0 else s + CSS  # some copies have no </body>
    open(p, "w", encoding="utf8").write(new)
    print("patched" if new != o else "unchanged", rel)
