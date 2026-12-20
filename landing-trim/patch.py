#!/usr/bin/env python3
"""Home page (signed out): less copy (Gabriele, 2026-12-20, "Yes" to one trimming pass after a
review that said the home page explains too many layers at once).
Rule from here on: every section does ONE thing (what I can do / why I should care / why I can
trust it); a sentence that repeats the picture or the next section goes. Nothing new is added.
- What it is: shorter sub; one sentence per pillar.
- How it works: shorter sub; one sentence per step (the video mention stays).
- Our roots: one sentence.
- Go deeper: the five chapter cards become one link that opens the long read at chapter 1
  (the reader has its own chapter picker; the other sections keep their links into it).
Not touched: hero, Find a table, Conversations, My universe, What we promise, closing.
Idempotent (each text is replaced only where the old one is found). Run after
landing-chapters/, landing-review2/ and landing-promise-line/, before lang-dormant/ and fouc/,
then landing-share/build.py.
  python3 landing-trim/patch.py
"""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = sys.argv[1:] or ["landing/body.html", "landing/timecapsule-landing.html",
                         "landing/timecapsule-landing-artifact.html"]
# (old markup, new markup, [(EN, IT, ES) new text nodes])
R = [
 ('<p class="sub">TimeCapsule is a place to meet, exchange ideas and think together. Instead of endless feeds and passing interactions, it makes room for thoughtful conversations and relationships that grow over time.</p>',
  '<p class="sub">Instead of endless feeds, room for thoughtful conversations and relationships that grow over time.</p>',
  [("Instead of endless feeds, room for thoughtful conversations and relationships that grow over time.",
    "Invece di feed infiniti, spazio a conversazioni ponderate e a relazioni che crescono nel tempo.",
    "En lugar de feeds infinitos, espacio para conversaciones reflexivas y relaciones que crecen con el tiempo.")]),
 ('<span>Live conversations with a handful of people, instead of speed and endless content.</span>',
  '<span>Live conversations with a handful of people.</span>',
  [("Live conversations with a handful of people.", "Conversazioni dal vivo con poche persone.",
    "Conversaciones en directo con unas pocas personas.")]),
 ('<span>Meet people, discover shared interests and build relationships over time. What starts at a table can become something you make together.</span>',
  '<span>Meet people, discover shared interests and build relationships over time.</span>', []),
 ("<span>Conversations don't have to disappear when the table ends. Revisit them, discover connections and build on what others have shared.</span>",
  "<span>Conversations don't have to disappear when the table ends.</span>",
  [("Conversations don't have to disappear when the table ends.",
    "Le conversazioni non devono sparire quando il tavolo finisce.",
    "Las conversaciones no tienen por qué desaparecer cuando la mesa termina.")]),
 ('<br>Find your table. Talk, exchange ideas, brainstorm and discover different perspectives. You never know what an idea might become when people come together.</p>',
  '<br>You never know what an idea might become when people come together.</p>',
  [("You never know what an idea might become when people come together.",
    "Non sai mai cosa può diventare un'idea quando le persone si incontrano.",
    "Nunca sabes en qué puede convertirse una idea cuando las personas se reúnen.")]),
 ('<p>Sit at a table, face to face on video. One click can open a world of ideas, encounters and possibilities.</p>',
  '<p>Sit at a table, face to face on video.</p>',
  [("Sit at a table, face to face on video.", "Siediti a un tavolo, faccia a faccia, in video.",
    "Siéntate a una mesa, cara a cara, por vídeo.")]),
 ('<p>Follow the conversation, take notes, create summaries and keep track of the ideas that emerge.</p>',
  '<p>Take notes and keep track of the ideas that emerge.</p>',
  [("Take notes and keep track of the ideas that emerge.", "Prendi appunti e tieni traccia delle idee che emergono.",
    "Toma notas y sigue el hilo de las ideas que surgen.")]),
 ('<p>Appreciate valuable contributions. TimeCoins recognize them, and trust grows through participation over time.</p>',
  '<p>TimeCoins recognize valuable contributions, and trust grows over time.</p>',
  [("TimeCoins recognize valuable contributions, and trust grows over time.",
    "I TimeCoins riconoscono i contributi di valore, e la fiducia cresce nel tempo.",
    "Los TimeCoins reconocen las aportaciones valiosas, y la confianza crece con el tiempo.")]),
 ('<p>Revisit what was said, reflect on it, and take the conversation somewhere new.</p>',
  '<p>Revisit what was said and take the conversation somewhere new.</p>',
  [("Revisit what was said and take the conversation somewhere new.",
    "Rivedi ciò che è stato detto e porta la conversazione altrove.",
    "Vuelve a lo que se dijo y lleva la conversación a un lugar nuevo.")]),
 (" around a simple belief: everyone's time has equal value. We bring that belief into a new space, where people exchange ideas, share knowledge and give their time to one another.</p>",
  " around a simple belief: everyone's time has equal value.</p>",
  [("TimeCapsule comes from the team behind TimeRepublik, founded in 2012 around a simple belief: everyone's time has equal value.",
    "TimeCapsule nasce dal team di TimeRepublik, fondata nel 2012 attorno a una convinzione semplice: il tempo di ognuno ha lo stesso valore.",
    "TimeCapsule nace del equipo de TimeRepublik, fundada en 2012 en torno a una convicción sencilla: el tiempo de cada persona vale lo mismo.")]),
 ('<p class="sub">The thinking behind TimeCapsule, in five short chapters. Start anywhere.</p>',
  '<p class="sub">The thinking behind TimeCapsule, in five short chapters.</p>',
  [("The thinking behind TimeCapsule, in five short chapters.", "Il pensiero dietro TimeCapsule, in cinque brevi capitoli.",
    "El pensamiento detrás de TimeCapsule, en cinco capítulos breves.")]),
]
START = ("Start reading", "Inizia a leggere", "Empieza a leer")
DICTAT = '"See today\'s tables":['


def js(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


strings = [t for r in R for t in r[2]] + [START]
for rel in FILES:
    p = os.path.join(ROOT, rel)
    s = o = open(p, encoding="utf8").read()
    for old, new, _ in R:
        if old in s:
            assert s.count(old) == 1, (rel, old[:40])
            s = s.replace(old, new)
    # Go deeper: five cards -> one link into the reader
    m = re.search(r'<ol class="lp-chl">.*?</ol>', s, flags=re.S)
    if m:
        a = re.search(r'<a class="lp-more"[^>]*>[^<]*(<svg.*?</svg>)</a>', s, flags=re.S)
        arrow = a.group(1) if a else ""
        s = s[:m.start()] + '<a class="lp-more lp-deep-go" href="#read=what" data-go="what">' + START[0] + arrow + "</a>" + s[m.end():]
    j = s.find(DICTAT)
    if j >= 0:
        add = "".join("%s:[%s,%s,%s]," % (js(e), js(i), js(x), js(e)) for e, i, x in strings if (js(e) + ":[") not in s)
        s = s[:j] + add + s[j:]
    if s != o:
        open(p, "w", encoding="utf8").write(s)
    print(rel, "changed" if s != o else "already done")
d = os.path.join(ROOT, "landing/dict-landing.txt")
t = open(d, encoding="utf8").read()
add = "".join("|".join(x) + "\n" for x in strings if ("\n" + x[0] + "|") not in "\n" + t)
if add:
    open(d, "w", encoding="utf8").write(t.rstrip("\n") + "\n" + add)
