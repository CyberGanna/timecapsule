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
  if(typeof LIS!=="undefined"&&LIS.T&&!GC.done){GC.done=true;try{sessionStorage.setItem("tc-gc-done","1")}catch(e){}}
  const ph=W<760, bx=ph?[54,W-54,H*.5,H*.8]:[W*.3,W*.8,H*.4,H*.76];
  const at=T=>{const c=CITY[T.p[0][1]];if(!c)return null;const q=proj(c[0],c[1]);return q[2]>.45?q:null};
  const inb=(q,m)=>q&&q[0]>bx[0]-m&&q[0]<bx[1]+m&&q[1]>bx[2]-m&&q[1]<bx[3]+m;
  const show=!GC.done&&card.hidden&&!dragging&&!(typeof LIS!=="undefined"&&LIS.T);
  let q=GC.T?at(GC.T):null;const ok=show&&inb(q,40);
  GC.a+=((ok?1:0)-GC.a)*.07;if(GC.a<.01)GC.a=0;
  if(!ok&&!GC.a){GC.T=null;if(!show)return;let best=null,bd=1e9;
    for(const T of TABLES){if(T.lis===false)continue;const p=at(T);if(!inb(p,0))continue;const d=Math.hypot(p[0]-(bx[0]+bx[1])/2,p[1]-(bx[2]+bx[3])/2)-p[2]*60;if(d<bd){bd=d;best=T}}
    if(best){GC.T=best;const p=at(best);GC.side=p[0]>W*.55?-1:1}return}
  if(!q||!GC.a)return;
  const [x,y]=q,s=GC.side,lx=x+s*(ph?62:84),ly=y-(ph?54:64);
  const L=(window.TCI18N&&TCI18N.lang)||"en",tx=({it:[ "clicca un punto per ascoltare","tocca un punto per ascoltare"],es:["haz clic en un punto para escuchar","toca un punto para escuchar"]}[L]||["click a dot to listen in","tap a dot to listen in"])[ph?1:0];
  ctx.save();ctx.globalAlpha=GC.a;ctx.font='italic 500 '+(ph?14:15)+'px Sora, system-ui, sans-serif';ctx.textAlign="center";ctx.textBaseline="alphabetic";
  const tw=ctx.measureText(tx).width,cx=Math.max(tw/2+12,Math.min(W-tw/2-12,lx));
  ctx.shadowColor="rgba(4,6,20,.9)";ctx.shadowBlur=8;ctx.fillStyle="#EEF1FF";ctx.fillText(tx,cx,ly);ctx.shadowBlur=0;
  /* a curved arrow from under the words to the dot, like the onboarding "you're here" */
  const sx=cx,sy=ly+9,kx=cx,ky=y,dd=Math.hypot(x-kx,y-ky)||1,ex=x-(x-kx)/dd*11,ey=y-(y-ky)/dd*11;
  ctx.strokeStyle="#EEF1FF";ctx.lineWidth=1.6;ctx.lineCap="round";ctx.lineJoin="round";
  ctx.beginPath();ctx.moveTo(sx,sy);ctx.quadraticCurveTo(kx,ky,ex,ey);ctx.stroke();
  const an=Math.atan2(ey-ky,ex-kx);ctx.beginPath();ctx.moveTo(ex-9*Math.cos(an-.5),ey-9*Math.sin(an-.5));ctx.lineTo(ex,ey);ctx.lineTo(ex-9*Math.cos(an+.5),ey-9*Math.sin(an+.5));ctx.stroke();
  ctx.restore();
}
'''
R = [
 ('for(const b of (W<760?[]:bubbles)){if(!card.hidden||(FOCT&&b.T!==FOCT))continue;',
  'for(const b of (W<760?[]:bubbles)){if(!FOCT/*tc-globe-calm: no bubbles at rest*/||!card.hidden||b.T!==FOCT)continue;'),
 ('<path d="M6 6l12 12M18 6L6 18"/></svg></button></div>',
  '<rect x="7" y="7" width="10" height="10" rx="2" fill="currentColor" stroke="none"/></svg></button></div>'),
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
