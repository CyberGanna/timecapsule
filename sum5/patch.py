#!/usr/bin/env python3
"""AI summary shows five lines before "More" (Karim 2026-12-07: "in summary leave at least 5 lines as default").

Saved conversation page: the summary was cut to two lines (conv-calm/, PR #411). Now it is cut to
five, on phone and desktop, at every AA text size. A summary of five lines or fewer shows whole
and the "More" button is hidden; it comes back by itself if the text gets longer (other
conversation, language, AA size, window width).

Usage: python3 sum5/patch.py library/timecapsule-library.html
Run after the other library patches (conv-calm/, tx-noav/, transcript-size/, tx-aa/), before fouc/. Idempotent.
"""
import sys
P = sys.argv[1] if len(sys.argv) > 1 else "library/timecapsule-library.html"
s = open(P, encoding="utf-8").read()
OLD = "#sumTx.cclip{display:-webkit-box;-webkit-line-clamp:2;"
NEW = "#sumTx.cclip{display:-webkit-box;-webkit-line-clamp:5;line-clamp:5;"
if OLD in s:
    s = s.replace(OLD, NEW)
assert NEW in s, "summary clamp not found"

JS = r'''<script id="tc-sum5-js">(function(){
function fit(){var st=document.getElementById("sumTx"),b=document.getElementById("cMore");if(!st||!b)return;
 if(!st.classList.contains("cclip"))return;
 b.hidden=st.scrollHeight<=st.clientHeight+2}
function go(){fit();var st=document.getElementById("sumTx");
 if(st){if(window.ResizeObserver)new ResizeObserver(fit).observe(st);
  new MutationObserver(fit).observe(st,{childList:true,characterData:true,subtree:true})}
 new MutationObserver(function(){fit()}).observe(document.documentElement,{attributes:true,attributeFilter:["data-txs","lang"]});
 addEventListener("resize",fit);addEventListener("hashchange",function(){setTimeout(fit,60)});
 if(document.fonts&&document.fonts.ready)document.fonts.ready.then(fit);setTimeout(fit,300)}
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",go);else go();
})();</script>
'''
if 'id="tc-sum5-js"' not in s:
    s = s.replace("</body>", JS + "</body>", 1)
open(P, "w", encoding="utf-8").write(s)
print("sum5: summary clamp 5 lines,", P)
