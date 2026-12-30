#!/usr/bin/env python3
"""My universe: no "A table for you" box (Gabriele 2026-12-29 8:24 PM: "lose box a table for you").
The matching code stays; the box is just not shown. Idempotent, marker tc-nosug.
Run after book-shelves/patch.py, before lang-dormant/ and fouc/."""
import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "help", "live-pages", "myuniverse.html")
s = open(p, encoding="utf8").read()
if 'id="tc-nosug"' not in s:
    i = s.rindex("</body>")
    open(p, "w", encoding="utf8").write(s[:i] + '<style id="tc-nosug">html body #tcsug{display:none!important}</style>\n' + s[i:]); print("patched")
