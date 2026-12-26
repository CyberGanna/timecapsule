#!/usr/bin/env python3
"""Saved conversation: the next round lives in the rounds box (Karim 2026-12-08, option E,
mock-ups in end-boxes/compare-2.png).

"Round 1 · Round 2 · Round 3 · Round 4 (2)": the last segment is the next round. For the host it
carries a teal count of people who asked for a seat. Tapping it opens a panel right under the
rounds (no pop-up), and tapping again closes it:
- host:    "Round 4 · Not planned yet" + violet "Plan round 4" (it starts hosting), then the seat
           requests with Invite / Not this time.
- guest:   "Round 4 · Not planned yet" + "Ask <host> for another round".
- visitor: "Round 4 · Not planned yet" + the short ask form (Why you'd like to join, Ask for a chair).
No explanations, no extra line under the rounds. The old cards after the transcript are hidden;
their working parts (#nextRound, #reqs, #gAskBox/#gAsked, #vForm/#vSent) move into the panel so the
page's own code keeps driving them. #req in the hash opens the panel. "More from <host>" stays at
the end for guests and visitors (more-host/ hides it for the host).

Usage: python3 next-card/patch.py library/timecapsule-library.html
Run after the other library patches (conv-calm/, ..., more-host/), before invite-ticked/ and fouc/. Idempotent.
"""
import re, sys
P = sys.argv[1] if len(sys.argv) > 1 else "library/timecapsule-library.html"
s = open(P, encoding="utf-8").read()
s = re.sub(r'<style id="tc-next-card">.*?</style>', "", s, flags=re.S)
s = re.sub(r'<script id="tc-next-card-js">.*?</script>', "", s, flags=re.S)

CSS = r'''<style id="tc-next-card">
#vrec .grid>aside .card.r-host,#vrec .grid>aside .card.r-guest,#vrec .grid>aside .card.r-visitor{display:none!important}
.nxw{display:inline-flex;align-items:stretch;gap:0;margin:18px 0 0;padding:3px;border:1px solid var(--line,#3A4175);border-radius:12px;max-width:100%;box-sizing:border-box}
.nxw[hidden]{display:none!important}
.nxw>#rRounds{margin:0!important;padding:0!important;border:0!important;border-radius:0!important;flex:0 1 auto;min-width:0}
.nxw>#rRounds[hidden]{display:none!important}
@media (max-width:860px){.nxw{display:flex}.nxw>#rRounds{flex:1 1 auto}}
.nxtab{flex:none;display:inline-flex;align-items:center;gap:6px;border:0;border-radius:9px;background:none;color:var(--soft,#C9CFF0);font:inherit;font-size:13.5px;padding:7px 14px;cursor:pointer;white-space:nowrap}
.nxtab:hover{color:var(--fg,#EEF1FF)}
.nxtab[aria-expanded=true]{background:rgba(124,92,255,.16);color:var(--fg,#EEF1FF);box-shadow:inset 0 0 0 1px rgba(124,92,255,.55)}
.nxtab .nxn{display:inline-grid;place-items:center;min-width:18px;height:18px;padding:0 5px;box-sizing:border-box;border-radius:9px;background:var(--lamp,#17C3C8);color:var(--lamp-ink,#0E1430);font-size:11px;font-weight:700}
.nxtab .nxn[hidden]{display:none}
@media (max-width:480px){.nxtab{padding:7px 8px}.nxw .rounds button{padding:7px 6px!important;gap:4px!important}}
.nxc{margin:12px 0 4px;border:1px solid var(--line,#3A4175);border-radius:14px;padding:14px;background:var(--surface,#20264A);transition:box-shadow .6s}
.nxc[hidden]{display:none!important}
.nxc .nxh{display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.nxc .nxh .nxt{flex:1 1 auto;font-size:15px;color:var(--soft,#C9CFF0)}
.nxc .nxh .nxt b{color:var(--fg,#EEF1FF);font-weight:500}
.nxc #nextRound{display:inline-flex!important;align-items:center;justify-content:center;gap:5px!important;width:auto!important;margin:0!important;min-height:0!important;padding:8px 14px!important;border-radius:10px!important;background:var(--violet,#7C5CFF)!important;color:#fff!important;border:0!important;box-shadow:none!important;font-size:13.5px!important;font-weight:600;line-height:1.3;white-space:nowrap;flex:none}
.nxc #nextRound:hover{filter:brightness(1.08)}
.nxc #nextRound[hidden]{display:none!important}
.nxc .nxs{margin-top:12px}
.nxc .nxs[hidden]{display:none}
.nxc #nxSG,.nxc #nxSV{margin-top:0}
.nxc .nxp{margin:0 0 4px;font-size:17px;font-weight:600;color:var(--fg,#EEF1FF);line-height:1.35}
.nxc .nxq{margin:0 0 8px;font-size:14px;color:var(--soft,#C9CFF0);line-height:1.5}
.nxc #gAskBox{margin-top:10px}
.nxc .nxs>p.sm{margin:0 0 4px!important;color:var(--mute,#A9B0D6);font-size:12.5px;line-height:1.5}
.nxc #reqs{margin:0}
.nxc #gAsk{all:unset;box-sizing:border-box;display:inline-flex;align-items:center;cursor:pointer;padding:9px 16px;border:1px solid var(--lamp,#17C3C8);border-radius:10px;color:var(--lamp,#17C3C8);font-size:14px;font-weight:600}
.nxc #gAsk:hover{background:rgba(23,195,200,.1)}
.nxc #gAsked{margin:0;font-size:13.5px}
.nxc #vMsg{display:block;width:100%;box-sizing:border-box;min-height:72px;margin:6px 0 10px;padding:10px 12px;border:1px solid var(--line,#3A4175);border-radius:10px;background:var(--bg,#1B2144);color:var(--fg,#EEF1FF);font:inherit;font-size:14px;resize:vertical}
.nxc #vMsg::placeholder{color:var(--mute,#A9B0D6)}
.nxc #vForm.nxshut>label,.nxc #vForm.nxshut>textarea,.nxc #vForm.nxshut>#vCancel{display:none!important}
.nxc #vCancel{margin-left:8px;min-height:44px;padding:0 16px;border:1px solid var(--line,#3A4175);border-radius:12px;background:none;color:var(--soft,#C9CFF0);font:inherit;font-size:14px;cursor:pointer}
.nxc #vCancel:hover{color:var(--fg,#EEF1FF)}
.nxc #vSend{width:auto!important;padding:0 18px!important}

/* separate round pills again (Karim 2026-12-08: each round reads as its own event) */
.nxw{border:0!important;padding:0!important;border-radius:0!important}
body.conv-calm #vrec .nxw>#rRounds.rounds{display:flex!important;flex-wrap:wrap;gap:8px!important;overflow:visible}
body.conv-calm #vrec .rounds button{border:1px solid var(--line,#3A4175)!important;border-radius:99px!important;padding:7px 14px!important;min-height:34px;flex:none!important}
body.conv-calm #vrec .rounds button[aria-pressed=true]{border-color:var(--lamp,#17C3C8)!important;background:rgba(23,195,200,.1)!important}
@media (max-width:760px){body.conv-calm #vrec .rounds button{padding:7px 13px!important}}

/* quiet line, no box (Karim 2026-12-08: "too invasive, this space is for conversations") */
#vrec .nxc{border:0!important;background:none!important;padding:0!important;margin:10px 0 2px!important;border-radius:0}
#vrec .nxc .nxh .nxt{font-size:14px}
#vrec .nxc #nextRound{padding:6px 12px!important;font-size:13px!important}
#vrec .nxc #nxSG,#vrec .nxc #nxSV{display:flex;flex-wrap:wrap;align-items:baseline;gap:4px 8px}
#vrec .nxc #nxSG[hidden],#vrec .nxc #nxSV[hidden]{display:none!important}
#vrec .nxc .nxp{margin:0;font-size:14px;font-weight:400;color:var(--soft,#C9CFF0)}
#vrec .nxc .nxq{display:none}
#vrec .nxc #gAskBox{margin:0}
#vrec .nxc #gAsk{padding:0;border:0;border-radius:0;font-size:14px;font-weight:600;color:var(--lamp,#17C3C8)}
#vrec .nxc #gAsk:hover{background:none;text-decoration:underline;text-underline-offset:3px}
#vrec .nxc #vForm{flex:1 1 100%}
#vrec .nxc #vForm.nxshut{flex:0 1 auto}
#vrec .nxc #vForm.nxshut #vSend{all:unset;padding:0!important;cursor:pointer;font-size:14px;font-weight:600;color:var(--lamp,#17C3C8)}
#vrec .nxc #vForm.nxshut #vSend:hover{text-decoration:underline;text-underline-offset:3px}
#vrec .nxc #vSend{min-height:40px!important}
#vrec .nxc #vCancel{min-height:40px}
#vrec .nxc #vSent,#vrec .nxc #gAsked{font-size:14px}
#vrec .nxc #nxSee{all:unset;cursor:pointer;flex-basis:100%;font-size:14px;color:var(--soft,#C9CFF0)}
#vrec .nxc #nxSee b{color:var(--lamp,#17C3C8);font-weight:600}
#vrec .nxc #nxSee:hover b{text-decoration:underline;text-underline-offset:3px}
#vrec .nxc #nxSee[hidden]{display:none!important}
#vrec .nxc #nxSH.nxfold{display:none!important}

/* host view less quiet (Karim 2026-12-08) */
#vrec .nxc.nxhost:not(#nxSide .nxc){border:1px solid rgba(124,92,255,.5)!important;background:var(--surface,#20264A)!important;border-radius:14px;padding:14px 16px!important;margin:12px 0 4px!important}
#vrec .nxc.nxhost .nxh .nxt{font-size:16px}
#vrec .nxc.nxhost .nxh .nxt b{font-weight:600}
#vrec .nxc.nxhost #nextRound{padding:9px 16px!important;font-size:14px!important}
#vrec .nxc.nxhost #nxSee{font-size:14.5px;margin-top:2px}
/* ONE Rounds box (Karim 2026-12-08): under the summary on phone, in the right margin on desktop; column stays centred */
#nxSide{display:block;box-sizing:border-box;border:1px solid var(--line,#3A4175);border-radius:16px;padding:16px;background:var(--surface,#20264A);margin:18px 0 6px}
#nxSide .nxsl{all:unset;box-sizing:border-box;display:flex;align-items:center;gap:6px;width:100%;cursor:pointer;margin:0 0 10px;font-size:11.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--mute,#A9B0D6);font-weight:600}
#nxSide .nxw{display:block!important;margin:0!important}
#nxSide .nxsl svg{width:18px;height:18px;margin-left:auto;transition:transform .2s}
#nxSide .nxsl[aria-expanded=true] svg{transform:rotate(180deg)}
#nxSide .nxsl .nxcur{letter-spacing:.04em}
#nxSide.nxshut .nxw{display:none!important}
#nxSide.nxshut .nxsl{margin:0}
#nxSide.nxshut .nxc{margin-top:12px!important}
#nxSide .nxw>#rRounds.rounds{display:flex!important;flex-direction:column!important;flex-wrap:nowrap!important;gap:6px!important}
#nxSide .rounds button{justify-content:flex-start;gap:6px!important;width:100%;box-sizing:border-box}
#nxSide .rounds button small{display:inline!important;margin-left:auto!important}
#nxSide .nxc,#vrec #nxSide .nxc.nxhost{margin:14px 0 0!important;padding:14px 0 0!important;border:0!important;border-top:1px solid var(--line,#3A4175)!important;border-radius:0!important;background:none!important}
#nxSide .nxc .nxh{flex-direction:column;align-items:flex-start;gap:10px}
#nxSide .nxc #nxSG,#nxSide .nxc #nxSV{flex-direction:column;align-items:flex-start;gap:6px}
#nxSide .nxc #vForm{width:100%}
#nxSide .nxc #vForm:not(.nxshut) #vSend,#nxSide .nxc #vForm:not(.nxshut) #vCancel{padding:0 14px!important}
#nxSide .nxc #vForm #vCancel{margin:8px 0 0 6px}
@media (min-width:1400px){
#vrec.nxwide{position:relative}
#vrec.nxwide #nxSide{position:absolute;left:calc(100% + 32px);top:0;width:280px;margin:0}
#vrec.nxwide #nxSide.nxshut .nxw{display:block!important}
#vrec.nxwide #nxSide .nxsl{cursor:default;pointer-events:none;margin:0 0 10px}
#vrec.nxwide #nxSide .nxsl svg,#vrec.nxwide #nxSide .nxcur{display:none}
#vrec.nxwide #nxSide.nxshut .nxc{margin-top:14px!important}
}
.done .nxwd{all:unset;margin-left:auto;padding-left:12px;flex:none;cursor:pointer;font-size:13px;color:var(--mute,#A9B0D6);text-decoration:underline;text-underline-offset:3px}
.done .nxwd:hover{color:var(--text,#E9ECF8)}
</style>'''

JS = r'''<script id="tc-next-card-js">(function(){
var D=window.TCI18N_DICT;if(D){var N={"Not planned yet":["Non ancora pianificato","Aún sin planificar","Δεν έχει προγραμματιστεί ακόμα"],"There\x27s more to explore here.":["C\x27è ancora molto da esplorare.","Aún queda mucho por explorar."],"Rounds":["Giri","Rondas"],"Withdraw":["Ritira","Retirar"],"Asked. You\x27ll get notified.":["Chiesto. Riceverai una notifica.","Pedido. Recibirás una notificación."],"would like a chair":["vorrebbero una sedia","quieren una silla"],"See who":["Vedi chi","Ver quién"],"Would you like a chair at the next round?":["Vuoi una sedia al prossimo giro?","¿Quieres una silla en la próxima ronda?"],"Ask the host for a chair at the next round. The host chooses who\x27s invited.":["Chiedi all\x27host una sedia al prossimo giro. È l\x27host a scegliere chi invitare.","Pide al anfitrión una silla en la próxima ronda. El anfitrión elige a quién invita.","Ζήτα από τον οικοδεσπότη μια καρέκλα στον επόμενο γύρο. Εκείνος διαλέγει ποιους θα καλέσει."]};for(var k in N)D[k]=N[k]}
function $(i){return document.getElementById(i)}
function go(){var rr=$("rRounds");if(!rr||$("nxCard"))return;
 var w=document.createElement("div");w.className="nxw";rr.parentNode.insertBefore(w,rr);w.appendChild(rr);
 var tab=document.createElement("span");tab.id="nxTab";tab.hidden=true;tab.innerHTML='<span id="nxN"></span><span id="nxCount" hidden></span>';w.appendChild(tab);
 var c=document.createElement("section");c.className="nxc";c.id="nxCard";c.hidden=true;
 c.innerHTML='<div class="nxh"><span class="nxt"><b><span>Round</span> <span id="nxN2" data-noi18n>4</span></b> · <span>Not planned yet</span></span></div>'
  +'<div class="nxs" id="nxSH"></div>'
  +'<div class="nxs" id="nxSG"><p class="nxp"><span>There\x27s more to explore here.</span></p></div>'
  +'<div class="nxs" id="nxSV"><p class="nxp"><span>Would you like a chair at the next round?</span></p><p class="nxq"><span>Ask the host for a chair at the next round. The host chooses who\x27s invited.</span></p></div>';
 w.parentNode.insertBefore(c,w.nextSibling);
 var nr=$("nextRound");if(nr)c.querySelector(".nxh").appendChild(nr);
 c.querySelector(".nxh").insertAdjacentHTML("beforeend",'<button type="button" id="nxSee" hidden><span id="nxSeeN" data-noi18n></span> <span class="nxs1">would like a chair</span> · <b><span>See who</span></b></button>');
 $("nxSH").classList.add("nxfold");$("nxSee").onclick=function(){$("nxSH").classList.toggle("nxfold")};
 var rc=$("reqCard");if(rc){var sm=rc.querySelector("p.sm");if(sm)$("nxSH").appendChild(sm);if($("reqs"))$("nxSH").appendChild($("reqs"))}
 if($("gAskBox"))$("nxSG").appendChild($("gAskBox"));if($("gAsked"))$("nxSG").appendChild($("gAsked"));
 if($("vForm")){$("nxSV").appendChild($("vForm"));$("vForm").classList.add("nxshut");
  document.addEventListener("click",function(e){var f=$("vForm");if(!f||!f.classList.contains("nxshut")||!(e.target.closest&&e.target.closest("#vSend")))return;e.stopPropagation();e.preventDefault();f.classList.remove("nxshut");var m=$("vMsg");if(m)m.focus()},true);
  if(!$("vCancel")&&$("vSend")){$("vSend").insertAdjacentHTML("afterend",'<button type="button" id="vCancel"><span>Cancel</span></button>');$("vCancel").onclick=function(){var f=$("vForm"),m=$("vMsg");if(m)m.value="";f.classList.add("nxshut")}}}if($("vSent"))$("nxSV").appendChild($("vSent"));
 function open(o){c.hidden=!o}
 function role(){var h=document.querySelector("#vrec .grid>aside .card.r-host"),g=document.querySelector("#vrec .grid>aside .card.r-guest"),v=document.querySelector("#vrec .grid>aside .card.r-visitor");
  return h&&!h.hidden?"host":g&&!g.hidden?"guest":v&&!v.hidden?"visitor":""}
 var last="";
 function sync(){var r=role();w.hidden=false;open(!!r);
  var n=$("nextN")?$("nextN").textContent:"";["nxN","nxN2"].forEach(function(i){if($(i).textContent!==n)$(i).textContent=n});
  if(nr)nr.hidden=r!="host";c.classList.toggle("nxhost",r=="host");c.querySelector(".nxh").style.display=r=="host"?"":"none";
  $("nxSH").hidden=r!="host";$("nxSG").hidden=r!="guest";$("nxSV").hidden=r!="visitor";
  var k=parseInt(($("reqN")?$("reqN").textContent:"").trim(),10)||0,cn=$("nxCount");
  var show=r=="host"&&k>0;if(cn.hidden!==!show)cn.hidden=!show;if(cn.textContent!==String(k))cn.textContent=String(k);
  $("nxSH").querySelectorAll("p.sm").forEach(function(p){p.hidden=!k});
  var se=$("nxSee");if(se){se.hidden=!show;if($("nxSeeN").textContent!==String(k))$("nxSeeN").textContent=String(k)}
  last=r}
 sync();
 new MutationObserver(sync).observe(document.querySelector("#vrec .grid>aside")||document.body,{attributes:true,attributeFilter:["hidden"],subtree:true,childList:true,characterData:true});
 ["nextN","reqN"].forEach(function(i){if($(i))new MutationObserver(sync).observe($(i),{childList:true,characterData:true,subtree:true})});
 setTimeout(function(){var mq=matchMedia("(min-width:1400px)"),vr=$("vrec");if(!vr)return;
  var side=document.createElement("aside");side.id="nxSide";side.setAttribute("aria-label","Rounds");side.innerHTML='<button type="button" class="nxsl" id="nxFold" aria-expanded="false"><span>Rounds</span> <span class="nxcur" id="nxCur" data-noi18n></span><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></button>';side.classList.add("nxshut");
  w.parentNode.insertBefore(side,w);side.appendChild(w);side.appendChild(c);
  var mark=document.createComment("nx-home");side.parentNode.insertBefore(mark,side);
  function place(){if(mq.matches){vr.classList.add("nxwide");if(side.parentNode!==vr||vr.lastElementChild!==side)vr.appendChild(side)}
   else{vr.classList.remove("nxwide");if(mark.nextSibling!==side)mark.parentNode.insertBefore(side,mark.nextSibling)}}
  $("nxFold").onclick=function(){var o=side.classList.toggle("nxshut");this.setAttribute("aria-expanded",o?"false":"true")};
  function cur(){var b=w.querySelector('.rounds button[aria-pressed=true]'),n=w.querySelectorAll('.rounds button').length;var t=b?("· "+(b.textContent.match(/\d+/)||[""])[0]+"/"+n):"";if($("nxCur").textContent!==t)$("nxCur").textContent=t}
  cur();new MutationObserver(cur).observe(w,{subtree:true,attributes:true,attributeFilter:["aria-pressed"],childList:true});
  place();mq.addEventListener("change",place)},0);
 function req(){if(!/(^|&|#)req(&|$)/.test(location.hash)||role()!="host")return;open(true);$("nxSH").classList.remove("nxfold");
  c.scrollIntoView({block:"center"});c.style.boxShadow="0 0 0 2px #17C3C8";setTimeout(function(){c.style.boxShadow=""},1800)}
 setTimeout(req,450)}
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",go);else go();

/* withdraw a request */
(function(){function W(box,on){var b=document.getElementById(box);if(!b||b.querySelector(".nxwd"))return;var a=document.createElement("button");a.type="button";a.className="nxwd";a.innerHTML="<span>Withdraw</span>";b.appendChild(a);a.onclick=function(){b.hidden=true;on()}}
W("gAsked",function(){var x=document.getElementById("gAskBox");if(x)x.hidden=false});
W("vSent",function(){var f=document.getElementById("vForm"),m=document.getElementById("vMsg");if(m)m.value="";if(f){f.hidden=false;f.classList.add("nxshut")}});
var d=window.TCI18N_DICT,L=(document.documentElement.lang||"en").slice(0,2),ix={it:0,es:1}[L];if(ix!=null&&d&&d.Withdraw)document.querySelectorAll(".nxwd span").forEach(function(e){e.textContent=d.Withdraw[ix]})})();
})();</script>'''
i = s.rfind("</body>")
s = s[:i] + CSS + JS + s[i:]

# shorter confirmation (Gabriele 2026-12-08)
s = s.replace("<span>Asked. We'll tell you when Gregory plans it.</span>", "<span>Asked. You'll get notified.</span>")
open(P, "w", encoding="utf-8").write(s)
print("next-card: patched", P)
