#!/usr/bin/env python3
"""Profile, Universe: the size the map has is the least the Universe ever takes (Gabriele 2027-01-01 6:41 PM, with a
picture of the Universe on his real profile: "keep this as fixed minimum size. Even when I open a list of book with
no or few books"). Opening a shelf, a genre or the list of all shelves, however short or empty, keeps the height the
map had, so what is below does not jump up. A longer list still grows.
The established mock-up profile already held its height against its tabs (profile-options/a9.js, fit()); the
"My profile" of a new member (#new&me) and the real profile (app/map.html, in a frame, no tabs) did not.
Idempotent, marker tc-unimin. Run after universe-me/patch.py, before lang-dormant/ and fouc/.
Then run app/build.py, which builds the real profile's map (app/map.html) from this page."""
import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "profile", "timecapsule-profile-v2.html")
A, Z = "<!--tc-unimin-->", "<!--/tc-unimin-->"
BLOCK = A + """<script>(function(){var v=document.getElementById('uniview'),svg=document.getElementById('uni'),box=v&&v.parentNode;if(!box||!svg)return;
var base=0,baseW=0,c=document.body.classList;
function onMap(){return svg.style.display!=='none'&&svg.getBoundingClientRect().height>0&&!c.contains('opt-lineopen')&&!c.contains('opt-allrows')}
function keep(){var w=box.getBoundingClientRect().width;if(!w)return;
 if(onMap()){box.style.removeProperty('min-height');base=box.getBoundingClientRect().height;baseW=w}
 else if(base)box.style.setProperty('min-height',Math.round(base*(baseW&&w<baseW?w/baseW:1))+'px','important')}
new MutationObserver(keep).observe(document.body,{attributes:true,attributeFilter:['class']});
new MutationObserver(keep).observe(svg,{attributes:true,attributeFilter:['style']});
if(window.ResizeObserver)new ResizeObserver(keep).observe(box);
addEventListener('load',keep);keep()})();</script>""" + Z
s = open(p, encoding="utf-8").read()
if A in s:
    s = s[:s.index(A)] + s[s.index(Z) + len(Z):]
i = s.rindex("</body>")
s = s[:i] + BLOCK + "\n" + s[i:]
open(p, "w", encoding="utf-8").write(s)
print("tc-unimin ok")
