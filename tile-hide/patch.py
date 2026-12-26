"""Live Table: hide any picture from your own screen (Gabriele 2026-12-20: "Maybe swiping a tile it hides
it and creates a small tab somewhere easy to reopen", then for other people's pictures too; "merge all").
- Phone/tablet: swipe a picture sideways and it leaves the grid. Computer: point at a picture and a small
  "Hide" mark appears in its top-left corner.
- The hidden picture becomes a small tab with the person's name ("You" for yourself): in a strip just above the buttons on
  phones, under the buttons on a computer. One tap on the tab brings the picture back.
- It only changes your own screen. You still hear the person, they are never told, and nothing is sent.
  The tab lights up green while that person speaks. Tabs are forgotten when you leave the table.
- One-time tip on touch screens ("Swipe a picture away to hide it from your screen"): first three visits,
  or until the first swipe (localStorage tc-hide-tip). No new button in the bar.
Idempotent, marker "tc-tilehide". Run after the other Live Table patches, before lang-dormant/ and fouc/.
  python3 tile-hide/patch.py
"""
import os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'live-table')
TAIL = '''<style id="tc-tilehide">.tile.tc-hid{display:none}
.tile.tc-drag{transition:none;z-index:6}
.tile.tc-back{transition:transform .18s ease-out,opacity .18s ease-out}
.tc-hb{z-index:4;position:absolute;left:8px;top:8px;display:none;align-items:center;gap:6px;height:30px;padding:0 10px;border:0;border-radius:9px;background:rgba(14,20,48,.85);color:#fff;font:600 12.5px/1 Sora,system-ui,sans-serif;cursor:pointer}
.tc-hb svg{width:15px;height:15px}
.tc-hb:hover{background:rgba(14,20,48,.97)}
.tile .hand~.tc-hb{top:40px}
@media (hover:hover){.tile:hover .tc-hb,.tile:focus-within .tc-hb{display:inline-flex}}
.tc-tabs{display:flex;flex-wrap:wrap;gap:8px;justify-content:center}
.tc-tabs:empty{display:none}
.tc-tabs.tc-fix{position:fixed;left:0;right:0;z-index:29;padding:8px 12px;background:var(--bg,#1B2144);border-top:1px solid var(--line,#3A4175);flex-wrap:nowrap;overflow-x:auto;justify-content:flex-start}
.tc-tab{display:inline-flex;align-items:center;gap:7px;height:34px;padding:0 13px 0 10px;border-radius:999px;border:1px solid rgba(255,255,255,.16);background:rgba(255,255,255,.06);color:#DDE1F7;font:600 13px/1 Sora,system-ui,sans-serif;cursor:pointer;transition:border-color .2s,box-shadow .2s}
.tc-tab svg{width:15px;height:15px}
.tc-tab:hover{background:rgba(255,255,255,.1)}
.tc-tab.sp{border-color:#3DDC84;box-shadow:0 0 0 3px rgba(61,220,132,.18)}
.tc-htip{position:absolute;z-index:9;left:50%;top:6px;transform:translateX(-50%);max-width:calc(100% - 24px);padding:9px 14px;border-radius:12px;background:#0E1430;color:#fff;font:500 13px/1.35 Sora,system-ui,sans-serif;box-shadow:0 8px 22px rgba(0,0,0,.45);text-align:center}</style>
<script>(function(D,N){if(!D)return;for(var k in N)if(!(k in D))D[k]=N[k]})(window.TCI18N_DICT,{"Hide":["Nascondi","Ocultar"],"Hide from my screen":["Nascondi dal mio schermo","Ocultar de mi pantalla"],"Show again":["Mostra di nuovo","Mostrar de nuevo"],"Swipe a picture away to hide it from your screen":["Scorri via un riquadro per nasconderlo dal tuo schermo","Desliza una imagen para ocultarla de tu pantalla"]});
(function(){try{
 var stage=document.getElementById("stage"),wrap=stage&&stage.closest(".stagewrap"),ctrl=wrap&&wrap.querySelector(".ctrl");if(!stage||!wrap)return;
 var hid=[],tabs=document.createElement("div");tabs.className="tc-tabs";
 var EYE='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg>';
 var EYEOFF=EYE.replace("</svg>",'<path d="M4 4l16 16"/></svg>');
 function T(s){try{return typeof window.tr==="function"?window.tr(s):s}catch(e){return s}}
 function E(s){return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;")}
 function place(){var fixed=ctrl&&getComputedStyle(ctrl).position==="fixed",after=(fixed||!ctrl)?stage:ctrl;if(tabs.previousElementSibling!==after)after.after(tabs);
  tabs.classList.toggle("tc-fix",!!fixed);tabs.style.bottom=fixed?ctrl.offsetHeight+"px":"";stage.style.marginBottom=fixed&&hid.length?"52px":""}
 var sig="";
 function paint(){
  hid=hid.filter(function(n){var p=who(n);return p&&!p.out});
  stage.querySelectorAll(".tile").forEach(function(t){
   var n=t.dataset.n,h=hid.indexOf(n)>=0;t.classList.toggle("tc-hid",h);
   if(!t.querySelector(".tc-hb")){var b=document.createElement("button");b.type="button";b.className="tc-hb";b.dataset.hide=n;b.title=T("Hide from my screen");b.setAttribute("aria-label",T("Hide from my screen")+": "+(n===ME?T("You"):n));b.innerHTML=EYEOFF+"<span>"+E(T("Hide"))+"</span>";t.appendChild(b)}
  });
  place();
  var s=hid.map(function(n){var p=who(n),m=n===ME?!S.myMic:p.muted;return n+(S.speaking===n&&!m?"*":"")}).join("|")+"#"+ME;
  if(s!==sig){sig=s;tabs.innerHTML=hid.map(function(n){var p=who(n),m=n===ME?!S.myMic:p.muted,l=n===ME?T("You"):n;
   return '<button type="button" class="tc-tab'+(S.speaking===n&&!m?" sp":"")+'" data-show="'+E(n)+'" title="'+E(T("Show again"))+'" aria-label="'+E(T("Show again")+": "+l)+'">'+EYE+"<span>"+E(l)+"</span></button>"}).join("")}
 }
 function hide(n){if(hid.indexOf(n)<0)hid.push(n);try{localStorage.setItem("tc-hide-tip","done")}catch(e){}untip();paint()}
 function show(n){var i=hid.indexOf(n);if(i>=0)hid.splice(i,1);paint()}
 stage.addEventListener("click",function(e){var b=e.target.closest(".tc-hb");if(b){e.stopPropagation();e.preventDefault();hide(b.dataset.hide)}},true);
 tabs.addEventListener("click",function(e){var b=e.target.closest(".tc-tab");if(b)show(b.dataset.show)});
 /* swipe on touch screens */
 var sw=null,eat=0;
 function tileOf(n){var r=null;stage.querySelectorAll(".tile").forEach(function(t){if(t.dataset.n===n)r=t});return r}
 function move(dx){var t=sw&&tileOf(sw.n);if(!t)return;t.classList.add("tc-drag");t.classList.remove("tc-back");t.style.transform="translateX("+dx+"px) rotate("+(dx/40)+"deg)";t.style.opacity=String(Math.max(.35,1-Math.abs(dx)/260))}
 stage.addEventListener("touchstart",function(e){if(e.touches.length!==1)return;var t=e.target.closest(".tile");if(!t||e.target.closest("button"))return;sw={n:t.dataset.n,x:e.touches[0].clientX,y:e.touches[0].clientY,dx:0,on:false}},{passive:true});
 stage.addEventListener("touchmove",function(e){if(!sw)return;var dx=e.touches[0].clientX-sw.x,dy=e.touches[0].clientY-sw.y;
  if(!sw.on){if(Math.abs(dx)<12)return;if(Math.abs(dx)<Math.abs(dy)*1.5){sw=null;return}sw.on=true}
  sw.dx=dx;move(dx)},{passive:true});
 function end(){if(!sw)return;var s=sw;sw=null;if(!s.on)return;eat=Date.now();var t=tileOf(s.n);
  if(Math.abs(s.dx)>70){if(t){t.style.transform="";t.style.opacity="";t.classList.remove("tc-drag")}hide(s.n)}
  else if(t){t.classList.remove("tc-drag");t.classList.add("tc-back");t.style.transform="";t.style.opacity=""}}
 stage.addEventListener("touchend",end);stage.addEventListener("touchcancel",end);
 stage.addEventListener("click",function(e){if(Date.now()-eat<350){e.stopPropagation();e.preventDefault()}},true);
 /* one-time tip, touch screens only */
 var tipEl=null;
 function untip(){if(tipEl){tipEl.remove();tipEl=null}}
 try{var touch=window.matchMedia&&matchMedia("(hover:none)").matches,v=localStorage.getItem("tc-hide-tip");
  if(touch&&v!=="done"&&(+v||0)<3){localStorage.setItem("tc-hide-tip",String((+v||0)+1));
   setTimeout(function(){if(hid.length)return;tipEl=document.createElement("div");tipEl.className="tc-htip";tipEl.setAttribute("role","status");tipEl.textContent=T("Swipe a picture away to hide it from your screen");wrap.appendChild(tipEl);tipEl.addEventListener("click",untip);setTimeout(untip,9000)},2500)}}catch(e){}
 new MutationObserver(function(){if(sw&&sw.on)move(sw.dx);paint()}).observe(stage,{childList:true});
 setInterval(paint,600);paint();
}catch(e){}})();</script>'''
for name in ('timecapsule-live-table.html', 'timecapsule-live-table-real.html'):
    P = os.path.join(R, name); t = open(P, encoding='utf-8').read()
    if 'tc-tilehide' in t: print(name, 'already patched'); continue
    b = t.rindex('</body>'); open(P, 'w', encoding='utf-8').write(t[:b] + TAIL + t[b:]); print(name, 'patched')
