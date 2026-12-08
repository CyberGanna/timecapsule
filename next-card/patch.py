#!/usr/bin/env python3
"""Saved conversation: the next round comes up under the rounds box (Karim 2026-12-08 chose option A,
mock-ups in end-boxes/).

One quiet card right under "Round 1 · 2 · 3":
- host:    "ROUND 4  Not planned yet  [Plan round 4]" (violet, it starts hosting) and
           "• 2 people want a seat · See who"; the requests open inside the card (no pop-up).
- guest:   "ROUND 4  If there's a next round, you'll be invited." and the "Ask <host> for another round" link.
- visitor: "ROUND 4  This conversation is still going." and "Would you like a chair next round? · Ask",
           which opens the short ask form inside the card.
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
.nxc{margin:14px 0 4px;border:1px solid var(--line,#3A4175);background:var(--surface,#20264A);border-radius:14px;padding:12px 14px;transition:box-shadow .6s}
.nxc[hidden]{display:none}
.nxc .nxr{display:flex;align-items:center;gap:6px 10px;flex-wrap:wrap;min-height:34px}
.nxc .nxk{font-size:11.5px;letter-spacing:1.4px;text-transform:uppercase;color:var(--mute,#A9B0D6);font-weight:600;white-space:nowrap}
.nxc .nxt{flex:1 1 0;min-width:6em;color:var(--soft,#C9CFF0);font-size:13.5px;line-height:1.4}
.nxc #nextRound{width:auto!important;margin:0!important;min-height:34px!important;padding:0 14px!important;border-radius:10px!important;background:var(--violet,#7C5CFF)!important;color:#fff!important;border:0!important;font-size:13.5px!important;font-weight:600;white-space:nowrap;flex:none}
.nxc #nextRound:hover{filter:brightness(1.08)}
.nxc .nx2{display:flex;align-items:center;gap:8px;margin-top:10px;padding-top:10px;border-top:1px solid var(--line,#3A4175);font-size:13.5px;color:var(--soft,#C9CFF0);min-height:22px}
.nxc .nx2[hidden]{display:none}
.nxc .nxd{width:8px;height:8px;border-radius:50%;background:var(--lamp,#17C3C8);flex:none}
.nxc .nxd[hidden]{display:none}
.nxc .nxl{flex:1;min-width:0}
.nxc .nxtg{margin-left:auto;background:none;border:0;padding:4px 0;font:inherit;font-size:13.5px;font-weight:500;color:var(--lamp,#17C3C8);cursor:pointer;white-space:nowrap}
.nxc .nxtg:hover{text-decoration:underline;text-underline-offset:3px}
.nxc .nxp{margin-top:6px}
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
var D=window.TCI18N_DICT;if(D){var N={"Not planned yet":["Non ancora pianificato","Aún sin planificar","Δεν έχει προγραμματιστεί ακόμα"],
"If there's a next round, you'll be invited.":["Se ci sarà un altro giro, sarai invitato.","Si hay otra ronda, te invitarán.","Αν γίνει επόμενος γύρος, θα προσκληθείς."],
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
 c.innerHTML='<div class="nxr"><span class="nxk"><span>Round</span> <span id="nxN" data-noi18n>4</span></span><span class="nxt" id="nxT"></span></div>'
  +'<div class="nx2" id="nxH"><span class="nxd" id="nxDot"></span><span class="nxl" id="nxHL"></span><button type="button" class="nxtg" id="nxHT" aria-expanded="false" aria-controls="nxHP"><span>See who</span></button></div>'
  +'<div class="nxp" id="nxHP" hidden></div>'
  +'<div class="nx2" id="nxG"></div>'
  +'<div class="nx2" id="nxV"><span class="nxl"><span>Would you like a chair next round?</span></span><button type="button" class="nxtg" id="nxVT" aria-expanded="false" aria-controls="nxVP"><span>Ask</span></button></div>'
  +'<div class="nxp" id="nxVP" hidden></div>';
 rr.parentNode.insertBefore(c,rr.nextSibling);
 var nr=$("nextRound");if(nr)c.querySelector(".nxr").appendChild(nr);
 var rc=$("reqCard");if(rc){var sm=rc.querySelector("p.sm");if(sm)$("nxHP").appendChild(sm);if($("reqs"))$("nxHP").appendChild($("reqs"))}
 if($("gAskBox"))$("nxG").appendChild($("gAskBox"));if($("gAsked"))$("nxG").appendChild($("gAsked"));
 if($("vForm"))$("nxVP").appendChild($("vForm"));if($("vSent"))$("nxVP").appendChild($("vSent"));
 function tog(btn,panel,openL,closedL,force){var o=force!==undefined?force:panel.hidden;panel.hidden=!o;btn.setAttribute("aria-expanded",o?"true":"false");if(openL)btn.innerHTML="<span>"+(o?openL:closedL)+"</span>"}
 $("nxHT").onclick=function(){tog($("nxHT"),$("nxHP"),"Hide","See who")};
 $("nxVT").onclick=function(){var p=$("nxVP");tog($("nxVT"),p);$("nxVT").hidden=!p.hidden;if(!p.hidden){var t=$("vMsg");if(t)t.focus({preventScroll:true})}};
 function role(){var h=document.querySelector("#vrec .grid>aside .card.r-host"),g=document.querySelector("#vrec .grid>aside .card.r-guest"),v=document.querySelector("#vrec .grid>aside .card.r-visitor");
  return h&&!h.hidden?"host":g&&!g.hidden?"guest":v&&!v.hidden?"visitor":""}
 var last="";
 function sync(){var r=role();c.hidden=!r;
  var n=$("nextN")?$("nextN").textContent:"";if($("nxN").textContent!==n)$("nxN").textContent=n;
  var t=r=="host"?"Not planned yet":r=="guest"?"If there's a next round, you'll be invited.":r=="visitor"?"This conversation is still going.":"";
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
 sync();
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
