#!/usr/bin/env python3
"""Table page: faces and names open the person pop-up on CLICK only (Gabriele 2026-11-19), so a
mouse that rests on one for about a second gets a small tooltip, "About Mia", telling that a click
opens something (Gabriele 2026-12-14: "I should have a tool tip that shows when I hover for a second
or so"). Mouse only; hides on leave, click, scroll and Esc; never while that person's pop-up is open.
New words carry their own IT/ES; no Greek.
Idempotent, marker "tc-facetip". ORDER after a rebuild: any time before lang-dormant/ and fouc/.
  python3 table-face-tip/patch.py
"""
import pathlib, re
f = pathlib.Path(__file__).resolve().parent.parent / "table-detail/timecapsule-table.html"
s = f.read_text(encoding="utf-8")
s = re.sub(r'<style id="tc-facetip-css">.*?</style>', '', s, flags=re.S)
s = re.sub(r'<script id="tc-facetip">.*?</script>', '', s, flags=re.S)
CSS = ('.tcft{position:fixed;z-index:60;left:0;top:0;padding:6px 10px;border-radius:8px;background:#0E1230;color:#EEF1FF;'
       'font-size:12.5px;font-weight:500;line-height:1.2;white-space:nowrap;pointer-events:none;box-shadow:0 6px 18px rgba(5,7,20,.5);'
       'opacity:0;transform:translateY(3px);transition:opacity .15s ease,transform .15s ease}'
       '.tcft.on{opacity:1;transform:none}@media (prefers-reduced-motion:reduce){.tcft{transition:none}}')
JS = r'''(function(){if(!window.matchMedia||!matchMedia("(hover:hover)").matches)return;
var L=(window.TCI18N&&TCI18N.lang)||"en",W={it:"Chi è ",es:"Sobre "}[L]||"About ";
var tip=document.createElement("div");tip.className="tcft";tip.setAttribute("role","tooltip");tip.setAttribute("data-noi18n","");tip.hidden=true;document.body.appendChild(tip);
var cur=null,tm=0;
function open(el){var u=document.querySelector(".ucard");return !!(u&&!u.hidden)}
function hide(){clearTimeout(tm);cur=null;tip.classList.remove("on");tip.hidden=true}
function show(el){if(cur!==el||open())return;tip.textContent=W+el.dataset.u;tip.hidden=false;
 var r=el.getBoundingClientRect(),w=tip.offsetWidth,h=tip.offsetHeight,x=Math.max(8,Math.min(r.left+r.width/2-w/2,innerWidth-w-8)),y=r.top-h-8;if(y<8)y=r.bottom+8;
 tip.style.left=x+"px";tip.style.top=y+"px";requestAnimationFrame(function(){tip.classList.add("on")})}
document.addEventListener("mouseover",function(e){var el=e.target.closest&&e.target.closest("[data-u]");if(el===cur)return;hide();if(!el)return;cur=el;tm=setTimeout(function(){show(el)},900)});
document.addEventListener("click",hide,true);document.addEventListener("keydown",function(e){if(e.key==="Escape")hide()});
addEventListener("scroll",hide,{passive:true});addEventListener("blur",hide);
})();'''
i = s.rindex('</body>')
f.write_text(s[:i] + '<style id="tc-facetip-css">' + CSS + '</style><script id="tc-facetip">' + JS + '</script>' + s[i:], encoding="utf-8")
print("table-face-tip patched", f.name)
