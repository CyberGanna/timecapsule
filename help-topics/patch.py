#!/usr/bin/env python3
"""FAQ and Guides name the 15 table topics (Gabriele 2026-12-28: "Update everything with new topics, also FAQ and Guides").
- FAQ: new question "Which topics can a table be about?" before the picture question;
- Guides, Hosting a table, step 1: names three of the topics as examples.
When the topic list changes, change TOPICS here and re-run. Idempotent. Run after help-host-picture/, before lang-dormant/ and fouc/.
Greek is paused: the Greek slot of new entries holds the English text."""
import os, json, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOPICS = ["Philosophy", "Religion", "Home", "Craft", "Travel", "Science & Tech", "History", "Society", "Wellbeing", "Books & Films",
          "Work & Money", "Languages", "Sport", "Art & Design", "Music"]
IT = ["Filosofia", "Religione", "Casa", "Artigianato", "Viaggi", "Scienza e tecnologia", "Storia", "Società", "Benessere", "Libri e film",
      "Lavoro e denaro", "Lingue", "Sport", "Arte e design", "Musica"]
ES = ["Filosofía", "Religión", "Hogar", "Artesanía", "Viajes", "Ciencia y tecnología", "Historia", "Sociedad", "Bienestar", "Libros y películas",
      "Trabajo y dinero", "Idiomas", "Deporte", "Arte y diseño", "Música"]
def lst(a, word): return ", ".join(a[:-1]) + " " + word + " " + a[-1]
MARK = "<!--tc-helptopics-->"
Q = ("Which topics can a table be about?", "Di quali temi può parlare un tavolo?", "¿De qué temas puede tratar una mesa?")
A = ("There are %d topics: %s. Every table has one topic, and you choose it when you host." % (len(TOPICS), lst(TOPICS, "and")),
     "Ci sono %d temi: %s. Ogni tavolo ha un tema, e lo scegli quando ospiti." % (len(IT), lst(IT, "e")),
     "Hay %d temas: %s. Cada mesa tiene un tema, y lo eliges cuando organizas." % (len(ES), lst(ES, "y")))
BEFORE = '<summary><span>Can I choose the picture of my table?</span>'
G_OLD = "Choose Host a table and pick a topic first. Your table gets a picture"
G_NEW = ("Choose Host a table and pick a topic first, such as Science & Tech, Art & Design or Work & Money. Your table gets a picture",
         "Scegli Ospita un tavolo e per prima cosa scegli un tema, come Scienza e tecnologia, Arte e design o Lavoro e denaro. Il tavolo riceve un'immagine",
         "Elige Organiza una mesa y primero escoge un tema, como Ciencia y tecnología, Arte y diseño o Trabajo y dinero. La mesa recibe una imagen")
G_OLD_IT = "Scegli Ospita un tavolo e per prima cosa scegli un tema. Il tavolo riceve un'immagine"
G_OLD_ES = "Elige Organiza una mesa y primero escoge un tema. La mesa recibe una imagen"

def split_dict(h):
    k = h.find('window.TCI18N_DICT={')
    if k < 0: return h, '', ''
    e = h.find('</script>', k)
    return h[:k], h[k:e], h[e:]

def content(h):
    h = h.replace(G_OLD, html.escape(G_NEW[0], quote=False))
    # an older answer of this patch is replaced, so the list follows TOPICS
    a = h.find('<details>' + MARK)
    while a >= 0:
        b = h.index('</details>', a) + len('</details>\n'); h = h[:a].rstrip(' ') + h[b:]; a = h.find('<details>' + MARK)
    if BEFORE in h:
        i = h.rindex(' <details', 0, h.index(BEFORE))
        h = h[:i] + ' <details>%s<summary><span>%s</span><svg><use href="#i-plus"/></svg></summary><p>%s</p></details>\n' % (MARK, Q[0], html.escape(A[0], quote=False)) + h[i:]
    return h

def dictionary(d):
    # the Guides paragraph is one dictionary entry: its key and translations take the example topics too
    d = d.replace(G_OLD, G_NEW[0]).replace(G_OLD_IT, G_NEW[1]).replace(G_OLD_ES, G_NEW[2])
    head = 'window.TCI18N_DICT={'
    for w in (Q, A):
        if json.dumps(w[0]) + ':' not in d: d = head + json.dumps(w[0]) + ':' + json.dumps([w[1], w[2], w[0]], ensure_ascii=False) + ',' + d[len(head):]
    return d

for f in ['help/faq-body.html', 'help/guides-body.html', 'help/timecapsule-faq.html', 'help/timecapsule-guides.html', 'legal/guides-live.html']:
    p = os.path.join(ROOT, f)
    if not os.path.exists(p): continue
    h = o = open(p, encoding='utf8').read()
    a, d, z = split_dict(h); a, z = content(a), content(z)
    if d: d = dictionary(d)
    h = a + d + z
    if h != o: open(p, 'w', encoding='utf8').write(h); print('patched', f)
p = os.path.join(ROOT, 'help/dict-help.txt'); h = o = open(p, encoding='utf8').read()
h = h.replace(G_OLD, G_NEW[0]).replace(G_OLD_IT, G_NEW[1]).replace(G_OLD_ES, G_NEW[2])
for w in (Q, A):
    if ('\n' + w[0] + '|') not in h: h = h.rstrip('\n') + '\n' + '|'.join(w) + '\n'
if h != o: open(p, 'w', encoding='utf8').write(h); print('patched help/dict-help.txt')
