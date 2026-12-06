#!/usr/bin/env python3
"""Landing "How it works" sub (Gabriele 2026-12-06): adds "You never know what an idea might become when people come together."
Run after landing-trust-grows (before fouc/). Idempotent."""
import json, re, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
L = R / 'landing'
C = [
("Find your table. Talk, exchange ideas, brainstorm and discover different perspectives.",
 "Find your table. Talk, exchange ideas, brainstorm and discover different perspectives. You never know what an idea might become when people come together.",
 "Trova il tuo tavolo. Parla, scambia idee, fai brainstorming e scopri punti di vista diversi. Non sai mai cosa può diventare un'idea quando le persone si incontrano.",
 "Encuentra tu mesa. Habla, intercambia ideas, haz lluvia de ideas y descubre perspectivas diferentes. Nunca sabes en qué puede convertirse una idea cuando las personas se juntan.",
 "Βρες το τραπέζι σου. Μίλα, αντάλλαξε ιδέες, κάνε brainstorming και ανακάλυψε διαφορετικές οπτικές. Ποτέ δεν ξέρεις τι μπορεί να γίνει μια ιδέα όταν οι άνθρωποι βρίσκονται μαζί."),
]
for f in ['body.html', 'timecapsule-landing.html', 'timecapsule-landing-artifact.html']:
    p = L / f; s = p.read_text(encoding='utf-8'); o = s
    for old, new, *_ in C:
        s = s.replace('>' + old + '<', '>' + new + '<')
    m = re.search(r'window\.TCI18N_DICT=(\{.*?\});\n', s, re.S)
    if m and f != 'body.html':
        D = json.loads(m.group(1).replace('<\\/', '</'))
        for old, new, it, es, el in C: D[new] = [it, es, el]
        js = json.dumps(D, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
        s = s[:m.start(1)] + js + s[m.end(1):]
    if s != o: p.write_text(s, encoding='utf-8'); print('patched', f)
for p, row in [(L / 'dict-landing.txt', lambda c: f'{c[1]}|{c[2]}|{c[3]}'), (R / 'i18n/dict-el.txt', lambda c: f'{c[1]}|{c[4]}')]:
    s = p.read_text(encoding='utf-8'); have = {l.split('|')[0] for l in s.splitlines()}
    add = ''.join(row(c) + '\n' for c in C if c[1] not in have)
    if add: p.write_text(s.rstrip('\n') + '\n' + add, encoding='utf-8'); print('dict +', p.name)
