#!/usr/bin/env python3
"""Landing promises: box 2 = joining (first name only), box 4 = each table (name, alias or anonymous).
"Last name" instead of "surname" (Gabriele 2026-11-30). Also guidelines "someone's surname" -> "someone's last name". Idempotent."""
import json, re, pathlib, subprocess
R = pathlib.Path(__file__).resolve().parent.parent
C = [
("No surname required", "No last name required", "Il cognome non serve", "No hace falta apellido", "Δεν χρειάζεται επώνυμο"),
("Join with your first name or an alias. Share only as much about yourself as you choose.",
 "Join with just your first name. Share only as much about yourself as you choose.",
 "Entra solo con il tuo nome. Condividi di te solo quanto vuoi.",
 "Únete solo con tu nombre. Comparte de ti solo lo que quieras.",
 "Μπες μόνο με το μικρό σου όνομα. Μοιράσου για τον εαυτό σου μόνο όσα θέλεις."),
("Use your name or take part anonymously. You can change your choice at any time.",
 "At every table, use your name, an alias, or take part anonymously. You can change it any time.",
 "A ogni tavolo, usa il tuo nome, un alias, o partecipa in forma anonima. Puoi cambiarlo in qualsiasi momento.",
 "En cada mesa, usa tu nombre, un alias, o participa de forma anónima. Puedes cambiarlo cuando quieras.",
 "Σε κάθε τραπέζι, χρησιμοποίησε το όνομά σου, ένα ψευδώνυμο ή πάρε μέρος ανώνυμα. Μπορείς να το αλλάξεις όποτε θέλεις."),
]
L = R / 'landing'
for f in ['body.html', 'timecapsule-landing.html', 'timecapsule-landing-artifact.html']:
    p = L / f; s = p.read_text(encoding='utf-8'); o = s
    for old, new, *_ in C:
        s = s.replace('>' + old + '<', '>' + new + '<')
    m = re.search(r'window\.TCI18N_DICT=(\{.*?\});\n', s, re.S)
    if m and f != 'body.html':
        D = json.loads(m.group(1).replace('<\\/', '</'))
        for old, new, it, es, el in C:
            D[new] = [it, es, el]
        js = json.dumps(D, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
        s = s[:m.start(1)] + js + s[m.end(1):]
    if s != o: p.write_text(s, encoding='utf-8'); print('patched', f)
for p, row in [(L / 'dict-landing.txt', lambda c: f'{c[1]}|{c[2]}|{c[3]}'), (R / 'i18n/dict-el.txt', lambda c: f'{c[1]}|{c[4]}')]:
    s = p.read_text(encoding='utf-8'); have = {l.split('|')[0] for l in s.splitlines()}
    add = ''.join(row(c) + '\n' for c in C if c[1] not in have)
    if add: p.write_text(s.rstrip('\n') + '\n' + add, encoding='utf-8'); print('dict +', p.name)
# guidelines wording, keys and text change together so translations still match
for f in subprocess.run(['grep', '-rlI', "someone's surname\\|someone&#x27;s surname", str(R), '--include=*.html', '--include=*.txt', '--include=*.py', '--include=*.json', '--include=*.md'], capture_output=True, text=True).stdout.split():
    if '/promises-split/' in f: continue
    p = pathlib.Path(f); s = p.read_text(encoding='utf-8')
    s2 = s.replace("someone's surname", "someone's last name").replace("someone&#x27;s surname", "someone&#x27;s last name")
    if s2 != s: p.write_text(s2, encoding='utf-8'); print('wording', p.relative_to(R))
