#!/usr/bin/env python3
"""Home page globe on phones: a finger on the planet turns it in every direction
(Gabriele, 2026-12-14: "When I scroll to see the southern hemisphere the whole
page scrolls down to the next section").

Before: on phones the canvas let every up/down drag scroll the page, so the
globe could only be turned sideways. Now, while the page is at the top:
- a drag that starts ON the planet turns it up/down as well as sideways;
- when the planet reaches its tilt limit, the same drag carries on as a page
  scroll (with a little glide when the finger lifts), so nobody gets stuck;
- a drag that starts above the planet (sky, headline) scrolls the page as before.
Desktop and the World page (which has no page to scroll) are unchanged.

Idempotent, marker "tc-globe-touch". Run after globe-direct/, before fouc/.
"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ["landing/timecapsule-landing.html", "landing/timecapsule-landing-artifact.html"]
JS = r'''<script id="tc-globe-touch">/* phones: a drag on the planet turns it; past the tilt limit it scrolls the page */
(function(){
  if(typeof cv==="undefined"||typeof rot==="undefined")return;
  var on=false,x0=0,y0=0,lat0=0,lon0=0,sc0=0,ly=0,lt=0,v=0,raf=0;
  function top(y){window.scrollTo({top:y,left:0,behavior:"instant"})}
  function done(){
    if(!on)return;on=false;
    try{dragging=false}catch(e){}cv.classList.remove("drag");
    if(v>0.25&&window.scrollY>0){var last=performance.now();(function glide(now){var dt=Math.min(40,now-last);last=now;top(window.scrollY+v*dt);v*=Math.pow(0.95,dt/16);if(v>0.03)raf=requestAnimationFrame(glide)})(last)}
  }
  cv.addEventListener("touchstart",function(e){
    cancelAnimationFrame(raf);on=false;
    if(!matchMedia("(max-width:760px)").matches||e.touches.length!==1||window.scrollY>8)return;
    var t=e.touches[0];if(Math.hypot(t.clientX-CX,t.clientY-CY)>R)return;
    on=true;x0=t.clientX;y0=ly=t.clientY;lat0=rot.lat;lon0=rot.lon;sc0=window.scrollY;lt=e.timeStamp;v=0;
  },{passive:true});
  cv.addEventListener("touchmove",function(e){
    if(!on)return;
    if(e.touches.length!==1){done();return}
    if(e.cancelable)e.preventDefault();
    var t=e.touches[0],want=lat0+(t.clientY-y0)*90/R,lat=Math.max(-60,Math.min(60,want));
    rot.lat=lat;rot.lon=lon0+(t.clientX-x0)*90/R;
    var over=(lat-want)*R/90, y=Math.max(0,sc0+over);
    if(Math.abs(y-window.scrollY)>0.5)top(y);
    var dt=e.timeStamp-lt;if(dt>0)v=over>0?(ly-t.clientY)/dt:0;
    ly=t.clientY;lt=e.timeStamp;
  },{passive:false});
  cv.addEventListener("touchend",done);cv.addEventListener("touchcancel",done);
  /* the browser took the drag over to scroll the page: let the planet spin again */
  cv.addEventListener("pointercancel",function(){try{dragging=false}catch(e){}cv.classList.remove("drag")});
})();
</script>
'''
for rel in FILES:
    p = os.path.join(ROOT, rel)
    s = open(p, encoding="utf8").read()
    if "tc-globe-touch" in s:
        print("already", rel); continue
    assert s.count("</body>") == 1, rel
    s = s.replace("</body>", JS + "</body>")
    open(p, "w", encoding="utf8").write(s)
    print("patched", rel)
