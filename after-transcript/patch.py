"""Saved conversation (library page), single column (phone/tablet): the side
cards (Pick it up again / Join the next round, More from <host>, Share) come
AFTER the transcript instead of before it. Desktop two-column layout unchanged.
Idempotent; re-run after rebuilding the library page (before fouc/)."""
import re, sys
P = sys.argv[1] if len(sys.argv) > 1 else "library/timecapsule-library.html"
CSS = '<style id="tc-after-transcript">@media (max-width:860px){.grid>aside{order:0!important}}</style>'
s = open(P, encoding="utf-8").read()
s = re.sub(r'<style id="tc-after-transcript">.*?</style>', "", s, flags=re.S)
i = s.rfind("</body>")
s = s[:i] + CSS + s[i:]
open(P, "w", encoding="utf-8").write(s)
print("after-transcript: patched", P)
