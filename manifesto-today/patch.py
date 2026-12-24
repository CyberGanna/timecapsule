#!/usr/bin/env python3
"""The long read says what exists and what is planned (Gabriele, 2026-12-24, after a review).

1. Home page, chapter "How to use SitDownSociety": one list becomes two, "What you can do
   today" and "Where we are going" (talks, lectures and workshops, shared projects, AI tools).
   Gregory's sentences are kept, only sorted; "Return and meet again" is added (second review,
   same day: it is one of the things that make the place different). Page A (landing/timecapsule-home.html) is frozen
   and is not touched.
2. FAQ, "What if the table says no?": nobody can preserve only their own part.

New strings EN/IT/ES (Greek paused, languages dormant).

Run from anywhere, after rebuilding the home page or the FAQ and before fouc/, then
landing-share/build.py. Idempotent:

  python3 manifesto-today/patch.py && python3 landing-share/build.py
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANDING = ["landing/body.html", "landing/timecapsule-landing.html", "landing/timecapsule-landing-artifact.html"]
FAQ = "help/timecapsule-faq.html"
DICT = "landing/dict-landing.txt"

STR = [
 ("What you can do today", "Cosa puoi fare oggi", "Lo que puedes hacer hoy"),
 ("Organise and take part in live video conversations in small groups to exchange knowledge, explore ideas and learn from one another.",
  "Organizzare e prendere parte a conversazioni in video dal vivo, in piccoli gruppi, per scambiare conoscenze, esplorare idee e imparare gli uni dagli altri.",
  "Organizar y participar en conversaciones por vídeo en directo, en grupos pequeños, para intercambiar conocimientos, explorar ideas y aprender unos de otros."),
 ("Where we are going", "Dove stiamo andando", "Hacia dónde vamos"),
 ("Learn together in new ways", "Imparare insieme in modi nuovi", "Aprender juntos de nuevas maneras"),
 ("Talks, lectures and workshops, alongside live conversations.",
  "Incontri, lezioni e workshop, accanto alle conversazioni dal vivo.",
  "Charlas, clases y talleres, junto a las conversaciones en directo."),
 ("Take part more easily, with the help of AI", "Partecipare più facilmente, con l'aiuto dell'IA", "Participar con más facilidad, con la ayuda de la IA"),
 ("Tools that help people follow conversations, discover relevant contributions, overcome language barriers, organise shared knowledge and prepare activities.",
  "Strumenti che aiutano le persone a seguire le conversazioni, scoprire i contributi rilevanti, superare le barriere linguistiche, organizzare la conoscenza condivisa e preparare le attività.",
  "Herramientas que ayudan a seguir las conversaciones, descubrir aportaciones relevantes, superar las barreras del idioma, organizar el conocimiento compartido y preparar actividades."),
 ("Return and meet again", "Ritornare e ritrovarsi", "Volver y encontrarse de nuevo"),
 ("Start a new round of a conversation, with the same people or new ones, and continue where you left off.",
  "Iniziare un nuovo round di una conversazione, con le stesse persone o con altre, e riprendere da dove eravate rimasti.",
  "Empezar una nueva ronda de una conversación, con las mismas personas u otras, y continuar donde lo dejasteis."),
]

STYLE = ('<style id="tc-mantoday">.lp-pr .lp-when{margin:40px 0 20px;font-family:Sora,system-ui,sans-serif;'
         'font-weight:400;font-size:22px;line-height:1.3;color:var(--head)}'
         '.lp-pr .lp-later div::before{border-style:dashed;border-color:#7F88B8}</style>')
OPEN = "        <p>Its environment combines human interaction with AI capabilities."
CLOSE = "        </dl>\n"
item = lambda t, d: "          <div><dt>%s</dt><dd>%s</dd></div>\n" % (t, d)
NEW = ("        " + STYLE + '<h3 class="lp-when">What you can do today</h3>\n        <dl>\n'
       + item("Host and participate", STR[1][0])
       + item("Preserve and pass on knowledge",
              "Return to conversations, add to them and pass them on, with authorship and original context intact.")
       + item(STR[7][0], STR[8][0])
       + '        </dl>\n        <h3 class="lp-when">Where we are going</h3>\n        <dl class="lp-later">\n'
       + item(STR[3][0], STR[4][0])
       + item("Turn ideas into shared projects",
              "Connect with others, discover common ground, develop initiatives and put collective ideas into practice.")
       + item(STR[5][0], STR[6][0]) + CLOSE)


def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        return f.read()


def write(rel, old, new):
    if new != old:
        with open(os.path.join(ROOT, rel), "w", encoding="utf-8") as f:
            f.write(new)
    print(rel, "changed" if new != old else "already done")


js = lambda x: json.dumps(x, ensure_ascii=False)

for rel in LANDING:
    s = o = read(rel)
    if 'id="tc-mantoday"' in s:    # already there: write both lists again
        a = s.rindex("\n", 0, s.index('<style id="tc-mantoday">')) + 1
        b = s.index(CLOSE, s.index(CLOSE, a) + 1) + len(CLOSE)
    else:
        assert s.count(OPEN) == 1, rel
        a = s.index(OPEN)
        b = s.index(CLOSE, a) + len(CLOSE)
    s = s[:a] + NEW + s[b:]
    at = s.find('"Turn ideas into shared projects":[')
    if at >= 0:
        s = s[:at] + "".join("%s:[%s,%s,%s]," % (js(e), js(i), js(x), js(e)) for e, i, x in STR
                             if js(e) + ":[" not in s) + s[at:]
    write(rel, o, s)

t = o = read(DICT)
for row in STR:
    if "\n" + row[0] + "|" not in "\n" + t:
        t = t.rstrip("\n") + "\n" + "|".join(row) + "\n"
write(DICT, o, t)

FAQ_ADD = [
 ("for 7 days, then it's deleted.", " A conversation is preserved as a whole, so nobody can preserve only their own part."),
 ("per 7 giorni, poi viene cancellato.", " Una conversazione si preserva per intero, quindi nessuno può preservare solo la propria parte."),
 ("durante 7 días, y luego se borra.", " Una conversación se preserva entera, así que nadie puede preservar solo su parte."),
]
s = o = read(FAQ)
for end, more in FAQ_ADD:
    if end + more not in s:
        assert end in s, end
        s = s.replace(end, end + more)
write(FAQ, o, s)
