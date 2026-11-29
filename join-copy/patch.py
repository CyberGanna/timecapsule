"""Saved Conversation (host view): clearer copy for people asking to join the next round.
Idempotent. Run when rebuilding library/timecapsule-library.html (after appear/ and vis-follows/).
"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = os.path.join(ROOT, 'library/timecapsule-library.html')
CH = [
 ("Asking to join", "Want a seat next round",
  "Vogliono un posto al prossimo giro", "Quieren un lugar en la próxima ronda", "Θέλουν θέση στον επόμενο γύρο"),
 ("People who weren't at the table. You decide who sits down next time.",
  "They read this Conversation and would like to join it. You choose who's invited.",
  "Hanno letto questa Conversazione e vorrebbero partecipare. Scegli tu chi invitare.",
  "Leyeron esta Conversación y les gustaría unirse. Tú eliges a quién invitar.",
  "Διάβασαν αυτή τη Συζήτηση και θα ήθελαν να συμμετάσχουν. Εσύ επιλέγεις ποιον θα προσκαλέσεις."),
]
h = open(F, encoding='utf8').read()
if CH[0][1] in h:
    print('already applied'); sys.exit()
h = h.replace('<h3>' + CH[0][0] + ' <span id="reqN"', '<h3>' + CH[0][1] + ' <span id="reqN"', 1)
h = h.replace('>' + CH[1][0] + '</p>', '>' + CH[1][1] + '</p>', 1)
k = h.find('window.TCI18N_DICT={') + len('window.TCI18N_DICT={')
h = h[:k] + ''.join(json.dumps(n, ensure_ascii=False) + ':' + json.dumps([it, es, el], ensure_ascii=False) + ',' for o, n, it, es, el in CH) + h[k:]
open(F, 'w', encoding='utf8').write(h)
d = os.path.join(ROOT, 'i18n/dict-el.txt'); t = open(d, encoding='utf8').read()
for o, n, it, es, el in CH:
    if (n + '|') not in t: t = t.rstrip('\n') + '\n' + n + '|' + el + '\n'
open(d, 'w', encoding='utf8').write(t)
print('done')
