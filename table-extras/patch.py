"""Table page (host, upcoming or live): add chairs and time with TimeCoins (Gabriele, 2026-11-29).
Prices from the TimeCoins shop proposal: Two more chairs = 10 (up to 12 chairs), Thirty more minutes = 8 (once per table).
Inline confirm under the Details row, no pop-up. Balance in the avatar menu updates.
Idempotent (marker tc-extras). Run after the other table-detail patches.
"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = os.path.join(ROOT, 'table-detail/timecapsule-table.html')
NEW = [
 ("Add 2 chairs · 10 TimeCoins", "Aggiungi 2 posti · 10 TimeCoins", "Añadir 2 sillas · 10 TimeCoins", "Πρόσθεσε 2 καρέκλες · 10 TimeCoins"),
 ("Add 30 minutes · 8 TimeCoins", "Aggiungi 30 minuti · 8 TimeCoins", "Añadir 30 minutos · 8 TimeCoins", "Πρόσθεσε 30 λεπτά · 8 TimeCoins"),
 ("Use 10 TimeCoins?", "Usare 10 TimeCoins?", "¿Usar 10 TimeCoins?", "Να χρησιμοποιηθούν 10 TimeCoins;"),
 ("Use 8 TimeCoins?", "Usare 8 TimeCoins?", "¿Usar 8 TimeCoins?", "Να χρησιμοποιηθούν 8 TimeCoins;"),
 ("Add", "Aggiungi", "Añadir", "Πρόσθεσε"),
 ("2 chairs added.", "2 posti aggiunti.", "2 sillas añadidas.", "Προστέθηκαν 2 καρέκλες."),
 ("30 minutes added.", "30 minuti aggiunti.", "30 minutos añadidos.", "Προστέθηκαν 30 λεπτά."),
 ("90 minutes", "90 minuti", "90 minutos", "90 λεπτά"),
]
def rep(h, old, new):
    if h.count(old) != 1: sys.exit('anchor %d: %r' % (h.count(old), old[:80]))
    return h.replace(old, new)
h = open(F, encoding='utf8').read()
if 'tc-extras' in h: print('already applied'); sys.exit()
h = rep(h, "const t=T(),start=isLive()?new Date(st.liveSince):new Date(st.startAt),end=new Date(+start+60*60000);",
           "const t=T(),start=isLive()?new Date(st.liveSince):new Date(st.startAt),end=new Date(+start+(t.mins||60)*60000);/*tc-extras*/const xh=st.kind===\"host\"&&!st.past;")
h = rep(h, '<span>${"Small on purpose, so everyone is heard."}</span></dd></div></div>',
           '<span>${"Small on purpose, so everyone is heard."}</span></dd></div></div>')
h = rep(h, '<dd>${t.lang}<span>${"60 minutes"}</span></dd>',
           '<dd>${t.lang}<span>${(t.mins||60)===90?"90 minutes":"60 minutes"}</span>${xh?tcX("time",t):""}</dd>')
FN = r'''/*tc-extras*/var tcCoins=42,tcXo="",tcXd="";
function tcX(k,t){
  if(tcXd===k)return '<span class="tcxd">'+(k==="chairs"?"2 chairs added.":"30 minutes added.")+'</span>';
  if(k==="chairs"&&t.seats>=12)return "";if(k==="time"&&t.mins)return "";
  if(tcXo===k)return '<span class="tcxc"><span>'+(k==="chairs"?"Use 10 TimeCoins?":"Use 8 TimeCoins?")+'</span> <button type="button" class="tcxy" data-xy="'+k+'">Add</button><button type="button" class="tcxn" data-xn="1">Cancel</button></span>';
  return '<button type="button" class="tcx" data-x="'+k+'">'+(k==="chairs"?"Add 2 chairs · 10 TimeCoins":"Add 30 minutes · 8 TimeCoins")+'</button>';
}
document.addEventListener("click",function(e){var b=e.target.closest("[data-x],[data-xy],[data-xn]");if(!b)return;e.preventDefault();
  var t=T();tcXd="";
  if(b.dataset.x)tcXo=b.dataset.x;
  else if(b.dataset.xn)tcXo="";
  else{var k=b.dataset.xy,p=k==="chairs"?10:8;if(tcCoins<p)return;tcCoins-=p;if(k==="chairs")t.seats=Math.min(12,t.seats+2);else t.mins=90;tcXo="";tcXd=k;
    document.querySelectorAll(".tch-coins").forEach(function(a){a.textContent="● "+tcCoins+" TimeCoins"})}
  var y=scrollY;render();scrollTo(0,y);});
function render(){'''
h = rep(h, 'function render(){', FN)
h = rep(h, '<ul class="who2">${rows}${frees}</ul>`;', '<ul class="who2">${rows}${frees}</ul>${st.kind==="host"&&!st.past?`<div class="facts2 tcxw">${tcX("chairs",t)}</div>`:""}`;')
h = rep(h, '</head>', '<style id="tc-extras-css">.facts2.tcxw{display:block;border:0;margin:4px 0 0}.facts2.tcxw .tcx,.facts2.tcxw .tcxc,.facts2.tcxw .tcxd{margin-top:4px}.facts2.tcxw .tcxd{display:block;font-size:13px}.facts2 .tcx{all:unset;cursor:pointer;display:inline-block;margin-top:8px;font-size:13px;color:#17C3C8;font-weight:500;text-decoration:underline;text-underline-offset:3px}.facts2 .tcx:focus-visible,.facts2 .tcxc button:focus-visible{outline:2px solid #17C3C8;outline-offset:2px;border-radius:4px}.facts2 .tcxc{display:flex!important;flex-wrap:wrap;align-items:center;gap:8px;margin-top:8px!important;font-size:13px!important;color:var(--fg)!important}.facts2 .tcxc button{min-height:30px;padding:0 12px;border-radius:9px;font:inherit;font-size:13px;cursor:pointer;border:1px solid var(--line);background:none;color:var(--fg)}.facts2 .tcxc .tcxy{background:#17C3C8;border-color:#17C3C8;color:#0E1430;font-weight:600}.facts2 .tcxd{color:#3DDC97!important;margin-top:8px!important}</style></head>')
k = h.find('window.TCI18N_DICT={') + len('window.TCI18N_DICT={')
h = h[:k] + ''.join(json.dumps(en, ensure_ascii=False) + ':' + json.dumps([it, es, el], ensure_ascii=False) + ',' for en, it, es, el in NEW if json.dumps(en, ensure_ascii=False) + ':' not in h[k:k+400000]) + h[k:]
open(F, 'w', encoding='utf8').write(h)
d = os.path.join(ROOT, 'i18n/dict-el.txt'); t = open(d, encoding='utf8').read()
for en, it, es, el in NEW:
    if ('\n' + en + '|') not in t: t = t.rstrip('\n') + '\n' + en + '|' + el + '\n'
open(d, 'w', encoding='utf8').write(t); print('done')
