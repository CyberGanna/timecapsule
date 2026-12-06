#!/usr/bin/env python3
"""Landing How it works step "Keep the conversation going" -> "Keep ideas alive" (Gabriele 2026-12-06), new body text.
Landing only; other pages keep "Keep the conversation going". Run after landing-coins-step (before fouc/). Idempotent."""
import json, re, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
L = R / 'landing'
C = [
("Keep the conversation going",
 "Keep ideas alive",
 "Mantieni vive le idee",
 "Mantén vivas las ideas",
 "Κράτα τις ιδέες ζωντανές"),
("Revisit what was said, line by line, or start another round on the same topic.",
 "Revisit what was said, reflect on it, and take the conversation somewhere new.",
 "Rileggi ciò che è stato detto, riflettici e porta la conversazione verso nuove strade.",
 "Repasa lo que se dijo, reflexiona sobre ello y lleva la conversación a un lugar nuevo.",
 "Ξαναδές τι ειπώθηκε, σκέψου το και πήγαινε τη συζήτηση κάπου καινούργια."),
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
