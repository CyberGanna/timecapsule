"""Table page (host): "Add more chairs" always shows while the table has fewer than 12 chairs (Gabriele 2026-12-24).
Before, a table with fewer than 8 chairs showed no link at all (edit-table/ hid it: the first 8 are set in Edit table).
Now the link stays. Chairs up to 8 are free and the stepper says "Free"; from the 9th they cost 5 TimeCoins each.
"You don't have enough TimeCoins." still appears only after a tap, and only when the next chair has to be paid.
Run after patch_nocoins.py and edit-table/patch.py. Idempotent (marker tc-xfree8)."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = os.path.join(ROOT, 'table-detail/timecapsule-table.html')
def rep(h, old, new):
    if h.count(old) != 1: sys.exit('anchor %d: %r' % (h.count(old), old[:80]))
    return h.replace(old, new)
h = open(F, encoding='utf8').read()
if 'tc-xfree8' in h: print('already applied'); sys.exit()
h = rep(h, 'if(k==="chairs"&&t.seats<8)return "";/*tc-edittable: the first 8 chairs are free, set in Edit table*/', '/*tc-xfree8: the link stays below 8 chairs; those chairs are free*/')
h = rep(h, 'function tcX(k,t){', 'function tcFree(t){return Math.max(0,8-t.seats)}function tcCost(t,n){return Math.max(0,n-tcFree(t))*5}\nfunction tcX(k,t){')
h = rep(h, 'mx=Math.max(1,Math.min(mx,Math.floor(tcCoins/5)));', 'mx=Math.max(1,Math.min(mx,tcFree(t)+Math.floor(tcCoins/5)));')
h = rep(h, '''<span class="tcpr"><span data-noi18n>'+(tcN*5)+'</span> TimeCoins</span></span><span class="tcrow"><button type="button" class="tcxy" data-xy="chairs">''',
           '''<span class="tcpr">'+(tcCost(t,tcN)?'<span data-noi18n>'+tcCost(t,tcN)+'</span> TimeCoins':'<span>Free</span>')+'</span></span><span class="tcrow"><button type="button" class="tcxy" data-xy="chairs">''')
h = rep(h, 'if(tcCoins<(b.dataset.x==="chairs"?5:4))', 'if(tcCoins<(b.dataset.x==="chairs"?(tcFree(t)?0:5):4))')
h = rep(h, 'p=k==="chairs"?tcN*5:tcM/15*4;', 'p=k==="chairs"?tcCost(t,tcN):tcM/15*4;')
if '"Free":' not in h:
    k = h.find('window.TCI18N_DICT={') + len('window.TCI18N_DICT={')
    h = h[:k] + '"Free":' + json.dumps(["Gratis", "Gratis", "Free"]) + ',' + h[k:]
open(F, 'w', encoding='utf8').write(h); print('done')
