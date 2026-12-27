"""Home page on phones: the section after the globe trembled while scrolling past the globe
(Gabriele 2026-12-27: "when I scroll past the globe, the next section wiggles a lot, like it trembles...
as soon as the globe disappears when it's halfway, maybe we should block that animation").
Two causes, both in how the fixed globe behaves while the page scrolls over it:
1. The globe kept drawing (a full-screen picture, sixty times a second) until it was completely out of
   sight. It now stops drawing once the page has scrolled half a screen, and starts again when you come
   back up (his idea).
2. On phones the browser's address bar hides while you scroll, which changes the height of the window.
   Every such change made the globe throw away its picture, build a new one at the new height and change
   size. On touch screens the globe now ignores a change of HEIGHT ONLY while the page is scrolled:
   it keeps its picture and its height. A change of width (turning the phone) still rebuilds it,
   and so does a height change while the page is at the very top.
3. (second round, he said "Still does it") A swipe that starts ON the planet turns it and, past the tilt
   limit, scrolls the page by hand (globe-touch/, his ask of 2026-12-14). That hand-made scroll is the
   only scroll on the page not done by the phone itself; it is now steadier (see TOUCH below). This
   patch REPLACES the tc-globe-touch script, so run it after globe-touch/.
Not reproduced in the sandbox (no iPhone here): to be confirmed by him on his phone.
Pages: the home page files that hold the globe. Idempotent (marker tc-globe-steady).
ORDER: after globe-lower/ and the other globe patches; before lang-dormant/ and fouc/; then
landing-share/build.py.
  python3 globe-steady/patch.py
"""
import os, re, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
FILES = sys.argv[1:] or ['landing/body.html', 'landing/timecapsule-landing.html', 'landing/timecapsule-landing-artifact.html']
OLD, NEW = 'window.__lpPause=scrollY>innerHeight*1.05', 'window.__lpPause=scrollY>innerHeight*.5'
JS = r"""<script id="tc-globe-steady">/* phones: the globe keeps its picture and its height while the address bar hides */
(function(){
  if(typeof cv==="undefined"||typeof resize!=="function")return;
  if(!(window.matchMedia&&matchMedia("(pointer:coarse)").matches))return;
  var again=false;
  function pin(){try{cv.style.height=H+"px"}catch(e){}}
  removeEventListener("resize",resize);
  addEventListener("resize",function(){
    if(again)return;
    if(innerWidth===W&&(window.scrollY||0)>2)return;      /* the address bar hid or came back: keep the picture */
    cv.style.height="";resize();pin();
    again=true;try{dispatchEvent(new Event("resize"))}finally{again=false}   /* let the scripts that follow the globe's size run after it */
  });
  addEventListener("scroll",function(){      /* back at the top: take the screen's real height again */
    if((window.scrollY||0)<=2&&(innerHeight!==H||innerWidth!==W)){cv.style.height="";resize();pin()}
  },{passive:true});
  addEventListener("load",pin);pin();
})();</script>"""
TOUCH = r"""<script id="tc-globe-touch">/* phones: a drag on the planet turns it; past the tilt limit it scrolls the page.
   v2 (globe-steady): the hand-made scroll measures the finger on the SCREEN (the window can shift under a
   still finger when the browser's bars move, which fed back into the scroll), moves the page once per
   frame by whole pixels, and lets go with a glide that slows like the phone's own. */
(function(){
  if(typeof cv==="undefined"||typeof rot==="undefined")return;
  var on=false,x0=0,y0=0,lat0=0,lon0=0,sc0=0,ly=0,lt=0,v=0,raf=0,want=null,fr=0,r0=1,gl=false,set=0;
  function put(y){set=Math.max(0,Math.round(y));window.scrollTo({top:set,left:0,behavior:"instant"})}
  /* the glide lets go the moment anything else moves the page: a new touch anywhere, a wheel, or a scroll it did not make
     (seen in his recording: a finger back on the page while the glide still ran, and the two fought) */
  function drop(){gl=false;cancelAnimationFrame(raf)}
  addEventListener("touchstart",drop,{capture:true,passive:true});addEventListener("wheel",drop,{capture:true,passive:true});
  function frame(){fr=0;if(want!==null&&Math.abs(want-window.scrollY)>=1)put(want)}
  function ask(y){want=y;if(!fr)fr=requestAnimationFrame(frame)}
  function done(){
    if(!on)return;on=false;want=null;
    try{dragging=false}catch(e){}cv.classList.remove("drag");
    if(v>0.15&&window.scrollY>0){
      var last=performance.now(),pos=window.scrollY;v=Math.min(v,4);gl=true;set=Math.round(pos);
      (function glide(now){
        if(!gl||Math.abs(window.scrollY-set)>1.5){gl=false;return}
        var dt=Math.min(40,now-last);last=now;pos+=v*dt;put(pos);v*=Math.pow(0.9965,dt);
        if(v>0.02&&Math.abs(window.scrollY-set)<=1.5)raf=requestAnimationFrame(glide);else gl=false})(last);
    }
  }
  cv.addEventListener("touchstart",function(e){
    drop();on=false;want=null;
    if(!matchMedia("(max-width:760px)").matches||e.touches.length!==1||window.scrollY>8)return;
    var t=e.touches[0];if(Math.hypot(t.clientX-CX,t.clientY-CY)>R)return;
    on=true;r0=R;x0=t.screenX;y0=ly=t.screenY;lat0=rot.lat;lon0=rot.lon;sc0=window.scrollY;lt=e.timeStamp;v=0;
  },{passive:true});
  cv.addEventListener("touchmove",function(e){
    if(!on)return;
    if(e.touches.length!==1){done();return}
    if(e.cancelable)e.preventDefault();
    var t=e.touches[0],aim=lat0+(t.screenY-y0)*90/r0,lat=Math.max(-60,Math.min(60,aim));
    rot.lat=lat;rot.lon=lon0+(t.screenX-x0)*90/r0;
    var over=(lat-aim)*r0/90;
    ask(Math.max(0,sc0+over));
    var dt=e.timeStamp-lt;
    if(dt>0){var inst=over>0?(ly-t.screenY)/dt:0;v=over>0?v*.6+inst*.4:0}
    ly=t.screenY;lt=e.timeStamp;
  },{passive:false});
  cv.addEventListener("touchend",done);cv.addEventListener("touchcancel",done);
  /* the browser took the drag over to scroll the page: let the planet spin again */
  cv.addEventListener("pointercancel",function(){try{dragging=false}catch(e){}cv.classList.remove("drag")});
})();</script>"""
for rel in FILES:
    p = os.path.join(ROOT, rel)
    s = o = open(p, encoding='utf8').read()
    s = s.replace(OLD, NEW)
    s = re.sub(r'<script id="tc-globe-steady">.*?</script>', '', s, flags=re.S)
    if '<canvas id="c"' in s:      # body.html is only the sections under the globe: it gets the pause rule alone
        i = s.find('<script id="tc-globe-lower">')      # must run after the globe's own script
        assert i > 0, rel
        i = s.find('</script>', i) + len('</script>')
        s = s[:i] + JS + s[i:]
    if '<script id="tc-globe-touch">' in s:      # the hand-made scroll of globe-touch/, steadier (see TOUCH)
        s = re.sub(r'<script id="tc-globe-touch">.*?</script>', lambda m: TOUCH, s, count=1, flags=re.S)
    assert NEW in s, rel
    if s != o: open(p, 'w', encoding='utf8').write(s)
    print(rel, 'changed' if s != o else 'already done')
