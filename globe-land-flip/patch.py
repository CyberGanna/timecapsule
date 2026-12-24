#!/usr/bin/env python3
"""Globe: the sea sometimes took the colour of the land (Gabriele 2026-12-24, with a picture:
"Sometimes this happens with the colors of the globe").
Cause: when a tiny island (5 to 7 points) lies exactly on the edge of the planet, the map library can
take it inside out and paint the whole planet as that island. It happened in about 3 of 1,000
positions, and it stayed while the globe stood still, as it does while you listen.
Now every outline knows its centre and size. Outlines wholly behind the planet are not drawn, and
islands of up to 2 degrees are left out while they touch the edge, where they are under a pixel thick.
Idempotent, marker "tc-land-flip". On every page with the globe; run after the page is built, before
landing-share/build.py. The frozen page A (landing/timecapsule-home.html) is not touched.
  python3 globe-land-flip/patch.py
"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ["world/timecapsule-world.html", "landing/world-base.html", "landing/timecapsule-landing.html",
         "landing/timecapsule-landing-artifact.html", "help/live-pages/world.html", "invite/pages/world.html"]
MARK = "/*tc-land-flip*/"
AT = "function GEOPATH(c){"
CODE = MARK + """const LANDP=[];LANDD3.geometries.forEach(g=>(g.type==="Polygon"?[g.coordinates]:g.coordinates).forEach(poly=>{
  const v=poly[0].map(([lo,la])=>{const l=lo*rad,p=la*rad;return [Math.cos(p)*Math.cos(l),Math.cos(p)*Math.sin(l),Math.sin(p)]});
  const c=[0,1,2].map(k=>v.reduce((s,q)=>s+q[k],0)),m=Math.hypot(...c)||1;c.forEach((q,k)=>c[k]=q/m);
  const far=Math.acos(Math.max(-1,Math.min(1,Math.min(...v.map(q=>q[0]*c[0]+q[1]*c[1]+q[2]*c[2])))));
  LANDP.push({c,far,g:{type:"Polygon",coordinates:poly}})}));
/* the land to draw now: nothing that is wholly behind, and no speck of an island lying on the edge */
function landNow(){const l=-(rot.lon+.0013)*rad,p=(rot.lat-.0007)*rad,x=Math.cos(p)*Math.cos(l),y=Math.cos(p)*Math.sin(l),z=Math.sin(p);
  return {type:"GeometryCollection",geometries:LANDP.filter(q=>{const up=Math.asin(Math.max(-1,Math.min(1,q.c[0]*x+q.c[1]*y+q.c[2]*z)));
    return up>(q.far<2*rad?q.far+.002:-q.far-.002)}).map(q=>q.g)}}
"""
USE, NOW = "GEOPATH(ctx)(LANDD3)", "GEOPATH(ctx)(landNow())"
for rel in FILES:
    f = os.path.join(ROOT, rel)
    s = open(f, encoding="utf-8").read()
    if MARK in s:
        print(rel, "already done")
        continue
    assert s.count(AT) == 1 and s.count(USE) == 1, rel
    s = s.replace(AT, CODE + AT).replace(USE, NOW)
    open(f, "w", encoding="utf-8").write(s)
    print(rel, "changed")
