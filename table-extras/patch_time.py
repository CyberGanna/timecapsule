"""Table page (host): time works like chairs (Gabriele 2026-11-29 "Do the same for the time").
"Add more time" -> "Extra time [− 30 min +] 8 TimeCoins" then [Add 30 minutes] [Cancel].
Steps of 15 minutes, 4 TimeCoins per 15 (same as the shop's 8 per 30), table up to 120 minutes.
Run after patch_stepper2.py. Idempotent (marker tc-xtime).
"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = os.path.join(ROOT, 'table-detail/timecapsule-table.html')
NEW = [
 ("Add more time", "Aggiungi tempo", "Añadir más tiempo", "Πρόσθεσε χρόνο"),
 ("Extra time", "Tempo in più", "Tiempo extra", "Επιπλέον χρόνος"),
 ("minutes", "minuti", "minutos", "λεπτά"),
 ("minutes added.", "minuti aggiunti.", "minutos añadidos.", "λεπτά προστέθηκαν."),
 ("Less time", "Meno tempo", "Menos tiempo", "Λιγότερος χρόνος"), ("More time", "Più tempo", "Más tiempo", "Περισσότερος χρόνος"),
]
def rep(h, old, new):
    if h.count(old) != 1: sys.exit('anchor %d: %r' % (h.count(old), old[:80]))
    return h.replace(old, new)
h = open(F, encoding='utf8').read()
if 'tc-xtime' in h: print('already applied'); sys.exit()
h = rep(h, '<span>${(t.mins||60)===90?"90 minutes":"60 minutes"}</span>',
           '<span class="tcin"><span data-noi18n>${t.mins||60}</span> <span>minutes</span></span>')
h = rep(h, """:'<span class="tcxd">30 minutes added.</span>';""",
           """:'<span class="tcxd"><span data-noi18n>'+tcMadd+'</span> <span>minutes added.</span></span>';
  /*tc-xtime*/if(k==="time"){var mm=120-(t.mins||60);if(mm<=0)return "";tcM=Math.max(15,Math.min(tcM,mm));
    if(tcXo!=="time")return '<button type="button" class="tcx" data-x="time">Add more time</button>';
    return '<span class="tcxc tcx2"><span class="tcrow"><span>Extra time</span><span class="tcst"><button type="button" data-xt="-15" aria-label="Less time"'+(tcM<=15?" disabled":"")+'>−</button><b data-noi18n>'+tcM+' min</b><button type="button" data-xt="15" aria-label="More time"'+(tcM>=mm?" disabled":"")+'>+</button></span><span class="tcpr"><span data-noi18n>'+(tcM/15*4)+'</span> TimeCoins</span></span><span class="tcrow"><button type="button" class="tcxy" data-xy="time"><span>Add</span> <span data-noi18n>'+tcM+'</span> <span>minutes</span></button><button type="button" class="tcxn" data-xn="1">Cancel</button></span></span>'}""")
h = rep(h, 'if(k==="time"&&t.mins)return "";', '')
h = rep(h, 'var tcCoins=', 'var tcM=30,tcMadd=0,tcCoins=')
h = rep(h, 'closest("[data-x],[data-xy],[data-xn],[data-xs]")', 'closest("[data-x],[data-xy],[data-xn],[data-xs],[data-xt]")')
h = rep(h, 'var t=T();tcXd="";if(b.dataset.xs){',
           'var t=T();tcXd="";if(b.dataset.xt){tcM+= +b.dataset.xt;var y1=scrollY;render();scrollTo(0,y1);var g=document.querySelector(\'.tcst [data-xt="\'+b.dataset.xt+\'"]:not([disabled])\');if(g)g.focus();return}if(b.dataset.xs){')
h = rep(h, 'p=k==="chairs"?tcN*5:8;', 'p=k==="chairs"?tcN*5:tcM/15*4;')
h = rep(h, '}else t.mins=90;', '}else{tcMadd=tcM;t.mins=Math.min(120,(t.mins||60)+tcM);tcM=30}')
h = rep(h, '.facts2 .tcst b{min-width:22px;', '.facts2 .tcin span,.facts2 .tcrow span,.facts2 .tcxd span,.facts2 .tcxc span{display:inline!important;margin:0!important;color:inherit;font-size:inherit;line-height:inherit}.facts2 .tcxc .tcrow{display:flex!important;gap:10px}.facts2 .tcrow .tcst{display:inline-flex!important}.facts2 .tcpr,.facts2 .tcpr span{color:#E8C468!important}.facts2 .tcxy span{color:#0E1430!important}.facts2 .tcst b{min-width:22px;white-space:nowrap;padding:0 4px;')
k = h.find('window.TCI18N_DICT={') + len('window.TCI18N_DICT={')
h = h[:k] + ''.join(json.dumps(en, ensure_ascii=False) + ':' + json.dumps([it, es, el], ensure_ascii=False) + ',' for en, it, es, el in NEW if json.dumps(en, ensure_ascii=False) + ':' not in h) + h[k:]
open(F, 'w', encoding='utf8').write(h)
d = os.path.join(ROOT, 'i18n/dict-el.txt'); t = open(d, encoding='utf8').read()
for en, it, es, el in NEW:
    if ('\n' + en + '|') not in t: t = t.rstrip('\n') + '\n' + en + '|' + el + '\n'
open(d, 'w', encoding='utf8').write(t); print('done')
