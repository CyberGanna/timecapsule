#!/usr/bin/env python3
"""Host a table: no "Keep a transcript" switch (Karim 2026-12-08: the table votes at the end).
No "Video recording" switch either (Karim 2026-12-08): every table is filmed.
Usage: python3 preserve-vote/patch_create.py help/live-pages/create.html help/live-pages/agenda.html (before fouc/). Idempotent."""
import re, sys
for P in (sys.argv[1:] or ["help/live-pages/create.html", "help/live-pages/agenda.html"]):
    s = open(P, encoding="utf-8").read()
    s = re.sub(r'<style id="tc-pv-create">.*?</style>', "", s, flags=re.S)
    i = s.rfind("</body>")
    s = s[:i] + '<style id="tc-pv-create">label.tog:has(#ntcap),label.tog:has(#ntvid),#ntvidh{display:none!important}</style>' + s[i:]
    open(P, "w", encoding="utf-8").write(s)
    print("preserve-vote create: patched", P)
