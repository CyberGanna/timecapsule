#!/usr/bin/env python3
"""Profile universe: the small book tip goes away once an orbit is clicked (Gabriele, 2026-12-30:
"the tip of the book travels with the orbit. Should disappear once I click and the orbit moves").

Clicking an orbit turns it into a line of dots. The tip of the book under the pointer was hidden
at the click, but the pointer was still over the moving dot, so it came back and travelled along.
While an orbit is open as a line (window.__uniHold = 1e15) the tip is never shown.

Same day: "also when I hover away the tip of books and films should disappear". The tip stayed after
the pointer left a book. It now goes away as soon as the pointer is more than 20px from that book,
leaves the page, or the window loses focus. A book reached with the keyboard keeps its tip.

Idempotent. Run on profile/timecapsule-profile-v2.html after the patch that opens an orbit as a
line, before lang-dormant/ and fouc/; then `python3 app/build.py` for the test's copy.
"""
import pathlib
root = pathlib.Path(__file__).resolve().parent.parent
f = root / "profile/timecapsule-profile-v2.html"; s = o = f.read_text(encoding="utf8")
OLD = 'var tin=function(){if(U.list||U.e>0)return;'
NEW = 'var tin=function(){/*tc-orbittip*/if(window.__uniHold>=1e15){utip.hidden=true;U.tipf=null;return}if(U.list||U.e>0)return;'
if "/*tc-orbittip*/" not in s:
    assert s.count(OLD) == 1
    s = s.replace(OLD, NEW)
# 2. the tip leaves with the pointer. The map redraws its dots all the time, so the browser does not always
#    say that the pointer left a dot; the page now checks the distance itself on every pointer move.
OLD2 = 'utip.hidden=false;U.tipf=tin},'
NEW2 = 'utip.hidden=false;U.tipf=tin;window.__tipg=g/*tc-orbittip2*/},'
JS = ('<script>/*tc-orbittip-away*/(function(){function off(){var t=document.getElementById("utip");if(t)t.hidden=true}'
      'document.addEventListener("pointermove",function(e){var t=document.getElementById("utip"),g=window.__tipg;if(!t||t.hidden||!g)return;'
      'if(!g.isConnected){off();return}if(g.matches(":focus-visible"))return;/* reached with the keyboard: it stays */'
      'var r=g.getBoundingClientRect();if(Math.hypot(e.clientX-(r.left+r.width/2),e.clientY-(r.top+r.height/2))>20)off()},true);'
      'document.documentElement.addEventListener("pointerleave",off);window.addEventListener("blur",off)})();</script>')
if "/*tc-orbittip2*/" not in s:
    assert s.count(OLD2) == 1
    s = s.replace(OLD2, NEW2)
if "/*tc-orbittip-away*/" not in s:
    i = s.rindex("</body>")  # the page's scripts also write the word, the last one closes the page
    s = s[:i] + JS + s[i:]
if s != o: f.write_text(s, encoding="utf8")
print("profile", "patched" if s != o else "already patched")
