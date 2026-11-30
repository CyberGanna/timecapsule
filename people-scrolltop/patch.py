"""People page (Gabriele 2026-11-30): picking another filter tab (or topic/sort) while scrolled down
brings the results back to the top, right under the sticky filter bar. Idempotent (marker tc-pscroll)."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = sys.argv[1:] or ['help/live-pages/people.html', 'invite/pages/people.html']
JS = r'''<script id="tc-pscroll">(function(){
var f=document.querySelector(".filters"),pl=document.getElementById("pills");if(!f||!pl)return;
var mark=document.createElement("div");mark.setAttribute("aria-hidden","true");f.parentNode.insertBefore(mark,f);
function go(){var top=parseFloat(getComputedStyle(f).top)||0,t=mark.getBoundingClientRect().top+scrollY-top;
  if(scrollY>t+1)scrollTo({top:t,behavior:"auto"})}
pl.addEventListener("click",function(e){if(e.target.closest("button"))requestAnimationFrame(go)});
["topic","sort"].forEach(function(id){var s=document.getElementById(id);if(s)s.addEventListener("change",function(){requestAnimationFrame(go)})});
})();</script>'''
for rel in FILES:
    p = os.path.join(ROOT, rel); s = open(p, encoding='utf8').read()
    if 'id="tc-pscroll"' in s: print('unchanged', rel); continue
    k = s.rfind('</body>'); s = s[:k] + JS + s[k:] if k >= 0 else s + JS
    open(p, 'w', encoding='utf8').write(s); print('patched', rel)
