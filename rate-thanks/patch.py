#!/usr/bin/env python3
"""Rate & tip "Thanks for your feedback" step: calmer spacing, gold coin glow, softer summary (Karim 2026-12-08:
"fix spacing and make it a bit better looking. Not busy though"). CSS only, no new copy.
Usage: python3 rate-thanks/patch.py [files]. Default: rate-tip page + My tables (both copies). Idempotent; run before fouc/."""
import re, sys
CSS = """<style id="tc-rate-thanks">
.step.thanks:not([hidden]){padding-top:4px!important;padding-bottom:4px;gap:0!important;display:grid!important;justify-items:center;text-align:center}
.step.thanks .badge{width:76px;height:76px;background:radial-gradient(closest-side,rgba(242,193,78,.22),rgba(242,193,78,0) 100%)!important;border:0!important;margin:0 0 26px!important}
.step.thanks .badge svg{width:60px;height:60px;filter:drop-shadow(0 6px 18px rgba(242,193,78,.28))}
.step.thanks h2{font-size:24px!important;line-height:1.2;margin:0 0 8px!important;letter-spacing:-.005em}
.step.thanks #thanksline{font-size:15px;color:var(--mute,#A9B0D6);margin:0 0 20px!important}
.step.thanks .summary{max-width:440px;padding:6px 20px!important;border-radius:16px;background:rgba(255,255,255,.03)!important}
.step.thanks .summary div{padding-block:12px!important;font-size:15px;align-items:baseline}
.step.thanks .summary div:last-child{border-bottom:0!important}
.step.thanks .summary span{color:var(--mute,#A9B0D6);white-space:nowrap}
.step.thanks .summary b{font-weight:600;text-align:right}
.step.thanks .summary div:last-child b{color:#F2C14E}
.step.thanks .summary div.rtcm{display:block!important}
.step.thanks .summary div.rtcm span{display:block;margin-bottom:6px}
.step.thanks .summary div.rtcm>:not(span){display:block;text-align:left!important;font-weight:400;white-space:normal;overflow-wrap:anywhere;line-height:1.5}
html:not(.embed) .card.tbl .tbanner,html:not(.embed) .rtpop .card.tbl .tbanner,html:not(.embed) .compact .card.tbl .tbanner{height:136px!important;border-radius:14px!important;opacity:1!important;margin-bottom:6px}
@media (min-width:700px){html:not(.embed) .card.tbl .tbanner,html:not(.embed) .rtpop .card.tbl .tbanner,html:not(.embed) .compact .card.tbl .tbanner{height:160px!important}}
html:not(.embed) .card.tbl h1{font-size:21px!important;font-weight:600!important;letter-spacing:-.01em!important}
.rtt{margin:0 0 6px;font-size:13px;color:var(--mute,#A9B0D6);display:flex;align-items:center;gap:8px;justify-content:inherit}
.rtt i{width:8px;height:8px;border-radius:50%;background:#E79BC8;flex:none}
.rtt{display:none!important}
html.embed main,html.embed .card.tbl{grid-template-columns:minmax(0,1fr)!important;min-width:0;max-width:100%}
html.embed .card.tbl .ttl,html.embed .card.tbl .ttl>div{min-width:0;max-width:100%}
html.embed .card.tbl .tbanner{flex:none!important;display:block!important;width:100%!important;height:136px!important;border-radius:14px!important;overflow:hidden;position:relative}
html.embed .card.tbl .tbanner img{width:100%!important;height:100%!important;object-fit:cover;display:block}
html.embed .card.tbl .ttl>div:not(.tbanner){flex:none!important;justify-items:start!important;text-align:left!important;width:100%}
html.embed .cta:not(.ghost),html.embed .reopen{background:#17C3C8!important;color:#0E1430!important}
html.embed .cta.ghost{background:transparent!important;color:var(--text,#EEF1FF)!important}
html.embed .ctr button.plus{background:#17C3C8!important;border-color:#17C3C8!important;color:#0E1430!important}
html.embed .opt.sel{border-color:#17C3C8!important;background:rgba(23,195,200,.14)!important}
html.embed .opt.sel .dot{border-color:#17C3C8!important}
html.rt-done .rtscrim{align-items:center!important;justify-content:center!important;padding:16px!important}
html.rt-done .rtpop{width:min(420px,100%)!important;height:auto!important;max-height:calc(100vh - 32px)!important;border:1px solid var(--line,#3A4175)!important;border-radius:20px!important;background:var(--panel,#20264A)!important;box-shadow:0 20px 50px rgba(0,0,0,.45)!important}
html.rt-done .rtpop{position:relative!important}
html.rt-done .rtpop header.ph{position:absolute!important;top:10px!important;right:10px!important;left:auto!important;padding:0!important;background:none!important;border:0!important;z-index:2}
html.rt-done .rtpop header.ph>*:not(.rtx){display:none!important}
html.rt-done .rtpop main{padding:26px 22px 4px!important;background:transparent!important}
html.rt-done .rtpop .bar{border-top:0!important;background:transparent!important;padding:14px 22px 20px!important}
html.rt-done .rtpop .bar .hint{display:none!important}
html.rt-done .step.thanks h2{font-size:21px!important;margin:0 0 6px!important}
html.rt-done .step.thanks #thanksline{font-size:14px;margin:0 0 18px!important}
html.rt-done .step.thanks .summary{padding:2px 16px!important;border-radius:14px;background:rgba(255,255,255,.025)!important}
html.rt-done .step.thanks .summary div{padding-block:10px!important;font-size:14px}
.step.thanks .rts{display:none!important}
.step.thanks .rts{margin:0 auto;max-width:340px;font-size:15px;line-height:1.6;color:var(--soft,#C9CFF0);text-align:center}
.step.thanks .rts b{color:var(--text,#EEF1FF);font-weight:600}.step.thanks .rts b.g{color:#F2C14E}
html.rt-done .step.thanks #thanksline{margin:0 0 14px!important}
.step.thanks #thanksline{display:none!important}
.step.thanks .summary.rtgone{display:none!important}
.step.thanks .rtc{display:grid;grid-template-columns:1fr 1fr;gap:10px;width:100%;max-width:440px;margin:0 auto;text-align:left}
.step.thanks .rtc .t{background:var(--field,#252B52);border-radius:14px;padding:14px;min-width:0}
.step.thanks .rtc small{display:block;color:var(--mute,#A9B0D6);font-size:12px;margin-bottom:6px}
.step.thanks .rtc b{display:block;font-size:15px;font-weight:300;color:var(--text,#EEF1FF);overflow-wrap:anywhere}
.step.thanks .rtc .g b{color:#F2C14E}
.step.thanks .rtc .w{grid-column:1/-1}.step.thanks .rtc .w p{margin:0;font-weight:300;font-size:14.5px;line-height:1.5;color:var(--text,#EEF1FF);overflow-wrap:anywhere}
.step.thanks .rtf{font-weight:300;font-size:13px;color:var(--mute,#A9B0D6);text-align:center;margin:14px 0 0}
html.rt-done .step.thanks h2,.step.thanks h2{margin-bottom:20px!important}
.step.thanks .rts .rtn{display:block;margin:16px 0 0;padding:12px 16px;border:1px solid var(--line,#3A4175);border-radius:14px;background:rgba(255,255,255,.025);font-size:14px;line-height:1.5;color:var(--text,#EEF1FF);text-align:left}
.step.thanks .rts .rtn small{display:block;font-size:14px;color:var(--mute,#A9B0D6);margin-bottom:4px}
.step.thanks .badge{display:none!important}
.sub2 .subcoin{display:none!important}
.step.thanks h2{margin-top:0!important}
.ph .back{margin:0!important;padding:0!important;min-height:0;font-size:15px;color:var(--mute,#A9B0D6);margin-right:auto!important}
.ph:has(.back:not([hidden])) .ended{display:none!important}
</style>""" + """<script id="tc-rate-thanks-js">(function(){
function go(){var b=document.getElementById("back"),ph=document.querySelector(".ph");if(b&&ph&&b.parentNode!==ph)ph.insertBefore(b,ph.firstChild);var h=document.querySelector(".tbl h1");if(!h)return;var t=h.textContent.trim();
 ["s2","s3"].forEach(function(id){var s=document.getElementById(id);if(!s)return;var r=s.querySelector(".rtt");
  if(!r){r=document.createElement("p");r.className="rtt";r.setAttribute("data-noi18n","");s.insertBefore(r,s.firstChild)}
  if(r.dataset.t!==t){r.dataset.t=t;r.innerHTML='<i aria-hidden="true"></i>';r.appendChild(document.createTextNode(t));var d=document.querySelector(".ttl .stp i");if(d)r.firstChild.style.background=getComputedStyle(d).backgroundColor;else r.firstChild.style.display='none'}})}
if(document.readyState!=="loading")go();document.addEventListener("DOMContentLoaded",go);window.addEventListener("load",go);
document.addEventListener("click",function(){setTimeout(go,0);setTimeout(done,0)},true);
function sentence(){var sm=document.getElementById("summary");if(!sm)return;
 /* Karim 2026-12-08: back to the grid; the note row is called "Your comment" */
 sm.querySelectorAll(":scope>div>span").forEach(function(x){var L=(document.documentElement.lang||"en").slice(0,2);if(/^(Your note|La tua nota|Tu nota|Your comment|Il tuo commento|Tu comentario)$/.test(x.textContent.trim())){x.textContent=L=="it"?"Il tuo commento":L=="es"?"Tu comentario":"Your comment";x.parentNode.classList.add("rtcm")}});tiles(sm)}
/* Karim 2026-12-08, option C: tiles instead of the grid */
function tiles(sm){var rows=[].slice.call(sm.querySelectorAll(":scope>div"));if(rows.length<3)return;var L=(document.documentElement.lang||"en").slice(0,2);
 var cv=rows[0],aw=rows[rows.length-2],lf=rows[rows.length-1],cm=sm.querySelector(".rtcm");
 var lab=function(d){return d.querySelector("span").textContent.trim()},val=function(d){return d.querySelector("b").textContent.trim()};
 var parts=val(aw).split(" · ").map(function(x){var m=x.match(/^(.*): *([0-9]+)$/);return m?[m[1],+m[2]]:null}).filter(Boolean),tot=0;parts.forEach(function(x){tot+=x[1]});
 var tc=function(n){return n+"\u00a0TimeCoin"+(n==1?"":"s")},to=L=="en"?" to ":" a ";var av=!parts.length?(L=="it"?"Nessuno":L=="es"?"Nadie":"No one"):parts.length==1?tc(parts[0][1])+to+parts[0][0]:tc(tot)+to+parts.length+"\u00a0"+(L=="it"?"persone":L=="es"?"personas":"people");
 var n=+(val(lf).match(/[0-9]+/)||[0])[0],one=n==1,ft;
 if(L=="it")ft=n?"Ti "+(one?"resta 1 TimeCoin · scade":"restano "+n+" TimeCoins · scadono")+" tra 7 giorni":"Hai dato tutti i tuoi TimeCoins";
 else if(L=="es")ft=n?"Te "+(one?"queda 1 TimeCoin · caduca":"quedan "+n+" TimeCoins · caducan")+" en 7 días":"Diste todos tus TimeCoins";
 else ft=n?n+" TimeCoin"+(one?"":"s")+" left · "+(one?"it expires":"they expire")+" in 7 days":"You gave all your TimeCoins";
 var nt=document.getElementById("note"),nv=cm&&nt?nt.value.trim():"";
 var e=function(t){var d=document.createElement("div");d.textContent=t;return d.innerHTML};
 var hs=document.documentElement.classList.contains("rt-host");var h=(hs?'':'<div class="t"><small>'+e(lab(cv))+'</small><b>'+e(val(cv))+'</b></div>')+'<div class="t'+(parts.length?' g':'')+(hs?' w':'')+'"><small>'+e(lab(aw))+'</small><b>'+e(av)+'</b></div>'+(nv?'<div class="t w"><small>'+e(lab(cm))+'</small><p>'+e(nv)+'</p></div>':'');
 var w=sm.parentNode.querySelector(".rtc");if(!w){w=document.createElement("div");w.className="rtc";w.setAttribute("data-noi18n","");sm.parentNode.insertBefore(w,sm.nextSibling)}
 var f=sm.parentNode.querySelector(".rtf");if(!f){f=document.createElement("p");f.className="rtf";f.setAttribute("data-noi18n","");w.parentNode.insertBefore(f,w.nextSibling)}
 if(w.innerHTML!==h)w.innerHTML=h;if(f.textContent!==ft)f.textContent=ft;sm.classList.add("rtgone")}
function done(){sentence();var t=document.getElementById("s3");document.documentElement.classList.toggle("rt-done",!!(t&&!t.hidden))}
})();</script>"""
FILES = sys.argv[1:] or ["rate-tip/timecapsule-rate-tip.html","help/live-pages/mytables.html","invite/pages/mytables.html"]
for F in FILES:
    s = open(F, encoding="utf-8").read()
    s = re.sub(r'<style id="tc-rate-thanks">.*?</style>', "", s, flags=re.S)
    s = re.sub(r'<script id="tc-rate-thanks-js">.*?</script>', "", s, flags=re.S)
    # My tables holds the pop-up as a <template id="rtpl"> with its own </body>: patch every </body>
    s = s.replace("</body>", CSS + "</body>")
    # "note" could be confused with Table notes / My notes (Karim 2026-12-08): call it a comment
    for a, b in [('"Add a note (optional)":["Aggiungi una nota (facoltativa)","Añade una nota (opcional)",', '"Add a comment (optional)":["Aggiungi un commento (facoltativo)","Añade un comentario (opcional)",'),
                 ('>Add a note (optional)<', '>Add a comment (optional)<'),
                 ('aria-label="Note about the conversation"', 'aria-label="Comment about the conversation"')]:
        s = s.replace(a, b)
    open(F, "w", encoding="utf-8").write(s); print("rate-thanks:", F)
