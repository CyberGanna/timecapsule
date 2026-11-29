"""Table page (host): "Add more chairs" opens a stepper to choose how many (5 TimeCoins each, up to 12 chairs)
(Gabriele, 2026-11-29). Run after table-extras/patch.py. Idempotent (marker tc-xstep).
"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = os.path.join(ROOT, 'table-detail/timecapsule-table.html')
NEW = [
 ("Add more chairs", "Aggiungi posti", "Añadir más sillas", "Πρόσθεσε καρέκλες"),
 ("chairs", "posti", "sillas", "καρέκλες"), ("chair", "posto", "silla", "καρέκλα"),
 ("chairs added.", "posti aggiunti.", "sillas añadidas.", "καρέκλες προστέθηκαν."),
 ("chair added.", "posto aggiunto.", "silla añadida.", "καρέκλα προστέθηκε."),
 ("Fewer chairs", "Meno posti", "Menos sillas", "Λιγότερες καρέκλες"), ("More chairs", "Più posti", "Más sillas", "Περισσότερες καρέκλες"),
]
def rep(h, old, new):
    if h.count(old) != 1: sys.exit('anchor %d: %r' % (h.count(old), old[:80]))
    return h.replace(old, new)
h = open(F, encoding='utf8').read()
if 'tc-xstep' in h: print('already applied'); sys.exit()
h = rep(h, '/*tc-extras*/var tcCoins=42,tcXo="",tcXd="";', '/*tc-extras*/var tcCoins=42,tcXo="",tcXd="",tcN=1,tcAdded=0;/*tc-xstep*/')
h = rep(h, '''  if(tcXd===k)return '<span class="tcxd">'+(k==="chairs"?"2 chairs added.":"30 minutes added.")+'</span>';''',
'''  if(tcXd===k)return k==="chairs"?'<span class="tcxd"><span data-noi18n>'+tcAdded+'</span> <span>'+(tcAdded===1?"chair added.":"chairs added.")+'</span></span>':'<span class="tcxd">30 minutes added.</span>';
  if(k==="chairs"){var mx=12-t.seats;if(mx<=0)return "";tcN=Math.max(1,Math.min(tcN,mx));
    if(tcXo!=="chairs")return '<button type="button" class="tcx" data-x="chairs">Add more chairs</button>';
    return '<span class="tcxc"><span class="tcst"><button type="button" data-xs="-1" aria-label="Fewer chairs"'+(tcN<=1?" disabled":"")+'>−</button><b data-noi18n>'+tcN+'</b><button type="button" data-xs="1" aria-label="More chairs"'+(tcN>=mx?" disabled":"")+'>+</button></span><span>'+(tcN===1?"chair":"chairs")+'</span> <button type="button" class="tcxy" data-xy="chairs"><span>Add</span> · <span data-noi18n>'+(tcN*5)+'</span> TimeCoins</button><button type="button" class="tcxn" data-xn="1">Cancel</button></span>'}''')
h = rep(h, '''document.addEventListener("click",function(e){var b=e.target.closest("[data-x],[data-xy],[data-xn]");if(!b)return;e.preventDefault();
  var t=T();tcXd="";''', '''document.addEventListener("click",function(e){var b=e.target.closest("[data-x],[data-xy],[data-xn],[data-xs]");if(!b)return;e.preventDefault();
  var t=T();tcXd="";if(b.dataset.xs){tcN+= +b.dataset.xs;var y0=scrollY;render();scrollTo(0,y0);var f=document.querySelector('.tcst [data-xs="'+b.dataset.xs+'"]:not([disabled])');if(f)f.focus();return}''')
h = rep(h, 'var k=b.dataset.xy,p=k==="chairs"?10:8;if(tcCoins<p)return;tcCoins-=p;if(k==="chairs")t.seats=Math.min(12,t.seats+2);else t.mins=90;',
           'var k=b.dataset.xy,p=k==="chairs"?tcN*5:8;if(tcCoins<p)return;tcCoins-=p;if(k==="chairs"){tcAdded=tcN;t.seats=Math.min(12,t.seats+tcN);tcN=1}else t.mins=90;')
h = rep(h, '<style id="tc-extras-css">', '<style id="tc-extras-css">.facts2 .tcst{display:inline-flex;align-items:center;border:1px solid var(--line);border-radius:9px;overflow:hidden}.facts2 .tcxc .tcst button{border:0;border-radius:0;min-height:30px;width:32px;padding:0;font-size:16px}.facts2 .tcst button[disabled]{opacity:.35;cursor:default}.facts2 .tcst b{min-width:22px;text-align:center;font-weight:600;font-variant-numeric:tabular-nums}')
k = h.find('window.TCI18N_DICT={') + len('window.TCI18N_DICT={')
h = h[:k] + ''.join(json.dumps(en, ensure_ascii=False) + ':' + json.dumps([it, es, el], ensure_ascii=False) + ',' for en, it, es, el in NEW if json.dumps(en, ensure_ascii=False) + ':' not in h) + h[k:]
open(F, 'w', encoding='utf8').write(h)
d = os.path.join(ROOT, 'i18n/dict-el.txt'); t = open(d, encoding='utf8').read()
for en, it, es, el in NEW:
    if ('\n' + en + '|') not in t: t = t.rstrip('\n') + '\n' + en + '|' + el + '\n'
open(d, 'w', encoding='utf8').write(t); print('done')
