"""People page: the list title follows the selected filter (Gabriele 2026-11-30).
Everyone = "Hosts and regulars"; any other filter shows its own name (Crossing universes, Live now...).
Idempotent (marker tc-ptitle). Usage: python3 people-title/patch.py [files]"""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = sys.argv[1:] or ['help/live-pages/people.html', 'invite/pages/people.html']
JS = r'''<script id="tc-ptitle">(function(){
var gt=document.getElementById("gt"),pl=document.getElementById("pills");if(!gt||!pl)return;
var N={all:"Hosts and regulars",wave:"Crossing universes",live:"Live now",soon:"Hosting today",trusted:"Trusted",follow:"Following"},last;
function upd(){var b=pl.querySelector('[aria-pressed="true"]'),f=b?b.dataset.f:"all",t=N[f]||N.all;if(t===last)return;last=t;
  gt.textContent=t;if(window.TCI18N&&TCI18N.refresh)try{TCI18N.refresh()}catch(e){}}
new MutationObserver(upd).observe(pl,{subtree:true,childList:true,attributes:true,attributeFilter:["aria-pressed"]});upd();
})();</script>'''
for rel in FILES:
    p = os.path.join(ROOT, rel); s = open(p, encoding='utf8').read()
    if 'id="tc-ptitle"' in s: print('unchanged', rel); continue
    k = s.rfind('</body>'); s = s[:k] + JS + s[k:] if k >= 0 else s + JS
    open(p, 'w', encoding='utf8').write(s); print('patched', rel)
