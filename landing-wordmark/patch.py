#!/usr/bin/env python3
"""Home page (signed out) only: the wordmark reads "tellorum" (bold, one weight).

Replaces the wordmark text beside the logo in the header, the footer and the
long-read reader. No other page is touched. Idempotent.
Re-run after rebuilding the landing (build.py brings the old wordmark back),
before lang-dormant/ and fouc/.

  python3 landing-wordmark/patch.py            # the three landing files
  python3 landing-wordmark/patch.py <file>...  # given files
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = [
    "landing/body.html",
    "landing/timecapsule-landing.html",
    "landing/timecapsule-landing-artifact.html",
]
OLD = ("<b>time</b><i>capsule</i>", "<b>time</b>capsule")
NEW = "<b>tellorum</b>"


def patch(path):
    with open(path, encoding="utf-8") as f:
        s = f.read()
    n = 0
    for old in OLD:
        n += s.count(old)
        s = s.replace(old, NEW)
    if n:
        with open(path, "w", encoding="utf-8") as f:
            f.write(s)
    print("%s: %d replaced, %d wordmark(s) now tellorum" % (path, n, s.count(NEW)))


if __name__ == "__main__":
    for p in sys.argv[1:] or [os.path.join(ROOT, f) for f in FILES]:
        patch(p)
