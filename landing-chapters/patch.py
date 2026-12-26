#!/usr/bin/env python3
"""Home page (signed out), after the review Gabriele shared on 2026-12-20
("Go ahead with your suggestions"):

1. The five long-read chapters repeat less. Each opens with its one central
   question, and four paragraphs lose the part another chapter already says
   (the record for future generations stays in What, Purpose and We believe;
   "judgement stays with people" stays in Why and We believe).
2. Pillar "Trust that grows" gains one sentence about making things together.
3. Pillar "Conversations that continue": the body is Gabriele's wording of
   2026-12-20 ("Conversations don't have to disappear when the table ends...").

Text is replaced only where it is shown (between tags), so the patch is
idempotent. New IT/ES go into the page dictionary and landing/dict-landing.txt.
Run after landing-voice/, before lang-dormant/ and fouc/, then re-run
landing-share/build.py.
Usage: python3 landing-chapters/patch.py [files]
"""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = sys.argv[1:] or [
    "landing/body.html", "landing/timecapsule-landing.html",
    "landing/timecapsule-landing-artifact.html"]

# (shown text before, after, Italian, Spanish)
EDITS = [
    ("Technology serves human expression rather than replacing it. TimeCapsule is a shared human space where people meet, think, communicate and develop understanding together, preserving what each generation has to share for those who follow.",
     "Technology serves human expression rather than replacing it. TimeCapsule is a shared human space where people meet, think, communicate and develop understanding together.",
     "La tecnologia è al servizio dell'espressione umana, invece di sostituirla. TimeCapsule è uno spazio umano condiviso dove le persone si incontrano, pensano, comunicano e costruiscono insieme la comprensione.",
     "La tecnología está al servicio de la expresión humana en lugar de sustituirla. TimeCapsule es un espacio humano compartido donde las personas se encuentran, piensan, se comunican y desarrollan juntas la comprensión."),
    ("This makes participation more accessible and collaboration easier, while judgement, creativity and initiative remain with people.",
     "This makes participation more accessible and collaboration easier.",
     "Così la partecipazione diventa più accessibile e la collaborazione più semplice.",
     "Así la participación es más accesible y la colaboración más fácil."),
    ("Build a lasting record of ideas, experiences and conversations, with authorship and original context intact, so that future generations can revisit it and build upon it.",
     "Return to conversations, add to them and pass them on, with authorship and original context intact.",
     "Tornare alle conversazioni, arricchirle e tramandarle, con autori e contesto originale intatti.",
     "Volver a las conversaciones, ampliarlas y transmitirlas, con la autoría y el contexto original intactos."),
    ("The purpose is not simply to connect more people or produce more content. It is to create a digital environment where technology serves human connection, shared knowledge and collective creation, while preserving the freedom, dignity and safety of the people who give it meaning.",
     "The purpose is not simply to connect more people or produce more content. It is to protect the freedom, dignity and safety of the people who give this place its meaning, and the continuity of what they create together.",
     "Lo scopo non è semplicemente connettere più persone o produrre più contenuti. È proteggere la libertà, la dignità e la sicurezza delle persone che danno senso a questo luogo, e la continuità di ciò che creano insieme.",
     "El propósito no es simplemente conectar a más personas ni producir más contenido. Es proteger la libertad, la dignidad y la seguridad de las personas que dan sentido a este lugar, y la continuidad de lo que crean juntas."),
    ("Meet people, discover shared interests and build relationships over time.",
     "Meet people, discover shared interests and build relationships over time. What starts at a table can become something you make together.",
     "Incontra persone, scopri interessi comuni e costruisci relazioni nel tempo. Quello che nasce a un tavolo può diventare qualcosa da realizzare insieme.",
     "Conoce a personas, descubre intereses comunes y construye relaciones con el tiempo. Lo que empieza en una mesa puede convertirse en algo que hacéis juntos."),
    ("A conversation doesn't end when the table does. Revisit it, explore the ideas further and build on what others have shared.",
     "Conversations don't have to disappear when the table ends. Revisit them, discover connections and build on what others have shared.",
     "Le conversazioni non devono sparire quando il tavolo finisce. Ritrovale, scopri i collegamenti e costruisci su quello che gli altri hanno condiviso.",
     "Las conversaciones no tienen por qué desaparecer cuando la mesa termina. Vuelve a ellas, descubre conexiones y construye sobre lo que otros han compartido."),
]
# chapter heading -> its central question (EN, IT, ES)
QUESTIONS = [
    ("<h2>What is TimeCapsule</h2>", "What are we building?", "Che cosa stiamo costruendo?", "¿Qué estamos construyendo?"),
    ("<h2>How to use TimeCapsule</h2>", "What can people do here?", "Che cosa si può fare qui?", "¿Qué se puede hacer aquí?"),
    ("<h2>Why TimeCapsule</h2>", "Why does this matter now?", "Perché conta adesso?", "¿Por qué importa ahora?"),
    ("<h2>Why it exists</h2>", "What are we protecting?", "Che cosa proteggiamo?", "¿Qué protegemos?"),
    ("<h2>We believe</h2>", "What do we believe?", "In che cosa crediamo?", "¿En qué creemos?"),
]
CSS = ('<style id="tc-landch">.lp-ch h2:has(+.lp-cq){margin-bottom:12px}'
       ".lp-ch .lp-cq{margin:0 0 34px;font-size:17px;line-height:1.5;color:var(--vio,#A995FF)}</style>")
DICTAT = '"See today\'s tables":['


def js(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


new = []
for rel in FILES:
    p = os.path.join(ROOT, rel)
    s = o = open(p, encoding="utf8").read()
    words = []
    for old, en, it, es in EDITS:
        if ">" + en + "<" not in s:
            assert ">" + old + "<" in s, (rel, old[:40])
            s = s.replace(">" + old + "<", ">" + en + "<")
        words.append((en, it, es))
    for h, en, it, es in QUESTIONS:
        q = '<p class="lp-cq">' + en + "</p>"
        if q not in s:
            assert s.count(h) == 1, (rel, h)
            s = s.replace(h, h + q)
        words.append((en, it, es))
    if "tc-landch" not in s:
        i = s.find('<article class="lp-ch"')
        s = s[:i] + CSS + s[i:]
    j = s.find(DICTAT)
    if j >= 0:
        s = s[:j] + "".join("%s:[%s,%s,%s]," % (js(e), js(it), js(es), js(e)) for e, it, es in words
                            if (js(e) + ":[") not in s) + s[j:]
    new = words
    if s != o:
        open(p, "w", encoding="utf8").write(s)
    print(rel, "changed" if s != o else "already done")
d = os.path.join(ROOT, "landing/dict-landing.txt")
t = open(d, encoding="utf8").read()
add = "".join("%s|%s|%s\n" % w for w in new if ("\n" + w[0] + "|") not in "\n" + t)
if add:
    open(d, "w", encoding="utf8").write(t.rstrip("\n") + "\n" + add)
