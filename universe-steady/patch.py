#!/usr/bin/env python3
"""My universe: the page no longer changes size between genres (Gabriele 2026-12-29 8:27 PM).
Long lists (All, Drama) bring a scrollbar, which narrowed and shifted the page; its place is now
always kept. Idempotent, marker tc-steady. Run before lang-dormant/ and fouc/."""
import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "help", "live-pages", "myuniverse.html")
s = open(p, encoding="utf8").read()
if 'id="tc-steady"' not in s:
    i = s.rindex("</body>")
    open(p, "w", encoding="utf8").write(s[:i] + '<style id="tc-steady">html{scrollbar-gutter:stable;overflow-y:scroll}</style>\n' + s[i:]); print("patched")
