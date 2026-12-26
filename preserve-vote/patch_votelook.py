#!/usr/bin/env python3
"""Vote screen look (library #save, Karim 2026-12-08 "beautify without overcrowding").
Faces of the table above the line, a soft teal glow, the sub-line in the Newsreader serif (like the after-vote screen),
rounder buttons, gentle fade-in. No new copy. Run after preserve-vote/patch.py, before fouc/. Idempotent."""
import re, sys
CSS = """<style id="tc-votelook">
#vsave.pv-vote #pvVote{position:relative;isolation:isolate}
#vsave.pv-vote #pvVote::before{content:"";position:absolute;left:50%;top:50%;width:min(760px,92vw);height:420px;transform:translate(-50%,-55%);background:radial-gradient(closest-side,rgba(23,195,200,.13),rgba(23,195,200,0));z-index:-1;pointer-events:none}
#pvVote .vf{display:flex;justify-content:center;margin:0 0 18px}
#pvVote .vf span{width:42px;height:42px;border-radius:50%;display:grid;place-items:center;font-size:15px;font-weight:600;color:#fff;border:3px solid var(--bg,#1B2144);margin-left:-10px;position:relative}
#pvVote .vf span:first-child{margin-left:0}
#pvVote .vf span:nth-child(1){z-index:6}#pvVote .vf span:nth-child(2){z-index:5}#pvVote .vf span:nth-child(3){z-index:4}#pvVote .vf span:nth-child(4){z-index:3}#pvVote .vf span:nth-child(5){z-index:2}#pvVote .vf span:nth-child(6){z-index:1}
#pvVote .vf span.h{box-shadow:0 0 0 2px #F2C14E}
#pvVote #pvCrumb{font-size:14px;color:var(--mute,#A9B0D6)}
#pvVote h1{font-size:clamp(30px,4.6vw,46px);font-weight:600;letter-spacing:-.01em;line-height:1.12;margin:10px auto 16px;max-width:none}
@media (min-width:900px){#pvVote h1{white-space:nowrap;width:max-content;position:relative;left:50%;translate:-50% 0;margin-left:0!important;margin-right:0!important}}
#pvVote .pvq{font-family:Newsreader,Georgia,serif;font-size:clamp(19px,2vw,22px);line-height:1.5;color:var(--soft,#C9CFF0);max-width:600px;margin:0 auto 32px}
#pvVote .pvb{gap:12px}
#pvVote .pvb button{min-height:52px;padding:0 28px;border-radius:999px;font-size:16px;transition:transform .15s,box-shadow .15s,background .15s}
#pvYes{box-shadow:0 8px 28px rgba(23,195,200,.28)}
#pvYes:hover{transform:translateY(-1px);box-shadow:0 10px 34px rgba(23,195,200,.38)}
#pvNo:hover{background:rgba(255,255,255,.04)!important}
#pvVote .pvsm{margin-top:22px}
@media (prefers-reduced-motion:no-preference){#vsave.pv-vote #pvVote>*{animation:pvIn .6s ease both}#vsave.pv-vote #pvVote>*:nth-child(2){animation-delay:.06s}#vsave.pv-vote #pvVote>*:nth-child(3){animation-delay:.12s}#vsave.pv-vote #pvVote>*:nth-child(4){animation-delay:.18s}#vsave.pv-vote #pvVote>*:nth-child(5){animation-delay:.24s}#vsave.pv-vote #pvVote>*:nth-child(6){animation-delay:.3s}}
@keyframes pvIn{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
@media (max-width:760px){#pvVote .pvb{flex-direction:column;align-items:stretch;max-width:340px;margin:0 auto;width:100%}}
</style>"""
JS = """<script id="tc-votelook-js">(function(){
var P=[["G","#C98A5B","Gregory",1],["L","#C2649A","Lena"],["T","#5C7BD9","Tom"],["A","#4F9DA6","Ana"],["N","#5B8C5A","Nikos"],["G","#8E7CC3","Gabriele"]];
function go(){var v=document.getElementById("pvVote");if(!v||v.querySelector(".vf"))return;
 v.insertAdjacentHTML("afterbegin",'<div class="vf" aria-hidden="true">'+P.map(function(p){return '<span'+(p[3]?' class="h"':'')+' style="background:'+p[1]+'" title="'+p[2]+'">'+p[0]+'</span>'}).join("")+'</div>')}
go();new MutationObserver(go).observe(document.documentElement,{childList:true,subtree:true});
})();</script>"""
for F in (sys.argv[1:] or ["library/timecapsule-library.html"]):
    s = open(F, encoding="utf-8").read()
    s = re.sub(r'<style id="tc-votelook">.*?</style>', "", s, flags=re.S)
    s = re.sub(r'<script id="tc-votelook-js">.*?</script>', "", s, flags=re.S)
    i = s.rfind("</body>"); s = s[:i] + CSS + JS + s[i:]
    open(F, "w", encoding="utf-8").write(s); print("votelook:", F)
