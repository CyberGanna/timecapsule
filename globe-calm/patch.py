#!/usr/bin/env python3
"""Globe (World + home page hero), Gabriele 2026-12-14: "we don't need the bubbles of people talking
when I don't do any actions. Let's push people to click on the dots. Maybe the stop listening should
have the square icon." Then: "Maybe, arrow like the onboarding YOU ARE HERE that says click on a dot
to listen. Or tooltip? ... or label on the globe", and, about the listening line: "More graphic
consistency with the rest of the platform."
1. No speech bubbles while nothing is being listened to. (The bubble of the table you ARE listening
   to is unchanged.)
2. A LABEL ON THE GLOBE, drawn like the onboarding "you're here" marker: small italic white words,
   "click a dot to listen in" ("tap a dot..." on phones), with a curved arrow that ends on one real,
   listenable host dot and travels with it as the planet turns. One label at a time; when its dot
   leaves the middle of the planet it fades and another dot takes it. Hidden while listening, while a
   details card is open and while dragging; gone for the rest of the visit once you have listened
   (sessionStorage tc-gc-done). The legend line at the bottom right stays as it was.
   Tried and dropped the same day: stronger rings round the dots and a hint next to Join ("messy").
3. "Stop listening" carries the square stop icon; the small pill's close cross becomes the same square.
4. The listening line matches the cards and the Table page: LIVE spaced out as on cards, the same
   green five-bar wave (not teal bars), free-listen time in the text face.
5. CONNECTIONS START FROM THE HOST (Gabriele: "the behaviour of the dots and connections is not really
   clear... if I click on a dot the globe scrolls to the host position so you see all the connections
   starting from the host"). The green lines of a table always run from its host to each guest, never
   from whoever is speaking; while you listen they stay on (they used to fade and jump with each
   speaker). The speaker is shown by the glow on their dot only; the thin threads of light that flew
   from the speaker are no longer drawn. A click on any dot of a table already turned the globe to
   its host (flyTo); that is unchanged.
Idempotent, marker "tc-globe-calm". Re-run after rebuilding World or the landing: after listen-voice/,
globe-join/, globe-direct/, globe-faces/, globe-touch/; before lang-dormant/ and fouc/.
  python3 globe-calm/patch.py
"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ['world/timecapsule-world.html', 'landing/world-base.html', 'landing/timecapsule-landing.html',
         'landing/timecapsule-landing-artifact.html']
FN = r'''/*tc-globe-calm: label on the globe*/
const GC={T:null,a:0,done:false,side:1};try{GC.done=!!sessionStorage.getItem("tc-gc-done")}catch(e){}
function gcHint(now){
  /* a click that starts listening: the hover label of that table goes at once, it does not ride the turning globe to the host */
  {const lt=typeof LIS!=="undefined"?LIS.T:null;if(lt!==GC.lt){GC.lt=lt;if(lt){try{HOV=null;tip.hidden=true;cv.classList.remove("on")}catch(e){}}}}
  if(typeof LIS!=="undefined"&&LIS.T&&!GC.done){GC.done=true;try{sessionStorage.setItem("tc-gc-done","1")}catch(e){}}
  const ph=W<760, bx=ph?[54,W-54,H*.5,H*.8]:[W*.3,W*.8,H*.4,H*.76];
  const at=T=>{const c=CITY[T.p[0][1]];if(!c)return null;const q=proj(c[0],c[1]);return q[2]>.45?q:null};
  const inb=(q,m)=>q&&q[0]>bx[0]-m&&q[0]<bx[1]+m&&q[1]>bx[2]-m&&q[1]<bx[3]+m;
  const show=!GC.done&&card.hidden&&!dragging&&!(typeof LIS!=="undefined"&&LIS.T);
  let q=GC.T?at(GC.T):null;const ok=show&&inb(q,40);
  /* a click on a dot (listening or card open): the label goes at once, it does not ride the turning globe */if(!show&&!dragging)GC.a=0;GC.a+=((ok?1:0)-GC.a)*.07;if(GC.a<.01)GC.a=0;
  if(!ok&&!GC.a){GC.T=null;if(!show)return;let best=null,bd=1e9;
    for(const T of TABLES){if(T.lis===false)continue;const p=at(T);if(!inb(p,0))continue;const d=Math.hypot(p[0]-(bx[0]+bx[1])/2,p[1]-(bx[2]+bx[3])/2)-p[2]*60;if(d<bd){bd=d;best=T}}
    if(best){GC.T=best;const p=at(best);GC.side=p[0]>W*.55?-1:1}return}
  if(!q||!GC.a)return;
  const [x,y]=q,s=GC.side,lx=x+s*(ph?62:84),ly=y-(ph?54:64);
  const L=(window.TCI18N&&TCI18N.lang)||"en",tx=({it:[ "clicca un punto per ascoltare","tocca un punto per ascoltare"],es:["haz clic en un punto para escuchar","toca un punto para escuchar"]}[L]||["click a dot to listen in","tap a dot to listen in"])[ph?1:0];
  ctx.save();ctx.globalAlpha=GC.a;ctx.font='italic 500 '+(ph?14:15)+'px Sora, system-ui, sans-serif';ctx.textAlign="center";ctx.textBaseline="alphabetic";
  const tw=ctx.measureText(tx).width,cx=Math.max(tw/2+12,Math.min(W-tw/2-12,lx));
  /* soft dark shadow so the words read over bright land */ctx.shadowColor="rgba(4,6,20,.95)";ctx.shadowBlur=12;ctx.shadowOffsetY=1;ctx.fillStyle="#fff";ctx.fillText(tx,cx,ly);ctx.shadowBlur=5;ctx.fillText(tx,cx,ly);ctx.shadowBlur=0;ctx.shadowOffsetY=0;ctx.fillText(tx,cx,ly);
  /* a curved arrow from under the words to the dot, like the onboarding "you're here" */
  const sx=cx,sy=ly+9,kx=cx,ky=y,dd=Math.hypot(x-kx,y-ky)||1,ex=x-(x-kx)/dd*11,ey=y-(y-ky)/dd*11;
  ctx.strokeStyle="#fff";ctx.lineWidth=1.6;ctx.shadowColor="rgba(4,6,20,.9)";ctx.shadowBlur=6;ctx.shadowOffsetY=1;ctx.lineCap="round";ctx.lineJoin="round";
  ctx.beginPath();ctx.moveTo(sx,sy);ctx.quadraticCurveTo(kx,ky,ex,ey);ctx.stroke();
  const an=Math.atan2(ey-ky,ex-kx);ctx.beginPath();ctx.moveTo(ex-9*Math.cos(an-.5),ey-9*Math.sin(an-.5));ctx.lineTo(ex,ey);ctx.lineTo(ex-9*Math.cos(an+.5),ey-9*Math.sin(an+.5));ctx.stroke();
  ctx.restore();
}
'''
R = [
 ('for(const b of (W<760?[]:bubbles)){if(!card.hidden||(FOCT&&b.T!==FOCT))continue;',
  'for(const b of (W<760?[]:bubbles)){continue;/*tc-globe-calm: no speech bubbles, at rest or while listening*/if(!FOCT||!card.hidden||b.T!==FOCT)continue;'),
 ('<path d="M6 6l12 12M18 6L6 18"/></svg></button></div>',
  '<rect x="7" y="7" width="10" height="10" rx="2" fill="currentColor" stroke="none"/></svg></button></div>'),
 # 5. connections always start from the HOST (not from whoever speaks), and stay while you listen
 ('    const age=T.spT?now-T.spT:1e9;if(age>7500)continue;\n    const fa=Math.max(0,Math.min(1,age/600)*Math.min(1,(7500-age)/1500)*cutF(T,now));if(fa<=0)continue;\n    ctx.beginPath();for(const A of T.arcs)if(A.i===T.spI||A.j===T.spI)trace(A);',
  '    const gcF=T===LT()/*tc-globe-calm: the host\'s star*/,age=T.spT?now-T.spT:1e9;if(age>7500&&!gcF)continue;\n    const fa=gcF?1:Math.max(0,Math.min(1,age/600)*Math.min(1,(7500-age)/1500)*cutF(T,now));if(fa<=0)continue;\n    ctx.beginPath();for(const A of T.arcs)if(A.i===0)trace(A);'),
 ('const s=shots[i],k=(now-s.t0)/5200;if(k>1){shots.splice(i,1);continue}if(k<0)continue;',
  'const s=shots[i],k=(now-s.t0)/5200;if(k>1){shots.splice(i,1);continue}if(k<0)continue;if(shots)continue;/*tc-globe-calm: no threads from the speaker*/'),
 # 6. the globe turns until the host sits in the MIDDLE (it used to stop 170px left of centre, a
 #    leftover from the old details card), so the whole star is in view
 # 7. every person at the table is shown in the faces row (there is room; no "+3")
 ('lf.innerHTML=T.p.slice(0,5).map(([n])=>`<span class="f" data-n="${n}">${face(n)}</span>`).join("")+(T.p.length>5?`<span class="more">+${T.p.length-5}</span>`:"");',
  'lf.innerHTML=T.p.map(([n])=>`<span class="f" data-n="${n}">${face(n)}</span>`).join("")/*tc-globe-calm: all faces*/;'),
 # 8. simpler dots: flat discs, no halo on every dot, no ripples, no white flash on tables you are not
 #    listening to. Left: the host's one slow ring (the invitation to click) and, on the table in
 #    focus, the white speaker and the white ring on the host. Phones: plain dots, steady ring in focus.
 ('const mod=i===0, sp=T.speaking===n&&now-T.spT<2600;',
  'const mod=i===0, sp=hi/*tc-globe-calm: speaker only on the table in focus*/&&T.speaking===n&&now-T.spT<2600;'),
 ('ctx.fillStyle=gl;ctx.beginPath();ctx.arc(x,y,r*(sp?6:3.5),0,7);ctx.fill();',
  'if(sp/*tc-globe-calm: no halo on every dot*/){ctx.fillStyle=gl;ctx.beginPath();ctx.arc(x,y,r*6,0,7);ctx.fill()}'),
 ('const [x,y,z]=proj(r.l,r.p);if(z<=0)continue;ctx.strokeStyle="rgba(255,214,160,1)"',
  'const [x,y,z]=proj(r.l,r.p);if(z<=0)continue;if(ripples)continue;/*tc-globe-calm: no ripples*/ctx.strokeStyle="rgba(255,214,160,1)"'),
 ('const on=lk>.15, pu=on?(.5+.5*Math.sin(now/170))*lk:0;',
  'const on=false/*tc-globe-calm: no pulsing ring on phones*/, pu=0;'),
 # 9. no breathing ring on the hosts either: the host is just the larger dot
 ('if(mod){const k=(now/2800+T.ph)%1;ctx.strokeStyle=`rgba(127,240,242,${(1-k)*.6})`',
  'if(mod&&0/*tc-globe-calm: no host ring*/){const k=(now/2800+T.ph)%1;ctx.strokeStyle=`rgba(127,240,242,${(1-k)*.6})`'),
 ('const dx=mob?0:-170, off=', 'const dx=0/*tc-globe-calm: host in the middle*/, off='),
 ('  // ripples: one slow, faint ring\n',
  '  try{gcHint(now)}catch(e){}\n  // ripples: one slow, faint ring\n'),
 ('let last=performance.now(), spin=1, FLY=null, SEL=null, HOV=null;',
  FN + 'let last=performance.now(), spin=1, FLY=null, SEL=null, HOV=null;'),
]
CSS = '''<style id="tc-globe-calm">
#lbar .lb-x{display:inline-flex;align-items:center;gap:9px}
#lbar .lb-x:before{content:"";flex:none;width:10px;height:10px;border-radius:2px;background:currentColor}
/* the listening line reads like the cards and the Table page */
#lbar .lb-s .lb-live{font-weight:600;letter-spacing:.14em}
#lbar .lb-eq,#lmini .lb-eq{display:inline-flex!important;align-items:center!important;gap:2.5px!important;width:auto!important;height:18px!important}
#lbar .lb-eq i,#lmini .lb-eq i{flex:none!important;width:3px;height:8px;border-radius:2px;background:#3DDC84!important;transform-origin:center!important;animation:gceq 1s ease-in-out infinite!important}
#lbar .lb-eq i:nth-child(2),#lmini .lb-eq i:nth-child(2){height:15px;animation-delay:.12s!important}
#lbar .lb-eq i:nth-child(3),#lmini .lb-eq i:nth-child(3){height:6px;animation-delay:.24s!important}
#lbar .lb-eq i:nth-child(4),#lmini .lb-eq i:nth-child(4){height:18px;animation-delay:.36s!important}
#lbar .lb-eq:after,#lmini .lb-eq:after{content:"";flex:none;width:3px;height:11px;border-radius:2px;background:#3DDC84;animation:gceq 1s ease-in-out .48s infinite}
#lbar.paused .lb-eq i,#lbar.off .lb-eq i,#lbar.paused .lb-eq:after,#lbar.off .lb-eq:after{animation:none!important;transform:scaleY(.4);background:var(--mute)!important}
#lbar .lb-free .lb-left{font-family:inherit;font-size:inherit;color:inherit;font-variant-numeric:tabular-nums}
@keyframes gceq{0%,100%{transform:scaleY(.4)}50%{transform:scaleY(1)}}
@media (prefers-reduced-motion:reduce){#lbar .lb-eq i,#lmini .lb-eq i,#lbar .lb-eq:after,#lmini .lb-eq:after{animation:none!important}}

/* listening line locked under the header once the globe is scrolled away (was a floating pill bottom right) */
#lmini{left:0!important;right:0!important;bottom:auto!important;top:calc(64px + env(safe-area-inset-top,0px))!important;max-width:none!important;box-sizing:border-box;gap:14px!important;padding:8px max(24px,env(safe-area-inset-right,0px)) 8px max(24px,env(safe-area-inset-left,0px))!important;border-radius:0!important;background:rgba(20,25,54,.96)!important;backdrop-filter:blur(10px);box-shadow:0 14px 24px -14px rgba(5,7,20,.75)!important;z-index:19!important}
#lmini:before{content:"LIVE";flex:none;color:#3DDC84;font-size:12px;font-weight:600;letter-spacing:.14em}
#lmini .t{font-size:15px!important}
#lmini .t:hover{text-decoration:underline}
#lmini .x{width:auto!important;height:34px!important;display:inline-flex!important;align-items:center;gap:8px;padding:0 14px!important;border:1px solid #5FE0DE!important;border-radius:10px!important;color:#5FE0DE!important;font:inherit;font-size:13.5px;font-weight:600}
#lmini .x svg{width:14px;height:14px;margin:0 -2px}
#lmini .x:after{content:"Stop"}
@media (max-width:640px){#lmini{top:calc(56px + env(safe-area-inset-top,0px))!important;padding-left:16px!important;padding-right:16px!important;gap:10px!important}#lmini .t{font-size:14px!important}}
/* all faces of the table; leftmost on top, the speaker above all */
.lb-faces .f:nth-child(1){z-index:12}.lb-faces .f:nth-child(2){z-index:11}.lb-faces .f:nth-child(3){z-index:10}.lb-faces .f:nth-child(4){z-index:9}.lb-faces .f:nth-child(5){z-index:8}.lb-faces .f:nth-child(6){z-index:7}.lb-faces .f:nth-child(7){z-index:6}.lb-faces .f:nth-child(8){z-index:5}.lb-faces .f:nth-child(9){z-index:4}.lb-faces .f:nth-child(10){z-index:3}.lb-faces .f:nth-child(11){z-index:2}.lb-faces .f:nth-child(12){z-index:1}
.lb-faces .f.sp{z-index:20!important}
@media (max-width:760px){.lb-faces .f{width:34px;height:34px}}
/* order while listening: topic and host, the question, "<name> is speaking", the faces, the buttons */
#lbar:not([hidden]){display:flex!important;flex-direction:column;align-items:flex-start}
#lbar>.lb-meta{order:1;margin-top:8px!important}
#lbar>.lb-t{order:2;margin-top:0!important}
#lbar>.lb-s{order:3;margin-top:1px;max-width:100%}
#lbar>.lb-faces{order:4;margin-top:13px!important}
/* one rhythm: the same visible gap topic > question > speaking line > faces (measured on screen) */
@media (max-width:760px){#lbar>.lb-t{margin-top:7px!important}#lbar>.lb-s{margin-top:11px}#lbar>.lb-faces{margin-top:17px!important}}
#lbar>.lb-btns{order:5}
</style>'''
for rel in FILES:
    f = os.path.join(ROOT, rel)
    s = open(f, encoding='utf-8').read()
    for old, new in R:
        if new in s: continue
        assert s.count(old) == 1, (rel, old[:60])
        s = s.replace(old, new)
    s = re.sub(r'<style id="tc-globe-calm">.*?</style>', '', s, flags=re.S)
    i = s.rindex('</body>')
    s = s[:i] + CSS + s[i:]
    open(f, 'w', encoding='utf-8').write(s)
    print('globe-calm patched', rel)
