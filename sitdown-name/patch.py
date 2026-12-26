#!/usr/bin/env python3
"""Every page: the name in the texts is SitDownSociety (Gabriele, 2026-12-24: "Replace
timecapsule with SitDownSociety"; always one word, no spaces).

Everything a visitor reads changes: page text, page titles, screen reader labels, FAQ,
Guides, Terms, the sample emails, and the Italian, Spanish and Greek kept in each page
(dictionary keys change together with the text they translate, so they still match).

Left alone on purpose:
- file names and paths (timecapsule-table.html, Introduction-to-TimeCapsule.pdf);
- sample web and email addresses (timecapsule.app/t/..., hello@timecapsule.app);
- PDFs, slides and old mock-ups (manifesto/, presentations/, profile-options/, logo/,
  conv-calm/); the home pages (landing/) are done by landing-sitdown/patch.py;
- the internal index of prototypes (index.html), which names the PDFs by their titles;
- TimeCoins, which keep their name.

Idempotent. Run it LAST of the content patches after rebuilding any page (the sources
and older patches still write the old name), before lang-dormant/ and fouc/.
  python3 sitdown-name/patch.py            # every page in the repository
  python3 sitdown-name/patch.py <file>...  # given files
"""
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = ("landing", "manifesto", "presentations", "profile-options", "logo", "conv-calm",
        "sitdownsociety", "node_modules", "build-plan", "journey", "notes")
SKIP_FILES = ("index.html",)
EXTRA = ("live-table/live-real.js",)
OLD = "Time" + "Capsule"
NEW = "SitDownSociety"
# not inside a file name or path: no letter, digit, "/" or "-" before, no letter, digit or
# "-" after, and not "TimeCapsule.pdf"
NAME = re.compile(r"(?<![\w/\-])" + OLD + r"(?![\w\-]|\.pdf)")


def patch(rel):
    p = os.path.join(ROOT, rel)
    with open(p, encoding="utf8") as f:
        s = o = f.read()
    s, n = NAME.subn(NEW, s)
    if s != o:
        with open(p, "w", encoding="utf8") as f:
            f.write(s)
        print(rel, n, "changed")


if __name__ == "__main__":
    files = sys.argv[1:]
    if not files:
        os.chdir(ROOT)
        files = sorted(f for f in glob.glob("**/*.html", recursive=True)
                       if f.split(os.sep)[0] not in SKIP and f not in SKIP_FILES)
        files += [f for f in EXTRA if os.path.exists(f)]
    for rel in files:
        patch(rel)
