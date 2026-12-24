#!/usr/bin/env python3
"""Three one-time tips for new members (Gabriele, 2026-12-14). No pop-ups: small
bubbles in the look of the swipe tip, each shown at one moment and gone after a tap.

1. Tables page, first visits after sign-up: "Welcome, Sofia. Swipe a live table
   left to listen in. Join when you feel like talking." On phones it takes the
   place of the swipe tip's text (one bubble, never two); on desktop it says
   "Listen in to a live table...", and its arrow points at the first "Listen in" button
   (Gabriele 2026-12-24: the tip should point at the section above the buttons). Until their
   first table a new member also has none of the sample chairs ("Go back in", "Chair saved").
2. Award step after a table, the first time: "Tap + to thank someone who made
   you think." Finishing the award flow marks the first table as done.
3. Back on the Tables page after that first table: one card at the top of the
   page, "Find people on your wavelength. Add a book or a film you love to your
   profile. It helps the right people find you." (2026-12-23, replaces the bubble under the
   avatar). It opens onboarding/#fill, see onboarding-2step/.

State is kept per browser (localStorage tc-new, tc-new-name, tc-nut1, tc-nut2,
tc-nut3, tc-first-table); sign-up sets tc-new (onboarding-2step/signup.js). Prototype: add ?tips=1 or ?tips=3
to the Tables page address, or ?tips to the award page, to see a tip again.

Idempotent (blocks are replaced). Run after tables-phone-v2/ and the other
page patches, before fouc/.
"""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
rd = lambda n: open(os.path.join(HERE, n), encoding="utf8").read()
CARD = open(os.path.join(ROOT, "onboarding-2step", "tables.css"), encoding="utf8").read()
CSS = '<style id="tc-nut-css">' + rd("tips.css") + '</style>'
JOBS = [
 (["help/live-pages/agenda.html", "invite/pages/agenda.html"], CSS.replace("</style>", CARD + "</style>") + '<script id="tc-nut-js">' + rd("tables.js") + '</script>'),
 (["rate-tip/timecapsule-rate-tip.html"], CSS + '<script id="tc-nut-js">' + rd("award.js") + '</script>'),
]
OLD = re.compile(r'(<style id="tc-nut-css">.*?</style>)?<script id="tc-nut-js">.*?</script>', re.S)
for files, block in JOBS:
    for rel in files:
        p = os.path.join(ROOT, rel)
        if not os.path.exists(p): continue
        s = open(p, encoding="utf8").read()
        if OLD.search(s):  # keep its place, other patches come after it
            s = OLD.sub(lambda m: block, s, count=1)
        else:
            i = s.rfind("</body>")
            s = s[:i] + block + s[i:] if i >= 0 else s + block
        open(p, "w", encoding="utf8").write(s)
        print("patched", rel)
