"""People page: teal ? next to the "Crossing universes" title, opening a small explanation box (Gabriele 2026-11-30).
Shown only while the Crossing universes filter is selected. EN/IT/ES/EL. Idempotent (marker tc-pxhelp).
Run after people-title/patch.py. Usage: python3 people-cross-help/patch.py [files]"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = sys.argv[1:] or ['help/live-pages/people.html', 'invite/pages/people.html']
P = "People whose universe crosses yours: they've read the same books or watched the same films. Those you share the most with come first."
L = "More in the FAQ"
A = "What is Crossing universes?"
D = {P: ["Persone il cui universo incrocia il tuo: hanno letto gli stessi libri o visto gli stessi film. Prima quelle con cui hai più in comune.",
         "Personas cuyo universo se cruza con el tuyo: han leído los mismos libros o visto las mismas películas. Primero, las que más comparten contigo.",
         "Άνθρωποι που το σύμπαν τους συναντά το δικό σου: έχουν διαβάσει τα ίδια βιβλία ή δει τις ίδιες ταινίες. Πρώτα όσοι μοιράζονται τα περισσότερα μαζί σου."],
     L: ["Altro nelle FAQ", "Más en las preguntas frecuentes", "Περισσότερα στις Συχνές ερωτήσεις"],
     A: ["Cos'è Universi che si incrociano?", "¿Qué es Universos que se cruzan?", "Τι είναι τα Σύμπαντα που συναντιούνται;"]}
CSS = ('<style id="tc-pxhelp-css">.sh:has(#gt){position:relative}'
 '#pxq{display:inline-flex;align-items:center;justify-content:center;width:16px;height:16px;border-radius:50%;border:1px solid var(--teal,#17C3C8);'
 'color:var(--teal,#17C3C8);background:none;padding:0;font-family:inherit;font-size:10px;font-weight:400;line-height:normal;letter-spacing:0;cursor:pointer;position:relative;margin-left:-4px;vertical-align:middle;flex:none;align-self:center}'
 '#pxq::after{content:"";position:absolute;inset:-12px}#pxq[hidden],#pxbox[hidden]{display:none!important}'
 '#pxbox{position:absolute;z-index:6;top:calc(100% + 8px);left:0;width:min(320px,calc(100vw - 32px));padding:14px 16px;border-radius:12px;'
 'background:#0B0E1E;border:1px solid rgba(238,241,255,.14);box-shadow:0 14px 34px rgba(0,0,0,.5);display:grid;gap:6px}'
 '#pxbox b{font-weight:500;font-size:14px;padding-right:22px}#pxbox p{margin:0;font-size:13px;font-weight:300;line-height:1.5;color:#D3D8F5}'
 '#pxbox a{justify-self:start;color:var(--teal,#17C3C8);font-size:13px;text-decoration:none;padding:4px 0}'
 '@media(max-width:640px){#pxbox{left:0!important;width:calc(100vw - 32px)}}'
 '#pxx{position:absolute;top:6px;right:8px;background:none;border:0;color:#A9B0D6;font-size:18px;line-height:1;cursor:pointer;padding:4px}</style>')
JS = r'''<script id="tc-pxhelp">(function(){
var gt=document.getElementById("gt"),pl=document.getElementById("pills");if(!gt||!pl)return;var sh=gt.parentNode;
var q=document.createElement("button");q.type="button";q.id="pxq";q.textContent="?";q.hidden=true;q.setAttribute("aria-expanded","false");q.setAttribute("aria-controls","pxbox");q.setAttribute("aria-label","What is Crossing universes?");
var bx=document.createElement("div");bx.id="pxbox";bx.setAttribute("role","dialog");bx.setAttribute("aria-label","Crossing universes");bx.hidden=true;
bx.innerHTML='<button type="button" id="pxx" aria-label="Close">×</button><b>Crossing universes</b><p>__P__</p><a href="__FAQ__" target="_top">__L__</a>';
gt.insertAdjacentElement("afterend",q);sh.appendChild(bx);
function place(){bx.style.left=Math.max(0,q.offsetLeft-12)+"px";var r=bx.getBoundingClientRect();if(r.right>innerWidth-16)bx.style.left=Math.max(0,parseFloat(bx.style.left)-(r.right-innerWidth+16))+"px"}
function show(o){bx.hidden=!o;q.setAttribute("aria-expanded",o?"true":"false");if(o)place()}
q.addEventListener("click",function(e){e.stopPropagation();show(bx.hidden)});
bx.querySelector("#pxx").addEventListener("click",function(){show(false);q.focus()});
document.addEventListener("click",function(e){if(!bx.hidden&&!bx.contains(e.target))show(false)});
document.addEventListener("keydown",function(e){if(e.key==="Escape"&&!bx.hidden){show(false);q.focus()}});
function upd(){var b=pl.querySelector('[aria-pressed="true"]'),on=!!b&&b.dataset.f==="wave";q.hidden=!on;if(!on)show(false);
  if(on&&gt.nextElementSibling!==q)gt.insertAdjacentElement("afterend",q)}
new MutationObserver(upd).observe(pl,{subtree:true,childList:true,attributes:true,attributeFilter:["aria-pressed"]});upd();
if(window.TCI18N&&TCI18N.refresh)try{TCI18N.refresh()}catch(e){}
})();</script>'''
for rel in FILES:
    p = os.path.join(ROOT, rel); s = open(p, encoding='utf8').read()
    if 'id="tc-pxhelp"' in s: print('unchanged', rel); continue
    faq = os.path.relpath(os.path.join(ROOT, 'help/timecapsule-faq.html'), os.path.dirname(p)) + '#start'
    js = JS.replace('__P__', P.replace("'", "\\'")).replace('__L__', L).replace('__FAQ__', faq)
    add = ''.join(json.dumps(k, ensure_ascii=False) + ':' + json.dumps(v, ensure_ascii=False) + ',' for k, v in D.items() if json.dumps(k, ensure_ascii=False) + ':' not in s)
    if add and 'window.TCI18N_DICT={' in s: s = s.replace('window.TCI18N_DICT={', 'window.TCI18N_DICT={' + add, 1)
    s = s.replace('</head>', CSS + '</head>', 1)
    k = s.rfind('</body>'); s = s[:k] + js + s[k:] if k >= 0 else s + js
    open(p, 'w', encoding='utf8').write(s); print('patched', rel)
