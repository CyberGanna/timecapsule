#!/usr/bin/env python3
"""Saved conversation on phones: "Change" opens the appear choice as a sheet from
the bottom (Gabriele, 2026-12-14: he found the small card in the page cramped on
a phone and was weighing a full page pop-up; the sheet is the middle way).

- Phones (640px and below) only, and only when opened with "Change". The first,
  unanswered question stays in the page as before; desktop is unchanged.
- The sheet is the same panel restyled, so saving works exactly as before:
  two large rows (As myself / Anonymous) with one line each on what they mean,
  the "Something you'd rather leave out?" link, a full-width Done.
- The link turns the sheet into a second step, "Leave something out", nearly
  full height, with the list of the person's own passages and a back arrow.
- Closes with Done, a tap outside, or Esc.

Idempotent (block is replaced). Run after appear-line/ and the other library
patches, before fouc/.
"""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
rd = lambda n: open(os.path.join(HERE, n), encoding="utf8").read()
BLOCK = '<style id="tc-appear-sheet-css">' + rd("sheet.css") + '</style><script id="tc-appear-sheet-js">' + rd("sheet.js") + '</script>'
P = os.path.join(ROOT, "library/timecapsule-library.html")
s = open(P, encoding="utf8").read()
s = re.sub(r'<style id="tc-appear-sheet-css">.*?</style><script id="tc-appear-sheet-js">.*?</script>', "", s, flags=re.S)
i = s.rfind("</body>")
s = s[:i] + BLOCK + s[i:] if i >= 0 else s + BLOCK
open(P, "w", encoding="utf8").write(s)
print("patched library")
