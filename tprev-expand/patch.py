"""After the table (host): the transcript preview has no inner scroll bar (Gabriele, 2026-11-29).
It shows the first lines with a soft fade and a text button "Show the whole transcript" / "Show less".
Idempotent (marker tc-tprev). Run after the other library patches.
"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = os.path.join(ROOT, 'library/timecapsule-library.html')
NEW = [("Show the whole transcript", "Mostra tutta la trascrizione", "Mostrar toda la transcripción", "Δείξε όλη την απομαγνητοφώνηση"),
       ("Show less", "Mostra meno", "Mostrar menos", "Δείξε λιγότερα")]
h = open(F, encoding='utf8').read()
if 'tc-tprev' in h: print('already applied'); sys.exit()
old = '.tprev{border:1px solid var(--line);border-radius:14px;padding:16px 16px 6px;background:var(--surface);max-height:260px;overflow:auto}'
if h.count(old) != 1: sys.exit('css anchor')
h = h.replace(old, '.tprev{border:1px solid var(--line);border-radius:14px;padding:16px 16px 6px;background:var(--surface);position:relative}'
  '/*tc-tprev*/.tprev.clip{max-height:300px;overflow:hidden}.tprev.clip::after{content:"";position:absolute;left:0;right:0;bottom:0;height:90px;border-radius:0 0 14px 14px;background:linear-gradient(rgba(0,0,0,0),var(--surface));pointer-events:none}'
  '.tpmore{all:unset;cursor:pointer;display:inline-block;margin:10px 0 0;color:#17C3C8;font-size:14px;font-weight:500;text-decoration:underline;text-underline-offset:3px}.tpmore:focus-visible{outline:2px solid #17C3C8;outline-offset:2px;border-radius:3px}')
old = '<div class="tprev"><ol class="tx" id="sTx"></ol></div>'
if h.count(old) != 1: sys.exit('html anchor')
h = h.replace(old, '<div class="tprev clip" id="sTxBox"><ol class="tx" id="sTx"></ol></div><button type="button" class="tpmore" id="sTxMore" aria-expanded="false" aria-controls="sTxBox">Show the whole transcript</button>')
JS = ''';/*tc-tprev*/(function(){var b=document.getElementById("sTxMore"),x=document.getElementById("sTxBox");if(!b||!x)return;
 b.addEventListener("click",function(){var open=x.classList.toggle("clip")===false;b.setAttribute("aria-expanded",String(open));b.textContent=open?"Show less":"Show the whole transcript";if(!open)x.scrollIntoView({block:"nearest"})});
 function fit(){if(b.getAttribute("aria-expanded")==="true")return;b.hidden=x.scrollHeight<=x.clientHeight+4}
 new MutationObserver(fit).observe(x,{childList:true,subtree:true});setTimeout(fit,0);addEventListener("resize",fit)})();
'''
i = h.rfind('})();')
h = h[:i] + JS + h[i:]
k = h.find('window.TCI18N_DICT={') + len('window.TCI18N_DICT={')
h = h[:k] + ''.join(json.dumps(en, ensure_ascii=False) + ':' + json.dumps([it, es, el], ensure_ascii=False) + ',' for en, it, es, el in NEW if json.dumps(en, ensure_ascii=False) + ':' not in h) + h[k:]
open(F, 'w', encoding='utf8').write(h)
d = os.path.join(ROOT, 'i18n/dict-el.txt'); t = open(d, encoding='utf8').read()
for en, it, es, el in NEW:
    if ('\n' + en + '|') not in t: t = t.rstrip('\n') + '\n' + en + '|' + el + '\n'
open(d, 'w', encoding='utf8').write(t); print('done')
