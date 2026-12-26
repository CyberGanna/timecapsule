#!/usr/bin/env python3
"""Globe on phones sits below the words (Gabriele, 2026-12-19: "on mobile lets
lower the world a bit, so we can see the text above and buttons not over the
globe").

Before: on phones the top of the planet was always at 36% of the screen height,
so on shorter screens the headline, the faces and the "Join on video" /
"Stop listening" buttons lay on top of the planet.
Now, under 760px wide, the planet starts at least GAP px below the block of
words that is showing (the headline at rest, the table while listening). It
never goes higher than before, and it glides to its new place when the block
changes. A click still brings the host to the same spot on the planet.
Desktop is unchanged.

Idempotent, marker "tc-globe-lower". Run after globe-calm/ and globe-touch/,
before lang-dormant/ and fouc/.
"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ["world/timecapsule-world.html", "landing/world-base.html",
         "landing/timecapsule-landing.html", "landing/timecapsule-landing-artifact.html"]
JS = r'''<script id="tc-globe-lower">/* phones: the planet starts below the words, never under them */
(function(){
  if(typeof cv==="undefined"||typeof resize!=="function")return;
  var GAP=30,off=0,raf=0,last=0;
  var calm=window.matchMedia&&matchMedia("(prefers-reduced-motion:reduce)").matches;
  function base(){return H*.36+R}
  function block(){
    var b=document.body.classList.contains("lis")?document.getElementById("lbar"):null;
    if(!b||b.hidden||!b.offsetHeight)b=document.querySelector(".hud");
    return b?b.offsetTop+b.offsetHeight:0;
  }
  function want(){return W<760?Math.max(0,block()+GAP-H*.36):0}
  function put(){if(W<760)CY=base()+off}
  function step(now){
    raf=0;var w=want(),d=w-off,dt=Math.min(50,now-last||16);last=now;
    if(calm||Math.abs(d)<.5)off=w;else{off+=d*(1-Math.pow(.86,dt/16));raf=requestAnimationFrame(step)}
    put();
  }
  function kick(){if(!raf){last=0;raf=requestAnimationFrame(step)}}
  function snap(){off=want();put()}
  addEventListener("resize",snap);snap();
  addEventListener("load",snap);
  if(document.fonts&&document.fonts.ready)document.fonts.ready.then(kick);
  new MutationObserver(kick).observe(document.body,{attributes:true,attributeFilter:["class"]});
  var lb=document.getElementById("lbar");
  if(lb)new MutationObserver(kick).observe(lb,{attributes:true,childList:true,subtree:true,characterData:true});
  /* a click brings the host to the same spot on the planet as before, wherever the planet sits */
  if(typeof flyTo==="function"){var fly=flyTo;flyTo=function(T){if(W<760){var c=CY;CY=base();try{fly(T)}finally{CY=c}}else fly(T)}}
})();
</script>
'''
for rel in FILES:
    p = os.path.join(ROOT, rel)
    s = open(p, encoding="utf8").read()
    if "tc-globe-lower" in s:
        print("already", rel); continue
    i = s.rfind("</body>")  # World has stray end tags: the last one is the real end
    assert i > 0, rel
    s = s[:i] + JS + s[i:]
    open(p, "w", encoding="utf8").write(s)
    print("patched", rel)
