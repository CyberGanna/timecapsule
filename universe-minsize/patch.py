#!/usr/bin/env python3
"""Profile, Universe: the size the map has is the least the Universe ever takes (Gabriele 2027-01-01 6:41 PM, with a
picture of the Universe on his real profile: "keep this as fixed minimum size. Even when I open a list of book with
no or few books"). Opening a shelf, a genre or the list of all shelves, however short or empty, keeps the height the
map had, so what is below does not jump up. A longer list still grows.
The established mock-up profile already held its height against its tabs (profile-options/a9.js, fit()); the
"My profile" of a new member (#new&me) and the real profile (app/map.html, in a frame, no tabs) did not.
6:51 PM, with a picture of Books | Films under the Universe line: "keep this distance too. Don't come down with
titles": Books | Films stays at the same place in every state, and the list starts right under it (the held height
used to stretch the rows and push them down). 6:53 PM: "make the orbit line a bit lower from BOOK FILM" (12px).
7:01 PM: "The line goes to the original position and then the new adjusted position. Fix": the moving picture of
the orbit (svg.opt-morph of profile-options/a9.js) now slides those 12px while it unrolls, and back when it closes.
7:05 PM: "in films it still does it": after a switch of Books | Films with a shelf open, the next opening was taken
for a closing. Now a closing is only when the resting line leaves and the moving one comes in the same moment.
9:56 PM, picture of "All shelves": "can you move back to universe on the same line as books films?": the link
of the list's heading row (profile-options/a7.js) is moved into the Books | Films row, at its right end.
Idempotent, marker tc-unimin. Run after universe-me/patch.py, before lang-dormant/ and fouc/.
Then run app/build.py, which builds the real profile's map (app/map.html) from this page."""
import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "profile", "timecapsule-profile-v2.html")
A, Z = "<!--tc-unimin-->", "<!--/tc-unimin-->"
BLOCK = A + """<style id="tc-unimin">/* the open shelf's orbit line sits a little lower under Books | Films (Gabriele 2027-01-01 6:53 PM) */
#uniview .uni svg.opt-strip{padding-top:12px;box-sizing:content-box}
/* "Back to universe" sits on the line of Books | Films, at the right (Gabriele 2027-01-01 9:56 PM) */
html body .unitog.opt-kind>button.tc-back{display:none!important}
html body .unitog.opt-kind.opt-kind-all>button.tc-back{all:unset;display:block!important;margin-left:auto;align-self:center;cursor:pointer;color:var(--teal)!important;font-size:13px!important;font-weight:400!important;letter-spacing:0!important;text-transform:none!important;padding:6px 4px!important;border:0!important;background:none!important}
html body .unitog.opt-kind.opt-kind-all>button.tc-back::after{display:none!important}
html body .unitog.opt-kind.opt-kind-all>button.tc-back:focus-visible{outline:2px solid var(--teal);outline-offset:2px;border-radius:4px}
html body .unitog.opt-kind.opt-kind-all{width:100%;box-sizing:border-box}</style>
<script>(function(){var v=document.getElementById('uniview'),svg=document.getElementById('uni'),box=v&&v.parentNode;if(!box||!svg)return;
var base=0,baseW=0,tab0=null,c=document.body.classList;
function onMap(){return svg.style.display!=='none'&&svg.getBoundingClientRect().height>0&&!c.contains('opt-lineopen')&&!c.contains('opt-allrows')}
function tabY(){var tabs=document.querySelector('.unitog.opt-kind');return tabs?tabs.getBoundingClientRect().top-box.getBoundingClientRect().top:0}
function back(){var t=document.querySelector('.unitog.opt-kind'),b=document.querySelector('.opt-allhead button');if(t&&b){b.classList.add('tc-back');t.appendChild(b)}}
function keep(){back();var w=box.getBoundingClientRect().width;if(!w)return;
 box.style.removeProperty('padding-top');
 if(onMap()){box.style.removeProperty('min-height');box.style.removeProperty('align-content');base=box.getBoundingClientRect().height;baseW=w;tab0=tabY();return}
 if(!base)return;
 /* the list starts at the top (no stretched rows), and Books | Films stays where it was over the map */
 box.style.setProperty('align-content','start','important');
 var d=Math.max(0,tab0-tabY()),h=Math.round(base*(baseW&&w<baseW?w/baseW:1));
 if(d>.5)box.style.setProperty('padding-top',d+'px','important');
 box.style.setProperty('min-height',(getComputedStyle(box).boxSizing==='border-box'?h:h-d)+'px','important')}
new MutationObserver(keep).observe(document.body,{attributes:true,attributeFilter:['class']});
new MutationObserver(keep).observe(svg,{attributes:true,attributeFilter:['style']});
if(window.ResizeObserver)new ResizeObserver(keep).observe(box);
addEventListener('load',keep);keep()})();
/* the orbit unrolls straight to where the line rests (12px lower), and rolls back up from there: no jump at the end */
(function(){var box=document.querySelector('#uniview .uni');if(!box)return;var D=12;
/* closing = the resting line is taken away and the moving one put in, in one go; a switch of Books | Films only takes the line away */
new MutationObserver(function(ms){var up=false,mo=null;ms.forEach(function(m){
 [].forEach.call(m.removedNodes,function(n){if(n.classList&&n.classList.contains('opt-strip'))up=true});
 [].forEach.call(m.addedNodes,function(n){if(n.classList&&n.classList.contains('opt-morph'))mo=n})});
 if(!mo||!mo.isConnected)return;
 mo.style.transform='translateY('+(up?D:0)+'px)';void mo.getBoundingClientRect();
 mo.style.transition='transform .65s cubic-bezier(.65,0,.35,1)';mo.style.transform='translateY('+(up?0:D)+'px)'}).observe(box,{childList:true})})();</script>""" + Z
s = open(p, encoding="utf-8").read()
if A in s:
    s = s[:s.index(A)] + s[s.index(Z) + len(Z):]
i = s.rindex("</body>")
s = s[:i] + BLOCK + "\n" + s[i:]
open(p, "w", encoding="utf-8").write(s)
print("tc-unimin ok")
