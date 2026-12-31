#!/usr/bin/env python3
"""A dash before every book or film title in the profile's list (Gabriele, 2026-12-30:
"can you put a - before every title?"). The titles under a shelf or a genre read as a list.

Idempotent. Run on profile/timecapsule-profile-v2.html after book-shelves/ and profile-list/,
before lang-dormant/ and fouc/; then `python3 app/build.py` for the test's copy (app/map.html).
"""
import pathlib
root = pathlib.Path(__file__).resolve().parent.parent
CSS = ('<style id="tc-listdash">/*tc-listdash*/'
       '.opt-items>div:not(.opt-all){position:relative;padding-left:15px}'
       '.opt-items>div:not(.opt-all)::before{content:"\\2013";position:absolute;left:0;top:0;color:var(--mute)}'
       '</style>')
f = root / "profile/timecapsule-profile-v2.html"; s = f.read_text(encoding="utf8")
if "/*tc-listdash*/" in s: print("profile already patched")
else:
    assert s.count("</head>") == 1
    f.write_text(s.replace("</head>", CSS + "</head>"), encoding="utf8"); print("profile patched")
