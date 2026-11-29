"""Table page extras: not enough TimeCoins (Gabriele 2026-11-29).
Clicking "Add more chairs"/"Add more time" without enough coins for the smallest step shows
"You don't have enough TimeCoins." with a link to the TimeCoins page. The stepper never goes above what you can pay.
Run after patch_time.py. Idempotent (marker tc-xnocoin).
"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = os.path.join(ROOT, 'table-detail/timecapsule-table.html')
NEW = [("You don't have enough TimeCoins.", "Non hai abbastanza TimeCoins.", "No tienes suficientes TimeCoins.", "Δεν έχεις αρκετά TimeCoins."),
       ("See your TimeCoins", "Vedi i tuoi TimeCoins", "Ver tus TimeCoins", "Δες τα TimeCoins σου")]
def rep(h, old, new):
    if h.count(old) != 1: sys.exit('anchor %d: %r' % (h.count(old), old[:80]))
    return h.replace(old, new)
h = open(F, encoding='utf8').read()
if 'tc-xnocoin' in h: print('already applied'); sys.exit()
h = rep(h, 'function tcX(k,t){', '''function tcX(k,t){
  /*tc-xnocoin*/if(tcXno===k)return '<span class="tcxd tcno"><span>You don\\'t have enough TimeCoins.</span> <a href="../timecoins/timecapsule-timecoins.html" target="_top">See your TimeCoins</a></span>';''')
h = rep(h, 'var mm=120-(t.mins||60);if(mm<=0)return "";', 'var mm=120-(t.mins||60);if(mm<=0)return "";mm=Math.min(mm,Math.floor(tcCoins/4)*15);if(mm<15)mm=15;')
h = rep(h, 'var mx=12-t.seats;if(mx<=0)return "";', 'var mx=12-t.seats;if(mx<=0)return "";mx=Math.max(1,Math.min(mx,Math.floor(tcCoins/5)));')
h = rep(h, 'var tcM=30,', 'var tcXno="",tcM=30,')
h = rep(h, 'if(b.dataset.x)tcXo=b.dataset.x;', 'tcXno="";if(b.dataset.x){if(tcCoins<(b.dataset.x==="chairs"?5:4)){tcXno=b.dataset.x;tcXo=""}else tcXo=b.dataset.x}')
h = rep(h, '<style id="tc-extras-css">', '<style id="tc-extras-css">.facts2 .tcno{color:#E8C468!important}.facts2 .tcno span{color:#E8C468!important}.facts2 .tcno a{color:#17C3C8;text-decoration:underline;text-underline-offset:3px;margin-left:4px}')
k = h.find('window.TCI18N_DICT={') + len('window.TCI18N_DICT={')
h = h[:k] + ''.join(json.dumps(en, ensure_ascii=False) + ':' + json.dumps([it, es, el], ensure_ascii=False) + ',' for en, it, es, el in NEW if json.dumps(en, ensure_ascii=False) + ':' not in h) + h[k:]
open(F, 'w', encoding='utf8').write(h)
d = os.path.join(ROOT, 'i18n/dict-el.txt'); t = open(d, encoding='utf8').read()
for en, it, es, el in NEW:
    if ('\n' + en + '|') not in t: t = t.rstrip('\n') + '\n' + en + '|' + el + '\n'
open(d, 'w', encoding='utf8').write(t); print('done')
