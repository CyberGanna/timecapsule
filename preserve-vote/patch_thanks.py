#!/usr/bin/env python3
"""After the vote (library #save): one calm, centred screen about THIS table (Karim 2026-12-08, mock-up thanks-mock/).
Faces + "You sat with ... for 58 minutes around one question", the vote as headline (yes/no wording), the questions
asked at the table, "3 of 6 have answered", one quiet link to more tables. Replaces the old thank-you + table list.
Usage: python3 preserve-vote/patch_thanks.py [library html]. Run after preserve-vote/patch.py, before fouc/. Idempotent."""
import re, sys, json
CSS = """<style id="tc-thanks">
#pvThanks{max-width:620px;margin:0 auto;padding:40px 20px 56px;text-align:center}
#pvThanks .tf{display:flex;justify-content:center;margin-bottom:14px}
#pvThanks .tf span{width:44px;height:44px;border-radius:50%;display:grid;place-items:center;font-size:15px;font-weight:600;color:#fff;border:3px solid var(--bg,#1B2144);margin-left:-10px;position:relative}
#pvThanks .tf span:first-child{margin-left:0}
#pvThanks .tf span:nth-child(1){z-index:6}#pvThanks .tf span:nth-child(2){z-index:5}#pvThanks .tf span:nth-child(3){z-index:4}#pvThanks .tf span:nth-child(4){z-index:3}#pvThanks .tf span:nth-child(5){z-index:2}#pvThanks .tf span:nth-child(6){z-index:1}
#pvThanks .tf span.h{box-shadow:0 0 0 2px #F2C14E}
#pvThanks .tw{font-size:14px;color:var(--mute,#A9B0D6);line-height:1.6;margin:0 0 26px}
#pvThanks .tw b{color:var(--fg,#EEF1FF);font-weight:500}
#pvThanks h1{font-size:clamp(28px,4.2vw,38px);font-weight:600;line-height:1.15;margin:0 0 14px}
#pvThanks .tl{font-family:Newsreader,Georgia,serif;font-size:21px;line-height:1.5;color:var(--soft,#C9CFF0);margin:0 auto 30px;max-width:540px}
#pvThanks .ta{text-align:left;margin:0 auto 30px;max-width:520px}
#pvThanks .ta h2{font-size:11px;letter-spacing:.14em;font-weight:600;color:var(--mute,#A9B0D6);text-transform:uppercase;margin:0 0 10px;text-align:center}
#pvThanks .tq{display:flex;gap:12px;align-items:flex-start;padding:12px 14px;border:1px solid rgba(242,193,78,.28);background:rgba(242,193,78,.06);border-radius:12px;margin-bottom:8px}
#pvThanks .tq svg{flex:none;margin-top:3px;color:#F2C14E}
#pvThanks .tq p{margin:0;font-family:Newsreader,Georgia,serif;font-size:17px;line-height:1.45}
#pvThanks .tq small{display:block;font-family:Sora,sans-serif;font-size:12px;color:var(--mute,#A9B0D6);margin-top:3px}
#pvThanks .ts{display:flex;flex-direction:column;align-items:center;gap:10px}
#pvThanks .td{display:flex;gap:6px}#pvThanks .td i{width:9px;height:9px;border-radius:50%;background:var(--line,#3A4175)}#pvThanks .td i.on{background:#17C3C8}
#pvThanks .ts p{margin:0;font-size:14px;color:var(--soft,#C9CFF0);line-height:1.55;max-width:460px}
#pvThanks .ts p b{color:var(--fg,#EEF1FF);font-weight:500}
#pvThanks .tm{margin-top:44px;font-size:14px;color:var(--mute,#A9B0D6)}
#pvThanks .tm a{color:#17C3C8;text-decoration:none}
#vsave.pv-th #gSaved,#vsave.pv-th #hSaved{display:none!important}
@media (max-width:560px){#pvThanks{padding-top:24px}#pvThanks .tl{font-size:19px}#pvThanks .tf span{width:38px;height:38px;font-size:13px}}
</style>"""
JS = r"""<script id="tc-thanks-js">(function(){
var D={"You sat with":["Eri al tavolo con","Estuviste en la mesa con"],"You hosted":["Hai ospitato","Fuiste anfitrión de"],
"for 58 minutes around one question:":["per 58 minuti intorno a una domanda:","durante 58 minutos alrededor de una pregunta:"],
"You voted to preserve it.":["Hai votato per preservarla.","Votaste por preservarla."],
"You chose to let it go.":["Hai scelto di lasciarla andare.","Elegiste dejarla ir."],
"If the table agrees, this conversation joins the collection, and you'll have helped keep it for everyone who comes after.":["Se il tavolo è d'accordo, questa conversazione entra nella raccolta, e avrai aiutato a custodirla per chi verrà dopo.","Si la mesa está de acuerdo, esta conversación se suma a la colección, y habrás ayudado a guardarla para quienes vengan después."],
"That's always fine. If the others preserve it, your words and your face stay out, unless you change your mind.":["Va sempre bene. Se gli altri la preservano, le tue parole e il tuo volto restano fuori, a meno che tu non cambi idea.","Siempre está bien. Si los demás la preservan, tus palabras y tu cara quedan fuera, salvo que cambies de opinión."],
"Asked at this table":["Chiesto a questo tavolo","Preguntado en esta mesa"],
"3 of 6 have answered.":["3 su 6 hanno risposto.","3 de 6 han respondido."],
"The table decides within 24 hours. We'll let you know.":["Il tavolo decide entro 24 ore. Ti faremo sapere.","La mesa decide en 24 horas. Te avisaremos."],
"More":["Altri","Más"],"Philosophy tables this week":["tavoli di Filosofia questa settimana","mesas de Filosofía esta semana"],"and":["e","y"]};
function T(t){var L=(document.documentElement.lang||"en").slice(0,2),ix={it:0,es:1}[L];return ix!=null&&D[t]?D[t][ix]:t}
function sp(t){return '<span>'+T(t)+'</span>'}
var Q='<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .8-1 1.5V14M12 17h.01"/></svg>';
function guest(){var g=document.querySelector(".s-guest");return g&&!g.hidden}
function show(y){var v=document.getElementById("vsave");if(!v)return;var old=document.getElementById("pvThanks");if(old)old.remove();
 var g=guest(),P=g?[["G","#C98A5B","Gregory",1],["L","#C2649A","Lena"],["T","#5C7BD9","Tom"],["A","#4F9DA6","Ana"],["N","#5B8C5A","Nikos"],["G","#8E7CC3","Gabriele"]]:[["G","#C98A5B","Gregory",1],["L","#C2649A","Lena"],["T","#5C7BD9","Tom"],["A","#4F9DA6","Ana"],["N","#5B8C5A","Nikos"],["G","#8E7CC3","Gabriele"]];
 var names=g?'<b data-noi18n>Gregory, Lena, Tom, Ana</b> '+sp("and")+' <b data-noi18n>Nikos</b>':'<b data-noi18n>Lena, Tom, Ana, Nikos</b> '+sp("and")+' <b data-noi18n>Gabriele</b>';
 var h='<div id="pvThanks"><div class="tf" aria-hidden="true">'+P.map(function(p){return '<span'+(p[3]?' class="h"':'')+' style="background:'+p[1]+'" title="'+p[2]+'">'+p[0]+'</span>'}).join("")+'</div>'
 +'<p class="tw">'+sp(g?"You sat with":"You hosted")+' '+names+'<br>'+sp("for 58 minutes around one question:")+' <b data-noi18n>Is free will an illusion?</b></p>'
 +'<h1>'+sp(y?"You voted to preserve it.":"You chose to let it go.")+'</h1>'
 +'<p class="tl">'+sp(y?"If the table agrees, this conversation joins the collection, and you'll have helped keep it for everyone who comes after.":"That's always fine. If the others preserve it, your words and your face stay out, unless you change your mind.")+'</p>'
 +'<section class="ta"><h2>'+sp("Asked at this table")+'</h2>'
 +'<div class="tq">'+Q+'<p data-noi18n>Can you be responsible for a choice you didn\'t make freely?<small>Lena · 41:10</small></p></div>'
 +'<div class="tq">'+Q+'<p data-noi18n>Is predictable the same as forced?<small>Tom · 39:15</small></p></div></section>'
 +'<div class="ts"><div class="td" aria-hidden="true"><i class="on"></i><i class="on"></i><i class="on"></i><i></i><i></i><i></i></div><p><b>'+T("3 of 6 have answered.")+'</b> '+sp("The table decides within 24 hours. We'll let you know.")+'</p></div>'
 +'<p class="tm">'+sp("More")+' <a href="../help/live-pages/agenda.html" target="_top">'+sp("Philosophy tables this week")+'</a></p></div>';
 v.insertAdjacentHTML("afterbegin",h);v.classList.add("pv-th");scrollTo(0,0)}
document.addEventListener("click",function(e){var b=e.target.closest&&e.target.closest("#pvYes,#pvNo");if(!b)return;var y=b.id==="pvYes";setTimeout(function(){show(y)},30)});
window.addEventListener("hashchange",function(){var v=document.getElementById("vsave");if(v)v.classList.remove("pv-th");var o=document.getElementById("pvThanks");if(o)o.remove()});
})();</script>"""
for P in (sys.argv[1:] or ["library/timecapsule-library.html"]):
    s = open(P, encoding="utf-8").read()
    s = re.sub(r'<style id="tc-thanks">.*?</style>', "", s, flags=re.S)
    s = re.sub(r'<script id="tc-thanks-js">.*?</script>', "", s, flags=re.S)
    i = s.rfind("</body>"); s = s[:i] + CSS + JS + s[i:]
    open(P, "w", encoding="utf-8").write(s); print("thanks:", P)
