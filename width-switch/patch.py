"""Tables page: the phone layout and the desktop layout never mix (Gabriele 2026-12-13, screenshot:
after going back from a Table page on desktop, live rows showed the phone swipe panel, "Listen in /
Swipe right to stop / Video", on the left and everything else pushed right).
Cause: the phone scripts (tables-phone-v2/, live-cards/) decide ONCE, while the page loads, whether
the screen is a phone (max-width 640px). When the page is built at phone width and then shown wider
(a browser restoring the page after Back, a preloaded or background tab that reports no width yet,
a window made wider), the phone markup stays in the rows while the phone styles no longer apply.
Fix, two parts:
- the page remembers the width class it was built for; when the real width class is different
  (checked when the width changes, when the page is shown again after Back, and when the tab
  becomes visible) it loads itself again once, so it is rebuilt for the right screen. It never
  reloads while hidden or while the window reports no width, and at most once every 4 seconds.
- safety net in the styles: above 640px the phone-only pieces are hidden and swiped rows sit still,
  so nothing can look broken even for the moment before the page reloads.
Idempotent. ORDER after a rebuild of agenda.html: after tables-phone-v2/ and live-cards/; before fouc/.
  python3 width-switch/patch.py
"""
import os, re
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'help', 'live-pages', 'agenda.html')
CSS = """@media (min-width:641px){
.tp2-pan,.tp2-tip,.tp2-faces,.tp2-more,.tp2-fold,.tp2-grab,.tp2-shd,#tp2-scrim,.lc-faces,.lc-bars{display:none!important}
#main .agenda>.ev.tp2-sw{transform:none!important}
html.tp2-lock,html.tp2-lock body{overflow:visible!important}
}"""
JS = r"""(function(){
var mq=window.matchMedia("(max-width:640px)"),built=mq.matches,K="tc-wsw-at";
function real(){return window.innerWidth>0&&!document.hidden}
function check(){
 if(!real()||mq.matches===built)return;
 var now=Date.now(),last=0;try{last=+sessionStorage.getItem(K)||0}catch(e){}
 if(now-last<4000)return;
 try{sessionStorage.setItem(K,String(now))}catch(e){}
 location.reload();
}
if(mq.addEventListener)mq.addEventListener("change",check);else if(mq.addListener)mq.addListener(check);
window.addEventListener("pageshow",function(){setTimeout(check,0)});
document.addEventListener("visibilitychange",check);
window.addEventListener("resize",function(){clearTimeout(check.t);check.t=setTimeout(check,150)});
})();"""
s = open(P, encoding='utf-8').read()
s = re.sub(r'<style id="tc-wsw-css">.*?</style>', '', s, flags=re.S)
s = re.sub(r'<script id="tc-wsw">.*?</script>', '', s, flags=re.S)
i = s.rfind('</body>'); assert i > 0
s = s[:i] + '<style id="tc-wsw-css">' + CSS + '</style><script id="tc-wsw">' + JS + '</script>' + s[i:]
open(P, 'w', encoding='utf-8').write(s); print('patched agenda.html')
