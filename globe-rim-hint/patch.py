#!/usr/bin/env python3
"""Home page globe, Gabriele 2026-12-24: "can we try with the click a dot arrow on the right of the
globe. In space. Pointing to the globe, so the arrow doesn't point to any specific dots and doesn't
sit over things."
The words "click a dot to listen in" (phones "tap a dot") and their arrow, drawn on the globe by
globe-calm/, now stand still in the dark to the right of the globe; the arrow ends just before the
rim. They keep clear of the numbers at the top right and, on phones, of the Join button. When they
show and when they go is unchanged: hidden while a card is open, gone after the first listen.
Home page only: World (world/) and the frozen page A keep the label on the globe.
Idempotent, marker "tc-rim-hint". Run after globe-calm/ and globe-hint-once/, then landing-share/build.py.
  python3 globe-rim-hint/patch.py
"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ["landing/timecapsule-landing.html", "landing/timecapsule-landing-artifact.html"]
MARK = "/*tc-rim-hint*/"

# 1. visible whenever nothing else is going on, no longer tied to a dot
A0 = "  const ph=W<760, bx=ph?[54,W-54"
A1 = '  const L=(window.TCI18N&&TCI18N.lang)||"en",tx=('
SHOW = MARK + """  const ph=W<760,show=!GC.done&&card.hidden&&!(typeof LIS!=="undefined"&&LIS.T);
  if(!show)GC.a=0;GC.a+=((show?1:0)-GC.a)*.07;if(GC.a<.01)return;
"""
# 2. where the words go: under the numbers (phones: beside Join), clear of the rim
B0 = "  const tw=ctx.measureText(tx).width,cx="
B1 = "  /* soft dark shadow so the words read"
PLACE = """  const tw=ctx.measureText(tx).width,m=ph?20:40;
  if(!GC.box||GC.box.W!==W||GC.box.H!==H||now-GC.box.t>1000){const c=cv.getBoundingClientRect(),q=k=>{const e=document.querySelector(k);return e&&e.getBoundingClientRect()};
    /* narrow screens have the numbers at the bottom: there the words sit beside Join */
    let r=q(".count");const low=!r||r.top-c.top>H/2;if(low)r=q(".hud .lp-acts .cta");GC.box={W,H,low,t:now,b:r?r.bottom-c.top:H*.3,l:r?r.left:W}}
  const rim=(y,r)=>Math.sqrt(Math.max(0,r*r-(CY-y)*(CY-y))),top=x=>CY-Math.sqrt(Math.max(0,(R+30)*(R+30)-Math.max(0,x-CX)**2));
  const low=GC.box.low;let far=W-m-tw/2,ly=GC.box.b+(low?-14:56),cx=CX+rim(ly+8,R+34)+tw/2;
  /* no room beside the globe (phones, tablets): above its right shoulder */
  const over=low||cx>far;
  if(over){cx=far;const y=top(cx-tw/2)-8;if(low)ly=Math.min(ly,y);else{if(y<GC.box.b+50)cx=Math.min(far,GC.box.l-28-tw/2);ly=Math.min(ly,top(cx-tw/2)-26)}}
  else cx=Math.min(far,cx+18);
"""
# 3. the arrow: from under the words to just before the rim
C0 = "  const sx=cx,sy=ly+9,kx=cx,ky=y,"
C1 = '  ctx.strokeStyle="#fff";ctx.lineWidth=1.6;'
ARROW = """  const sx=cx,sy=ly+11;let ex,ey,kx=cx,ky;
  if(over){const an=Math.asin(Math.max(0,cx-34-CX)/(R+10));ex=CX+(R+10)*Math.sin(an);ey=CY-(R+10)*Math.cos(an);ky=ey-6}
  else{ey=sy+50;ex=CX+rim(ey,R+12);ky=ey}
"""

def cut(s, a, b, new, rel):
    assert s.count(a) == 1, (rel, a)
    i = s.index(a)
    j = s.index(b, i)
    return s[:i] + new + s[j:]

for rel in FILES:
    f = os.path.join(ROOT, rel)
    s = open(f, encoding="utf-8").read()
    if MARK in s:
        print(rel, "already done")
        continue
    s = cut(s, A0, A1, SHOW, rel)
    s = cut(s, B0, B1, PLACE, rel)
    s = cut(s, C0, C1, ARROW, rel)
    open(f, "w", encoding="utf-8").write(s)
    print(rel, "changed")
