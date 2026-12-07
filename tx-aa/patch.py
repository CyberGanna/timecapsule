#!/usr/bin/env python3
"""Transcript text size "AA" button (Karim 2026-12-07: "Can we put a toggle to increase text in the transcript? AA").

A quiet teal-outlined "AA" button (small A + big A). Each tap steps the transcript one size up:
normal -> larger -> largest -> back to normal. Passages, speaker names and the AI summary grow
together. The choice is remembered on the device (localStorage "tcTxSize").
Where: at the right end of the sticky Chapters / People line above the transcript (saved
conversation page) and at the right of the Round line in the full transcript reader.
The normal step = today's sizes (transcript-size/, PRs #435/#436).

Usage: python3 tx-aa/patch.py library/timecapsule-library.html
Run after the other library patches (conv-calm/, tx-noav/, transcript-size/), before fouc/. Idempotent.
"""
import re, sys
P = sys.argv[1] if len(sys.argv) > 1 else "library/timecapsule-library.html"
s = open(P, encoding="utf-8").read()

# Desktop: text 17.5, names 13, summary 17. Phone (<=640px): text 17.5, names 14.5, summary 18.
def step(k, t, n, sm, nm_ph, sm_ph):
    a = 'html[data-txs="%d"]' % k
    return (f'{a} .tx li p,{a} .tx p{{font-size:{t}px!important}}'
            f'{a} .tx li .who b,{a} .tx .who{{font-size:{n}px!important}}'
            f'{a} body #sumTx{{font-size:{sm}px!important}}'
            f'@media (max-width:640px){{{a} .tx li .who b{{font-size:{nm_ph}px!important}}{a} body #sumTx{{font-size:{sm_ph}px!important}}}}')

CSS = ('<style id="tc-tx-aa">'
  '.txaa{flex:none;display:inline-flex;align-items:center;justify-content:center;gap:1px;min-width:44px;height:34px;box-sizing:border-box;'
  'margin-left:auto;padding:0 10px;border:1px solid rgba(23,195,200,.45);border-radius:999px;background:none;color:#5FE3E7;'
  'font-family:Newsreader,Georgia,serif;line-height:1;cursor:pointer;-webkit-tap-highlight-color:transparent}'
  '.txaa span{display:block;line-height:1}.txaa .a1{font-size:13px;margin-top:4px}.txaa .a2{font-size:19px}'
  '.txaa:hover{border-color:#5FE3E7;background:rgba(23,195,200,.08)}'
  '.txaa:focus-visible{outline:2px solid #17C3C8;outline-offset:2px}'
  '.txaa:focus:not(:focus-visible){outline:none;box-shadow:none}'
  'html[data-txs] .txaa{background:rgba(23,195,200,.12);border-color:#17C3C8}'
  '.cbar .ctl{align-items:center}'
  '@media (max-width:640px){.cbar .ctl .txaa{flex:none;height:auto;align-self:stretch;border-radius:12px;padding:0 10px}}'
  '#tcReader .rmeta .txaa{float:right;margin:-8px 0 0 12px}'
  + step(1, 20, 14.5, 19.5, 16.5, 20.5)
  + step(2, 23, 16, 22, 18.5, 23)
  + '</style>\n')

JS = r'''<script id="tc-tx-aa-js">(function(){
var KEY="tcTxSize",N=3,H=document.documentElement;
var L={en:["Text size","normal","larger","largest"],it:["Dimensione del testo","normale","più grande","massima"],
 es:["Tamaño del texto","normal","más grande","máximo"],el:["Μέγεθος κειμένου","κανονικό","μεγαλύτερο","μέγιστο"]};
function lang(){var l=(window.TCI18N&&TCI18N.lang)||H.lang||"en";l=String(l).slice(0,2);return L[l]?l:"en"}
function get(){var v=0;try{v=parseInt(localStorage.getItem(KEY),10)||0}catch(e){}return v>0&&v<N?v:0}
function apply(v){if(v)H.setAttribute("data-txs",v);else H.removeAttribute("data-txs");
 [].forEach.call(document.querySelectorAll(".txaa"),label)}
function label(b){var v=get(),t=L[lang()];b.setAttribute("aria-label",t[0]+": "+t[v+1]);b.title=t[0]}
function btn(){var b=document.createElement("button");b.type="button";b.className="txaa";b.setAttribute("data-noi18n","");
 b.innerHTML='<span class="a1" aria-hidden="true">A</span><span class="a2" aria-hidden="true">A</span>';
 b.addEventListener("click",function(){var v=(get()+1)%N;try{localStorage.setItem(KEY,v)}catch(e){}apply(v)});label(b);return b}
function place(){
 var c=document.querySelector("#cBar .ctl");if(c&&!c.querySelector(".txaa"))c.appendChild(btn());
 var m=document.querySelector("#tcReader .rmeta");if(m&&!m.querySelector(".txaa")){m.classList.add("has-aa");m.appendChild(btn())}}
apply(get());
function go(){place();new MutationObserver(function(){place()}).observe(document.body,{childList:true,subtree:true});
 addEventListener("hashchange",function(){setTimeout(function(){[].forEach.call(document.querySelectorAll(".txaa"),label)},50)})}
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",go);else go();
})();</script>
'''
s = re.sub(r'<style id="tc-tx-aa">.*?</style>\n', '', s, flags=re.S)
s = re.sub(r'<script id="tc-tx-aa-js">.*?</script>\n', '', s, flags=re.S)
assert s.count("</head>") == 1
s = s.replace("</head>", CSS + "</head>", 1)
i = s.rfind("</body>")
s = s[:i] + JS + s[i:]
open(P, "w", encoding="utf-8").write(s)
print("tx-aa: ok")
