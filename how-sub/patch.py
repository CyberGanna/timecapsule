#!/usr/bin/env python3
"""Landing How it works subtitle gets a second line (Gabriele 2026-11-30). Idempotent."""
import json, re, pathlib
R = pathlib.Path(__file__).resolve().parent.parent; L = R / 'landing'
A = 'No feeds, no algorithms. Just people, live.'
N = 'Find your table. Talk, exchange ideas, brainstorm and discover different perspectives.'
T = ["Trova il tuo tavolo. Parla, scambia idee, fai brainstorming e scopri punti di vista diversi.",
     "Encuentra tu mesa. Habla, intercambia ideas, haz lluvia de ideas y descubre perspectivas diferentes.",
     "Βρες το τραπέζι σου. Μίλα, αντάλλαξε ιδέες, κάνε brainstorming και ανακάλυψε διαφορετικές οπτικές."]
for f in ['body.html', 'timecapsule-landing.html', 'timecapsule-landing-artifact.html']:
    p = L / f; s = p.read_text(encoding='utf-8'); o = s
    s = s.replace('<p class="sub">' + A + '</p>', '<p class="sub">' + A + '<br>' + N + '</p>')
    m = re.search(r'window\.TCI18N_DICT=(\{.*?\});\n', s, re.S)
    if m and f != 'body.html' and N not in m.group(1):
        D = json.loads(m.group(1).replace('<\\/', '</')); D[N] = T
        s = s[:m.start(1)] + json.dumps(D, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + s[m.end(1):]
    if s != o: p.write_text(s, encoding='utf-8'); print('patched', f)
for p, row in [(L / 'dict-landing.txt', f'{N}|{T[0]}|{T[1]}'), (R / 'i18n/dict-el.txt', f'{N}|{T[2]}')]:
    s = p.read_text(encoding='utf-8')
    if '\n' + N + '|' not in s: p.write_text(s.rstrip('\n') + '\n' + row + '\n', encoding='utf-8'); print('dict +', p.name)
