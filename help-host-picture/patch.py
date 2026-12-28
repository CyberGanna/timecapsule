#!/usr/bin/env python3
"""FAQ and Guides after Host a table changed (2026-12-28, PRs #708 to #714) and the Live Table got a join sound (PR #704):
- Host a table starts with the topic; the table gets a picture for its topic, See all picks another, Use my own adds yours;
- new FAQ questions: the table picture, and the host's Join sound switch.
Idempotent. Run after help-report/ and the other help patches, before lang-dormant/ and fouc/.
Greek is paused: the Greek slot of new entries holds the English text."""
import os, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# old text, (new EN, IT, ES)
REP = [
 # Guides, Hosting a table, step 1
 ("<h2>Pick a question</h2>",
  ("<h2>Pick a topic and a question</h2>", "<h2>Scegli un tema e una domanda</h2>", "<h2>Elige un tema y una pregunta</h2>")),
 ("Choose Host a table, pick a topic and write what you want to discuss. Open, short questions work best, because nobody can answer them alone.",
  ("Choose Host a table and pick a topic first. Your table gets a picture that fits the topic: choose See all to pick another, or Use my own to add yours. Then write what you want to discuss. Open, short questions work best, because nobody can answer them alone.",
   "Scegli Ospita un tavolo e per prima cosa scegli un tema. Il tavolo riceve un'immagine adatta al tema: scegli Vedi tutte per sceglierne un'altra, o Usa la mia per aggiungere la tua. Poi scrivi di cosa vuoi parlare. Funzionano meglio le domande brevi e aperte, perché nessuno può rispondere da solo.",
   "Elige Organiza una mesa y primero escoge un tema. La mesa recibe una imagen acorde con el tema: elige Ver todas para escoger otra, o Usar la mía para añadir la tuya. Luego escribe de qué quieres hablar. Funcionan mejor las preguntas breves y abiertas, porque nadie puede responderlas solo.")),
 # FAQ, How do I host a table?
 ('Choose Host a table at the top of the page, write your question and choose Host it now. Your table opens straight away. To set a day and time instead, choose Plan it for later. The guide Hosting a table walks you through it.',
  ('Choose Host a table at the top of the page, pick a topic, write your question and choose Host it now. Your table opens straight away. To set a day and time instead, choose Plan it for later. The guide Hosting a table walks you through it.',
   'Scegli Ospita un tavolo in alto nella pagina, scegli un tema, scrivi la tua domanda e scegli Ospitalo ora. Il tavolo si apre subito. Per fissare giorno e ora scegli Programmalo per dopo. La guida Ospitare un tavolo ti accompagna passo per passo.',
   'Elige Organiza una mesa arriba en la página, escoge un tema, escribe tu pregunta y elige Organízala ahora. La mesa se abre enseguida. Para fijar día y hora elige Planéala para más tarde. La guía Organizar una mesa te acompaña paso a paso.')),
]
# new FAQ questions: (placed before this question, [(question, answer)])
QA = [
 ('<summary><span>Can I host a private table?</span>', [
  (("Can I choose the picture of my table?", "Posso scegliere l'immagine del mio tavolo?", "¿Puedo elegir la imagen de mi mesa?"),
   ("Yes. When you pick a topic, your table gets a picture that fits it. Choose See all to pick another one for that topic, or Use my own to add your picture.",
    "Sì. Quando scegli un tema, il tavolo riceve un'immagine adatta. Scegli Vedi tutte per sceglierne un'altra per quel tema, o Usa la mia per aggiungere la tua immagine.",
    "Sí. Cuando escoges un tema, la mesa recibe una imagen acorde. Elige Ver todas para escoger otra de ese tema, o Usar la mía para añadir tu imagen.")),
 ]),
 ('<summary><span>Can I try hosting first?</span>', [
  (("Can I turn off the sound when someone joins?", "Posso disattivare il suono quando qualcuno entra?", "¿Puedo desactivar el sonido cuando alguien entra?"),
   ("Yes. A soft sound plays when someone joins a table. If you host, open People and turn off Join sound. It goes quiet for everyone at the table.",
    "Sì. Quando qualcuno entra in un tavolo si sente un suono leggero. Se ospiti, apri Persone e disattiva Suono d'ingresso. Diventa silenzioso per tutti al tavolo.",
    "Sí. Cuando alguien entra en una mesa suena un sonido suave. Si organizas, abre Personas y desactiva Sonido de entrada. Queda en silencio para todos en la mesa.")),
 ]),
]
def bare(t): return t[4:-5] if t.startswith("<h2>") else t
WORDS_ = [tuple(bare(x) for x in n) for _, n in REP] + [x for _, qas in QA for qa in qas for x in qa]

def split_dict(h):  # page text without the dictionary, so old keys stay untouched
    k = h.find('window.TCI18N_DICT={')
    if k < 0: return h, '', ''
    e = h.find('</script>', k)
    return h[:k], h[k:e], h[e:]

def content(h):
    for a, n in REP: h = h.replace(a, n[0])
    for at, qas in QA:
        if at in h and qas[0][0][0] not in h:
            i = h.rindex(' <details', 0, h.index(at))
            h = h[:i] + ''.join(' <details><!--tc-helphostpic--><summary><span>%s</span><svg><use href="#i-plus"/></svg></summary><p>%s</p></details>\n' % (q[0], a[0]) for q, a in qas) + h[i:]
    return h

for f in ['help/faq-body.html', 'help/guides-body.html', 'help/timecapsule-faq.html', 'help/timecapsule-guides.html', 'legal/guides-live.html']:
    p = os.path.join(ROOT, f)
    if not os.path.exists(p): continue
    h = o = open(p, encoding='utf8').read()
    a, d, z = split_dict(h); a, z = content(a), content(z)
    if d:
        head = 'window.TCI18N_DICT={'
        add = ''.join(json.dumps(w[0]) + ':' + json.dumps([w[1], w[2], w[0]], ensure_ascii=False) + ',' for w in WORDS_ if json.dumps(w[0]) + ':' not in d)
        d = head + add + d[len(head):]
    h = a + d + z
    if h != o: open(p, 'w', encoding='utf8').write(h); print('patched', f)
p = os.path.join(ROOT, 'help/dict-help.txt'); h = o = open(p, encoding='utf8').read()
for w in WORDS_:
    if ('\n' + w[0] + '|') not in h: h = h.rstrip('\n') + '\n' + '|'.join(w) + '\n'
if h != o: open(p, 'w', encoding='utf8').write(h); print('patched help/dict-help.txt')
