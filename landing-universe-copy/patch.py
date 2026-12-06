#!/usr/bin/env python3
"""Landing "Everyone carries a small universe" section: intro and point texts, final wording of Gabriele 2026-12-06 (also converts the earlier same-day wordings).
Run after landing-coin-icon (before fouc/). Idempotent."""
import json, re, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
L = R / 'landing'
C = [
('The books and films you love say something about you. Add your favourites to your profile and discover people who share your interests, or who introduce you to something new.', 'Add the books and films you love to your profile. Let them offer a glimpse into who you are.', 'Aggiungi al tuo profilo i libri e i film che ami. Lascia che offrano uno sguardo su chi sei.', 'Añade a tu perfil los libros y las películas que te encantan. Deja que ofrezcan un vistazo de quién eres.', 'Πρόσθεσε στο προφίλ σου τα βιβλία και τις ταινίες που αγαπάς. Άφησέ τα να δείξουν λίγο από το ποιος είσαι.'),
('Add to your profile the books and films you love. Discover people who share your interests, or introduce you to something new.', 'Add the books and films you love to your profile. Let them offer a glimpse into who you are.', 'Aggiungi al tuo profilo i libri e i film che ami. Lascia che offrano uno sguardo su chi sei.', 'Añade a tu perfil los libros y las películas que te encantan. Deja que ofrezcan un vistazo de quién eres.', 'Πρόσθεσε στο προφίλ σου τα βιβλία και τις ταινίες που αγαπάς. Άφησέ τα να δείξουν λίγο από το ποιος είσαι.'),
('Your favourite books and films become part of your profile.', 'Show others the stories, ideas and worlds that have shaped you.', 'Mostra agli altri le storie, le idee e i mondi che ti hanno formato.', 'Muestra a los demás las historias, las ideas y los mundos que te han marcado.', 'Δείξε στους άλλους τις ιστορίες, τις ιδέες και τους κόσμους που σε διαμόρφωσαν.'),
('Add your favourite books and films to your profile. Let others discover what inspires you.', 'Show others the stories, ideas and worlds that have shaped you.', 'Mostra agli altri le storie, le idee e i mondi che ti hanno formato.', 'Muestra a los demás las historias, las ideas y los mundos que te han marcado.', 'Δείξε στους άλλους τις ιστορίες, τις ιδέες και τους κόσμους που σε διαμόρφωσαν.'),
('Find people whose interests overlap with yours, and discover new perspectives along the way.', 'Connect through shared interests, and discover new ones through others.', 'Entra in contatto grazie a interessi comuni e scoprine di nuovi attraverso gli altri.', 'Conecta a través de intereses comunes y descubre otros nuevos gracias a los demás.', 'Συνδέσου μέσα από κοινά ενδιαφέροντα και ανακάλυψε καινούργια μέσα από τους άλλους.'),
("Connect through shared interests, and discover something new through someone else's universe.", 'Connect through shared interests, and discover new ones through others.', 'Entra in contatto grazie a interessi comuni e scoprine di nuovi attraverso gli altri.', 'Conecta a través de intereses comunes y descubre otros nuevos gracias a los demás.', 'Συνδέσου μέσα από κοινά ενδιαφέροντα και ανακάλυψε καινούργια μέσα από τους άλλους.'),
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
    add = ''.join(dict.fromkeys(row(c) + '\n' for c in C if c[1] not in have))
    if add: p.write_text(s.rstrip('\n') + '\n' + add, encoding='utf-8'); print('dict +', p.name)
