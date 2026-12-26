#!/usr/bin/env python3
"""Community guidelines brought in line with the current rules (Gabriele 2026-12-09):
every table is filmed, there is no live transcript, the table decides afterwards whether to preserve
the conversation, then each person chooses As myself / Anonymous, can leave out what they said, and
people who answered no are left out unless they join. "Respect privacy" rewritten; "In short" and the
"Keep it safe" intro no longer contradict it; draft date of the guidelines updated.
New strings EN/IT/ES (Greek paused). Text only, so it can run on the served page at any point.
Usage: python3 guidelines-rules/patch.py   (patches legal/timecapsule-legal.html; re-run after rebuilding it,
after legal/patch_guidelines_v2.py and no-alias/). Idempotent."""
import os, re, json, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, 'legal/timecapsule-legal.html')

def h(x):  # body text as the page writes it
    return html.escape(x, quote=False).replace("'", "&#x27;")

N = {}
def t(en, it, es):
    N[en] = [it, es]; return h(en)

REPS = [
 ("<p>Real people, kind talk, no selling, and what is said at a table stays at the table.</p>",
  "<p>" + t("Real people, kind talk, no selling, and your words stay yours.",
            "Persone vere, parole gentili, niente vendite, e le tue parole restano tue.",
            "Personas reales, conversación amable, nada de ventas, y tus palabras siguen siendo tuyas.") + "</p>"),
 ("<p>These are never allowed, on camera, in the transcript, in notes sent with Ask or in private messages:</p>",
  "<p>" + t("These are never allowed, on camera, in chat, in notes sent with Ask or in private messages:",
            "Questi comportamenti non sono mai ammessi, in video, in chat, nelle note inviate con Chiedi o nei messaggi privati:",
            "Esto nunca está permitido, en cámara, en el chat, en las notas enviadas con Preguntar o en mensajes privados:") + "</p>"),
 ("<li>" + h("Don't record, film or screenshot a table. The only record is the transcript, and only when the host keeps one.") + "</li>\n"
  "<li>Anyone at the table can leave their words out of a transcript, before or after it is saved. Their part is then removed, not just hidden.</li>",
  "<li>" + t("Don't record, film or screenshot a table yourself. TimeCapsule films every table, and when it ends the people who sat there decide together whether to preserve the conversation.",
             "Non registrare, filmare o fotografare lo schermo di un tavolo per conto tuo. TimeCapsule filma ogni tavolo e, quando finisce, chi si è seduto decide insieme se preservare la conversazione.",
             "No grabes, filmes ni hagas capturas de una mesa por tu cuenta. TimeCapsule graba en vídeo todas las mesas y, cuando terminan, quienes se sentaron deciden juntos si preservar la conversación.") + "</li>\n"
  "<li>" + t("If it is preserved, it goes to Conversations with its transcript and video, and you choose how you appear: as yourself, or anonymously, with no name on your words and your face and voice left out of the video.",
             "Se viene preservata, va in Conversazioni con trascrizione e video, e scegli come apparire: con il tuo nome oppure in forma anonima, senza nome sulle tue parole e con volto e voce esclusi dal video.",
             "Si se preserva, va a Conversaciones con su transcripción y su vídeo, y eliges cómo apareces: con tu nombre o de forma anónima, sin nombre en tus palabras y con tu rostro y tu voz fuera del vídeo.") + "</li>\n"
  "<li>" + t("You can change that choice at any time, or leave out anything you said, one passage or all of it. What you leave out is removed, not just hidden.",
             "Puoi cambiare questa scelta in qualsiasi momento, o togliere qualcosa che hai detto, un passaggio o tutto. Ciò che togli viene rimosso, non solo nascosto.",
             "Puedes cambiar esa elección cuando quieras, o dejar fuera algo que dijiste, un pasaje o todo. Lo que dejas fuera se elimina, no solo se oculta.") + "</li>\n"
  "<li>" + t("If you answered no and the table still preserves the conversation, you are left out unless you choose to join.",
             "Se hai risposto no e il tavolo preserva comunque la conversazione, resti fuori a meno che tu non scelga di esserci.",
             "Si respondiste que no y la mesa preserva igualmente la conversación, quedas fuera salvo que elijas participar.") + "</li><!--gl-rules-->"),
]
DATE = t("Draft of 9 December 2026", "Bozza del 9 dicembre 2026", "Borrador del 9 de diciembre de 2026")

s = open(P, encoding='utf8').read()
if 'gl-rules' not in s:
    for a, b in REPS:
        assert s.count(a) == 1, (a[:70], s.count(a))
        s = s.replace(a, b)
    a = s.index('<article class="art" id="d-guidelines"'); b = s.index('</article>', a)
    art = s[a:b]
    assert art.count('Draft of 8 November 2026') == 1
    s = s[:a] + art.replace('Draft of 8 November 2026', DATE) + s[b:]
    key = "window.TCI18N_DICT={"
    assert s.count(key) == 1
    for k, v in N.items():
        s = s.replace(key, key + json.dumps(k, ensure_ascii=False) + ":" + json.dumps(v, ensure_ascii=False).replace('</', '<\\/') + ",", 1)
    open(P, 'w', encoding='utf8').write(s); print('guidelines rules')
else:
    print('already applied')
