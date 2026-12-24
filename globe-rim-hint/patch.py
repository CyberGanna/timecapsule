#!/usr/bin/env python3
"""Home page globe, Gabriele 2026-12-24: "can we try with the click a dot arrow on the right of the
globe. In space. Pointing to the globe, so the arrow doesn't point to any specific dots and doesn't
sit over things."
The words "click a dot to listen in" (phones "tap a dot") and their arrow, drawn on the globe by
globe-calm/, now stand still in the dark to the right of the globe; the arrow ends just before the
rim. They keep clear of the numbers at the top right (narrow screens: they sit beside Join). When they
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
# 2. where the words go: above the right shoulder of the globe, left of the numbers (narrow: beside Join)
B0 = "  const tw=ctx.measureText(tx).width,cx="
B1 = "  /* soft dark shadow so the words read"
PLACE = """  const tw=ctx.measureText(tx).width,m=ph?20:40;
  if(!GC.box||GC.box.W!==W||GC.box.H!==H||now-GC.box.t>1000){const c=cv.getBoundingClientRect(),q=k=>{const e=document.querySelector(k);return e&&e.getBoundingClientRect()};
    /* narrow screens have the numbers at the bottom: there the words sit beside Join */
    let r=q(".count");const low=!r||r.top-c.top>H/2;if(low)r=q(".hud .lp-acts .cta");const tl=document.querySelector(".hud .tc-tl");GC.box={W,H,low,ink:tl?getComputedStyle(tl).color:"#D5D9F5",t:now,b:r?r.bottom-c.top:H*.3,l:r?r.left:W}}
  const low=GC.box.low,d=low?18:46,Q=R+10+d,far=low?W-m-tw/2:GC.box.l-28-tw/2;
  /* one angle from the top of the globe places everything: 35 degrees, less where the screen is narrow.
     Q is the bend of the arrow, out along the radius from the landing point, with the words above the bend */
  const th=Math.min(35*rad,Math.asin(Math.max(0,Math.min(1,(far-CX)/Q)))),cx=CX+Q*Math.sin(th),ky=CY-Q*Math.cos(th);
  const ly=ky-(low?28:39);
"""
# the words: same colour as the line under the title (Gabriele: "can we tame the color? ... maybe same as
# Small tables"), drawn once; the dark shadow was only needed over the land
D1 = "  /* a curved arrow from under the words"
WORDS = """  const ink=GC.box.ink;ctx.fillStyle=ink;ctx.fillText(tx,cx,ly);
"""
# 3. the arrow: down from the words, then straight at the centre of the globe, so it meets the rim at a
#    right angle (Gabriele: "adjust the radius so the arrow points perpendicularly to the globe")
C0 = "  const sx=cx,sy=ly+9,kx=cx,ky=y,"
C1 = '  ctx.strokeStyle="#fff";ctx.lineWidth=1.6;'
SH = 'ctx.shadowColor="rgba(4,6,20,.9)";ctx.shadowBlur=6;ctx.shadowOffsetY=1;'
C2 = '  ctx.strokeStyle=ink;ctx.lineWidth=1.5;'
ARROW = """  const sx=cx,sy=ly+11,kx=cx,ex=CX+(R+10)*Math.sin(th),ey=CY-(R+10)*Math.cos(th);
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
    s = cut(s, B1, D1, WORDS, rel)
    s = cut(s, C0, C1, ARROW, rel)
    s = s.replace(C1 + SH, C2)
    assert s.count(C2) == 1, rel
    open(f, "w", encoding="utf-8").write(s)
    print(rel, "changed")
