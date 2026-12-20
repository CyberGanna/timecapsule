#!/usr/bin/env python3
"""Home page (signed out): a Conversations section with a picture of the big
Conversations card, and a "Conversations" link in the header that scrolls to
it (Gabriele, 2026-12-20: "add a tab for the Conversations in the homepage?
Maybe a screenshot of the big card?").

The picture is a screenshot of the big card on the Conversations page
(card-desk.jpg, card-phone.jpg, embedded in the page). When that card changes,
retake it:  node landing-conv/shoot.js  and re-run this patch.

Marker "tc-landconv" (an older block is replaced). Idempotent. Run after
landing-now/, landing-wordmark/ and landing-type/, before lang-dormant/ and
fouc/, then re-run landing-share/build.py.
Usage: python3 landing-conv/patch.py [files]
"""
import base64, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FILES = sys.argv[1:] or [
    "landing/body.html", "landing/timecapsule-landing.html",
    "landing/timecapsule-landing-artifact.html"]
PAGE = "../help/live-pages/discussions.html"


def uri(name):
    with open(os.path.join(HERE, name), "rb") as f:
        return "data:image/jpeg;base64," + base64.b64encode(f.read()).decode()


# English | Italian | Spanish (Greek is paused: English stands in)
WORDS = [
    ("Conversations", "Conversazioni", "Conversaciones"),
    ("What a table leaves behind", "Quello che un tavolo lascia", "Lo que deja una mesa"),
    ("When a table ends, the conversation stays. Revisit what was said, discover how ideas evolve, and continue the conversation with the people who helped shape it.",
     "Quando un tavolo finisce, la conversazione resta. Rileggi quello che è stato detto, scopri come evolvono le idee e continua la conversazione con le persone che l'hanno fatta nascere.",
     "Cuando una mesa termina, la conversación sigue ahí. Vuelve a lo que se dijo, descubre cómo evolucionan las ideas y continúa la conversación con las personas que le dieron forma."),
    ("See the conversations", "Vedi le conversazioni", "Ver las conversaciones"),
    ("The big card on the Conversations page: a quote, the topic, a short summary and the people who took part.",
     "La scheda grande della pagina Conversazioni: una citazione, l'argomento, un breve riassunto e le persone che hanno partecipato.",
     "La tarjeta grande de la página Conversaciones: una cita, el tema, un breve resumen y las personas que participaron."),
]
ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
ALT = WORDS[4][0]
CSS = (
    "<style>"
    ".lp-conv{background:#1B2144;color:#EEF1FF;border-top:1px solid #2A3060;padding:96px 0;scroll-margin-top:64px}"
    ".lp-conv .sub{color:#C9CFF0}"
    ".lp-cvp{display:block;margin-top:40px;border-radius:16px;overflow:hidden;background:#20264A;"
    "box-shadow:0 18px 44px rgba(6,8,26,.42);text-decoration:none;transition:transform .25s ease}"
    "a.lp-cvp:hover{transform:translateY(-3px)}"
    ".lp-cvp img{display:block;width:100%;height:auto;max-width:none}"
    ".lp-conv .lp-more{margin-top:32px}"
    "@media(max-width:640px){.lp-conv{padding:64px 0}.lp-cvp{margin-top:28px;max-width:420px}}"
    "</style>"
)
OLD = re.compile(r"<!--tc-landconv-->.*?<!--/tc-landconv-->\n?", re.S)
OLDNAV = re.compile(r'<a href="#conversations" data-tc-landconv>.*?</a>', re.S)
OLDDICT = re.compile(r'/\*tc-landconv\*/.*?/\*/tc-landconv\*/', re.S)
BEFORE = '<section class="lp-orb" id="orbits"'
NAVAFTER = '<a href="#how">How it works</a>'
DICTAT = '"See today\'s tables":['


def js(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


for rel in FILES:
    p = os.path.join(ROOT, rel)
    s = o = open(p, encoding="utf8").read()
    s = OLD.sub("", s)
    s = OLDNAV.sub("", s)
    s = OLDDICT.sub("", s)
    site = rel.endswith("timecapsule-landing.html")  # only the site version has the page to link to
    pic = ('<picture><source media="(max-width:640px)" srcset="%s"><img src="%s" alt="%s" width="1140" height="409" loading="lazy"></picture>'
           % (uri("card-phone.jpg"), uri("card-desk.jpg"), ALT))
    card = ('<a class="lp-cvp" href="%s" target="_top">%s</a>' % (PAGE, pic)) if site else '<div class="lp-cvp">%s</div>' % pic
    more = ('<a class="lp-more" href="%s" target="_top"><span>%s</span>%s</a>' % (PAGE, WORDS[3][0], ARROW)) if site else ""
    block = ('<!--tc-landconv-->' + CSS +
             '<section class="lp-conv" id="conversations" aria-labelledby="h-conv"><div class="lp-w">'
             '<p class="ey">' + WORDS[0][0] + '</p><h2 id="h-conv">' + WORDS[1][0] + '</h2><p class="sub">' + WORDS[2][0] + '</p>'
             + card + more + '</div></section><!--/tc-landconv-->\n')
    i = s.find(BEFORE)
    assert i >= 0, rel
    s = s[:i] + block + s[i:]
    if NAVAFTER in s:
        s = s.replace(NAVAFTER, NAVAFTER + '<a href="#conversations" data-tc-landconv>Conversations</a>', 1)
    j = s.find(DICTAT)
    if j >= 0:
        add = "".join("%s:[%s,%s,%s]," % (js(e), js(it), js(es), js(e)) for e, it, es in WORDS
                      if (js(e) + ":[") not in s)
        s = s[:j] + "/*tc-landconv*/" + add + "/*/tc-landconv*/" + s[j:]
    if s != o:
        open(p, "w", encoding="utf8").write(s)
    print(rel, "changed" if s != o else "already done")
