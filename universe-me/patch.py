#!/usr/bin/env python3
"""The member's own profile (profile/timecapsule-profile-v2.html#new&me, opened by "My profile" after sign-up in the
mock-up) shows a filled universe (Gabriele 2026-12-29: "Can you populate a bit the universes of profiles. Now mine
is empty. In the mockup page. Not test.").

It had an empty box with only the sign-up book and film. Now it holds the same map as the established Profile,
drawn from what My universe saved in this browser (tc-myuni-readings-v4), or from the sample while nothing is
saved, so the Profile and My universe always agree. The sign-up book and film are added (Fiction / Drama).
The photo at the centre is the member's own, or their initial.

Idempotent, marker "tc-unime". Run after book-shelves/patch.py and new-member-profile/patch.py, before
lang-dormant/ and fouc/.
  python3 universe-me/patch.py
"""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
rd = lambda n: open(os.path.join(HERE, n), encoding="utf8").read().rstrip("\n")
P = os.path.join(ROOT, "profile/timecapsule-profile-v2.html")
s = open(P, encoding="utf8").read()
s = re.sub(r"/\*tc-unime\*/.*?/\*end tc-unime\*/", "", s, flags=re.S)
s = re.sub(r'<style id="tc-unime-css">.*?</style>\n?', "", s, flags=re.S)
s = re.sub(r'<script id="tc-unime-js">.*?</script>\n?', "", s, flags=re.S)
key = "/*end tc-shelves*/var RT=window.__RT=T"
assert s.count(key) == 1, "run book-shelves/patch.py first"
s = s.replace(key, "/*end tc-shelves*/" + rd("data.js") + "var RT=window.__RT=T")
i = s.rindex("</body>")
s = s[:i] + '<style id="tc-unime-css">' + rd("me.css") + '</style>\n<script id="tc-unime-js">' + rd("move.js") + "</script>\n" + s[i:]
open(P, "w", encoding="utf8").write(s); print("patched profile/timecapsule-profile-v2.html")
