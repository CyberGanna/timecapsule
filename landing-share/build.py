#!/usr/bin/env python3
"""Two copies of the signed-out home page that open WITHOUT the site password, to send to
friends and compare (Gabriele, 2026-12-22: "let's use these two pages for A, B testing").

  A  landing/timecapsule-home.html  the home page as it was until 2026-12-22: the long page,
     sitdown society wordmark since 2026-12-22 (landing-sitdown/patch.py puts it there).
     FROZEN: this script no longer rebuilds it. (It was made by an earlier
     version of this script, which undid landing-wordmark/ on a copy of the home page; see
     the git history.)
  B  landing/sitdown-home.html      today's home page as it is: the short page with
     "How it works" in three steps and the sitdown society wordmark.

  landing/timecapsule-landing.html  ->  landing/sitdown-home.html

functions/_middleware.js lets these two pages through without the password; every other
page, including the ones they link to, still asks for it. There is no visitor counting:
the test is done by sending A to some people and B to others and listening to them.

Re-run after any change to the home page, as the very last step (after landing-123/,
landing-sitdown/, lang-dormant/ and fouc/):

  python3 landing-share/build.py
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "landing/timecapsule-landing.html")
OUT = os.path.join(ROOT, "landing/sitdown-home.html")

with open(SRC, encoding="utf-8") as f:
    s = f.read()
assert "lp-123" in s and 'class="sds"' in s, "run landing-123/ and landing-sitdown/ first"
with open(OUT, "w", encoding="utf-8") as f:
    f.write(s)
print("landing/sitdown-home.html written (B). landing/timecapsule-home.html (A) is left as it is.")
