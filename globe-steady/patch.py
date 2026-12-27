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
    assert NEW in s, rel
    if s != o: open(p, 'w', encoding='utf8').write(s)
    print(rel, 'changed' if s != o else 'already done')
