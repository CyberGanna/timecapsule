#!/usr/bin/env python3
"""Find a table sub = Gabriele's exact wording (2026-12-13, 9:34 PM ET).
Landing says early that tables are on video (Gabriele 2026-12-13: the home page never said it).
Find a table sub and the first How it works step. Hero line unchanged on purpose.
Greek is paused: the Greek entry reuses the earlier Greek text.
Run after landing-join-step (before fouc/). Idempotent."""
import json, re, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
L = R / 'landing'
PREV = "Each table is a small group of people talking face to face on video about one topic. Pick a topic, see who is talking right now, or save a chair for later."
C = [
("Each table is a small group of people talking about one topic. Pick a topic, see who is talking right now, or save a chair for later.",
 "Each table is a small group of people having a live, face-to-face video conversation about one topic. Pick a topic, see who's talking right now, or save a chair for later.",
 "Ogni tavolo è un piccolo gruppo di persone in una conversazione video dal vivo, faccia a faccia, su un solo tema. Scegli un tema, guarda chi sta parlando ora, o tieni un posto per dopo.",
 "Cada mesa es un grupo pequeño de personas en una conversación por vídeo en directo, cara a cara, sobre un solo tema. Elige un tema, mira quién está hablando ahora, o reserva un sitio para luego."),
("One click can open a world of ideas, encounters and possibilities.",
 "Sit at a table, face to face on video. One click can open a world of ideas, encounters and possibilities.",
 "Siediti a un tavolo, faccia a faccia, in video. Un clic può aprire un mondo di idee, incontri e possibilità.",
 "Siéntate a una mesa, cara a cara, por vídeo. Un clic puede abrir un mundo de ideas, encuentros y posibilidades."),
]
for f in ['body.html', 'timecapsule-landing.html', 'timecapsule-landing-artifact.html']:
    p = L / f; s = p.read_text(encoding='utf-8'); o = s
    for old, new, *_ in C:
        s = s.replace('>' + old + '<', '>' + new + '<')
    s = s.replace('>' + PREV + '<', '>' + C[0][1] + '<')
    m = re.search(r'window\.TCI18N_DICT=(\{.*?\});\n', s, re.S)
    if m and f != 'body.html':
        D = json.loads(m.group(1).replace('<\\/', '</'))
        for old, new, it, es in C:
            if new not in D: D[new] = [it, es, (D.get(old) or [None, None, None])[2]]
        js = json.dumps(D, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
        s = s[:m.start(1)] + js + s[m.end(1):]
    if s != o: p.write_text(s, encoding='utf-8'); print('patched', f)
    else: print('unchanged', f)
p = L / 'dict-landing.txt'
s = p.read_text(encoding='utf-8'); have = {l.split('|')[0] for l in s.splitlines()}
add = ''.join(f'{c[1]}|{c[2]}|{c[3]}\n' for c in C if c[1] not in have)
if add: p.write_text(s.rstrip('\n') + '\n' + add, encoding='utf-8'); print('dict +', p.name)
