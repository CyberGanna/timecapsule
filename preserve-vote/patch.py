#!/usr/bin/env python3
"""After the table: the table votes whether the conversation is preserved (Karim 2026-12-08).

No live transcription. Right after the table everyone who sat (host included) answers ONE question:
"Is this conversation worth preserving?"  Yes, preserve it / No, let it go.
Kept if most of those who answer within 24h say yes and at least 2 say yes (host breaks ties).
Only if it is preserved does each person choose how they appear (notification), prototype:
  library #save&as=guest|host                 -> the vote, then the thank-you screen
  library #save&preserved&as=guest            -> "This conversation is being preserved" + appear choice
  library #save&preserved&no=1&as=guest       -> for a No voter: Join as myself / Join anonymously / Stay out (default)
  library #save&preserved&as=host             -> host review form ("The table chose to preserve it")
Usage: python3 preserve-vote/patch.py library/timecapsule-library.html  (after appear/, appear-line/, before fouc/). Idempotent.
"""
import re, sys
P = sys.argv[1] if len(sys.argv) > 1 else "library/timecapsule-library.html"
s = open(P, encoding="utf-8").read()
s = re.sub(r'<style id="tc-pv">.*?</style>', "", s, flags=re.S)
s = re.sub(r'<script id="tc-pv-js">.*?</script>', "", s, flags=re.S)

CSS = r'''<style id="tc-pv">
#pvVote{display:none;max-width:640px;margin:0 auto;text-align:center}
.fin .fhead{padding-bottom:48px!important;margin-bottom:48px!important}
.fin .fhead .fnote{margin-top:26px}
.fin .nxt h2{margin-bottom:18px}
.fin .nxt .nsub{margin-bottom:22px}
.fin .again{margin-bottom:48px}
#hSaved .nxt{display:none!important}
#gSaved .fhead .lead{max-width:640px}
#vsave:not(.pv-vote){margin-left:auto!important;margin-right:auto!important}
#vsave.pv-vote #pvVote{display:flex;flex-direction:column;justify-content:center;min-height:calc(100vh - 260px)}
#pvVote .pvb{justify-content:center}
#vsave.pv-vote{max-width:none!important;width:100%!important;margin-left:0!important;margin-right:0!important;padding-left:0!important;padding-right:0!important}
#vsave.pv-vote~*,main:has(>#vsave.pv-vote){max-width:none!important}
#pvVote .crumb{justify-content:center;text-align:center;width:100%}
@media (max-width:760px){#vsave.pv-vote #pvVote{min-height:calc(100vh - 420px);padding:0 20px}}
#pvVote .lead,#pvVote .pvq{margin-left:auto;margin-right:auto}
#vsave.pv-vote #hHead,#vsave.pv-vote #hForm,#vsave.pv-vote #gHead,#vsave.pv-vote #gForm{display:none!important}
#pvVote h1{margin:6px 0 10px}
#pvVote #pvCrumb{display:block}
#pvCrumb b{font-weight:500;color:var(--text,#E9ECF8)}
#pvVote .pvq{font-size:16px;line-height:1.55;color:var(--soft,#C9CFF0);margin:0 0 22px}
#pvVote .pvb{display:flex;gap:10px;flex-wrap:wrap}
#pvVote .pvb button{min-height:46px;padding:0 22px;border-radius:12px;font:inherit;font-size:15px;font-weight:600;cursor:pointer}
#pvYes{background:var(--lamp,#17C3C8);color:var(--lamp-ink,#0E1430);border:0}
#pvNo{background:none;color:var(--fg,#EEF1FF);border:1px solid var(--line,#3A4175)}
#pvVote .pvsm{margin:16px 0 0;font-size:13px;color:var(--mute,#A9B0D6);line-height:1.5}
#gForm .choice small.pvst{display:block}
</style>'''

JS = r'''<script id="tc-pv-js">(function(){
var D=window.TCI18N_DICT=window.TCI18N_DICT||{};
var N={
"The table":["Il tavolo","La mesa"],
"just ended":["è appena finito","acaba de terminar"],
"Is this conversation worth preserving?":["Vale la pena preservare questa conversazione?","¿Merece la pena preservar esta conversación?"],
"If the table says yes, it joins a growing collection of ideas and perspectives, ready to inspire others and spark new conversations.":["Se il tavolo dice sì, entra a far parte di una raccolta crescente di idee e prospettive, pronta a ispirare altri e ad accendere nuove conversazioni.","Si la mesa dice que sí, se suma a una colección creciente de ideas y perspectivas, lista para inspirar a otros y encender nuevas conversaciones."],
"Yes, preserve it":["Sì, conserviamola","Sí, conservarla"],
"No, let it go":["No, lasciamola andare","No, dejarla ir"],
"Everyone who sat answers. The table has 24 hours.":["Risponde chi era al tavolo. Il tavolo ha 24 ore.","Responde quien estuvo en la mesa. La mesa tiene 24 horas."],
"You said yes. The table has 24 hours to decide, and we'll let you know.":["Hai detto sì. Il tavolo ha 24 ore per decidere e ti faremo sapere.","Dijiste que sí. La mesa tiene 24 horas para decidir y te avisaremos."],
"You said no. If the table preserves it, your words and face stay out unless you choose to join.":["Hai detto no. Se il tavolo la conserva, le tue parole e il tuo volto restano fuori, a meno che tu non scelga di esserci.","Dijiste que no. Si la mesa la conserva, tus palabras y tu cara quedan fuera, salvo que decidas unirte."],
"The table decided":["Il tavolo ha deciso","La mesa decidió"],
"This conversation is being preserved":["Questa conversazione verrà conservata","Esta conversación se va a conservar"],
"Most of the table felt it was worth preserving. How do you want to appear?":["La maggior parte del tavolo pensa che valga la pena conservarla. Come vuoi apparire?","La mayoría de la mesa pensó que merecía conservarse. ¿Cómo quieres aparecer?"],
"The table chose to preserve this conversation":["Il tavolo ha scelto di conservare questa conversazione","La mesa eligió conservar esta conversación"],
"The people you sat with felt it was worth preserving, and your voice was part of it. Would you like to be in it?":["Le persone con cui eri al tavolo pensano che valesse la pena conservarla, e la tua voce ne faceva parte. Vuoi esserci?","Las personas con las que te sentaste pensaron que merecía conservarse, y tu voz era parte de ella. ¿Te gustaría estar en ella?"],
"Join as myself":["Partecipo come me","Unirme como yo"],
"Join anonymously":["Partecipo in forma anonima","Unirme de forma anónima"],
"Stay out":["Resto fuori","Quedarme fuera"],
"Your name is on your words, and you're in the video.":["Il tuo nome è sulle tue parole e sei nel video.","Tu nombre va con tus palabras y sales en el vídeo."],
"Your words stay without your name. Your face and voice are left out of the video.":["Le tue parole restano senza il tuo nome. Volto e voce restano fuori dal video.","Tus palabras quedan sin tu nombre. Tu cara y tu voz quedan fuera del vídeo."],
"Your words and face stay out. Others see “A participant's words aren't included”.":["Le tue parole e il tuo volto restano fuori. Gli altri vedono «Le parole di un partecipante non sono incluse».","Tus palabras y tu cara quedan fuera. Los demás ven «Las palabras de un participante no están incluidas»."],
"If you don't answer, you stay out.":["Se non rispondi, resti fuori.","Si no respondes, te quedas fuera."],
"The table chose to preserve it":["Il tavolo ha scelto di conservarla","La mesa eligió conservarla"]};
for(var k in N)D[k]=N[k];
function T(t){var L=(document.documentElement.lang||"en").slice(0,2),ix={it:0,es:1,el:2}[L];return ix!=null&&D[t]&&D[t][ix]?D[t][ix]:t}
function $(i){return document.getElementById(i)}
function has(k){return new RegExp("(^|[#&])"+k+"(=|&|$)").test(location.hash)}
function sp(t){return '<span>'+t+'</span>'}
function guest(){var g=document.querySelector(".s-guest");return g&&!g.hidden}
function run(){var v=$("vsave");if(!v)return;
 if(!$("pvVote")){var lead=document.querySelector("#hHead .lead");v.insertAdjacentHTML("afterbegin",'<div id="pvVote"><nav class="crumb" id="pvCrumb">'+sp("The table just ended")+'</nav><h1>'+sp("Is this conversation worth preserving?")+'</h1><p class="pvq">'+sp("If the table says yes, it joins a growing collection of ideas and perspectives, ready to inspire others and spark new conversations.")+'</p><div class="pvb"><button type="button" id="pvYes">'+sp("Yes, preserve it")+'</button><button type="button" id="pvNo">'+sp("No, let it go")+'</button></div><p class="pvsm">'+sp("Everyone who sat answers. The table has 24 hours.")+'</p></div>');
  if(lead){var q=lead.querySelector("[data-noi18n]"),pp=lead.textContent.split(" · ");if(q)$("pvCrumb").innerHTML=sp("The table")+' <b data-noi18n>'+q.textContent+'</b> '+sp("just ended")+' ('+pp[pp.length-1].trim().replace(" ","&nbsp;")+').'}
  function vote(y){v.classList.remove("pv-vote");var tx=y?"You said yes. The table has 24 hours to decide, and we'll let you know.":"You said no. If the table preserves it, your words and face stay out unless you choose to join.";
   ["hHead","hForm","gHead","gForm"].forEach(function(i){if($(i))$(i).hidden=true});
   if($("hSaved")){$("hSaved").hidden=false;$("hSavedTx").innerHTML=sp(tx)}
   if($("gSaved")){$("gSaved").hidden=false;$("gSavedTx").innerHTML=sp(tx);if($("gVidTx"))$("gVidTx").hidden=true}
   scrollTo(0,0)}
  $("pvYes").onclick=function(){vote(1)};$("pvNo").onclick=function(){vote(0)}}
 var save=/(^|[#&])save(&|$)/.test(location.hash),pres=has("preserved"),no=has("no");
 v.classList.toggle("pv-vote",save&&!pres&&!v.dataset.voted);
 if(!pres)return;
 var gh=$("gHead"),hh=$("hHead");
 if(hh){hh.querySelector(".crumb").innerHTML=sp("The table decided");hh.querySelector("h1").innerHTML=sp("The table chose to preserve it")}
 if(gh){gh.querySelector(".crumb").innerHTML=sp("The table decided");gh.querySelector("h1").innerHTML=sp(no?"The table chose to preserve this conversation":"This conversation is being preserved");
  gh.querySelector(".lead").innerHTML=sp(no?"The people you sat with felt it was worth preserving, and your voice was part of it. Would you like to be in it?":"Most of the table felt it was worth preserving. How do you want to appear?")}
 var ch=document.querySelector("#gForm .choice");
 if(ch&&no&&!ch.dataset.pv){ch.dataset.pv=1;
  var a=ch.querySelector('input[value=in]'),b=ch.querySelector('input[value=anon]');
  if(a)a.nextElementSibling.innerHTML=sp("Join as myself")+'<small>'+sp("Your name is on your words, and you're in the video.")+'</small>';
  if(b)b.nextElementSibling.innerHTML=sp("Join anonymously")+'<small>'+sp("Your words stay without your name. Your face and voice are left out of the video.")+'</small>';
  ch.insertAdjacentHTML("beforeend",'<label><input type="radio" name="me" value="out" checked><span>'+sp("Stay out")+'<small class="pvst">'+sp("Your words and face stay out. Others see “A participant's words aren't included”.")+'</small></span></label>');
  var h=ch.parentNode.querySelector("p.hint");if(h)h.innerHTML=sp("If you don't answer, you stay out.");
  var rm=ch.parentNode.querySelector(".rmwrap");if(rm)rm.hidden=true}
}
document.addEventListener("click",function(e){if(e.target.closest&&e.target.closest("#pvYes,#pvNo"))$("vsave").dataset.voted=1},true);
window.addEventListener("hashchange",function(){var v=$("vsave");if(v)delete v.dataset.voted;setTimeout(run,60)});
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",function(){setTimeout(run,50)});else setTimeout(run,50);
[400,1200].forEach(function(ms){setTimeout(run,ms)});
})();</script>'''
i = s.rfind("</body>")
s = s[:i] + CSS + JS + s[i:]

# "one question" is not always true (Gabriele 2026-12-08)
OLD_SIX = "Six people, one question, and an hour of real listening. Something you said will stay with someone, maybe longer than you think."
NEW_SIX = "Six people and an hour of real listening. Something you said will stay with someone, maybe longer than you think."
s = s.replace(">" + OLD_SIX + "<", ">" + NEW_SIX + "<")
s = s.replace('"' + NEW_SIX + '":["Sei persone e un\'ora di ascolto vero. Qualcosa che hai detto resterà a qualcuno, forse più a lungo di quanto pensi.","Seis personas y una hora de escucha de verdad. Algo que dijiste se quedará con alguien, quizá más de lo que crees."],', '')
s = s.replace('window.TCI18N_DICT={', 'window.TCI18N_DICT={"' + NEW_SIX + '":["Sei persone e un\'ora di ascolto vero. Qualcosa che hai detto resterà a qualcuno, forse più a lungo di quanto pensi.","Seis personas y una hora de escucha de verdad. Algo que dijiste se quedará con alguien, quizá más de lo que crees."],', 1)

# two lines: break before "Something" (Gabriele 2026-12-08)
SIX_A = "Six people and an hour of real listening."
SIX_B = "Something you said will stay with someone, maybe longer than you think."
s = s.replace(">" + NEW_SIX + "<", "><span>" + SIX_A + "</span><br><span>" + SIX_B + "</span><")
for k, v in [(SIX_A, '["Sei persone e un\'ora di ascolto vero.","Seis personas y una hora de escucha de verdad."]'), (SIX_B, '["Qualcosa che hai detto resterà a qualcuno, forse più a lungo di quanto pensi.","Algo que dijiste se quedará con alguien, quizá más de lo que crees."]')]:
    s = s.replace('"' + k + '":' + v + ',', '')
    s = s.replace('window.TCI18N_DICT={', 'window.TCI18N_DICT={"' + k + '":' + v + ',', 1)
open(P, "w", encoding="utf-8").write(s)
print("preserve-vote: patched", P)
