"""Table page: clearer chair stepper (Gabriele 2026-11-29 "the reading is confusing").
Row 1: "Extra chairs  [− 2 +]  10 TimeCoins". Row 2: [Add 2 chairs] [Cancel].
Run after table-extras/patch_stepper.py. Idempotent (marker tc-xstep2).
"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = os.path.join(ROOT, 'table-detail/timecapsule-table.html')
NEW = [("Extra chairs", "Posti in più", "Sillas extra", "Επιπλέον καρέκλες")]
h = open(F, encoding='utf8').read()
if 'tc-xstep2' in h: print('already applied'); sys.exit()
old = """    return '<span class="tcxc"><span class="tcst"><button type="button" data-xs="-1" aria-label="Fewer chairs"'+(tcN<=1?" disabled":"")+'>−</button><b data-noi18n>'+tcN+'</b><button type="button" data-xs="1" aria-label="More chairs"'+(tcN>=mx?" disabled":"")+'>+</button></span><span>'+(tcN===1?"chair":"chairs")+'</span> <button type="button" class="tcxy" data-xy="chairs"><span>Add</span> · <span data-noi18n>'+(tcN*5)+'</span> TimeCoins</button><button type="button" class="tcxn" data-xn="1">Cancel</button></span>'}"""
new = """    /*tc-xstep2*/return '<span class="tcxc tcx2"><span class="tcrow"><span>Extra chairs</span><span class="tcst"><button type="button" data-xs="-1" aria-label="Fewer chairs"'+(tcN<=1?" disabled":"")+'>−</button><b data-noi18n>'+tcN+'</b><button type="button" data-xs="1" aria-label="More chairs"'+(tcN>=mx?" disabled":"")+'>+</button></span><span class="tcpr"><span data-noi18n>'+(tcN*5)+'</span> TimeCoins</span></span><span class="tcrow"><button type="button" class="tcxy" data-xy="chairs"><span>Add</span> <span data-noi18n>'+tcN+'</span> <span>'+(tcN===1?"chair":"chairs")+'</span></button><button type="button" class="tcxn" data-xn="1">Cancel</button></span></span>'}"""
if h.count(old) != 1: sys.exit('anchor %d' % h.count(old))
h = h.replace(old, new)
h = h.replace('<style id="tc-extras-css">', '<style id="tc-extras-css">.facts2 .tcx2{flex-direction:column;align-items:flex-start!important;gap:10px!important}.facts2 .tcrow{display:flex;align-items:center;gap:10px;flex-wrap:wrap}.facts2 .tcpr{color:#E8C468;font-weight:500}', 1)
k = h.find('window.TCI18N_DICT={') + len('window.TCI18N_DICT={')
h = h[:k] + ''.join(json.dumps(en, ensure_ascii=False) + ':' + json.dumps([it, es, el], ensure_ascii=False) + ',' for en, it, es, el in NEW if json.dumps(en, ensure_ascii=False) + ':' not in h) + h[k:]
open(F, 'w', encoding='utf8').write(h)
d = os.path.join(ROOT, 'i18n/dict-el.txt'); t = open(d, encoding='utf8').read()
for en, it, es, el in NEW:
    if ('\n' + en + '|') not in t: t = t.rstrip('\n') + '\n' + en + '|' + el + '\n'
open(d, 'w', encoding='utf8').write(t); print('done')
