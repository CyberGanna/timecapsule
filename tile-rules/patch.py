"""Live Table: the rules for video tiles (Gabriele 2026-12-20: "Most videoconference platforms are kind of
random the way they display tiles", then "Yes. Maximize the size when we can").
- Everyone keeps their place. Host first, then guests in the order they sat down. A guest sees their own
  picture last; the host stays first on every screen, their own too. (Real video: the same sort is in live-real.js.)
- All pictures the same size; the speaker is marked on their picture, never moved or enlarged.
- Only people get a picture (no empty chairs in the grid; the People tab says how many chairs are free).
- Pictures are as large as the space allows: the script tries every number of columns for the people now
  visible (hidden pictures and the listener's own missing picture are not counted) and keeps the largest,
  with the shape of a picture held between 2:3 and 16:9 (on phones about 4:3 at the flattest). A short last row sits in the middle.
  Phone, tablet and computer use the same rule; nothing scrolls unless the screen is very short.
Idempotent, marker "tc-tilerules". Run after tile-hide/ and the other Live Table patches, before lang-dormant/ and fouc/.
  python3 tile-rules/patch.py
"""
import os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'live-table')
TAIL = '''<style id="tc-tilerules">html #stage.tc-tr{display:flex!important;flex-wrap:wrap;justify-content:center;align-content:center;width:100%!important;max-width:none!important;margin:0!important;min-height:0}
html #stage.tc-tr .tile{flex:0 0 auto;width:var(--tc-tw)!important;height:var(--tc-th)!important;aspect-ratio:auto!important}
html #stage.tc-tr .tile.tc-hid{display:none!important}
/* phones: the bars give their spare height to the pictures (Gabriele 2026-12-20: "loose some of the space between safari address and buttons") */
@media (max-width:640px){.stagewrap .ctrl{padding:4px 12px max(4px,calc(env(safe-area-inset-bottom) - 14px))!important}.stagewrap .ctrl .cb{height:40px}
.top{padding-top:8px!important;padding-bottom:8px!important;row-gap:4px!important}
.room{padding-top:6px!important}
/* the prototype's own bar is one line on a phone, not three */
#proto{flex-wrap:nowrap!important;overflow-x:auto;gap:8px!important;padding:4px 12px!important;min-height:0!important;white-space:nowrap}
#proto>b{display:none}#proto label{font-size:0}#proto label .seg{font-size:12px}#proto .pskip{margin-left:auto!important;flex:0 0 auto}}</style>
<script>(function(){try{
 var stage=document.getElementById("stage"),wrap=stage&&stage.closest(".stagewrap");if(!stage||!wrap)return;
 /* sample table: host first, then the others as they sat down, the viewer's own chair last */
 try{if(!document.documentElement.classList.contains("real")&&typeof S!=="undefined"&&S.people){
  var mine="Gabriele",rank=function(p){return p.n===MOD?0:p.n===mine?2:1};
  S.people=S.people.map(function(p,i){return{p:p,i:i}}).sort(function(a,b){return rank(a.p)-rank(b.p)||a.i-b.i}).map(function(x){return x.p});
  renderStage();try{renderPeople()}catch(e){}}}catch(e){}
 /* preview only: add #grow to the link and the table fills from 1 to 12 people, one every two seconds, then starts again.
    The title shows the count; tap the title to pause. (Tables hold 8 today; 12 is to see how the grid behaves.) */
 try{if(/[#&]grow(&|$)/.test(location.hash)&&!document.documentElement.classList.contains("real")&&typeof S!=="undefined"){
  var extra=["Lena","Marco","Aiko","Sam"],keys=Object.keys(ROOM),seq;
  extra.forEach(function(n,i){if(!who(n)){ROOM[n]=ROOM[keys[(i*2+1)%keys.length]];try{P[n]=P[keys[(i*2+1)%keys.length]]}catch(e){}S.people.splice(S.people.length-1,0,{n:n,muted:false,hand:false,out:false})}});
  seq=["Gabriele",MOD].concat(S.people.map(function(p){return p.n}).filter(function(n){return n!=="Gabriele"&&n!==MOD}));
  var cnt=0,paused=false,h1=document.querySelector(".ttl h1");
  var step=function(){if(paused)return;cnt=cnt>=seq.length?1:cnt+1;
   S.people.forEach(function(p){p.out=seq.indexOf(p.n)>=cnt});if(S.speaking&&who(S.speaking)&&who(S.speaking).out)S.speaking=null;
   if(h1){h1.setAttribute("data-noi18n","");h1.textContent=cnt+(cnt===1?" person":" people")}
   renderStage();try{renderPeople()}catch(e){}};
  if(h1)h1.addEventListener("click",function(){paused=!paused});
  step();setInterval(step,2000)}}catch(e){}
 var MINA=2/3,last="";
 function fit(){
  var n=0;stage.querySelectorAll(".tile").forEach(function(t){if(!t.classList.contains("tc-hid")&&getComputedStyle(t).display!=="none")n++});
  if(!n||!wrap.clientWidth)return;
  stage.classList.add("tc-tr");
  var gap=parseFloat(getComputedStyle(stage).columnGap)||12,W=wrap.clientWidth,H,ctrl=wrap.querySelector(".ctrl");
  var fixedCtrl=0,vh=window.innerHeight;
  if(ctrl&&getComputedStyle(ctrl).position==="fixed"){fixedCtrl=ctrl.offsetHeight;
   var tabs=wrap.querySelector(".tc-tabs.tc-fix"),top=stage.getBoundingClientRect().top+(window.scrollY||0);
   /* measure down to where the buttons really are: on iPhone the browser's own bars make the window height unreliable */
   var vv=window.visualViewport;vh=Math.min(window.innerHeight,document.documentElement.clientHeight||1e9,vv?vv.height:1e9),cr=ctrl.getBoundingClientRect();
   var floor=ctrl.offsetHeight&&cr.top>0?cr.top:vh;if(ctrl.offsetHeight&&cr.top>0)vh=cr.bottom;
   /* phones: size the pictures for the real page, without the prototype strip; a small scroll hides the strip (Gabriele 2026-12-20) */
   var pr=document.getElementById("proto");if(W<=640&&pr&&pr.offsetHeight)top-=pr.offsetHeight;
   H=floor-top-(tabs?tabs.offsetHeight:0)-8;
   /* what sits under the pictures in the page itself (the listener's bar) keeps its room too */
   for(var x=stage.nextElementSibling;x;x=x.nextElementSibling){var ps=getComputedStyle(x).position;if(x.offsetParent!==null&&ps!=="absolute"&&ps!=="fixed")H-=x.offsetHeight+(parseFloat(getComputedStyle(wrap).rowGap)||16)}}
  else{var used=0,g=parseFloat(getComputedStyle(wrap).rowGap)||16;
   Array.prototype.forEach.call(wrap.children,function(c){if(c!==stage&&c.offsetParent!==null&&getComputedStyle(c).position!=="absolute"&&getComputedStyle(c).position!=="fixed")used+=c.offsetHeight+g});
   H=wrap.clientHeight-used}
  var best=null,PH=W<=640,MAXA=PH?1.45:16/9;
  if(H>=150)for(var c=(W<=640&&n>8?3:1);c<=n;c++){var r=Math.ceil(n/c),w=(W-(c-1)*gap)/c,h=(H-(r-1)*gap)/r;
   if(w/h>MAXA)w=h*MAXA;else if(w/h<MINA)h=w/MINA;
   if(!best||w*h>best.w*best.h+1)best={w:w,h:h,c:c}}
  /* a very short screen (a phone held sideways): two or four a row, and the page scrolls */
  if(!best||best.w<96||best.h<84){var c2=Math.min(n,W>=600?4:2),w2=(W-(c2-1)*gap)/c2;best={w:w2,h:w2*.75}}
  /* phones: a picture is never much flatter than 4:3 (Gabriele 2026-12-20: "I want these dimensions fixing just the bottom");
     two a row at 4:3, and if eight do not quite fit the page scrolls a little */
  var fits=true;
  if(PH&&n>2&&best.c===2&&best.w<(W-gap)/2*.98){var w3=(W-gap)/2;best={w:w3,h:w3*.75};fits=false}
  /* phones: when everything fits, the page scrolls by the prototype strip and no further (no wiggle) */
  var rm=wrap.closest(".room");if(rm){var on=PH&&fixedCtrl&&best.c,pr2=document.getElementById("proto");
   rm.style.paddingBottom=on&&fits?(fixedCtrl+8)+"px":"";rm.style.boxSizing=on?"border-box":"";
   rm.style.minHeight=on?Math.round(vh+(pr2?pr2.offsetHeight:0)-(rm.getBoundingClientRect().top+(window.scrollY||0)))+"px":""}
  var k=Math.floor(best.w)+"x"+Math.floor(best.h);if(k===last)return;last=k;
  stage.style.setProperty("--tc-tw",Math.floor(best.w)+"px");stage.style.setProperty("--tc-th",Math.floor(best.h)+"px");
 }
 var q=0;function soon(){if(q)return;q=requestAnimationFrame(function(){q=0;fit()})}
 new MutationObserver(soon).observe(stage,{childList:true,subtree:true,attributes:true,attributeFilter:["class"]});
 new MutationObserver(soon).observe(document.body,{attributes:true,attributeFilter:["class"]});
 new MutationObserver(soon).observe(wrap,{childList:true});
 if(window.ResizeObserver)new ResizeObserver(soon).observe(wrap);
 window.addEventListener("resize",soon);if(window.visualViewport)window.visualViewport.addEventListener("resize",soon);window.addEventListener("pageshow",soon);window.addEventListener("orientationchange",soon);
 if(document.fonts&&document.fonts.ready)document.fonts.ready.then(soon);
 setTimeout(soon,300);setTimeout(soon,1200);setTimeout(soon,3000);fit();
}catch(e){}})();</script>'''
# Gabriele 2026-12-21, with a screen recording: "Why this wiggle when I scroll up?" On iPhone the page
# rubber-bands when dragged past its end (and it can only move by the Prototype strip's height anyway).
# No bounce on phones: the room stays still under the finger. Marker "tc-nobounce".
TAIL2 = '''<style id="tc-nobounce">@media (max-width:640px){html,body{overscroll-behavior:none}}</style>'''
for name in ('timecapsule-live-table.html', 'timecapsule-live-table-real.html'):
    P = os.path.join(R, name); t = open(P, encoding='utf-8').read(); did = []
    if 'tc-tilerules' not in t:
        b = t.rindex('</body>'); t = t[:b] + TAIL + t[b:]; did.append('patched')
    if 'tc-nobounce' not in t:
        b = t.rindex('</body>'); t = t[:b] + TAIL2 + t[b:]; did.append('no bounce')
    if did: open(P, 'w', encoding='utf-8').write(t)
    print(name, ', '.join(did) or 'already patched')
