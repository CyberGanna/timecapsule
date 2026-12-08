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
.step.thanks .summary span{color:var(--mute,#A9B0D6)}
.step.thanks .summary b{font-weight:600;text-align:right}
.step.thanks .summary div:last-child b{color:#F2C14E}
html:not(.embed) .card.tbl .tbanner,html:not(.embed) .rtpop .card.tbl .tbanner,html:not(.embed) .compact .card.tbl .tbanner{height:136px!important;border-radius:14px!important;opacity:1!important;margin-bottom:6px}
@media (min-width:700px){html:not(.embed) .card.tbl .tbanner,html:not(.embed) .rtpop .card.tbl .tbanner,html:not(.embed) .compact .card.tbl .tbanner{height:160px!important}}
html:not(.embed) .card.tbl h1{font-size:21px!important;font-weight:600!important;letter-spacing:-.01em!important}
.rtt{margin:0 0 6px;font-size:13px;color:var(--mute,#A9B0D6);display:flex;align-items:center;gap:8px;justify-content:inherit}
.rtt i{width:8px;height:8px;border-radius:50%;background:#E79BC8;flex:none}
.step.thanks .rtt{display:none!important}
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
function done(){var t=document.getElementById("s3");document.documentElement.classList.toggle("rt-done",!!(t&&!t.hidden))}
})();</script>"""
FILES = sys.argv[1:] or ["rate-tip/timecapsule-rate-tip.html","help/live-pages/mytables.html","invite/pages/mytables.html"]
for F in FILES:
    s = open(F, encoding="utf-8").read()
    s = re.sub(r'<style id="tc-rate-thanks">.*?</style>', "", s, flags=re.S)
    s = re.sub(r'<script id="tc-rate-thanks-js">.*?</script>', "", s, flags=re.S)
    # My tables holds the pop-up as a <template id="rtpl"> with its own </body>: patch every </body>
    s = s.replace("</body>", CSS + "</body>")
    open(F, "w", encoding="utf-8").write(s); print("rate-thanks:", F)
