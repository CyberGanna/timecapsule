#!/usr/bin/env python3
"""Landing "Trust that grows" pillar (Gabriele 2026-12-06): "again and again" read as negative; new body text.
Run after landing-copy-v3 (before fouc/). Idempotent."""
import json, re, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
L = R / 'landing'
C = [
("Sit with the same people again and again. Trust, relationships and ideas take shape over time.",
 "Meet people, discover shared interests and build relationships over time.",
 "Incontra persone, scopri interessi comuni e costruisci relazioni nel tempo.",
 "Conoce a personas, descubre intereses comunes y construye relaciones con el tiempo.",
 "Γνώρισε ανθρώπους, ανακάλυψε κοινά ενδιαφέροντα και χτίσε σχέσεις με τον καιρό."),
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
