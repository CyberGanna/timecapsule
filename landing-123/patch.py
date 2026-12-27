#!/usr/bin/env python3
"""Home page (signed out): "How it works" as three animated steps, second on the page, right under the globe,
and a much shorter page (Gabriele, 2026-12-22: people had to read a lot before understanding
what it is; "we need a 1, 2, 3"; mostly animation, very little text).

- New section #how, second on the page, before Find a table (Gabriele, 2026-12-22, from a
  review: hero, How it works, live tables, promises, go deeper; for twenty minutes it stood
  after Find a table). The arrow under the globe says "How it works". The pictures are large
  and grow with their column (drawn on a 334 x 272 grid, see style.css): 01 Talk (six faces, the speaker changes; the chat is opened and three messages arrive), 02 Preserve (the table
  ends, "Is this conversation worth preserving?", Yes / No, "Preserved", then the REAL big
  Conversations card), 03 Return (the REAL small Conversations cards, one is opened, then a
  chair is saved for the next round). One Join button under it (the page keeps exactly three).
  The two card pictures are big-card.jpg and small-cards.jpg: retake them with
  `node landing-123/shoot.js` whenever the Conversations cards change, then run this again.
- Our roots also shows, in white, where TimeRepublik was written about (press/*.svg), in one row
  from edge to edge under a thin line; on phones in three full rows.
- The header shows "Join →" (same arrow as the other Join buttons) next to Sign in once the Join under the globe is out of sight
  (Gabriele, 2026-12-24; until then the header had no Join on purpose).
- Taken off the page: What it is, the old How it works (four steps and the Live Table picture),
  Conversations, My universe. Their thinking stays in the long read.
- Our roots: one sentence. Go deeper (deeper.html): built like Our roots, a picture and one sentence,
  then the five questions the chapters answer, each opens its chapter (Gabriele, 2026-12-24:
  "needs a nice design like roots"; before that it was one link, Start reading).
- Header: How it works, Go deeper, Tables.
- What we promise: three boxes instead of four (Gabriele, 2026-12-22: "shall we reduce this
  into 3 boxes?"). "A first name is enough" is folded into "Your conversations are yours".
- Hero subtitle on this page only: "Small tables. Real people. A world of live video
  conversations." (Gabriele's wording; a review asked to say what people are joining).
- The steps carry no numbers (Gabriele, 2026-12-24: it is clear that they are three steps).
- Every section has one white title in the same size (36px, 29px on phones) and no small
  violet label above it (Gabriele, 2026-12-24: the names of sections were inconsistent).
The pictures play one after the other, never together (Gabriele, 2026-12-24: less chaotic); on phones
only the one nearest to the middle of the screen moves.
The pictures stand still when out of sight and for people who ask for reduced motion.

Can be run again: it replaces its own section. Run after every other landing patch, before lang-dormant/ and fouc/ on a rebuilt
page, then landing-share/build.py.
  python3 landing-123/patch.py
"""
import base64, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FILES = sys.argv[1:] or ["landing/body.html", "landing/timecapsule-landing.html",
                         "landing/timecapsule-landing-artifact.html"]
MARK, END = "<!--tc-land123-->", "<!--/tc-land123-->"
PMARK = "<!--tc-landpress-->"
rd = lambda n: open(os.path.join(HERE, n), encoding="utf8").read().strip()
b64 = lambda n, t: "data:image/%s;base64,%s" % (t, base64.b64encode(open(os.path.join(HERE, n), "rb").read()).decode())
SECTION, CSS, JS = rd("section.html"), rd("style.css"), rd("script.js")
SECTION = SECTION.replace("{{BIG}}", b64("big-card.jpg", "jpeg")).replace("{{CARDS}}", b64("small-cards.jpg", "jpeg"))
for _k in "123456":
    SECTION = SECTION.replace("{{F%s}}" % _k, b64("faces/f%s.jpg" % _k, "jpeg"))
# press logos: (file, name, height in px on desktop, height on phones). Vector files, white.
# The published vector logos; Daily News is traced from Gabriele's picture, and in Al Jazeera
# America the word AMERICA is set again in a light sans at the same place and size.
PRESS = [("time", "TIME", 25, 22), ("wired", "WIRED", 19, 17), ("fast-company", "Fast Company", 22, 20),
         ("vanity-fair", "Vanity Fair", 24, 21), ("al-jazeera-america", "Al Jazeera America", 32, 29),
         ("daily-news", "Daily News", 14, 13), ("huffpost", "HuffPost", 14, 13)]
PRESS_HTML = (PMARK + '<div class="lp-press"><ul aria-label="TimeRepublik in the press">' + "".join(
    '<li class="p-%s"><img src="%s" alt="%s" style="--h:%d;--m:%d"></li>' % (f, b64("press/%s.svg" % f, "svg+xml"), n, h, m)
    for f, n, h, m in PRESS) + "</ul></div>")

# Go deeper: the chapter keys of the long read, and the question at the top of each chapter
CHAPTERS = [("what", "What are we building?"), ("how-use", "What can people do here?"), ("why", "Why does this matter now?"),
            ("exists", "What are we protecting?"), ("believe", "What do we believe?")]
DEEP = rd("deeper.html").replace("{{CHAPTERS}}", "".join(
    '<li><a href="#read=%s" data-go="%s"><span>%s</span><svg viewBox="0 0 24 24" aria-hidden="true">'
    '<path d="M5 12h13M13 6l6 6-6 6"/></svg></a></li>' % (k, k, q) for k, q in CHAPTERS))

# new text: (EN, IT, ES)
STR = [
 ("Talk", "Parla", "Habla"),
 ("Join or host a live video conversation.",
  "Partecipa a una conversazione in video dal vivo, o ospitane una.",
  "Únete a una conversación por vídeo en directo, u organiza la tuya."),
 ("This is the book I mentioned", "Ecco il libro di cui parlavo", "Este es el libro que mencioné"),
 ("Adding it to my list!", "Lo aggiungo alla mia lista!", "¡Lo añado a mi lista!"),
 ("Shall we talk about it next time?", "Ne parliamo la prossima volta?", "¿Lo hablamos la próxima vez?"),
 ("Preserve", "Conserva", "Conserva"),
 ("Decide together whether the conversation is worth preserving.",
  "Decidete insieme se vale la pena conservare la conversazione.",
  "Decidid juntos si vale la pena conservar la conversación."),
 ("Return", "Ritorna", "Vuelve"),
 ("Revisit what you discussed. Discover new ideas. Meet again.",
  "Rivedi ciò di cui avete parlato. Scopri nuove idee. Ritrovatevi.",
  "Vuelve a lo que hablasteis. Descubre nuevas ideas. Volved a encontraros."),
 ("Share ideas, brainstorm, learn.", "Condividi idee, confrontati, impara.", "Comparte ideas, crea con otros, aprende."),
 ("Live video conversations in small groups. Host your own table or join one.",
  "Conversazioni in video dal vivo, in piccoli gruppi. Ospita il tuo tavolo o unisciti a uno.",
  "Conversaciones por vídeo en directo, en grupos pequeños. Organiza tu mesa o únete a una."),
 ("Explore a philosophical question", "Esplora una domanda filosofica", "Explora una pregunta filosófica"),
 ("Discuss a scientific discovery", "Parla di una scoperta scientifica", "Comenta un descubrimiento científico"),
 ("Build a project together", "Costruisci un progetto insieme ad altri", "Construye un proyecto con otros"),
 ("Share a life experience", "Condividi un'esperienza di vita", "Comparte una experiencia de vida"),
 ("Usually, when a video call ends, the ideas, links and comments are lost, and so are the connections you made.",
  "Di solito, quando una videochiamata finisce, le idee, i link e i commenti vanno persi, e con loro i legami che hai creato.",
  "Normalmente, cuando una videollamada termina, las ideas, los enlaces y los comentarios se pierden, y también las conexiones que hiciste."),
 ("Here, conversations can live beyond the moment. Return to the ideas, and to the people you met.",
  "Qui le conversazioni possono vivere oltre il momento. Ritorna alle idee, e alle persone che hai incontrato.",
  "Aquí las conversaciones pueden vivir más allá del momento. Vuelve a las ideas, y a las personas que conociste."),
 ("A world of live video conversations.",
  "Un mondo di conversazioni in video, dal vivo.",
  "Un mundo de conversaciones por vídeo, en directo."),
 ("The table just ended", "Il tavolo è appena finito", "La mesa acaba de terminar"),
 ("Is this conversation worth preserving?", "Vale la pena conservare questa conversazione?",
  "¿Vale la pena conservar esta conversación?"),
 ("Yes, preserve it", "Sì, conservala", "Sí, consérvala"),
 ("No, let it go", "No, lasciala andare", "No, déjala ir"),
 ("Preserved", "Conservata", "Conservada"),
 ("Next round", "Prossimo round", "Próxima ronda"),
 ("People first. AI as support", "Prima le persone. L'IA come supporto", "Primero las personas. La IA como apoyo"),
 ("Your privacy comes first", "La tua privacy viene prima", "Tu privacidad es lo primero"),
 ("Participants decide together whether to preserve a conversation. You choose whether your contributions appear under your name or anonymously, and can change that choice at any time.",
  "I partecipanti decidono insieme se conservare una conversazione. Tu scegli se i tuoi contributi appaiono con il tuo nome o in forma anonima, e puoi cambiare questa scelta in qualsiasi momento.",
  "Los participantes deciden juntos si conservar una conversación. Tú eliges si tus aportaciones aparecen con tu nombre o de forma anónima, y puedes cambiar esa elección cuando quieras."),
 ("Join with just your first name. We never sell your personal data or use your conversations to train AI.",
  "Entra con il solo nome. Non vendiamo mai i tuoi dati personali e non usiamo le tue conversazioni per addestrare l'IA.",
  "Únete solo con tu nombre. Nunca vendemos tus datos personales ni usamos tus conversaciones para entrenar IA."),
 ("Thursday", "Giovedì", "Jueves"),
 ("Save chair", "Prenota la sedia", "Reserva la silla"),
 ("Starting soon", "Tra poco", "Empieza pronto"),
 ("within the next hour", "entro la prossima ora", "en la próxima hora"),
 ("Host", "Host", "Anfitrión"),
 ("Save", "Salva", "Guardar"),
 ("chairs free", "sedie libere", "sillas libres"),
 ("Chair saved", "Sedia prenotata", "Silla reservada"),
 ("In 2012, we founded TimeRepublik, which grew into the world's largest time bank. That experience taught us that when people come together with a purpose, something magical happens.",
  "Nel 2012 abbiamo fondato TimeRepublik, che è diventata la più grande banca del tempo al mondo. Quell'esperienza ci ha insegnato che quando le persone si riuniscono con uno scopo, succede qualcosa di magico.",
  "En 2012 fundamos TimeRepublik, que se convirtió en el banco de tiempo más grande del mundo. Esa experiencia nos enseñó que cuando las personas se reúnen con un propósito, ocurre algo mágico."),
 ("We're bringing that belief into a new chapter. It's called SitDownSociety.",
  "Portiamo questa convinzione in un nuovo capitolo. Si chiama SitDownSociety.",
  "Llevamos esa convicción a un nuevo capítulo. Se llama SitDownSociety."),
 ("TimeCapsule comes from the team behind TimeRepublik, founded in 2012 around a simple belief: everyone's time has equal value.",
  "TimeCapsule nasce dal team di TimeRepublik, fondata nel 2012 attorno a una convinzione semplice: il tempo di ognuno ha lo stesso valore.",
  "TimeCapsule nace del equipo de TimeRepublik, fundada en 2012 en torno a una convicción sencilla: el tiempo de cada persona vale lo mismo."),
 ("We have more ways to communicate than ever, yet fewer places to really think together. Here's why we're building SitDownSociety, in five short chapters.",
  "Abbiamo più modi che mai per comunicare, eppure meno luoghi per pensare davvero insieme. Ecco perché stiamo costruendo SitDownSociety, in cinque brevi capitoli.",
  "Tenemos más formas que nunca de comunicarnos, y sin embargo menos lugares para pensar de verdad juntos. Aquí te contamos por qué estamos construyendo SitDownSociety, en cinco capítulos breves."),
 ("Some questions are too good to think about alone. Find yours, and see where other people take it.",
  "Alcune domande sono troppo belle per pensarci da soli. Trova la tua e scopri dove la portano gli altri.",
  "Algunas preguntas son demasiado buenas para pensarlas a solas. Encuentra la tuya y descubre adónde la llevan los demás."),
]
SWAP = [
 ('class="lp-down" href="#find"><span>Find a table</span>', 'class="lp-down" href="#what"><span>What it is</span>'),
 ('<span class="tl2">A world of conversations.</span>', '<span class="tl2">A world of live video conversations.</span>'),
 (" around a simple belief: everyone's time has equal value. We bring that belief into a new space, where people exchange ideas, share knowledge and give their time to one another.</p>",
  " around a simple belief: everyone's time has equal value.</p>"),
 # facts instead of a belief; the claim is Gabriele's, who wants no member numbers (2026-12-24)
 ("<p>SitDownSociety comes from the team behind TimeRepublik, founded in 2012 around a simple belief: everyone's time has equal value.</p>",
  '<div class="tx"><p>In 2012, we founded TimeRepublik, which grew into the world\'s largest time bank. That experience taught us that when people come together with a purpose, something magical happens.</p><p>We\'re bringing that belief into a new chapter. It\'s called SitDownSociety.</p></div>'),
 # one white title per section, no small violet label above it (Gabriele, 2026-12-24)
 ('  <p class="ey">Find a table</p>\n  <h2 id="h-find">', '  <h2 id="h-find">'),
 ('  <p class="ey" id="h-roots">Our roots</p>', '  <h2 id="h-roots">Our roots</h2>'),
 ('  <p class="ey">The long read</p>\n  <h2 id="h-deep">', '  <h2 id="h-deep">'),
 # "Manifesto" sounded too political in the menu (Gabriele, 2026-12-24)
 ('<a href="#deeper">Manifesto</a>', '<a href="#deeper">Go deeper</a>'),
 # what a table is stands in How it works already; here, why you would sit down (Gabriele, 2026-12-24)
 ("Each table is a small group of people having a live, face-to-face video conversation about one topic. Pick a topic, see who's talking right now, or save a chair for later.",
  "Some questions are too good to think about alone. Find yours, and see where other people take it."),
 # phones: the tables that are not live are the "Starting soon" rows of the Tables page (Gabriele, 2026-12-25)
 ("list.className='lf-grid';list.innerHTML=lv.concat(up).map(function(r,i){return row(r,i)}).join('');", rd("soon.js").rstrip("\n")),
 # pages that already hold soon.js: the countdown is amber only under 15 minutes (calm list look, 2026-12-27)
 ("function(e){e.textContent=inMin(+e.getAttribute('data-at'))})},15000)}",
  "function(e){var t=+e.getAttribute('data-at');e.textContent=inMin(t);e.classList.toggle('rw-soon',t-Date.now()<9e5)})},15000)}"),
 ("""<span data-at="'+t+'">'+inMin(t)+'</span></div>'+""",
  """<span data-at="'+t+'"'+(t-Date.now()<9e5?' class="rw-soon"':'')+'>'+inMin(t)+'</span></div>'+"""),
 ("' '+(free===1?'chair':'chairs')+' left</span>", "' '+(free===1?'chair':'chairs')+(render.q&&render.q.matches?' free':' left')+'</span>"),
 ('<a href="#about">About</a>', ""),
 ('<a href="#conversations" data-tc-landconv>Conversations</a>', ""),

]
DICTAT = '"See today\'s tables":['
js = lambda s: '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'

for rel in FILES:
    p = os.path.join(ROOT, rel)
    s = o = open(p, encoding="utf8").read()
    if END in s:        # already there: take the old section out, keep this file's Join link
        a, b = s.find(MARK), s.find(END) + len(END)
        while s[b:b + 1] == "\n":
            b += 1
        old, s = s[a:b], s[:a] + s[b:]
    else:
        a, b = s.find('<section class="lp-about"'), s.find('<section class="lp-how lp-prs"')
        assert 0 <= a < b, rel
        old, s = s[a:b], s[:a] + s[b:]
    f = s.find('<section class="lp-find"')
    assert f >= 0, rel
    # this file's own Join link (the artifact copy points elsewhere)
    j = re.search(r'<div class="lp-w lp-joinrow">.*?</div>', old, flags=re.S)
    sec = SECTION
    if j:
        sec = re.sub(r'<div class="lp-w lp-joinrow">.*?</div>', lambda m: j.group(0), sec, flags=re.S)
    keep = "".join(re.findall(r'<style id="tc-tellorum">.*?</style>', old, flags=re.S))
    s = (s[:f] + MARK + keep + '<style id="tc-land123">\n' + CSS + "\n</style>\n" + sec +
         "\n<script>" + JS + "</script>" + END + "\n\n" + s[f:])
    # press logos under the Our roots sentence
    s = re.sub(re.escape(PMARK) + r'<div class="lp-press">.*?</ul></div>', "", s, flags=re.S)
    r = s.find('<section class="lp-roots"')
    e = s.find("</div>\n</div>\n</section>", r)
    assert 0 <= r < e, rel
    s = s[:e + 6] + PRESS_HTML + s[e + 6:]
    # What we promise: four boxes become three
    s = re.sub(r'\s*<li>(?:(?!</li>).)*<b>A first name is enough</b>(?:(?!</li>).)*</li>', "", s, flags=re.S)
    s = s.replace("<span>We never sell your personal data or use your conversations to train AI.</span>",
                  "<span>Join with just your first name. We never sell your personal data or use your conversations to train AI.</span>")
    # What we promise: wording from the review Gabriele pasted on 2026-12-22
    s = s.replace("<b>People first, AI as support</b>", "<b>People first. AI as support</b>")
    s = s.replace("<b>Your conversations are yours</b>", "<b>Your privacy comes first</b>")
    s = s.replace("<span>Each table decides whether to preserve its conversation. You decide whether to appear under your name or anonymously, and can change that at any time.</span>",
                  "<span>Participants decide together whether to preserve a conversation. You choose whether your contributions appear under your name or anonymously, and can change that choice at any time.</span>")
    s = s.replace('class="lp-down" href="#how"><span>How it works</span>', 'class="lp-down" href="#what"><span>What it is</span>')
    for x, y in SWAP:
        s = s.replace(x, y)
    # Go deeper: a picture and one sentence like Our roots, then the question each chapter answers
    d = s.find('<section class="lp-deep"')
    h = s.find("</h2>", d) + 5
    e = s.find("</div>\n</section>", h)
    assert 0 <= d < h < e, rel
    s = s[:h] + "\n" + DEEP + "\n" + s[e:]
    k = s.find(DICTAT)
    if k >= 0:
        s = s[:k] + "".join("%s:[%s,%s,%s]," % (js(e), js(i), js(x), js(e)) for e, i, x in STR
                             if (js(e) + ":[") not in s) + s[k:]
    if s != o:
        open(p, "w", encoding="utf8").write(s)
    print(rel, "changed" if s != o else "already done")

d = os.path.join(ROOT, "landing/dict-landing.txt")
t = open(d, encoding="utf8").read()
add = "".join("|".join(x) + "\n" for x in STR if ("\n" + x[0] + "|") not in "\n" + t)
if add:
    open(d, "w", encoding="utf8").write(t.rstrip("\n") + "\n" + add)
