"""After the table (host): remove the "Who can read it" choice.
Who can read a saved Conversation now follows the table type:
Open table -> everyone (on the host's profile), Private table -> only the people who sat at it.
Idempotent (marker 'tc-visline'). Run after appear/patch.py when rebuilding library/timecapsule-library.html.
"""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = os.path.join(ROOT, 'library/timecapsule-library.html')
NEW = [
 ("Open table, so everyone can read it in Conversations. Others can ask to join the next round.",
  "Tavolo aperto, quindi tutti possono leggerla in Conversazioni. Altri possono chiedere di unirsi al prossimo giro.",
  "Mesa abierta, así que todos pueden leerla en Conversaciones. Otras personas pueden pedir unirse a la próxima ronda.",
  "Ανοιχτό τραπέζι, οπότε όλοι μπορούν να τη διαβάσουν στις Συζητήσεις. Άλλοι μπορούν να ζητήσουν να συμμετάσχουν στον επόμενο γύρο."),
]
h = open(F, encoding='utf8').read()
if 'tc-visline' in h:
    print('already applied'); sys.exit()
m = re.search(r'\n\s*<div class="sec">\s*<h2>Who can read it</h2>.*?</div>\s*</div>', h, re.S)
if not m: sys.exit('section not found')
line = '\n      <p class="subnote visline" data-k="tc-visline" style="margin:4px 0 0">' + NEW[0][0] + '</p>'
h = h[:m.start()] + line + h[m.end():]
k = h.find('window.TCI18N_DICT={') + len('window.TCI18N_DICT={')
h = h[:k] + ''.join(json.dumps(en, ensure_ascii=False) + ':' + json.dumps([it, es, el], ensure_ascii=False) + ',' for en, it, es, el in NEW) + h[k:]
open(F, 'w', encoding='utf8').write(h)
d = os.path.join(ROOT, 'i18n/dict-el.txt'); t = open(d, encoding='utf8').read()
for en, it, es, el in NEW:
    if (en + '|') not in t: t = t.rstrip('\n') + '\n' + en + '|' + el + '\n'
open(d, 'w', encoding='utf8').write(t)
print('done')
