"""Gabriele 2026-12-24: "What happens when a scammer sees a table that is backed by many people and wants to
exploit it? Let's say that he hosts it and in the picture he adds some advertising."  He said yes to both:

1. No uploaded picture on a backed table (a table people asked for). The host picks one of our own pictures
   (backed-guard/set.js, six pictures, loaded only when the choice is opened).
   - Host a table (help/live-pages/create.html and the Tables page's own copy of the form): while the question is
     locked as asked-for, the Picture block says "Choose a picture" and opens our pictures in place. The file
     picker and drag-and-drop are off. A picture uploaded before the question was locked is dropped.
   - Edit table on the host's table page: same choice instead of the upload.
     The question and topic are read-only there too (they were editable until the first guest saved a chair).
   - Found while testing: the question of a backed table was NOT locked any more (round-lock/ un-locks #ntq whenever
     the table is not a round, since PR #287), so a host could rewrite it. The guard keeps it read-only and puts the
     asked question back if it is changed.
2. Backers can report the table before it starts ("You backed this table. Something wrong with it? Report it",
   three reasons, in place, Undo). At 3 reports (my number, he gave none) the table is hidden until someone has
   looked at it. If it was advertising or spam: the table is removed, the host can no longer host tables people
   asked for, the pledges stay on the question for the next host.
   Table page prototype states: &bg=review and &bg=spam, or the two buttons in the prototype bar (shown on backed
   tables only). The backer's view is the sample table "Wind and the future of energy" opened from the Tables page.
   FAQ gets one question under "Tables people are asking for".

3. My tables (Gabriele 2026-12-24: "How can I see the tables I backed in general?", then "yes"): a fourth filter,
   Backed, lists what the person backed: with a host (Open table, three dots: Report this table), waiting for a host
   (days left, Take my TimeCoins back), and under Past the ones that happened. Not counted in All.
   The report link opens the table page with &bgreport=1, which opens the report form there.

4. "Backed by N people" also on the Tables page cards and on the table's own page (he said "do 5" to the
   coordinator's list, 2026-12-24); the guest's Details there say "No tips" instead of "8 to give".

Not built: the review itself (Admin is on hold), a notification to backers.
Idempotent. Re-run after rebuilding these pages, after table-ideas/, host-steps/, edit-table/, edit-blocks/,
before lang-dormant/ and fouc/. New strings EN/IT/ES (Greek paused).
"""
import json, pathlib, re
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
A, B = "<!--tc-backed-guard-->", "<!--/tc-backed-guard-->"
ASKED = re.search(r'window\.TCI_ASKED=(\[.*?\]\]);', (ROOT / "table-ideas/patch.py").read_text(encoding="utf8")).group(1)

DICT = {
 "Choose a picture": ["Scegli un'immagine", "Elige una imagen"],
 "Tables people asked for use one of our pictures.": ["I tavoli chiesti dalle persone usano una delle nostre immagini.", "Las mesas que la gente pidió usan una de nuestras imágenes."],
 "You backed this table.": ["Hai sostenuto questo tavolo.", "Apoyaste esta mesa."],
 "Something wrong with it?": ["Qualcosa non va?", "¿Algo no está bien?"],
 "Report it": ["Segnalalo", "Denúnciala"],
 "What is wrong with this table?": ["Cosa non va in questo tavolo?", "¿Qué pasa con esta mesa?"],
 "It's advertising or spam": ["È pubblicità o spam", "Es publicidad o spam"],
 "It isn't the conversation people asked for": ["Non è la conversazione che le persone hanno chiesto", "No es la conversación que la gente pidió"],
 "Something else": ["Altro", "Otra cosa"],
 "Send report": ["Invia segnalazione", "Enviar denuncia"],
 "Only people who backed this table can report it. The host is not told who did.": ["Solo chi ha sostenuto questo tavolo può segnalarlo. Chi ospita non sa chi è stato.", "Solo quien apoyó esta mesa puede denunciarla. Quien organiza no sabe quién fue."],
 "Thank you, we have your report.": ["Grazie, abbiamo ricevuto la tua segnalazione.", "Gracias, recibimos tu denuncia."],
 "When 3 backers report a table, it is hidden until we have looked at it. Your TimeCoins stay on hold.": ["Quando 3 sostenitori segnalano un tavolo, viene nascosto finché non l'abbiamo controllato. I tuoi TimeCoins restano in sospeso.", "Cuando 3 personas que la apoyaron denuncian una mesa, se oculta hasta que la revisemos. Tus TimeCoins quedan en espera."],
 "Undo": ["Annulla", "Deshacer"],
 "Your table is hidden for now": ["Il tuo tavolo è nascosto per ora", "Tu mesa está oculta por ahora"],
 "This table is hidden for now": ["Questo tavolo è nascosto per ora", "Esta mesa está oculta por ahora"],
 "This table was removed": ["Questo tavolo è stato rimosso", "Esta mesa fue retirada"],
 "Some of the people who backed it reported it. Until we have looked at it, nobody can see it or take a chair.": ["Alcune delle persone che l'hanno sostenuto lo hanno segnalato. Finché non l'abbiamo controllato, nessuno può vederlo o prendere una sedia.", "Algunas de las personas que la apoyaron la denunciaron. Hasta que la revisemos, nadie puede verla ni tomar una silla."],
 "If all is well it comes back just as it was, with every chair still saved. We will tell you either way.": ["Se è tutto a posto torna com'era, con ogni sedia ancora riservata. Te lo diremo in ogni caso.", "Si todo está bien vuelve tal como estaba, con cada silla guardada. Te avisaremos en cualquier caso."],
 "Some of the people who backed it reported it, so we are taking a look.": ["Alcune delle persone che l'hanno sostenuto lo hanno segnalato, quindi lo stiamo controllando.", "Algunas de las personas que la apoyaron la denunciaron, así que la estamos revisando."],
 "It was reported as advertising or spam, and we agreed.": ["È stato segnalato come pubblicità o spam, e siamo d'accordo.", "Fue denunciada como publicidad o spam, y estamos de acuerdo."],
 "You can no longer host tables people asked for. You can still host tables of your own.": ["Non puoi più ospitare tavoli chiesti dalle persone. Puoi ancora ospitare i tuoi tavoli.", "Ya no puedes organizar mesas que la gente pidió. Puedes seguir organizando tus propias mesas."],
 "The TimeCoins people pledged stay on the question for another host.": ["I TimeCoins impegnati restano sulla domanda per un altro host.", "Las TimeCoins comprometidas quedan en la pregunta para otro anfitrión."],
 "It was reported as advertising or spam, and we agreed. Thank you to those who told us.": ["È stato segnalato come pubblicità o spam, e siamo d'accordo. Grazie a chi ce l'ha detto.", "Fue denunciada como publicidad o spam, y estamos de acuerdo. Gracias a quienes nos avisaron."],
 "See other tables": ["Vedi altri tavoli", "Ver otras mesas"],
 "Backed by": ["Sostenuto da", "Apoyada por"], "people": ["persone", "personas"], "No tips": ["Niente mance", "Sin propinas"],
 "This table was backed. The backers' TimeCoins go to the host after the table.": ["Questo tavolo è stato sostenuto. I TimeCoins dei sostenitori vanno a chi ospita dopo il tavolo.", "Esta mesa fue apoyada. Las TimeCoins de quienes la apoyaron van al anfitrión después de la mesa."],
}
FAQ_Q = "Can a host use a backed table to advertise?"
FAQ_A = ("No. The subject stays as people asked for it, and the picture comes from our own set, so nothing can be uploaded. "
         "If a table you backed still looks wrong, open it and tap Report it. When 3 backers report a table, it is hidden until we have looked at it. "
         "If it was advertising or spam, the table is removed, the host can no longer host tables people asked for, "
         "and your TimeCoins stay on the question for the next host.")
FAQ_DICT = {
 FAQ_Q: ["Chi ospita può usare un tavolo sostenuto per fare pubblicità?", "¿Puede un anfitrión usar una mesa apoyada para hacer publicidad?", FAQ_Q],
 FAQ_A: ["No. Il tema resta come è stato chiesto e l'immagine viene dalla nostra raccolta, quindi non si può caricare nulla. "
         "Se un tavolo che hai sostenuto non ti convince, aprilo e tocca Segnalalo. Quando 3 sostenitori segnalano un tavolo, viene nascosto finché non l'abbiamo controllato. "
         "Se era pubblicità o spam, il tavolo viene rimosso, chi lo ospitava non può più ospitare tavoli chiesti dalle persone "
         "e i tuoi TimeCoins restano sulla domanda per il prossimo host.",
         "No. El tema queda como se pidió y la imagen sale de nuestra colección, así que no se puede subir nada. "
         "Si una mesa que apoyaste no te convence, ábrela y toca Denúnciala. Cuando 3 personas que la apoyaron denuncian una mesa, se oculta hasta que la revisemos. "
         "Si era publicidad o spam, la mesa se retira, quien la organizaba ya no puede organizar mesas que la gente pidió "
         "y tus TimeCoins quedan en la pregunta para el próximo anfitrión.", FAQ_A],
}

def block(base):
    js = (HERE / "guard.js").read_text(encoding="utf8")
    js = js.replace("__ASK__", ASKED).replace("__BASE__", base).replace("__DICT__", json.dumps(DICT, ensure_ascii=False).replace("</", "<\\/"))
    return A + "<style>" + (HERE / "guard.css").read_text(encoding="utf8") + "</style><script>" + js + "</script>" + B + "\n"

def strip(s):
    while A in s:
        e = s.index(B) + len(B)
        if s[e:e+1] == "\n": e += 1
        s = s[:s.index(A)] + s[e:]
    return s

for rel, base in [("help/live-pages/create.html", "../../backed-guard/"),
                  ("help/live-pages/agenda.html", "../../backed-guard/"),
                  ("table-detail/timecapsule-table.html", "../backed-guard/")]:
    f = ROOT / rel; s = strip(f.read_text(encoding="utf8"))
    i = s.rindex("</body>"); s = s[:i] + block(base) + s[i:]
    f.write_text(s, encoding="utf8"); print("patched", rel)

# My tables: the Backed filter (mine.js + mine.css). Only the copy that knows asked-for tables.
MA, MB = "<!--tc-backed-mine-->", "<!--/tc-backed-mine-->"
MINE_DICT = {
 "Backed": ["Sostenuti", "Apoyadas"], "You backed it": ["L'hai sostenuto", "Lo apoyaste"],
 "TimeCoins on hold": ["TimeCoins in sospeso", "TimeCoins en espera"], "Backed by": ["Sostenuto da", "Apoyada por"],
 "people": ["persone", "personas"], "hosted": ["ha ospitato", "organizó"], "hosts": ["ospita", "organiza"],
 "Your": ["I tuoi", "Tus"], "TimeCoins went to the host": ["TimeCoins sono andati a chi ha ospitato", "TimeCoins fueron para el anfitrión"],
 "No host yet": ["Ancora nessun host", "Aún sin anfitrión"], "21 days left": ["21 giorni rimasti", "Quedan 21 días"],
 "See it on Tables": ["Vedilo in Tavoli", "Verla en Mesas"], "Open table": ["Apri il tavolo", "Abrir la mesa"],
 "Take my TimeCoins back": ["Riprendi i miei TimeCoins", "Recuperar mis TimeCoins"], "Report this table": ["Segnala questo tavolo", "Denunciar esta mesa"],
 "With a host": ["Con un host", "Con anfitrión"], "Waiting for a host": ["In attesa di un host", "Esperando anfitrión"],
 "Tables that happened": ["Tavoli che si sono tenuti", "Mesas que se celebraron"],
 "Nothing backed right now": ["Niente di sostenuto al momento", "Nada apoyado por ahora"],
 "No backed tables yet": ["Ancora nessun tavolo sostenuto", "Aún no hay mesas apoyadas"],
 "See what people are asking for": ["Vedi cosa chiedono le persone", "Ver lo que pide la gente"],
}
f = ROOT / "help/live-pages/mytables.html"; s = f.read_text(encoding="utf8")
while MA in s:
    e = s.index(MB) + len(MB)
    if s[e:e+1] == "\n": e += 1
    s = s[:s.index(MA)] + s[e:]
mjs = (HERE / "mine.js").read_text(encoding="utf8").replace("__DICT__", json.dumps(MINE_DICT, ensure_ascii=False).replace("</", "<\\/"))
i = s.rindex("</body>")  # the page's own </body>: the Rate and tip template closes before it
s = s[:i] + MA + "<style>" + (HERE / "mine.css").read_text(encoding="utf8") + "</style><script>" + mjs + "</script>" + MB + "\n" + s[i:]
f.write_text(s, encoding="utf8"); print("patched help/live-pages/mytables.html")

# FAQ: one question under "Tables people are asking for"
f = ROOT / "help/timecapsule-faq.html"; s = f.read_text(encoding="utf8")
if FAQ_Q not in s:
    esc = lambda t: t.replace("&", "&amp;").replace("'", "&#39;")
    anchor = "<details><summary><span>What if more people back it than there are chairs?</span>"
    i = s.index(anchor)
    s = s[:i] + "<details><summary><span>" + esc(FAQ_Q) + '</span><svg><use href="#i-plus"/></svg></summary><p>' + esc(FAQ_A) + "</p></details>  " + s[i:]
    key = '"Can I tip TimeCoins at a table I backed?":['
    j = s.index(key)
    s = s[:j] + json.dumps(FAQ_DICT, ensure_ascii=False)[1:-1].replace("</", "<\\/") + "," + s[j:]
    f.write_text(s, encoding="utf8"); print("patched help/timecapsule-faq.html")
