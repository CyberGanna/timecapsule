#!/usr/bin/env python3
"""FAQ and Guides checked against the site (2026-12-23). What was out of date:
- the question system (Ask / Later / Ask the table, Keep) left the Live Table: guests write to the host in Chat, Notes is a plain notepad;
- the host can do more than "only the notes": mute, camera off, remove, a message on screen;
- "Asked for" is no longer in Host a table; coins to award expire after 7 days, not "a few days"; the FAQ has 7 topics.
New FAQ questions: listening without a chair, hiding a picture.
TimeCoins to award still say 8, as on the site today (following the table size is a separate change).
Idempotent. Run after onboarding-2step/, one-chair/, host-steps/patch_help.py, before lang-dormant/ and fouc/.
Greek is paused: the Greek slot of new entries holds the English text."""
import os, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# old text, (new EN, IT, ES)
REP = [
 # FAQ
 ("Only you. A note leaves your Notes tab only when you choose Ask, which sends it to the host.",
  ("Only you. Nobody else at the table can see them, not even the host.",
   "Solo tu. Nessun altro al tavolo può vederle, nemmeno l'host.",
   "Solo tú. Nadie más en la mesa puede verlas, ni siquiera el anfitrión.")),
 ("Only the notes. Questions guests send with Ask come to the host, who decides when to put them to the table. The host can't read or stop private messages.",
  ("The host can mute someone, turn off a camera or remove a person from the table, and can show a message on everyone's screen. Only you can turn your camera back on. The host can't read or stop private messages between guests.",
   "L'host può silenziare qualcuno, spegnere una videocamera o rimuovere una persona dal tavolo, e può mostrare un messaggio sullo schermo di tutti. Solo tu puoi riaccendere la tua videocamera. L'host non può leggere né fermare i messaggi privati tra ospiti.",
   "El anfitrión puede silenciar a alguien, apagar una cámara o quitar a una persona de la mesa, y puede mostrar un mensaje en la pantalla de todos. Solo tú puedes volver a encender tu cámara. El anfitrión no puede leer ni detener los mensajes privados entre invitados.")),
 ("Bring the table back to the question. If it goes on, report the person from their profile. Reports are read by our team.",
  ("Bring the table back to the question. If it goes on, open People to mute the person or remove them from the table, and report them from their profile. Reports are read by our team.",
   "Riporta il tavolo alla domanda. Se continua, apri Persone per silenziare la persona o rimuoverla dal tavolo, e segnalala dal suo profilo. Le segnalazioni le legge il nostro team.",
   "Vuelve a llevar la mesa a la pregunta. Si sigue, abre Personas para silenciar a la persona o quitarla de la mesa, y denúnciala desde su perfil. Nuestro equipo lee las denuncias.")),
 ("Tap Host it on the card, or choose it under Asked for in Host a table. If someone named you, the invitation is in your notifications. The subject stays as people asked for it, the table is Open with listeners, and it starts at least a day ahead and within 14 days. There's no Invite button: the backers are notified and have the first 24 hours to take a chair, then any free chair is open to everyone.",
  ("Tap Host it on the card. If someone named you, the invitation is in your notifications. The subject stays as people asked for it, the table is Open with listeners, and it starts at least a day ahead and within 14 days. There's no Invite button: the backers are notified and have the first 24 hours to take a chair, then any free chair is open to everyone.",
   "Tocca Ospitalo sulla scheda. Se qualcuno ha indicato te, trovi l'invito nelle notifiche. Il tema resta come è stato chiesto, il tavolo è Aperto con ascoltatori e inizia almeno un giorno dopo ed entro 14 giorni. Non c'è il pulsante Invita: chi l'ha sostenuto riceve una notifica e ha le prime 24 ore per prendere un posto, poi i posti liberi sono aperti a tutti.",
   "Toca Organizarla en la tarjeta. Si alguien te nombró, la invitación está en tus notificaciones. El tema queda como se pidió, la mesa es Abierta con oyentes y empieza al menos un día después y dentro de 14 días. No hay botón Invitar: quienes la apoyaron reciben un aviso y tienen las primeras 24 horas para tomar una silla; después, las sillas libres quedan abiertas a todos.")),
 ("Anyone can take part, backer or not: everyone can listen in and send the host a question.",
  ("Anyone can take part, backer or not: everyone can listen in and send the host a message.", None, None)),
 ("Can listeners ask a question?",
  ("Can listeners write to the host?", "Chi ascolta può scrivere all'host?", "¿Pueden los oyentes escribir al anfitrión?")),
 ("Yes. Listeners can send one written question to the host every 10 minutes. The host decides if it reaches the table. Listeners have no microphone or chat.",
  ("Yes, when the table is full. Choose Send message to host: only the host sees it, and you can send one every 10 minutes. If a chair is free, you can join the table instead. Listeners have no microphone or camera.",
   "Sì, quando il tavolo è pieno. Scegli Invia un messaggio all'host: lo vede solo l'host, e puoi inviarne uno ogni 10 minuti. Se c'è un posto libero, puoi invece entrare al tavolo. Chi ascolta non ha microfono né videocamera.",
   "Sí, cuando la mesa está completa. Elige Enviar mensaje al anfitrión: solo lo ve el anfitrión, y puedes enviar uno cada 10 minutos. Si hay una silla libre, puedes unirte a la mesa. Los oyentes no tienen micrófono ni cámara.")),
 # Guides
 ("Private notes on the side, and the two ways to use them.",
  ("A private notepad on the side, only for you.", "Un blocco note privato a lato, solo per te.", "Un bloc de notas privado al lado, solo para ti.")),
 ("6 topics", ("7 topics", "7 argomenti", "7 temas")),
 ("Your one control is the notes: questions guests send with Ask come to you, and you decide when to put them to the table. Private messages between guests are theirs, and you can't see or stop them.",
  ("If you need to, open People to mute someone, turn off a camera or remove a person. In Chat, choose On screen to show a message to the whole table. Private messages between guests are theirs, and you can't see or stop them.", None, None)),
 ("Share the table link, or use Invite friends to save a chair",
  ("Share the table link. If your table is already open, you'll find it at the top while you wait. You can also use Invite friends to save a chair", None, None)),
 ("Coins you don't award expire after a few days.", ("Coins you don't award expire after 7 days.", None, None)),
 ("Notes are for you: an idea to remember, or a question for the host.",
  ("Notes are for you: an idea to remember, or something you'd like to say later.", None, None)),
]
# whole paragraphs for the partial replacements above (EN, IT, ES)
FULL = [
 ("Anyone can take part, backer or not: everyone can listen in and send the host a message. The chairs go to the first backers who take one, until the table is full. Backers who listen still count, so their coins go to the host. If you don't come at all, your coins stay on hold and the topic can be hosted again.",
  "Chiunque può partecipare, che l'abbia sostenuto o no: tutti possono ascoltare e inviare un messaggio all'host. Le sedie vanno ai primi sostenitori che le prendono, finché il tavolo è pieno. Anche i sostenitori che ascoltano contano, quindi le loro monete vanno a chi ospita. Se non vieni affatto, le tue monete restano in sospeso e il tema può essere ospitato di nuovo.",
  "Cualquiera puede participar, la haya apoyado o no: todos pueden escuchar y enviar un mensaje al anfitrión. Las sillas son para los primeros que la apoyaron y las toman, hasta que la mesa se llena. Quienes la apoyaron y escuchan también cuentan, así que sus monedas van a quien organiza. Si no vienes, tus monedas quedan en espera y el tema puede organizarse de nuevo."),
 ("Open with the question and a short welcome, and bring in the quieter voices. If you need to, open People to mute someone, turn off a camera or remove a person. In Chat, choose On screen to show a message to the whole table. Private messages between guests are theirs, and you can't see or stop them.",
  "Apri con la domanda e un breve benvenuto, e coinvolgi le voci più silenziose. Se serve, apri Persone per silenziare qualcuno, spegnere una videocamera o rimuovere una persona. In Chat scegli Sullo schermo per mostrare un messaggio a tutto il tavolo. I messaggi privati tra ospiti sono loro: non puoi vederli né fermarli.",
  "Abre con la pregunta y una breve bienvenida, y da espacio a las voces más calladas. Si hace falta, abre Personas para silenciar a alguien, apagar una cámara o quitar a una persona. En Chat elige En pantalla para mostrar un mensaje a toda la mesa. Los mensajes privados entre invitados son suyos: no puedes verlos ni detenerlos."),
 ("Share the table link. If your table is already open, you'll find it at the top while you wait. You can also use Invite friends to save a chair for someone next to yours: when you sit together you both gain 5 TimeCoins. Before the table, My tables shows who is coming and lets you message your guests. You can invite more people than you have chairs: the first to accept sit, and the others get the next chair that frees up.",
  "Condividi il link del tavolo. Se il tavolo è già aperto, lo trovi in alto mentre aspetti. Puoi anche usare Invita amici per tenere un posto a qualcuno accanto al tuo: quando vi sedete insieme guadagnate entrambi 5 TimeCoins. Prima del tavolo, I miei tavoli mostra chi viene e ti permette di scrivere agli ospiti. Puoi invitare più persone dei posti che hai: chi accetta per primo si siede, gli altri prendono il prossimo posto che si libera.",
  "Comparte el enlace de la mesa. Si tu mesa ya está abierta, lo encuentras arriba mientras esperas. También puedes usar Invitar amigos para guardar una silla a alguien junto a la tuya: cuando os sentáis juntos, ambos ganáis 5 TimeCoins. Antes de la mesa, Mis mesas muestra quién viene y te permite escribir a tus invitados. Puedes invitar a más personas que sillas tienes: los primeros en aceptar se sientan, y los demás reciben la siguiente silla que quede libre."),
 ("After each table you finish, you get 8 TimeCoins to award. Split them between the host and the guests who inspired you. Coins you don't award expire after 7 days.",
  "Dopo ogni tavolo che porti a termine ricevi 8 TimeCoins da assegnare. Dividili tra l'host e gli ospiti che ti hanno ispirato. Le monete non assegnate scadono dopo 7 giorni.",
  "Después de cada mesa que terminas recibes 8 TimeCoins para dar. Repártelos entre el anfitrión y los invitados que te inspiraron. Las monedas que no das caducan a los 7 días."),
 ("Open the Notes tab and start typing. Notes are for you: an idea to remember, or something you'd like to say later.",
  "Apri la scheda Note e inizia a scrivere. Le note sono per te: un'idea da ricordare, o qualcosa che vorresti dire più tardi.",
  "Abre la pestaña Notas y empieza a escribir. Las notas son para ti: una idea que recordar, o algo que te gustaría decir más tarde."),
]
# Notes guide: two steps rewritten
N_A, N_B = '  <li><div class="body"><h2>Two ways to use a note</h2>', '</ol>'
N1 = ("Find them again", "Ritrovale", "Vuelve a encontrarlas")
N1P = ("Your notes wait for you in My tables after the table ends. You can export them as a text file.",
       "Le tue note ti aspettano in I miei tavoli dopo la fine del tavolo. Puoi esportarle come file di testo.",
       "Tus notas te esperan en Mis mesas cuando la mesa termina. Puedes exportarlas como archivo de texto.")
N2 = ("Want to ask the host something?", "Vuoi chiedere qualcosa all'host?", "¿Quieres preguntar algo al anfitrión?")
N2P = ("Open Chat and pick the host. Only the two of you see the message. Your notes stay with you.",
       "Apri Chat e scegli l'host. Il messaggio lo vedete solo voi due. Le tue note restano con te.",
       "Abre Chat y elige al anfitrión. Solo vosotros dos veis el mensaje. Tus notas se quedan contigo.")
NEW_NOTES = ''.join('  <li><!--tc-helpreview--><div class="body"><h2>%s</h2><p>%s</p></div></li>\n' % (a[0], b[0]) for a, b in ((N1, N1P), (N2, N2P))) + ' '
FLAGS = '<div><span class="flag k"><svg><use href="#i-pin"/></svg>Keep</span><span class="flag a"><svg><use href="#i-q"/></svg>Ask</span></div>'
# new FAQ questions, placed before "Who can see my notes?"
QA = [
 (("Can I listen without taking a chair?", "Posso ascoltare senza prendere un posto?", "¿Puedo escuchar sin ocupar una silla?"),
  ("Yes. Choose Listen in on a live table to hear it while you look around. When a table is full, you can also choose Enter as listener to watch it. You have no microphone or camera.",
   "Sì. Scegli Ascolta su un tavolo live per sentirlo mentre dai un'occhiata in giro. Quando un tavolo è pieno, puoi anche scegliere Entra come ascoltatore per guardarlo. Non hai microfono né videocamera.",
   "Sí. Elige Escuchar en una mesa en directo para oírla mientras miras lo demás. Cuando una mesa está completa, también puedes elegir Entrar como oyente para verla. No tienes micrófono ni cámara.")),
 (("Can I hide someone's picture?", "Posso nascondere l'immagine di qualcuno?", "¿Puedo ocultar la imagen de alguien?"),
  ("Yes, your own too. On a phone, swipe the picture away. On a computer, point at it and choose Hide. It changes only your screen, you still hear the person, and they aren't told. Tap their name to bring the picture back.",
   "Sì, anche la tua. Sul telefono, scorri via l'immagine. Al computer, passaci sopra e scegli Nascondi. Cambia solo il tuo schermo, continui a sentire la persona, e non viene avvisata. Tocca il suo nome per farla tornare.",
   "Sí, también la tuya. En el teléfono, desliza la imagen. En el ordenador, pasa el cursor y elige Ocultar. Solo cambia tu pantalla, sigues oyendo a la persona y no se le avisa. Toca su nombre para recuperarla.")),
]
QA_AT = '<summary><span>Who can see my notes?</span>'
WORDS = [n for _, n in REP if n[1]] + FULL + [N1, N1P, N2, N2P, ("On screen", "Sullo schermo", "En pantalla")] + [x for qa in QA for x in qa]

def split_dict(h):  # page text without the dictionary, so old keys stay untouched
    k = h.find('window.TCI18N_DICT={')
    if k < 0: return h, '', ''
    e = h.find('</script>', k)
    return h[:k], h[k:e], h[e:]

def content(h):
    for a, n in REP: h = h.replace(a, n[0])
    h = h.replace('Tap Host it on the card, or choose it under Asked for in Host a table.', 'Tap Host it on the card.')  # the page writes There&#39;s, so the full sentence above only matches the sources
    h = h.replace(FLAGS, '')
    h = h.replace('<span class="ub teal">Ask the table</span><span class="ub gh">Later</span>', '<span class="ub teal">On screen</span>')
    i = h.find(N_A)
    if i >= 0: h = h[:i] + NEW_NOTES + h[h.index(N_B, i):]
    if QA_AT in h and QA[0][0][0] not in h:
        i = h.rindex(' <details', 0, h.index(QA_AT))
        h = h[:i] + ''.join(' <details><!--tc-helpreview--><summary><span>%s</span><svg><use href="#i-plus"/></svg></summary><p>%s</p></details>\n' % (q[0], a[0]) for q, a in QA) + h[i:]
    return h

for f in ['help/faq-body.html', 'help/guides-body.html', 'help/timecapsule-faq.html', 'help/timecapsule-guides.html', 'legal/guides-live.html']:
    p = os.path.join(ROOT, f); h = o = open(p, encoding='utf8').read()
    a, d, z = split_dict(h); a, z = content(a), content(z)
    if d:
        head = 'window.TCI18N_DICT={'
        add = ''.join(json.dumps(w[0]) + ':' + json.dumps([w[1], w[2], w[0]], ensure_ascii=False) + ',' for w in WORDS if json.dumps(w[0]) + ':' not in d)
        d = head + add + d[len(head):]
    h = a + d + z
    if h != o: open(p, 'w', encoding='utf8').write(h); print('patched', f)
p = os.path.join(ROOT, 'help/dict-help.txt'); h = o = open(p, encoding='utf8').read()
for w in WORDS:
    if ('\n' + w[0] + '|') not in h: h = h.rstrip('\n') + '\n' + '|'.join(w) + '\n'
if h != o: open(p, 'w', encoding='utf8').write(h); print('patched help/dict-help.txt')
