#!/usr/bin/env python3
"""Profile universe: the small book tip goes away once an orbit is clicked (Gabriele, 2026-12-30:
"the tip of the book travels with the orbit. Should disappear once I click and the orbit moves").

Clicking an orbit turns it into a line of dots. The tip of the book under the pointer was hidden
at the click, but the pointer was still over the moving dot, so it came back and travelled along.
While an orbit is open as a line (window.__uniHold = 1e15) the tip is never shown.

Idempotent. Run on profile/timecapsule-profile-v2.html after the patch that opens an orbit as a
line, before lang-dormant/ and fouc/; then `python3 app/build.py` for the test's copy.
"""
import pathlib
root = pathlib.Path(__file__).resolve().parent.parent
f = root / "profile/timecapsule-profile-v2.html"; s = f.read_text(encoding="utf8")
OLD = 'var tin=function(){if(U.list||U.e>0)return;'
NEW = 'var tin=function(){/*tc-orbittip*/if(window.__uniHold>=1e15){utip.hidden=true;U.tipf=null;return}if(U.list||U.e>0)return;'
if "/*tc-orbittip*/" in s: print("profile already patched")
else:
    assert s.count(OLD) == 1
    f.write_text(s.replace(OLD, NEW), encoding="utf8"); print("profile patched")
