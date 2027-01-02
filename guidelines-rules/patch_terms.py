#!/usr/bin/env python3
"""Terms of service, Privacy policy and the hub promises brought in line with the current rules
(Gabriele 2026-12-09, after guidelines-rules/patch.py): every table is filmed, no live transcript, the table
decides whether to preserve the conversation, appear choice (As myself / Anonymous, 7 days), leave-out,
No voters left out, "Conversations" instead of "the library", no "A guest". The [7 days] for deleting the
video of a table that is not preserved is in square brackets: still to be confirmed.
New strings EN/IT/ES (Greek paused). Text only.
Usage: python3 guidelines-rules/patch_terms.py   (patches legal/timecapsule-legal.html; re-run after
rebuilding it, after guidelines-rules/patch.py). Idempotent."""
import os, json, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, 'legal/timecapsule-legal.html')

def h(x):
    return html.escape(x, quote=True).replace("&#x27;", "'").replace("'", "&#x27;")

N = {}
def t(en, it, es):
    N[en] = [it, es]; return h(en)
def li(*a): return "<li>" + t(*a) + "</li>"

R = []  # (old html, new html)
def r(old, new): R.append((old, new))

# ---- hub
r(">No ads, no tracking cookies, no recordings of calls.<",
  ">" + t("No ads, no tracking cookies, no AI training on your conversations.",
          "Niente pubblicità, niente cookie di tracciamento, nessun addestramento di IA sulle tue conversazioni.",
          "Sin anuncios, sin cookies de seguimiento, sin entrenar IA con tus conversaciones.") + "<")
r(">Anyone at the table can leave their words out of a transcript.<",
  ">" + t("You choose how you appear in a preserved conversation, and you can leave out anything you said.",
          "Scegli come apparire in una conversazione preservata, e puoi togliere qualsiasi cosa tu abbia detto.",
          "Eliges cómo apareces en una conversación preservada, y puedes dejar fuera cualquier cosa que hayas dicho.") + "<")
r(">Accounts, tables, transcripts, TimeCoins and leaving.<",
  ">" + t("Accounts, tables, preserved conversations, TimeCoins and leaving.",
          "Account, tavoli, conversazioni preservate, TimeCoins e come andarsene.",
          "Cuentas, mesas, conversaciones preservadas, TimeCoins y cómo irte.") + "<")

# ---- terms
r("<li>Video and sound are streamed live and are not recorded by us.</li>",
  li("Every table is filmed. When it ends, the people who sat there decide together whether to preserve the conversation.",
     "Ogni tavolo viene filmato. Quando finisce, chi si è seduto decide insieme se preservare la conversazione.",
     "Todas las mesas se graban en vídeo. Cuando terminan, quienes se sentaron deciden juntos si preservar la conversación."))
r("<h2>4. Your words and transcripts</h2>",
  "<h2>" + t("4. Your words and preserved conversations", "4. Le tue parole e le conversazioni preservate", "4. Tus palabras y las conversaciones preservadas") + "</h2>")
r("<li>When a host chooses Keep a transcript of the conversation, you allow us to store it and show it to the people who were at the table, with each line credited to your name.</li>\n"
  "<li>If you leave your words in a transcript that is saved to the library, you allow us to keep and show them there, with their authorship and date, as part of a lasting record for future readers. You can take them out at any time.</li>\n"
  "<li>You can ask us at any time to replace your name with &quot;A guest&quot; in a public transcript.</li>\n"
  "<li>Your notes are private. Only you see them, unless you send one with Ask or add it to the transcript.</li>",
  "\n".join([
   li("By sitting at a table you agree that we film it. If the table lets the conversation go, we delete the video within [7 days] and make no transcript.",
      "Sedendoti a un tavolo accetti che venga filmato. Se il tavolo lascia andare la conversazione, eliminiamo il video entro [7 giorni] e non creiamo alcuna trascrizione.",
      "Al sentarte en una mesa aceptas que la grabemos en vídeo. Si la mesa deja ir la conversación, eliminamos el vídeo en [7 días] y no hacemos ninguna transcripción."),
   li("If the table preserves it, we show the conversation in Conversations as a video with a summary and chapters, with authorship and date. We make a transcript to write the summary, the chapters and the captions and to let people search the conversation. It isn't shown as a text to read. You choose how you appear: as yourself, or anonymously, with your voice in the video but no name and no face. If you don't choose within 7 days, you appear anonymously.",
      "Se il tavolo la preserva, mostriamo la conversazione in Conversazioni come video con un riassunto e i capitoli, con autori e data. Creiamo una trascrizione per scrivere il riassunto, i capitoli e i sottotitoli e per permettere di cercare nella conversazione. Non viene mostrata come testo da leggere. Scegli come apparire: con il tuo nome oppure in forma anonima, con la tua voce nel video ma senza nome e senza volto. Se non scegli entro 7 giorni, appari in forma anonima.",
      "Si la mesa la preserva, mostramos la conversación en Conversaciones como vídeo con un resumen y capítulos, con autoría y fecha. Hacemos una transcripción para escribir el resumen, los capítulos y los subtítulos y para poder buscar en la conversación. No se muestra como texto para leer. Eliges cómo apareces: con tu nombre o de forma anónima, con tu voz en el vídeo pero sin nombre ni rostro. Si no eliges en 7 días, apareces de forma anónima."),
   li("If you answered no, your words, face and voice are left out unless you choose to join.",
      "Se hai risposto no, le tue parole, il tuo volto e la tua voce restano fuori a meno che tu non scelga di esserci.",
      "Si respondiste que no, tus palabras, tu rostro y tu voz quedan fuera salvo que elijas participar."),
   li("You can change how you appear, or leave out anything you said, at any time. What you leave out is removed, not just hidden.",
      "Puoi cambiare come appari, o togliere qualsiasi cosa tu abbia detto, in qualsiasi momento. Ciò che togli viene rimosso, non solo nascosto.",
      "Puedes cambiar cómo apareces, o dejar fuera cualquier cosa que hayas dicho, cuando quieras. Lo que dejas fuera se elimina, no solo se oculta."),
   li("Your notes are private. Only you see them, unless you send one with Ask.",
      "Le tue note sono private. Le vedi solo tu, a meno che tu non ne invii una con Chiedi.",
      "Tus notas son privadas. Solo las ves tú, salvo que envíes una con Preguntar."),
  ]))
r("<li>We use automatic tools to write the live transcript and captions, tidy notes and translate. They can make mistakes.</li>",
  li("We use automatic tools to write the transcript, summary, chapters and captions of preserved conversations, find the questions a table left open, tidy notes and translate. They can make mistakes.",
     "Usiamo strumenti automatici per scrivere la trascrizione, il riassunto, i capitoli e i sottotitoli delle conversazioni preservate, trovare le domande che un tavolo ha lasciato aperte, riordinare le note e tradurre. Possono sbagliare.",
     "Usamos herramientas automáticas para escribir la transcripción, el resumen, los capítulos y los subtítulos de las conversaciones preservadas, encontrar las preguntas que una mesa dejó abiertas, ordenar notas y traducir. Pueden equivocarse."))
r("<p>You can delete your account at any time in Settings. Your profile, notes and chats go with it. Lines you spoke in a public transcript stay in the library, credited to &quot;A guest&quot;.</p>",
  "<p>" + t("You can delete your account at any time in Settings. Your profile, notes and chats go with it. In preserved conversations you then appear anonymously. Leave out your words first if you want them removed.",
            "Puoi eliminare il tuo account in qualsiasi momento nelle Impostazioni. Profilo, note e chat vengono eliminati. Nelle conversazioni preservate apparirai in forma anonima. Togli prima le tue parole se vuoi che vengano rimosse.",
            "Puedes eliminar tu cuenta cuando quieras en Ajustes. Tu perfil, notas y chats se van con ella. En las conversaciones preservadas pasas a aparecer de forma anónima. Deja fuera antes tus palabras si quieres que se eliminen.") + "</p>")

# ---- privacy
r("<p>No ads, no data sales, no recordings of calls. You can download or delete your data at any time.</p>",
  "<p>" + t("No ads, no data sales, no AI training on your conversations. You can download or delete your data at any time.",
            "Niente pubblicità, nessuna vendita di dati, nessun addestramento di IA sulle tue conversazioni. Puoi scaricare o eliminare i tuoi dati in qualsiasi momento.",
            "Sin anuncios, sin venta de datos, sin entrenar IA con tus conversaciones. Puedes descargar o eliminar tus datos cuando quieras.") + "</p>")
r("<li>Conversations: transcripts, only when the host keeps one; your notes; your chat messages.</li>",
  li("Conversations: the video of each table; the transcript, only when the table preserves the conversation; your notes; your chat messages.",
     "Conversazioni: il video di ogni tavolo; la trascrizione, solo quando il tavolo preserva la conversazione; le tue note; i tuoi messaggi in chat.",
     "Conversaciones: el vídeo de cada mesa; la transcripción, solo cuando la mesa preserva la conversación; tus notas; tus mensajes de chat."))
r("<li>We don&#x27;t record the video or sound of tables.</li>",
  li("We don't keep a table's video unless the people who sat there choose to preserve the conversation.",
     "Non conserviamo il video di un tavolo, a meno che chi si è seduto scelga di preservare la conversazione.",
     "No conservamos el vídeo de una mesa, salvo que quienes se sentaron elijan preservar la conversación."))
r("<li>To run TimeCapsule for you: your account, tables, reminders and transcripts.</li>",
  li("To run TimeCapsule for you: your account, tables, reminders and preserved conversations.",
     "Per far funzionare TimeCapsule per te: account, tavoli, promemoria e conversazioni preservate.",
     "Para que TimeCapsule funcione para ti: tu cuenta, mesas, recordatorios y conversaciones preservadas."))
r("<li>With your consent: making a transcript public, and optional emails. You can change your mind at any time.</li>",
  li("With your consent: appearing as yourself in a preserved conversation, and optional emails. You can change your mind at any time.",
     "Con il tuo consenso: apparire con il tuo nome in una conversazione preservata, ed email facoltative. Puoi cambiare idea in qualsiasi momento.",
     "Con tu consentimiento: aparecer con tu nombre en una conversación preservada, y correos opcionales. Puedes cambiar de opinión cuando quieras."))
r("<li>People at a table see and hear you live, and can read its transcript if one is kept.</li>",
  li("People at a table see and hear you live. A preserved conversation can be read and watched in Conversations, where you appear the way you chose.",
     "Chi è al tavolo ti vede e ti sente dal vivo. Una conversazione preservata si può leggere e guardare in Conversazioni, dove appari nel modo che hai scelto.",
     "Quienes están en la mesa te ven y te oyen en directo. Una conversación preservada se puede leer y ver en Conversaciones, donde apareces como elegiste."))
r("<li>Private transcripts: until the host deletes them, or you delete your account.</li>\n"
  "<li>Public transcripts: kept in the library as a lasting record. You can ask for your name to be removed.</li>",
  li("Video of a table that is not preserved: deleted within [7 days].",
     "Video di un tavolo non preservato: eliminato entro [7 giorni].",
     "Vídeo de una mesa no preservada: se elimina en [7 días].") + "\n" +
  li("Preserved conversations: they stay in Conversations so people can revisit them and pick them up again. You can change how you appear or leave out what you said at any time.",
     "Conversazioni preservate: restano in Conversazioni perché si possano rivedere e riprendere. Puoi cambiare come appari o togliere ciò che hai detto in qualsiasi momento.",
     "Conversaciones preservadas: se quedan en Conversaciones para poder volver a ellas y retomarlas. Puedes cambiar cómo apareces o dejar fuera lo que dijiste cuando quieras."))

s = open(P, encoding='utf8').read()
if '<!--tp-rules-->' in s:
    print('already applied')
else:
    for a, b in R:
        assert s.count(a) == 1, (a[:70], s.count(a))
        s = s.replace(a, b)
    assert s.count('>Draft of 8 November 2026<') == 2
    s = s.replace('>Draft of 8 November 2026<', '>Draft of 9 December 2026<')
    s = s.replace('<article class="art" id="d-terms"', '<!--tp-rules--><article class="art" id="d-terms"', 1)
    key = "window.TCI18N_DICT={"
    assert s.count(key) == 1
    for k, v in N.items():
        s = s.replace(key, key + json.dumps(k, ensure_ascii=False) + ":" + json.dumps(v, ensure_ascii=False).replace('</', '<\\/') + ",", 1)
    open(P, 'w', encoding='utf8').write(s); print('terms and privacy rules')
