#!/usr/bin/env python3
"""Saved conversation: the next round comes up under the rounds box (Karim 2026-12-08 chose option A,
mock-ups in end-boxes/).

Host: a violet "Plan round 4" button right next to "Round 1 · 2 · 3" (Karim 2026-12-08: one line
less, no explanations). Under the rounds ONE line:
- host:    "• 2 people want a seat · See who"; the requests open under it (no pop-up).
- guest:   the "Ask <host> for another round" link.
- visitor: "Would you like a chair next round? · Ask", which opens the short ask form under it.
The old cards after the transcript (Pick it up again, Want a seat next round, Join the next round)
are hidden; their working parts (#nextRound, #reqs, #gAskBox/#gAsked, #vForm/#vSent) are moved into
the new card so the page's own code keeps driving them. "More from <host>" stays at the end for
guests and visitors (more-host/ hides it for the host). #req in the hash opens the requests.

Usage: python3 next-card/patch.py library/timecapsule-library.html
Run after the other library patches (conv-calm/, ..., more-host/), before fouc/. Idempotent.
"""
import re, sys
P = sys.argv[1] if len(sys.argv) > 1 else "library/timecapsule-library.html"
s = open(P, encoding="utf-8").read()
s = re.sub(r'<style id="tc-next-card">.*?</style>', "", s, flags=re.S)
s = re.sub(r'<script id="tc-next-card-js">.*?</script>', "", s, flags=re.S)

CSS = r'''<style id="tc-next-card">
#vrec .grid>aside .card.r-host,#vrec .grid>aside .card.r-guest,#vrec .grid>aside .card.r-visitor{display:none!important}
.nxw{display:inline-flex;align-items:stretch;gap:3px;margin:18px 0 0;padding:3px;border:1px solid var(--line,#3A4175);border-radius:12px;max-width:100%;box-sizing:border-box}
.nxw>#rRounds{margin:0!important;padding:0!important;border:0!important;border-radius:0!important;flex:0 1 auto;min-width:0}
@media (max-width:860px){.nxw{display:flex}.nxw>#rRounds{flex:1 1 auto}}
.nxc{margin:12px 0 4px;padding:0;border-radius:10px;transition:box-shadow .6s}
.nxc[hidden]{display:none}
.nxc .nxr{display:flex;align-items:center;gap:6px 10px;flex-wrap:wrap;min-height:34px}
.nxc .nxk{font-size:11.5px;letter-spacing:1.4px;text-transform:uppercase;color:var(--mute,#A9B0D6);font-weight:600;white-space:nowrap}
.nxc .nxt{flex:1 1 0;min-width:6em;color:var(--soft,#C9CFF0);font-size:13.5px;line-height:1.4}
.nxw #nextRound{display:inline-flex!important;align-items:center;justify-content:center;gap:5px!important;width:auto!important;margin:0!important;min-height:0!important;padding:7px 14px!important;border-radius:9px!important;background:var(--violet,#7C5CFF)!important;color:#fff!important;border:0!important;box-shadow:none!important;font-size:13.5px!important;font-weight:600;line-height:1.3;white-space:nowrap;flex:none}
.nxw #nextRound:hover{filter:brightness(1.08)}
.nxw #nextRound[hidden]{display:none!important}
@media (max-width:480px){.nxw #nextRound{font-size:0!important;padding:7px 10px!important;gap:4px!important}.nxw .rounds button{padding:7px 6px!important;gap:4px!important}.nxw #nextRound::before{content:"+ " attr(data-r);font-size:13.5px}.nxw #nextRound #nextN{font-size:13.5px}}
.nxc .nx2{display:flex;align-items:center;gap:8px;margin:0;padding:0;font-size:13.5px;color:var(--soft,#C9CFF0);min-height:22px}
.nxc .nx2[hidden]{display:none}
.nxc .nxd{width:8px;height:8px;border-radius:50%;background:var(--lamp,#17C3C8);flex:none}
.nxc .nxd[hidden]{display:none}
.nxc .nxl{flex:0 1 auto;min-width:0}
.nxc .nxtg{margin-left:12px;background:none;border:0;padding:4px 0;font:inherit;font-size:13.5px;font-weight:500;color:var(--lamp,#17C3C8);cursor:pointer;white-space:nowrap}
.nxc .nxtg:hover{text-decoration:underline;text-underline-offset:3px}
.nxc .nxp{margin-top:8px;border-top:1px solid var(--line,#3A4175);padding-top:4px}
.nxc .nxp[hidden]{display:none}
.nxc .nxp>p.sm{margin:4px 0 4px!important;color:var(--mute,#A9B0D6);font-size:12.5px;line-height:1.5}
.nxc #reqs{margin:0}
.nxc #gAskBox{flex:1}
.nxc #gAsk{all:unset;cursor:pointer;color:var(--lamp,#17C3C8);font-size:13.5px;font-weight:500}
.nxc #gAsk:hover{text-decoration:underline;text-underline-offset:3px}
.nxc #gAsked{margin:0;font-size:13.5px}
.nxc #vForm{margin-top:6px}
.nxc #vSent{margin-top:6px}
</style>'''

JS = r'''<script id="tc-next-card-js">(function(){
var D=window.TCI18N_DICT;if(D){var N={"The next round isn't planned yet.":["Il prossimo giro non è ancora pianificato.","La próxima ronda aún no está planificada.","Ο επόμενος γύρος δεν έχει προγραμματιστεί ακόμα."],
"This conversation is still going.":["Questa conversazione continua.","Esta conversación sigue.","Αυτή η συζήτηση συνεχίζεται."],
"people want a seat":["persone vogliono un posto","personas quieren un lugar","άτομα θέλουν θέση"],
"person wants a seat":["persona vuole un posto","persona quiere un lugar","άτομο θέλει θέση"],
"Seat requests":["Richieste di posto","Solicitudes de lugar","Αιτήματα για θέση"],
"See who":["Vedi chi","Ver quién","Δες ποιοι"],"Hide":["Nascondi","Ocultar","Απόκρυψη"],"Ask":["Chiedi","Pedir","Ζήτα"],
"Would you like a chair next round?":["Vorresti un posto al prossimo giro?","¿Quieres un lugar en la próxima ronda?","Θα ήθελες μια θέση στον επόμενο γύρο;"]};
for(var k in N)if(!(k in D))D[k]=N[k]}
function $(i){return document.getElementById(i)}
function go(){var rr=$("rRounds");if(!rr||$("nxCard"))return;
 var c=document.createElement("section");c.className="nxc";c.id="nxCard";c.setAttribute("aria-label","Next round");
 c.innerHTML='<span id="nxN" hidden>4</span><span id="nxT" hidden></span>'
  +'<div class="nx2" id="nxH"><span class="nxd" id="nxDot"></span><span class="nxl" id="nxHL"></span><button type="button" class="nxtg" id="nxHT" aria-expanded="false" aria-controls="nxHP"><span>See who</span></button></div>'
  +'<div class="nxp" id="nxHP" hidden></div>'
  +'<div class="nx2" id="nxG"></div>'
  +'<div class="nx2" id="nxV"><span class="nxl"><span>Would you like a chair next round?</span></span><button type="button" class="nxtg" id="nxVT" aria-expanded="false" aria-controls="nxVP"><span>Ask</span></button></div>'
  +'<div class="nxp" id="nxVP" hidden></div>';
 
 var w=document.createElement("div");w.className="nxw";rr.parentNode.insertBefore(w,rr);w.appendChild(rr);w.parentNode.insertBefore(c,w.nextSibling);
 var nr=$("nextRound");if(nr)w.appendChild(nr);
 var rc=$("reqCard");if(rc){var sm=rc.querySelector("p.sm");if(sm)$("nxHP").appendChild(sm);if($("reqs"))$("nxHP").appendChild($("reqs"))}
 if($("gAskBox"))$("nxG").appendChild($("gAskBox"));if($("gAsked"))$("nxG").appendChild($("gAsked"));
 if($("vForm"))$("nxVP").appendChild($("vForm"));if($("vSent"))$("nxVP").appendChild($("vSent"));
 function tog(btn,panel,openL,closedL,force){var o=force!==undefined?force:panel.hidden;panel.hidden=!o;btn.setAttribute("aria-expanded",o?"true":"false");if(openL)btn.innerHTML="<span>"+(o?openL:closedL)+"</span>"}
 $("nxHT").onclick=function(){tog($("nxHT"),$("nxHP"),"Hide","See who")};
 $("nxVT").onclick=function(){var p=$("nxVP");tog($("nxVT"),p);$("nxVT").hidden=!p.hidden;if(!p.hidden){var t=$("vMsg");if(t)t.focus({preventScroll:true})}};
 function role(){var h=document.querySelector("#vrec .grid>aside .card.r-host"),g=document.querySelector("#vrec .grid>aside .card.r-guest"),v=document.querySelector("#vrec .grid>aside .card.r-visitor");
  return h&&!h.hidden?"host":g&&!g.hidden?"guest":v&&!v.hidden?"visitor":""}
 function lab(){if(!nr)return;var L=window.TCI18N&&TCI18N.lang,ix={it:0,es:1,el:2}[L],D=window.TCI18N_DICT||{},v=ix!=null&&D.Round?D.Round[ix]:"Round";if(nr.getAttribute("data-r")!==v)nr.setAttribute("data-r",v)}
 var last="";
 function sync(){var r=role();c.hidden=!r;
  var n=$("nextN")?$("nextN").textContent:"";if($("nxN").textContent!==n)$("nxN").textContent=n;
  var t="";
  if($("nxT").getAttribute("data-k")!==t){$("nxT").setAttribute("data-k",t);$("nxT").innerHTML=t?"<span>"+t+"</span>":""}
  if(nr)nr.hidden=r!="host";
  $("nxH").hidden=r!="host";$("nxG").hidden=r!="guest";$("nxV").hidden=r!="visitor";
  if(r!="host")$("nxHP").hidden=true;if(r!="visitor"){$("nxVP").hidden=true;$("nxVT").hidden=false}
  if(r=="visitor"&&$("vSent")&&!$("vSent").hidden){$("nxVP").hidden=false;$("nxVT").hidden=true}
  var q=$("reqN")?$("reqN").textContent.trim():"",k=parseInt(q,10)||0;
  var hl=k?'<span data-noi18n>'+k+'</span> <span>'+(k==1?"person wants a seat":"people want a seat")+'</span>':'<span>Seat requests</span>';
  if($("nxHL").getAttribute("data-k")!==hl){$("nxHL").setAttribute("data-k",hl);$("nxHL").innerHTML=hl}
  $("nxDot").hidden=!k;
  if(r!==last){if(last)tog($("nxHT"),$("nxHP"),"Hide","See who",false);last=r}}
 sync();lab();setTimeout(lab,500);new MutationObserver(lab).observe(document.documentElement,{attributes:true,attributeFilter:["lang"]});
 new MutationObserver(sync).observe(document.querySelector("#vrec .grid>aside")||document.body,{attributes:true,attributeFilter:["hidden"],subtree:true,childList:true,characterData:true});
 ["nextN","reqN"].forEach(function(i){if($(i))new MutationObserver(sync).observe($(i),{childList:true,characterData:true,subtree:true})});
 function req(){if(!/(^|&|#)req(&|$)/.test(location.hash)||role()!="host")return;tog($("nxHT"),$("nxHP"),"Hide","See who",true);
  c.scrollIntoView({block:"center"});c.style.boxShadow="0 0 0 2px #17C3C8";setTimeout(function(){c.style.boxShadow=""},1800)}
 setTimeout(req,450)}
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",go);else go();
})();</script>'''
i = s.rfind("</body>")
s = s[:i] + CSS + JS + s[i:]
open(P, "w", encoding="utf-8").write(s)
print("next-card: patched", P)
