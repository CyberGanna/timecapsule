#!/usr/bin/env python3
"""Landing "Everyone carries a small universe" section: new intro and point texts (Gabriele 2026-12-06).
Run after landing-coin-icon (before fouc/). Idempotent."""
import json, re, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
L = R / 'landing'
C = [
("The books and films you love say something about you. Add your favourites to your profile and discover people who share your interests, or who introduce you to something new.",
 "Add to your profile the books and films you love. Discover people who share your interests, or introduce you to something new.",
 "Aggiungi al tuo profilo i libri e i film che ami. Scopri persone che condividono i tuoi interessi o che ti fanno conoscere qualcosa di nuovo.",
 "Añade a tu perfil los libros y las películas que te encantan. Descubre personas que comparten tus intereses o que te muestran algo nuevo.",
 "Πρόσθεσε στο προφίλ σου τα βιβλία και τις ταινίες που αγαπάς. Ανακάλυψε ανθρώπους που μοιράζονται τα ενδιαφέροντά σου ή που σου δείχνουν κάτι καινούργιο."),
("Your favourite books and films become part of your profile.",
 "Add your favourite books and films to your profile. Let others discover what inspires you.",
 "Aggiungi al tuo profilo i tuoi libri e film preferiti. Lascia che gli altri scoprano cosa ti ispira.",
 "Añade a tu perfil tus libros y películas favoritos. Deja que los demás descubran lo que te inspira.",
 "Πρόσθεσε στο προφίλ σου τα αγαπημένα σου βιβλία και ταινίες. Άφησε τους άλλους να ανακαλύψουν τι σε εμπνέει."),
("Find people whose interests overlap with yours, and discover new perspectives along the way.",
 "Connect through shared interests, and discover something new through someone else's universe.",
 "Entra in contatto grazie a interessi comuni e scopri qualcosa di nuovo attraverso l'universo di qualcun altro.",
 "Conecta a través de intereses comunes y descubre algo nuevo a través del universo de otra persona.",
 "Συνδέσου μέσα από κοινά ενδιαφέροντα και ανακάλυψε κάτι καινούργιο μέσα από το σύμπαν κάποιου άλλου."),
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
