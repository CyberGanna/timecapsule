#!/usr/bin/env python3
"""Transcript text one size up on phone (Karim 2026-12-07): Newsreader 16.5px -> 17.5px
under 640px wide; speaker names 13px -> 14.5px; summary 17px -> 18px. Desktop unchanged. Comparison: transcript-font/size-phone.png.
Usage: python3 transcript-size/patch.py library/timecapsule-library.html
Idempotent. Re-run after rebuilding the library page (any order, before fouc/)."""
import sys
P = sys.argv[1] if len(sys.argv) > 1 else "library/timecapsule-library.html"
s = open(P, encoding="utf-8").read()
CSS = '<style id="tc-tx-size">@media (max-width:640px){.tx li p{font-size:17.5px}.tx li .who b{font-size:14.5px}body #sumTx{font-size:18px}}</style>\n'
import re
s = re.sub(r'<style id="tc-tx-size">.*?</style>\n', '', s, flags=re.S)
assert s.count("</head>") == 1
s = s.replace("</head>", CSS + "</head>", 1)
open(P, "w", encoding="utf-8").write(s)
