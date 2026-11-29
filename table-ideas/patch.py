"""Table ideas (pledges) in the product, as agreed with Gabriele 2026-11-28.
Rules and picture: table-ideas/proposal.html.

- Tables page (agenda.html): row "Tables people are asking for" after the last day,
  in-card "Back it" picker (5-20 coins, optional named host), "Ask for a table" card,
  follows the topic filter, #ideas scrolls to it; sample table "Wind and the future
  of energy" shows "Asked for by 12 people".
- Create a table (agenda.html + create.html): "Asked for" group at the top of the
  Suggestions menu; picking one locks the subject, forces Open + a later date and
  shows the payout note. create.html#asked opens the invited idea directly.
- Bell (notifications.html): private host invitation, backed table happening, coins paid.
- TimeCoins page: "Back a table idea" goes to the row on the Tables page; wording.

Usage: python3 table-ideas/patch.py   (from the repo root; idempotent)
After rebuilding any of these pages, run this again.
"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AGENDA = os.path.join(ROOT, "help/live-pages/agenda.html")
CREATE = os.path.join(ROOT, "help/live-pages/create.html")
NOTIF = os.path.join(ROOT, "notifications/notifications.html")
COINS = os.path.join(ROOT, "timecoins/timecapsule-timecoins.html")
COINS_BODY = os.path.join(ROOT, "timecoins/body.html")

# English | Italian | Spanish | Greek
DICT = {
 "How backed tables work": ["Come funzionano i tavoli sostenuti", "Cómo funcionan las mesas apoyadas", "Πώς λειτουργούν τα τραπέζια με στήριξη"],
 "Back a topic you'd like to talk about with 5, 10 or 20 TimeCoins. You can cancel any time before someone hosts it.": ["Sostieni un tema di cui vorresti parlare con 5, 10 o 20 TimeCoins. Puoi annullare in qualsiasi momento prima che qualcuno lo ospiti.", "Apoya un tema del que te gustaría hablar con 5, 10 o 20 TimeCoins. Puedes cancelar en cualquier momento antes de que alguien la organice.", "Στήριξε ένα θέμα που θα ήθελες να συζητήσεις με 5, 10 ή 20 TimeCoins. Μπορείς να ακυρώσεις οποιαδήποτε στιγμή πριν το φιλοξενήσει κάποιος."],
 "We notify you as soon as a host sets the date and time.": ["Ti avvisiamo appena chi ospita fissa data e ora.", "Te avisamos en cuanto un anfitrión fije la fecha y la hora.", "Σε ειδοποιούμε μόλις ένας οικοδεσπότης ορίσει ημερομηνία και ώρα."],
 "Backers get the first 24 hours to take a chair. Anyone can listen in and send the host a question.": ["Chi ha sostenuto ha le prime 24 ore per prendere una sedia. Chiunque può ascoltare e mandare una domanda a chi ospita.", "Quienes la apoyaron tienen las primeras 24 horas para tomar una silla. Cualquiera puede escuchar y enviar una pregunta al anfitrión.", "Οι υποστηρικτές έχουν τις πρώτες 24 ώρες για να πάρουν καρέκλα. Όλοι μπορούν να ακούσουν και να στείλουν ερώτηση στον οικοδεσπότη."],
 "After the table, you answer one question: Was this the table you backed? Yes sends your coins to the host. Not really keeps them on the topic for the next host.": ["Dopo il tavolo rispondi a una domanda: Era il tavolo che hai sostenuto? Sì manda le monete a chi ha ospitato. Non proprio le lascia sul tema per il prossimo host.", "Después de la mesa respondes una pregunta: ¿Era la mesa que apoyaste? Sí envía tus monedas al anfitrión. No del todo las deja en el tema para el próximo anfitrión.", "Μετά το τραπέζι απαντάς σε μία ερώτηση: Ήταν το τραπέζι που στήριξες; Το Ναι στέλνει τα νομίσματα στον οικοδεσπότη. Το Όχι ακριβώς τα κρατά στο θέμα για τον επόμενο οικοδεσπότη."],
 "To host one, you need at least 3 tables hosted with good ratings.": ["Per ospitarne uno servono almeno 3 tavoli ospitati con buone valutazioni.", "Para organizar una necesitas al menos 3 mesas organizadas con buenas valoraciones.", "Για να φιλοξενήσεις ένα, χρειάζεσαι τουλάχιστον 3 τραπέζια που φιλοξένησες με καλές αξιολογήσεις."],
 "Read the full FAQ": ["Leggi tutte le FAQ", "Leer todas las preguntas", "Διάβασε όλες τις ερωτήσεις"],
 "Got it": ["Ho capito", "Entendido", "Κατάλαβα"],
 "Not ready to host yet? Back one, or suggest your own topic. Or host it, if you like.": ["Non ancora pronto a ospitare? Sostienine uno o suggerisci il tuo argomento. Oppure ospitalo tu, se ti va.", "¿Aún no estás listo para organizar? Apoya una o sugiere tu propio tema. O organízala tú, si quieres.", "Δεν είσαι ακόμα έτοιμος να φιλοξενήσεις; Στήριξε ένα ή πρότεινε το δικό σου θέμα. Ή φιλοξένησέ το εσύ, αν θέλεις."],
 "Have a topic in mind?": ["Hai un argomento in mente?", "¿Tienes un tema en mente?", "Έχεις κάποιο θέμα στο μυαλό σου;"],
 "Write it, choose 5 to 20 coins, and name a host if you like. You take a chair or listen in.": ["Scrivilo, scegli da 5 a 20 monete e, se vuoi, indica chi ospita. Tu prendi una sedia o ascolti.", "Escríbelo, elige de 5 a 20 monedas y, si quieres, nombra a quien la organice. Tú tomas una silla o escuchas.", "Γράψ' το, διάλεξε από 5 έως 20 νομίσματα και, αν θέλεις, πρότεινε οικοδεσπότη. Εσύ παίρνεις μια καρέκλα ή ακούς."],
 "Not ready to host?": ["Non te la senti di ospitare?", "¿No te sientes listo para organizar?", "Δεν είσαι έτοιμος να φιλοξενήσεις;"],
 "Say what you'd like to talk about and put 5 to 20 coins behind it. Someone else hosts it, and you take a chair or listen in.": ["Di' di cosa vorresti parlare e mettici da 5 a 20 monete. Qualcun altro lo ospita, e tu prendi una sedia o ascolti.", "Di de qué te gustaría hablar y pon de 5 a 20 monedas. Otra persona la organiza, y tú tomas una silla o escuchas.", "Πες για τι θα ήθελες να μιλήσεις και βάλε από 5 έως 20 νομίσματα. Κάποιος άλλος το φιλοξενεί κι εσύ παίρνεις μια καρέκλα ή ακούς."],
 "Tables people are asking for": ["Tavoli che le persone chiedono", "Mesas que la gente pide", "Τραπέζια που ζητά ο κόσμος"],
 "Back one with TimeCoins. The host receives them after the table.": ["Sostienine uno con i TimeCoins. Chi ospita li riceve dopo il tavolo.", "Apoya una con TimeCoins. Quien la organice los recibe después de la mesa.", "Στήριξε ένα με TimeCoins. Ο οικοδεσπότης τα παίρνει μετά το τραπέζι."],
 "people asked": ["persone l'hanno chiesto", "personas lo pidieron", "άτομα το ζήτησαν"],
 "person asked": ["persona l'ha chiesto", "persona lo pidió", "άτομο το ζήτησε"],
 "Back it": ["Sostienilo", "Apóyalo", "Στήριξέ το"],
 "You backed it": ["L'hai sostenuto", "Lo apoyaste", "Το στήριξες"],
 "You asked for it": ["L'hai chiesto tu", "Lo pediste tú", "Το ζήτησες εσύ"],
 "TimeCoins on hold": ["TimeCoins in sospeso", "TimeCoins en espera", "TimeCoins σε αναμονή"],
 "Take them back": ["Riprendili", "Recupéralos", "Πάρ' τα πίσω"],
 "Pledge a few TimeCoins. Cancel any time before someone hosts it.": ["Impegna qualche TimeCoin. Puoi annullare in qualsiasi momento prima che qualcuno lo ospiti.", "Compromete unas TimeCoins. Cancela cuando quieras antes de que alguien la organice.", "Δέσμευσε μερικά TimeCoins. Ακύρωσε όποτε θέλεις πριν το φιλοξενήσει κάποιος."],
 "Who would you like to host it?": ["Chi vorresti come host?", "¿A quién te gustaría como anfitrión?", "Ποιον θα ήθελες για οικοδεσπότη;"],
 "Search people (optional)": ["Cerca persone (facoltativo)", "Busca personas (opcional)", "Αναζήτηση ατόμων (προαιρετικό)"],
 "Only people who have hosted at least 3 tables can be asked.": ["Si può chiedere solo a chi ha già ospitato almeno 3 tavoli.", "Solo se puede pedir a quien ya organizó al menos 3 mesas.", "Μπορείς να ζητήσεις μόνο από όσους έχουν φιλοξενήσει τουλάχιστον 3 τραπέζια."],
 "Nobody found who has hosted before.": ["Nessuno trovato tra chi ha già ospitato.", "No se encontró a nadie que haya organizado antes.", "Δεν βρέθηκε κανείς που έχει φιλοξενήσει ξανά."],
 "Remove": ["Rimuovi", "Quitar", "Αφαίρεση"],
 "Only they will know.": ["Lo saprà solo questa persona.", "Solo esa persona lo sabrá.", "Θα το ξέρει μόνο αυτό το άτομο."],
 "Suggest": ["Suggerisci", "Sugerir", "Πρότεινε"],
 "You are pledging": ["Stai impegnando", "Vas a comprometer", "Δεσμεύεις"],
 "Your TimeCoins are set aside for this topic. You can cancel any time before someone hosts it. We'll notify you as soon as a host sets the date and time.": ["Le tue TimeCoins sono messe da parte per questo tema. Puoi annullare in qualsiasi momento prima che qualcuno lo ospiti. Ti avviseremo appena chi ospita fissa data e ora.", "Tus TimeCoins quedan reservadas para este tema. Puedes cancelar cuando quieras antes de que alguien la organice. Te avisaremos en cuanto quien organiza fije la fecha y la hora.", "Τα TimeCoins σου κρατιούνται για αυτό το θέμα. Μπορείς να ακυρώσεις όποτε θέλεις πριν το φιλοξενήσει κάποιος. Θα σε ειδοποιήσουμε μόλις ο οικοδεσπότης ορίσει ημερομηνία και ώρα."],
 "OK": ["OK", "OK", "OK"],
 "Suggest a topic": ["Suggerisci un argomento", "Sugiere un tema", "Πρότεινε ένα θέμα"],
 "Can't find your table?": ["Non trovi il tuo tavolo?", "¿No encuentras tu mesa?", "Δεν βρίσκεις το τραπέζι σου;"],
 "Name a subject, pick a topic, put 5 to 20 coins behind it.": ["Scrivi un argomento, scegli un tema, mettici da 5 a 20 monete.", "Escribe un asunto, elige un tema, pon de 5 a 20 monedas.", "Γράψε ένα θέμα, διάλεξε κατηγορία, βάλε από 5 έως 20 νομίσματα."],
 "Ask for a table": ["Chiedi un tavolo", "Pide una mesa", "Ζήτησε ένα τραπέζι"],
 "e.g. Is boredom good for us?": ["es. La noia ci fa bene?", "p. ej. ¿Nos sienta bien el aburrimiento?", "π.χ. Μας κάνει καλό η βαρεμάρα;"],
 "Nobody has asked for a table on this topic yet.": ["Nessuno ha ancora chiesto un tavolo su questo tema.", "Nadie ha pedido todavía una mesa sobre este tema.", "Κανείς δεν έχει ζητήσει ακόμα τραπέζι σε αυτό το θέμα."],
 "Backed. Your coins are on hold until the table happens.": ["Sostenuto. Le tue monete restano in sospeso finché il tavolo non si fa.", "Apoyada. Tus monedas quedan en espera hasta que se celebre la mesa.", "Το στήριξες. Τα νομίσματά σου μένουν σε αναμονή μέχρι να γίνει το τραπέζι."],
 "Asked. Your coins are on hold until the table happens.": ["Chiesto. Le tue monete restano in sospeso finché il tavolo non si fa.", "Pedida. Tus monedas quedan en espera hasta que se celebre la mesa.", "Το ζήτησες. Τα νομίσματά σου μένουν σε αναμονή μέχρι να γίνει το τραπέζι."],
 "Your coins are back in To use.": ["Le tue monete sono tornate in Da usare.", "Tus monedas han vuelto a Para usar.", "Τα νομίσματά σου επέστρεψαν στο Προς χρήση."],
 "Write what you'd like to talk about first.": ["Scrivi prima di cosa vorresti parlare.", "Escribe primero de qué te gustaría hablar.", "Γράψε πρώτα για τι θα ήθελες να μιλήσεις."],
 "Asked for by": ["Chiesto da", "Pedida por", "Το ζήτησαν"],
 "people": ["persone", "personas", "άτομα"],
 "Backed by": ["Sostenuto da", "Apoyada por", "Το στηρίζουν"],
 "person": ["persona", "persona", "άτομο"],
 "Anyone can listen and ask": ["Tutti possono ascoltare e fare domande", "Todos pueden escuchar y preguntar", "Όλοι μπορούν να ακούσουν και να ρωτήσουν"],
 "Listeners welcome": ["Ascoltatori benvenuti", "Oyentes bienvenidos", "Ακροατές ευπρόσδεκτοι"],
 "Listen in": ["Ascolta", "Escuchar", "Άκου"],
 # Create a table
 "Asked for": ["Richiesti", "Pedidas", "Ζητημένα"],
 "People asked for this table and put TimeCoins behind it.": ["Alcune persone hanno chiesto questo tavolo e ci hanno messo dei TimeCoins.", "Hay personas que pidieron esta mesa y pusieron TimeCoins.", "Κάποιοι ζήτησαν αυτό το τραπέζι και έβαλαν TimeCoins."],
 "After the table you receive the coins of each person who sat or listened for 10 minutes. The table needs at least 30 minutes and 3 guests.": ["Dopo il tavolo ricevi le monete di ogni persona che si è seduta o ha ascoltato per 10 minuti. Il tavolo deve durare almeno 30 minuti, con almeno 3 ospiti.", "Después de la mesa recibes las monedas de cada persona que se sentó o escuchó durante 10 minutos. La mesa necesita al menos 30 minutos y 3 invitados.", "Μετά το τραπέζι παίρνεις τα νομίσματα κάθε ατόμου που κάθισε ή άκουσε για 10 λεπτά. Το τραπέζι χρειάζεται τουλάχιστον 30 λεπτά και 3 καλεσμένους."],
 "The table is Open, so anyone can listen in. Set it for tomorrow or later, so the people who asked can plan to come. For the first 24 hours, only they can take a chair.": ["Il tavolo è Aperto, quindi chiunque può ascoltare. Fissalo da domani in poi, così chi l'ha chiesto può organizzarsi per venire. Nelle prime 24 ore solo loro possono prendere una sedia.", "La mesa es Abierta, así que cualquiera puede escuchar. Ponla para mañana o más adelante, para que quienes la pidieron puedan organizarse para venir. Durante las primeras 24 horas, solo ellos pueden tomar una silla.", "Το τραπέζι είναι Ανοιχτό, οπότε όλοι μπορούν να ακούσουν. Όρισέ το για αύριο ή αργότερα, ώστε όσοι το ζήτησαν να μπορούν να κανονίσουν να έρθουν. Τις πρώτες 24 ώρες μόνο εκείνοι μπορούν να πάρουν καρέκλα."],
 "The subject stays as people asked for it.": ["L'argomento resta come le persone l'hanno chiesto.", "El asunto se queda como lo pidieron.", "Το θέμα μένει όπως το ζήτησαν."],
 "Choose another subject": ["Scegli un altro argomento", "Elige otro asunto", "Διάλεξε άλλο θέμα"],
 "Asked-for tables are Open and at least a day ahead.": ["I tavoli richiesti sono aperti e almeno un giorno dopo.", "Las mesas pedidas son abiertas y con al menos un día de antelación.", "Τα ζητημένα τραπέζια είναι ανοιχτά και τουλάχιστον μία μέρα μετά."],
 # Bell
 "12 people would like you to host": ["12 persone vorrebbero che fossi tu a ospitare", "12 personas quieren que seas el anfitrión", "12 άτομα θα ήθελαν να είσαι οικοδεσπότης"],
 "Only you can see this": ["Lo vedi solo tu", "Solo tú puedes verlo", "Το βλέπεις μόνο εσύ"],
 "6 days to answer": ["6 giorni per rispondere", "6 días para responder", "6 μέρες για να απαντήσεις"],
 "They backed it with 140 TimeCoins. You receive them after the table, from each person who sits or listens for 10 minutes.": ["L'hanno sostenuto con 140 TimeCoins. Li ricevi dopo il tavolo, da ogni persona che si siede o ascolta per 10 minuti.", "La apoyaron con 140 TimeCoins. Los recibes después de la mesa, de cada persona que se siente o escuche durante 10 minutos.", "Το στήριξαν με 140 TimeCoins. Τα παίρνεις μετά το τραπέζι, από κάθε άτομο που κάθεται ή ακούει για 10 λεπτά."],
 "Host it": ["Ospitalo", "Organízala", "Φιλοξένησέ το"],
 "Not this time. Others can still pick it up.": ["Non questa volta. Altri possono ancora sceglierlo.", "Esta vez no. Otros todavía pueden elegirla.", "Όχι αυτή τη φορά. Άλλοι μπορούν ακόμα να το αναλάβουν."],
 "What are tables people are asking for?": ["Cosa sono i tavoli che le persone chiedono?", "¿Qué son las mesas que la gente pide?", "Τι είναι τα τραπέζια που ζητά ο κόσμος;"],
 "Topics people would like to talk about but don't want to host. They appear in one row on the Tables page. Anyone who has hosted at least 3 tables with good ratings can pick one up.": ["Argomenti di cui le persone vorrebbero parlare senza ospitare. Compaiono in una riga nella pagina Tavoli. Chi ha già ospitato almeno 3 tavoli con buone valutazioni può sceglierne uno.", "Temas de los que a la gente le gustaría hablar sin organizar. Aparecen en una fila de la página Mesas. Quien ya organizó al menos 3 mesas con buenas valoraciones puede elegir uno.", "Θέματα για τα οποία κάποιοι θα ήθελαν να μιλήσουν χωρίς να φιλοξενήσουν. Εμφανίζονται σε μία σειρά στη σελίδα Τραπέζια. Όποιος έχει φιλοξενήσει τουλάχιστον 3 τραπέζια με καλές αξιολογήσεις μπορεί να αναλάβει ένα."],
 "How do I suggest a topic?": ["Come suggerisco un argomento?", "¿Cómo sugiero un tema?", "Πώς προτείνω ένα θέμα;"],
 "On the Tables page, tap Suggest a topic. Write the subject, put 5 to 20 TimeCoins behind it and, if you like, name someone to host. Only they will know.": ["Nella pagina Tavoli tocca Suggerisci un argomento. Scrivi il tema, metti da 5 a 20 TimeCoins e, se vuoi, indica chi vorresti che ospitasse. Lo saprà solo quella persona.", "En la página Mesas, toca Sugiere un tema. Escribe el asunto, pon de 5 a 20 TimeCoins y, si quieres, nombra a quien te gustaría que la organizara. Solo esa persona lo sabrá.", "Στη σελίδα Τραπέζια πάτησε Πρότεινε ένα θέμα. Γράψε το θέμα, βάλε 5 έως 20 TimeCoins και, αν θέλεις, όρισε ποιον θα ήθελες να φιλοξενήσει. Μόνο εκείνος θα το ξέρει."],
 "What does Back it mean?": ["Cosa significa Sostienilo?", "¿Qué significa Apóyala?", "Τι σημαίνει Στήριξέ το;"],
 "You'd like that table too, so you set aside 5, 10 or 20 TimeCoins for it. You can cancel any time before someone hosts it, and we'll notify you as soon as a host sets the date and time.": ["Vorresti anche tu quel tavolo, quindi metti da parte 5, 10 o 20 TimeCoins. Puoi annullare in qualsiasi momento prima che qualcuno lo ospiti, e ti avviseremo appena chi ospita fissa data e ora.", "Tú también quieres esa mesa, así que reservas 5, 10 o 20 TimeCoins. Puedes cancelar cuando quieras antes de que alguien la organice, y te avisaremos en cuanto quien organiza fije la fecha y la hora.", "Θέλεις κι εσύ αυτό το τραπέζι, οπότε κρατάς 5, 10 ή 20 TimeCoins γι' αυτό. Μπορείς να ακυρώσεις όποτε θέλεις πριν το φιλοξενήσει κάποιος, και θα σε ειδοποιήσουμε μόλις ο οικοδεσπότης ορίσει ημερομηνία και ώρα."],
 "How do I host one?": ["Come ne ospito uno?", "¿Cómo organizo una?", "Πώς φιλοξενώ ένα;"],
 "Tap Host it on the card, or choose it under Asked for in Create a table. If someone named you, the invitation is in your notifications. The subject stays as people asked for it, the table is Open with listeners, and it starts at least a day ahead and within 14 days. There's no Invite button: the backers are notified and have the first 24 hours to take a chair, then any free chair is open to everyone.": ["Tocca Ospitalo sulla scheda, oppure sceglilo in Richiesti dentro Crea un tavolo. Se qualcuno ti ha indicato, l'invito è tra le tue notifiche. Il tema resta quello richiesto, il tavolo è Aperto con ascoltatori e inizia tra almeno un giorno ed entro 14 giorni. Non c'è il pulsante Invita: i sostenitori vengono avvisati e hanno le prime 24 ore per prendere una sedia, poi ogni sedia libera è aperta a tutti.", "Toca Organízala en la tarjeta, o elígela en Pedidas dentro de Crear una mesa. Si alguien te nombró, la invitación está en tus notificaciones. El tema queda como se pidió, la mesa es Abierta con oyentes y empieza al menos un día después y dentro de 14 días. No hay botón de Invitar: quienes la apoyaron reciben un aviso y tienen las primeras 24 horas para tomar una silla; después, cualquier silla libre queda abierta a todos.", "Πάτησε Φιλοξένησέ το στην κάρτα ή διάλεξέ το στα Ζητημένα μέσα στο Δημιούργησε τραπέζι. Αν κάποιος σε όρισε, η πρόσκληση είναι στις ειδοποιήσεις σου. Το θέμα μένει όπως ζητήθηκε, το τραπέζι είναι Ανοιχτό με ακροατές και ξεκινά τουλάχιστον μία μέρα αργότερα και μέσα σε 14 ημέρες. Δεν υπάρχει κουμπί Πρόσκλησης: οι υποστηρικτές ειδοποιούνται και έχουν τις πρώτες 24 ώρες για να πάρουν καρέκλα, μετά κάθε ελεύθερη καρέκλα είναι ανοιχτή σε όλους."],
 "When does the host receive the coins?": ["Quando chi ospita riceve le monete?", "¿Cuándo recibe las monedas quien organiza?", "Πότε παίρνει τα νομίσματα ο οικοδεσπότης;"],
 "After the table, each backer who sat or listened for at least 10 minutes answers one question when they rate: Was this the table you backed? Yes sends their coins to the host. Not really keeps them on the topic for the next host, so nobody gains by saying no. No answer within 7 days counts as Yes. The table needs at least 30 minutes and 3 guests, and the host has to be there for most of it. These coins never count toward Trusted.": ["Dopo il tavolo, ogni sostenitore che si è seduto o ha ascoltato per almeno 10 minuti risponde a una domanda quando valuta: Era il tavolo che hai sostenuto? Sì manda le sue monete a chi ha ospitato. Non proprio le lascia sul tema per il prossimo host, quindi nessuno guadagna a dire di no. Nessuna risposta entro 7 giorni vale come Sì. Il tavolo deve durare almeno 30 minuti con 3 ospiti, e chi ospita deve esserci per la maggior parte del tempo. Queste monete non contano mai per Trusted.", "Después de la mesa, cada persona que la apoyó y se sentó o escuchó al menos 10 minutos responde una pregunta al valorar: ¿Era la mesa que apoyaste? Sí envía sus monedas a quien organizó. No del todo las deja en el tema para el próximo anfitrión, así que nadie gana diciendo que no. Sin respuesta en 7 días cuenta como Sí. La mesa necesita al menos 30 minutos y 3 invitados, y quien organiza debe estar la mayor parte del tiempo. Estas monedas nunca cuentan para Trusted.", "Μετά το τραπέζι, κάθε υποστηρικτής που κάθισε ή άκουσε για τουλάχιστον 10 λεπτά απαντά σε μία ερώτηση όταν αξιολογεί: Ήταν το τραπέζι που στήριξες; Το Ναι στέλνει τα νομίσματά του στον οικοδεσπότη. Το Όχι ακριβώς τα κρατά στο θέμα για τον επόμενο οικοδεσπότη, οπότε κανείς δεν κερδίζει λέγοντας όχι. Αν δεν απαντήσεις σε 7 ημέρες, μετράει ως Ναι. Το τραπέζι χρειάζεται τουλάχιστον 30 λεπτά και 3 καλεσμένους, και ο οικοδεσπότης πρέπει να είναι εκεί τον περισσότερο χρόνο. Αυτά τα νομίσματα δεν μετράνε ποτέ για το Trusted."],
 "Can a host open a table, close it and keep the coins?": ["Chi ospita può aprire un tavolo, chiuderlo e tenersi le monete?", "¿Puede quien organiza abrir una mesa, cerrarla y quedarse las monedas?", "Μπορεί ένας οικοδεσπότης να ανοίξει ένα τραπέζι, να το κλείσει και να κρατήσει τα νομίσματα;"],
 "No. Coins stay on hold until the table has really happened, and only the coins of people who came are paid.": ["No. Le monete restano in sospeso finché il tavolo non si è davvero svolto, e vengono pagate solo quelle di chi è venuto.", "No. Las monedas quedan en espera hasta que la mesa se haya celebrado de verdad, y solo se pagan las de quienes vinieron.", "Όχι. Τα νομίσματα μένουν σε αναμονή μέχρι να γίνει πραγματικά το τραπέζι, και πληρώνονται μόνο όσων ήρθαν."],
 "What if more people back it than there are chairs?": ["E se lo sostengono più persone delle sedie disponibili?", "¿Y si la apoyan más personas que sillas hay?", "Κι αν το στηρίξουν περισσότεροι απ' όσες καρέκλες υπάρχουν;"],
 "Anyone can take part, backer or not: everyone can listen in and send the host a question. The chairs go to the first backers who take one, until the table is full. Backers who listen still count, so their coins go to the host. If you don't come at all, your coins stay on hold and the topic can be hosted again.": ["Chiunque può partecipare, che l'abbia sostenuto o no: tutti possono ascoltare e inviare una domanda a chi ospita. Le sedie vanno ai primi sostenitori che le prendono, finché il tavolo è pieno. Anche i sostenitori che ascoltano contano, quindi le loro monete vanno a chi ospita. Se non vieni affatto, le tue monete restano in sospeso e il tema può essere ospitato di nuovo.", "Cualquiera puede participar, la haya apoyado o no: todos pueden escuchar y enviar una pregunta a quien organiza. Las sillas son para los primeros que la apoyaron y las toman, hasta que la mesa se llena. Quienes la apoyaron y escuchan también cuentan, así que sus monedas van a quien organiza. Si no vienes, tus monedas quedan en espera y el tema puede organizarse otra vez.", "Όλοι μπορούν να συμμετέχουν, είτε το στήριξαν είτε όχι: όλοι μπορούν να ακούσουν και να στείλουν μια ερώτηση στον οικοδεσπότη. Οι καρέκλες πάνε στους πρώτους υποστηρικτές που τις παίρνουν, μέχρι να γεμίσει το τραπέζι. Οι υποστηρικτές που ακούνε μετράνε κι αυτοί, οπότε τα νομίσματά τους πάνε στον οικοδεσπότη. Αν δεν έρθεις καθόλου, τα νομίσματά σου μένουν σε αναμονή και το θέμα μπορεί να φιλοξενηθεί ξανά."],
 "What if nobody hosts it?": ["E se nessuno lo ospita?", "¿Y si nadie la organiza?", "Κι αν δεν το φιλοξενήσει κανείς;"],
 "After 30 days the topic closes and everyone gets their coins back.": ["Dopo 30 giorni il tema si chiude e tutti riavono le loro monete.", "Después de 30 días el tema se cierra y todos recuperan sus monedas.", "Μετά από 30 ημέρες το θέμα κλείνει και όλοι παίρνουν πίσω τα νομίσματά τους."],
 "How this works": ["Come funziona", "Cómo funciona", "Πώς λειτουργεί"],
 "Can listeners ask a question?": ["Chi ascolta può fare una domanda?", "¿Los oyentes pueden hacer una pregunta?", "Μπορούν οι ακροατές να κάνουν ερώτηση;"],
 "Yes. Listeners can send one written question to the host every 10 minutes. The host decides if it reaches the table. Listeners have no microphone or chat.": ["Sì. Chi ascolta può inviare una domanda scritta a chi ospita ogni 10 minuti. Chi ospita decide se portarla al tavolo. Chi ascolta non ha microfono né chat.", "Sí. Los oyentes pueden enviar una pregunta escrita a quien organiza cada 10 minutos. Quien organiza decide si llega a la mesa. Los oyentes no tienen micrófono ni chat.", "Ναι. Οι ακροατές μπορούν να στείλουν μία γραπτή ερώτηση στον οικοδεσπότη κάθε 10 λεπτά. Ο οικοδεσπότης αποφασίζει αν θα φτάσει στο τραπέζι. Οι ακροατές δεν έχουν μικρόφωνο ούτε συνομιλία."],
 "Can I tip TimeCoins at a table I backed?": ["Posso dare TimeCoins a un tavolo che ho sostenuto?", "¿Puedo dar TimeCoins en una mesa que apoyé?", "Μπορώ να δώσω TimeCoins σε τραπέζι που στήριξα;"],
 "No. At a backed table the rating has no tips: your pledge is the thanks.": ["No. A un tavolo sostenuto la valutazione non ha mance: il tuo sostegno è il grazie.", "No. En una mesa apoyada la valoración no tiene propinas: tu apoyo es el agradecimiento.", "Όχι. Σε τραπέζι που στηρίχτηκε η αξιολόγηση δεν έχει φιλοδωρήματα: η στήριξή σου είναι το ευχαριστώ."],
 "Not this time": ["Non questa volta", "Esta vez no", "Όχι αυτή τη φορά"],
 "Nobody will be told. Other hosts can take it up now.": ["Nessuno lo saprà. Ora altri host possono prenderlo.", "Nadie lo sabrá. Ahora otros anfitriones pueden asumirla.", "Κανείς δεν θα το μάθει. Τώρα μπορούν να το αναλάβουν άλλοι οικοδεσπότες."],
 "A table you backed is happening": ["Un tavolo che hai sostenuto si farà", "Una mesa que apoyaste se va a celebrar", "Ένα τραπέζι που στήριξες θα γίνει"],
 "Hosted by Lena": ["Ospitato da Lena", "Organizada por Lena", "Οικοδεσπότης: Lena"],
 "Your chair is held until tomorrow": ["La tua sedia è tenuta fino a domani", "Tu silla está reservada hasta mañana", "Η καρέκλα σου κρατιέται μέχρι αύριο"],
 "Your 10 TimeCoins are on hold until the table ends. No chair? You can listen in.": ["I tuoi 10 TimeCoins restano in sospeso fino alla fine del tavolo. Niente sedia? Puoi ascoltare.", "Tus 10 TimeCoins quedan en espera hasta que termine la mesa. ¿Sin silla? Puedes escuchar.", "Τα 10 TimeCoins σου μένουν σε αναμονή μέχρι να τελειώσει το τραπέζι. Δεν βρήκες καρέκλα; Μπορείς να ακούσεις."],
 "Your coins went to the host": ["Le tue monete sono andate a chi ha ospitato", "Tus monedas fueron para el anfitrión", "Τα νομίσματά σου πήγαν στον οικοδεσπότη"],
 "Not the table you asked for? Tell us within 2 days and your coins come back.": ["Non era il tavolo che avevi chiesto? Diccelo entro 2 giorni e le monete tornano a te.", "¿No era la mesa que pediste? Dínoslo en 2 días y te devolvemos las monedas.", "Δεν ήταν το τραπέζι που ζήτησες; Πες μας μέσα σε 2 μέρες και τα νομίσματα επιστρέφουν."],
 "You backed it with 10 TimeCoins": ["L'hai sostenuto con 10 TimeCoins", "La apoyaste con 10 TimeCoins", "Το στήριξες με 10 TimeCoins"],
 # TimeCoins page
 "Ask for a table, or back one someone asked for. The host receives your coins after you sit or listen for 10 minutes.": ["Chiedi un tavolo, o sostieni uno chiesto da altri. Chi ospita riceve le tue monete dopo che ti sei seduto o hai ascoltato per 10 minuti.", "Pide una mesa, o apoya una que otra persona pidió. Quien la organice recibe tus monedas después de que te sientes o escuches durante 10 minutos.", "Ζήτησε ένα τραπέζι ή στήριξε ένα που ζήτησε κάποιος άλλος. Ο οικοδεσπότης παίρνει τα νομίσματά σου αφού καθίσεις ή ακούσεις για 10 λεπτά."],
 "When you host a table people asked for, you receive the coins of each person who sat or listened for 10 minutes. To use only.": ["Quando ospiti un tavolo che altri hanno chiesto, ricevi le monete di ogni persona che si è seduta o ha ascoltato per 10 minuti. Solo in Da usare.", "Cuando organizas una mesa que otros pidieron, recibes las monedas de cada persona que se sentó o escuchó durante 10 minutos. Solo en Para usar.", "Όταν φιλοξενείς ένα τραπέζι που ζήτησαν άλλοι, παίρνεις τα νομίσματα κάθε ατόμου που κάθισε ή άκουσε για 10 λεπτά. Μόνο Προς χρήση."],
}

DICT_MARK = "/*tc-ideas-dict*/"
CORE = "};\n(function(){\nvar W=window;if(W.TCI18N)return"

def add_dict(s):
    if DICT_MARK in s:
        a = s.index(DICT_MARK); b = s.index("\n", a)
        s = s[:a] + s[b+1:]
    assert s.count(CORE) == 1, "i18n core marker"
    js = DICT_MARK + "(function(D,N){for(var k in N)if(!(k in D))D[k]=N[k]})(window.TCI18N_DICT," + json.dumps(DICT, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + ");\n"
    return s.replace(CORE, "};\n" + js + "(function(){\nvar W=window;if(W.TCI18N)return", 1)

def block(s, name, html):
    a, b = "<!--%s-->" % name, "<!--/%s-->" % name
    if a in s:
        e = s.index(b) + len(b)
        if s[e:e+1] == "\n": e += 1
        s = s[:s.index(a)] + s[e:]
    i = s.rindex("</body>")
    return s[:i] + a + html + b + "\n" + s[i:]

def rep_once(s, old, new, done_marker):
    if done_marker in s:
        return s
    assert s.count(old) == 1, ("not unique", old[:80], s.count(old))
    return s.replace(old, new, 1)

COIN = '<svg class="tci-coin" viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="19" fill="#E2AC3C"/><circle cx="20" cy="20" r="15" fill="#F5D166" stroke="#B07A1C" stroke-width="1.2"/><path d="M20 12V20L25.5 23.2" fill="none" stroke="#9A6614" stroke-width="2.4" stroke-linecap="round"/></svg>'

# ---------- Create a table: "Asked for" group (agenda.html and create.html) ----------
CREATE_HEAD = r"""<style id="tc-ideas-create">
#cpage .sgl .sgg{font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:var(--mute);padding:8px 16px 4px}
#cpage .sgl .sgg+button{margin-top:0}
#cpage .sgl small.tci-n{display:inline-flex;align-items:center;gap:4px;white-space:nowrap}
#cpage .sgl small.tci-n b{font-weight:500;color:var(--text)}
.tci-coin{width:13px;height:13px;flex:none}
#cpage .tci-note{border:1px solid var(--line);border-radius:12px;padding:12px 14px;margin:12px 0 0;font-size:13px;line-height:1.5;color:var(--mute);display:grid;gap:6px}
#cpage .tci-note b{color:var(--text);font-weight:500}
#cpage .tci-note button{justify-self:start;background:none;border:0;padding:0;color:var(--teal);font:inherit;font-size:13px;cursor:pointer}
#cpage textarea.tci-locked{opacity:.85;cursor:not-allowed}
#cpage [data-tci-off]{opacity:.35;pointer-events:none}
</style><script id="tc-ideas-create-js">
/* tc-ideas: Asked-for ideas in the Create a table Suggestions menu (Gabriele 2026-11-28) */
window.TCI_ASKED=[["Why do we keep old letters?","History",12,140],["What would a four-day week change?","Work & Tech",15,160],["Can a city be built for walking?","Travel",7,65],["Is there music everyone understands?","Music",4,35],["Should we still learn languages when machines translate?","Languages",9,90]];
window.tcAskedHTML=function(){
  var C='__COIN__',E=function(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})};
  return '<div class="sgg">Asked for</div>'+TCI_ASKED.map(function(a){return '<button role="menuitem" data-spark="'+E(a[0])+'" data-sth="'+E(a[1])+'" data-asked="1"><i style="background:'+((typeof THEMES!=="undefined"?THEMES:{})[a[1]]||"#A9B0D6")+'"></i><span>'+E(a[0])+'</span><small class="tci-n"><b>'+a[2]+'</b> <span>people</span> · <b>'+a[3]+'</b>'+C+'</small></button>'}).join("")+'<div class="sgg">Suggestions</div>';
};
(function(){
  function sh(){return document.getElementById("cpage")}
  function unlock(){var p=sh();if(!p)return;var q=p.querySelector("#ntq");if(q){q.readOnly=false;q.classList.remove("tci-locked")}
    p.querySelectorAll("[data-tci-off]").forEach(function(b){b.removeAttribute("data-tci-off");b.removeAttribute("aria-disabled")});
    var n=p.querySelector(".tci-note");if(n)n.remove()}
  function lock(q){var p=sh();if(!p)return;unlock();var a=TCI_ASKED.filter(function(x){return x[0]===q})[0];if(!a)return;
    var t=p.querySelector("#ntq");if(t){t.readOnly=true;t.classList.add("tci-locked")}
    var w=p.querySelector('[data-nw="date"]'),o=p.querySelector('[data-nv="open"]');
    if(typeof nt!=="undefined"){if(nt.whenK!=="date"&&w)w.click();if(nt.vis!=="open"&&o)o.click()}
    ['[data-nw="now"]','[data-nw="today"]','[data-nv="private"]'].forEach(function(s){var b=p.querySelector(s);if(b){b.setAttribute("data-tci-off","");b.setAttribute("aria-disabled","true");b.title="Asked-for tables are Open and at least a day ahead."}});
    var g=p.querySelector(".sparks.sgm");if(!g)return;
    g.insertAdjacentHTML("afterend",'<div class="tci-note"><span><b><span>People asked for this table and put TimeCoins behind it.</span></b></span><span>After the table you receive the coins of each person who sat or listened for 10 minutes. The table needs at least 30 minutes and 3 guests.</span><span>The table is Open, so anyone can listen in. Set it for tomorrow or later, so the people who asked can plan to come. For the first 24 hours, only they can take a chair.</span><span>The subject stays as people asked for it.</span></div>');
  }
  document.addEventListener("click",function(e){
    var u=e.target.closest&&e.target.closest("[data-tci-unlock]");
    if(u){e.stopPropagation();unlock();var t=sh()&&sh().querySelector("#ntq");if(t){t.value="";if(typeof nt!=="undefined")nt.title="";t.focus();if(typeof ntPreview==="function")ntPreview()}return}
    var b=e.target.closest&&e.target.closest("#cpage [data-spark]");if(!b)return;
    var q=b.dataset.spark;
    if(b.hasAttribute("data-asked"))setTimeout(function(){lock(q)},60);else unlock();
  },true);
  /* create.html#asked: opened from the host invitation in the bell */
  var fromBell=/asked/.test(location.hash),askedQ=(location.hash.match(/asked=([^&]+)/)||[])[1];askedQ=askedQ?decodeURIComponent(askedQ):TCI_ASKED[0][0];
  window.addEventListener("load",function(){if(!fromBell)return;setTimeout(function(){
    var b=document.querySelector('#cpage [data-asked][data-spark="'+askedQ.replace(/"/g,'\\"')+'"]');if(b)b.click()},500)});
})();
</script>""".replace("__COIN__", COIN.replace("'", "\\'"))

SPARK_OLD = '<div class="sgl" role="menu" hidden>${SPARKS.map('
SPARK_NEW = '<div class="sgl" role="menu" hidden>${window.tcAskedHTML?tcAskedHTML():""}${SPARKS.map('

def patch_create_part(s):
    s = rep_once(s, SPARK_OLD, SPARK_NEW, "tcAskedHTML?tcAskedHTML()")
    a, b = "<!--tc-ideas-create-->", "<!--/tc-ideas-create-->"
    if a in s:
        s = s[:s.index(a)] + s[s.index(b) + len(b):]
    i = s.index('</script>', s.index('<script id="tc-i18n">')) + len('</script>')
    return s[:i] + a + CREATE_HEAD + b + s[i:]

# ---------- Tables page row ----------
ROW = r"""<style id="tc-ideas-css">
#tc-ideas{scroll-margin-top:180px}
#tc-ideas .sh{flex-wrap:wrap}
.tci-row{display:flex;align-items:flex-start;gap:14px;overflow-x:auto;padding:2px 2px 10px;scroll-snap-type:x proximity;scrollbar-width:thin}
.tci-c{flex:0 0 250px;scroll-snap-align:start;background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:16px;display:flex;flex-direction:column;gap:9px;min-width:0;min-height:178px;box-sizing:border-box}
.tci-c.on{border-color:var(--teal)}
.tci-c.ask{background:none;border-style:dashed}
.tci-tag{display:inline-flex;align-items:center;gap:7px;font-size:12.5px;color:var(--soft,#C9CFF0)}
.tci-tag i{width:8px;height:8px;border-radius:50%;background:var(--c)}
.tci-t{font-weight:500;font-size:15.5px;line-height:1.35;color:var(--text)}
.tci-who{font-size:12.5px;color:var(--mute)}
.tci-who b{color:var(--text);font-weight:500}
.tci-sm{font-size:12.5px;line-height:1.45;color:var(--mute)}
.tci-act{margin-top:auto;display:flex;align-items:center;gap:12px;flex-wrap:wrap}
.tci-b{font:inherit;font-size:13.5px;font-weight:500;height:34px;padding:0 16px;border-radius:999px;border:1px solid var(--line);background:none;color:var(--text);cursor:pointer}
.tci-b:hover{border-color:rgba(238,241,255,.35)}
.tci-help{align-self:center;display:inline-grid;place-items:center;width:20px;height:20px;border-radius:50%;border:1px solid var(--line);color:var(--mute);font-size:12px;font-weight:500;text-decoration:none;margin-left:-4px}
.tci-help:hover,.tci-help:focus-visible{color:var(--text);border-color:rgba(238,241,255,.35);outline:none}
.tci-b.tci-h{display:inline-flex;align-items:center;text-decoration:none;border-color:var(--teal);color:var(--teal)}
.tci-b.pri{background:var(--teal);border-color:var(--teal);color:#0E1430}
.tci-l{background:none;border:0;padding:0;font:inherit;font-size:13px;color:var(--teal);cursor:pointer}
.tci-b:focus-visible,.tci-l:focus-visible,.tci-step button:focus-visible{outline:2px solid var(--teal);outline-offset:2px}
.tci-amts{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
.tci-amts button{display:inline-flex;align-items:center;justify-content:center;gap:6px;height:38px;border-radius:10px;border:1px solid var(--line);background:none;color:var(--text);font:inherit;font-size:14px;font-weight:500;cursor:pointer;font-variant-numeric:tabular-nums}
.tci-amts button[aria-pressed="true"]{border-color:var(--teal);background:rgba(23,195,200,.12)}
.tci-amts button:focus-visible{outline:2px solid var(--teal);outline-offset:2px}
.tci-step{display:flex;align-items:center;gap:10px;background:var(--raise,#252B52);border-radius:12px;padding:6px 8px;align-self:flex-start}
.tci-step button{width:28px;height:28px;border-radius:50%;border:1px solid var(--line);background:none;color:var(--text);font:inherit;font-size:16px;cursor:pointer}
.tci-step output{font-weight:600;font-size:17px;min-width:2ch;text-align:center;font-variant-numeric:tabular-nums}
.tci-coin{width:15px;height:15px;flex:none;vertical-align:-3px}
.tci-f{width:100%;box-sizing:border-box;background:var(--raise,#252B52);border:1px solid var(--line);border-radius:10px;color:var(--text);font:inherit;font-size:13.5px;padding:8px 10px}
textarea.tci-f{resize:none;height:58px}
.tci-done{color:var(--teal);font-size:13.5px;font-weight:500;display:inline-flex;align-items:center;gap:6px}
.tci-none{font-size:13.5px;color:var(--mute);margin:0 0 12px}
.ev .tci-asked{font-size:12.5px;color:var(--mute);margin-top:3px}
.ev .tci-asked b{color:var(--text);font-weight:500}
.tci-scrim{position:fixed;inset:0;z-index:200;background:rgba(8,11,30,.6);display:grid;place-items:center;padding:16px}
.tci-dlg{background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:22px 22px 18px;width:min(360px,100%);box-shadow:0 18px 40px rgba(5,8,25,.5);display:grid;gap:10px}
.tci-cft{margin:0;font-size:17px;font-weight:500;color:var(--text);display:flex;align-items:center;gap:6px;flex-wrap:wrap}
.tci-dlg .tci-sm{margin:0}
.tci-hw{margin:0;padding:0 0 0 18px;display:grid;gap:8px;font-size:13.5px;line-height:1.45;color:var(--mute)}
.tci-hw li::marker{color:var(--teal)}
.tci-dlg .tci-act.tci-hwa{justify-content:space-between;align-items:center}
.tci-hwa a{color:var(--teal);font-size:13.5px;text-decoration:none}
.tci-hwa a:hover{text-decoration:underline}
@media (min-width:560px){#tci-hw .tci-dlg{width:min(420px,100%)}}
.tci-dlg .tci-act{justify-content:flex-end;margin-top:6px;gap:18px}
.tci-hl{display:grid;gap:2px}
.tci-hi{display:flex;align-items:center;gap:10px;background:none;border:0;border-radius:10px;padding:6px 8px;color:var(--text);font:inherit;font-size:13.5px;cursor:pointer;text-align:left}
.tci-hi:hover,.tci-hi:focus-visible{background:rgba(255,255,255,.06);outline:none}
.tci-pick{display:flex;align-items:center;gap:10px;background:var(--raise,#252B52);border-radius:10px;padding:6px 10px;font-size:13.5px;color:var(--text)}
.tci-pick .tci-l{margin-left:auto;color:var(--mute)}
.tci-pav{width:24px;height:24px;border-radius:50%;overflow:hidden;flex:none;display:grid;place-items:center}
.tci-pav>*{width:100%;height:100%}
@media (max-width:640px){.tci-c{flex-basis:78vw}}
</style><script id="tc-ideas-js">
/* tc-ideas: "Tables people are asking for" (Gabriele 2026-11-28). Rules: table-ideas/proposal.html */
(function(){
const COIN='__COIN__';
const HOSTS=["Ana","David","Elif","Gregory","Jonas","Kofi","Lena","Marco","Mia","Omar","Priya","Sofia","Tom","Yuki"]; /* people who have hosted before */
const IDEAS=[
 {title:"Why do we keep old letters?",theme:"History",n:12},
 {title:"What would a four-day week change?",theme:"Work & Tech",n:15},
 {title:"Can a city be built for walking?",theme:"Travel",n:7},
 {title:"Is there music everyone understands?",theme:"Music",n:4},
 {title:"Should we still learn languages when machines translate?",theme:"Languages",n:9}
];
let open=-1, amt=10, host="", asking=false, askT="", askTh="Philosophy";
const E=s=>String(s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const col=t=>(THEMES[t]||"#A9B0D6");
function step(){return `<div class="tci-amts" role="group" aria-label="TimeCoins">${[5,10,20].map(v=>`<button type="button" data-tci-amt="${v}" aria-pressed="${v===amt}">${COIN}<span>${v}</span></button>`).join("")}</div>`}
function hostSel(){
  if(host) return `<span class="tci-sm">Who would you like to host it?</span><div class="tci-pick"><span class="tci-pav">${typeof av==="function"?av(host):""}</span><span>${E(host)}</span><button type="button" class="tci-l" data-tci-unhost aria-label="Remove">✕</button></div><span class="tci-sm">Only they will know.</span>`;
  return `<label class="tci-sm" for="tci-h">Who would you like to host it?</label><input class="tci-f" id="tci-h" type="search" placeholder="Search people (optional)" autocomplete="off"><div class="tci-hl" id="tci-hl"></div><span class="tci-sm">Only people who have hosted at least 3 tables can be asked.</span>`}
function hostList(q){q=q.trim().toLowerCase();if(!q)return "";const m=HOSTS.filter(h=>h.toLowerCase().includes(q)).slice(0,5);
  return m.length?m.map(h=>`<button type="button" class="tci-hi" data-tci-host="${E(h)}"><span class="tci-pav">${typeof av==="function"?av(h):""}</span><span>${E(h)}</span></button>`).join(""):`<span class="tci-sm">Nobody found who has hosted before.</span>`}
function hold(){return `<button type="button" class="tci-b pri" data-tci-hold>${asking?"Suggest":"Back it"}</button><button type="button" class="tci-l" data-tci-x>Cancel</button>`}
function card(d,i){
  const who=`<span class="tci-who"><span>Backed by</span> <b>${d.n}</b> <span>${d.n===1?"person":"people"}</span></span>`;
  let body;
  if(d.backed) body=`<span class="tci-done">✓ <span>${d.mine?"You asked for it":"You backed it"}</span></span><span class="tci-sm"><b>${d.backed}</b> <span>TimeCoins on hold</span></span><div class="tci-act"><button type="button" class="tci-l" data-tci-back="${i}">Take them back</button></div>`;
  else if(open===i) body=`<span class="tci-sm">Pledge a few TimeCoins. Cancel any time before someone hosts it.</span>${step()}${hostSel()}<div class="tci-act">${hold()}</div>`;
  else body=`<div class="tci-act"><button type="button" class="tci-b" data-tci-o="${i}">Back it</button><a class="tci-b tci-h" href="create.html#asked=${encodeURIComponent(d.title)}" target="_top">Host it</a></div>`;
  return `<div class="tci-c${open===i?" on":""}" style="--c:${col(d.theme)}"><span class="tci-tag"><i></i><span>${E(d.theme)}</span></span><span class="tci-t">${E(d.title)}</span>${who}${body}</div>`;
}
function askCard(){
  if(!asking) return `<div class="tci-c ask"><span class="tci-t">Have a topic in mind?</span><span class="tci-sm">Write it, choose 5 to 20 coins, and name a host if you like. You take a chair or listen in.</span><div class="tci-act"><button type="button" class="tci-b" data-tci-ask>Suggest a topic</button></div></div>`;
  return `<div class="tci-c ask on"><label class="tci-sm" for="tci-q">What would you like to talk about?</label><textarea class="tci-f" id="tci-q" maxlength="90" placeholder="e.g. Is boredom good for us?">${E(askT)}</textarea><label class="tci-sm" for="tci-th">Topic</label><select class="tci-f" id="tci-th">${Object.keys(THEMES).map(t=>`<option value="${E(t)}"${t===askTh?" selected":""}>${E(t)}</option>`).join("")}</select>${step()}${hostSel()}<div class="tci-act">${hold()}</div></div>`;
}
window.tcIdeasHTML=function(){
  const list=IDEAS.map((d,i)=>[d,i]).filter(([d])=>!S.topic||d.theme===S.topic);
  return `<section class="sec" id="tc-ideas"><div class="sh"><h2>Tables people are asking for</h2><a class="tci-help" href="../timecapsule-faq.html#ideas" target="_top" aria-label="How this works" aria-haspopup="dialog" title="How this works">?</a><span>Not ready to host yet? Back one, or suggest your own topic. Or host it, if you like.</span></div>${list.length?"":`<p class="tci-none">Nobody has asked for a table on this topic yet.</p>`}<div class="tci-row">${askCard()}${list.map(([d,i])=>card(d,i)).join("")}</div></section>`;
};
function paint(focusSel){const el=document.getElementById("tc-ideas");if(!el)return;const sc=el.querySelector(".tci-row").scrollLeft;el.outerHTML=tcIdeasHTML();const n=document.getElementById("tc-ideas");n.querySelector(".tci-row").scrollLeft=sc;if(focusSel){const f=n.querySelector(focusSel);if(f)f.focus()}}
function say(s){if(typeof toast==="function")toast(s)}
document.addEventListener("click",e=>{
  const b=e.target.closest&&e.target.closest("#tc-ideas button:not(.tci-arr)");if(!b)return;
  e.stopPropagation();
  const d=b.dataset;
  if(d.tciO!=null){open=+d.tciO;asking=false;amt=10;host="";paint("[data-tci-hold]");return}
  if(d.tciAmt!=null){amt=+d.tciAmt;const q=document.getElementById("tci-q");if(q)askT=q.value;const th=document.getElementById("tci-th");if(th)askTh=th.value;paint('[data-tci-amt="'+d.tciAmt+'"]');return}
  if(d.tciHost!=null){host=d.tciHost;const q=document.getElementById("tci-q");if(q)askT=q.value;const th=document.getElementById("tci-th");if(th)askTh=th.value;paint("[data-tci-unhost]");return}
  if(b.hasAttribute("data-tci-unhost")){host="";const q=document.getElementById("tci-q");if(q)askT=q.value;paint("#tci-h");return}
  if(b.hasAttribute("data-tci-x")){open=-1;asking=false;paint();return}
  if(b.hasAttribute("data-tci-ask")){asking=true;open=-1;amt=10;host="";askT="";askTh=S.topic||"Philosophy";paint("#tci-q");return}
  if(b.hasAttribute("data-tci-hold")){
    if(asking){const q=document.getElementById("tci-q"),t=q?q.value.trim():"";if(!t){say("Write what you'd like to talk about first.");q&&q.focus();return}
      const th=document.getElementById("tci-th").value;
      confirmPledge(()=>{IDEAS.unshift({title:t,theme:th,n:1,backed:amt,mine:true,host});asking=false;paint();say("Asked. Your coins are on hold until the table happens.")});return}
    confirmPledge(()=>{const x=IDEAS[open];if(x){x.backed=amt;x.host=host;x.n++}open=-1;paint();say("Backed. Your coins are on hold until the table happens.")});return}
  if(d.tciBack!=null){const x=IDEAS[+d.tciBack];if(x){if(x.mine)IDEAS.splice(+d.tciBack,1);else{x.backed=0;x.n--}}paint();say("Your coins are back in To use.");return}
},true);
/* confirm before coins move (Gabriele 2026-11-28: "you are pledging 10 TimeCoins, OK, Cancel") */
function confirmPledge(go){
  const back=document.activeElement;
  document.body.insertAdjacentHTML("beforeend",`<div class="tci-scrim" id="tci-cf"><div class="tci-dlg" role="dialog" aria-modal="true" aria-labelledby="tci-cft"><p class="tci-cft" id="tci-cft"><span>You are pledging</span> <b>${amt}</b> ${COIN} <span>TimeCoins</span></p><p class="tci-sm">Your TimeCoins are set aside for this topic. You can cancel any time before someone hosts it. We'll notify you as soon as a host sets the date and time.</p><div class="tci-act"><button type="button" class="tci-l" data-cf="0">Cancel</button><button type="button" class="tci-b pri" data-cf="1">OK</button></div></div></div>`);
  const el=document.getElementById("tci-cf");
  const close=ok=>{el.remove();document.removeEventListener("keydown",key,true);if(ok)go();else if(back&&back.isConnected)back.focus()};
  const key=e=>{if(e.key==="Escape"){e.stopPropagation();close(false)}};
  document.addEventListener("keydown",key,true);
  el.addEventListener("click",e=>{e.stopPropagation();const c=e.target.closest("[data-cf]");if(c)close(c.dataset.cf==="1");else if(e.target===el)close(false)});
  el.querySelector('[data-cf="1"]').focus();
}
/* "?" opens a small explanation (Gabriele 2026-11-29) */
function howItWorks(href){
  const back=document.activeElement;
  document.body.insertAdjacentHTML("beforeend",`<div class="tci-scrim" id="tci-hw"><div class="tci-dlg" role="dialog" aria-modal="true" aria-labelledby="tci-hwt"><p class="tci-cft" id="tci-hwt">How backed tables work</p><ul class="tci-hw"><li>Back a topic you'd like to talk about with 5, 10 or 20 TimeCoins. You can cancel any time before someone hosts it.</li><li>We notify you as soon as a host sets the date and time.</li><li>Backers get the first 24 hours to take a chair. Anyone can listen in and send the host a question.</li><li>After the table, you answer one question: Was this the table you backed? Yes sends your coins to the host. Not really keeps them on the topic for the next host.</li><li>To host one, you need at least 3 tables hosted with good ratings.</li></ul><div class="tci-act tci-hwa"><a href="${href}" target="_top">Read the full FAQ</a><button type="button" class="tci-b pri" data-hw="1">Got it</button></div></div></div>`);
  const el=document.getElementById("tci-hw");
  const close=()=>{el.remove();document.removeEventListener("keydown",key,true);if(back&&back.isConnected)back.focus()};
  const key=e=>{if(e.key==="Escape"){e.stopPropagation();close()}};
  document.addEventListener("keydown",key,true);
  el.addEventListener("click",e=>{if(e.target.closest("a"))return;e.stopPropagation();if(e.target.closest("[data-hw]")||e.target===el)close()});
  el.querySelector("[data-hw]").focus();
}
document.addEventListener("click",e=>{const a=e.target.closest&&e.target.closest(".tci-help");if(!a)return;e.preventDefault();e.stopPropagation();howItWorks(a.getAttribute("href"))},true);
document.addEventListener("change",e=>{
  if(e.target.id==="tci-th")askTh=e.target.value;
});
document.addEventListener("input",e=>{if(e.target.id==="tci-q")askT=e.target.value;if(e.target.id==="tci-h"){const l=document.getElementById("tci-hl");if(l)l.innerHTML=hostList(e.target.value)}});
/* a table that came from an idea, in the normal list */
if(!T.some(t=>t.asked))T.push({id:41,title:"Wind and the future of energy",theme:"Energy",host:"Lena",country:"Germany",lang:"English",at:at(3,19,0),seats:8,people:["Lena","Kofi","Ana"],asked:12});
render();
if(/ideas/.test(location.hash))setTimeout(()=>{const el=document.getElementById("tc-ideas");if(el)el.scrollIntoView({block:"start"})},300);
})();
</script>""".replace("__COIN__", COIN.replace("'", "\\'"))

RENDER_OLD = '  h+=`<div class="host-cta">'
RENDER_NEW = '  if(window.tcIdeasHTML&&S.day!=="live"&&S.day!=="mine")h+=tcIdeasHTML();\n  h+=`<div class="host-cta">'
EVMID_OLD = '${t.lang!=="English"?` · ${t.lang}`:""}</div></div></div>\n    ${chairs(t)}`}'
EVMID_NEW = '${t.lang!=="English"?` · ${t.lang}`:""}</div>${t.asked?`<div class="tci-asked"><span>Backed by</span> <b>${t.asked}</b> <span>people</span> · <span>Anyone can listen and ask</span></div>`:""}</div></div>\n    ${chairs(t)}`}'

ROW_OLD = '${t.lang!=="English"?` · ${t.lang}`:""}</div></div></div>\n    ${chairs(t)}\n    ${t.mine?'
ROW_NEW = '${t.lang!=="English"?` · ${t.lang}`:""}</div>${t.asked?`<div class="tci-asked"><span>Backed by</span> <b>${t.asked}</b> <span>people</span> · <span>Anyone can listen and ask</span></div>`:""}</div></div>\n    ${chairs(t)}\n    ${t.mine?'

def patch_rows(s):
    if "tci-asked" in s.split("function evRow",1)[1][:3000]:
        return s
    if ROW_OLD in s:
        assert s.count(ROW_OLD)==1
        s=s.replace(ROW_OLD,ROW_NEW,1)
    return s

def patch_agenda(p):
    s = open(p, encoding="utf-8").read()
    s = add_dict(s)
    s = patch_create_part(s)
    s = rep_once(s, RENDER_OLD, RENDER_NEW, "window.tcIdeasHTML&&S.day")
    s = rep_once(s, EVMID_OLD, EVMID_NEW, 'class="tci-asked"')
    s = patch_rows(s)
    s = block(s, "tc-ideas", ROW)
    open(p, "w", encoding="utf-8").write(s); print("patched", p)

def patch_create(p):
    s = open(p, encoding="utf-8").read()
    s = add_dict(s)
    s = patch_create_part(s)
    if RENDER_OLD in s: s = rep_once(s, RENDER_OLD, RENDER_NEW, "window.tcIdeasHTML&&S.day")
    if EVMID_OLD in s: s = s.replace(EVMID_OLD, EVMID_NEW, 1)
    s = patch_rows(s)
    s = block(s, "tc-ideas", ROW)
    open(p, "w", encoding="utf-8").write(s); print("patched", p)

# ---------- Bell ----------
N_OLD = "const N=[\n"
N_NEW = """const N=[
 {id:40,g:'today',f:'tables',un:1,ic:['k','coin'],t:'12 people would like you to host',d:[{q:'Why do we keep old letters?'}],meta:[{tag:'History'},'Only you can see this','6 days to answer'],say2:'They backed it with 140 TimeCoins. You receive them after the table, from each person who sits or listens for 10 minutes.',time:'18:55',go:'hostidea',acts:[{l:'Host it',c:'pri',go:'hostidea'},{l:'Not this time',c:'',ideano:1}]},/*tc-ideas*/
 {id:41,g:'today',f:'tables',un:1,ic:['t','chair'],t:'A table you backed is happening',d:[{q:'Wind and the future of energy'},' ','Hosted by Lena'],meta:[{tag:'Energy'},'Your chair is held until tomorrow'],say2:'Your 10 TimeCoins are on hold until the table ends. No chair? You can listen in.',time:'18:52',go:'agenda',acts:[{l:'Save a chair',c:'',save:1}]},
 {id:42,g:'earlier',f:'tips',un:0,ic:['k','coin'],t:'Your coins went to the host',d:[{q:'Is boredom good for us?'},' ','Hosted by Gregory'],meta:['You backed it with 10 TimeCoins'],say2:'Not the table you asked for? Tell us within 2 days and your coins come back.',time:'Yesterday',go:'mytables'},
"""
URL_OLD = 'URL_={savelater:'
URL_NEW = 'URL_={hostidea:"../help/live-pages/create.html#asked",savelater:'
ACT_OLD = "function actHtml(n){"
ACT_NEW = "function actHtml(n){if(n.state==='ideano')return `<span class=\"btn done\" style=\"color:var(--mute)\"><span>Nobody will be told. Other hosts can take it up now.</span></span>`;/*tc-ideas*/"
BELL_JS = r"""<script id="tc-ideas-bell">
/* tc-ideas: "Not this time" on a host invitation (Gabriele 2026-11-28) */
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('.it [data-a]');if(!b)return;const li=b.closest('.it'),n=N.find(x=>String(x.id)===li.dataset.id);if(!n||!n.acts)return;const a=n.acts[+b.dataset.a];if(!a||!a.ideano)return;e.stopPropagation();e.preventDefault();n.state='ideano';n.un=0;render()},true);
</script>"""

def patch_bell(p):
    s = open(p, encoding="utf-8").read()
    s = add_dict(s)
    s = rep_once(s, N_OLD, N_NEW, "id:40,g:'today'")
    s = rep_once(s, URL_OLD, URL_NEW, "hostidea:")
    s = rep_once(s, ACT_OLD, ACT_NEW, "n.state==='ideano'")
    if "History:" not in s[s.index("const TOP={"):s.index("const TOP={")+300]:
        s = s.replace('const TOP={', 'const TOP={History:"#E8B577",', 1)
    s = block(s, "tc-ideas", BELL_JS)
    open(p, "w", encoding="utf-8").write(s); print("patched", p)

# ---------- TimeCoins page ----------
C_TXT = [
 ("Pledge coins to a topic you want to talk about. Whoever hosts it receives them.", "Ask for a table, or back one someone asked for. The host receives your coins after you sit or listen for 10 minutes."),
 ("When you host a topic people pledged coins to, you receive the pledges. To use only.", "When you host a table people asked for, you receive the coins of each person who sat or listened for 10 minutes. To use only."),
]
COINS_JS = r"""<script id="tc-ideas-coins">
/* tc-ideas: Back a table idea happens on the Tables page (Gabriele 2026-11-28) */
document.addEventListener('click',e=>{const u=e.target.closest&&e.target.closest('[data-use="idea"]');if(!u)return;e.stopPropagation();e.preventDefault();location.href='../help/live-pages/agenda.html#ideas'},true);
</script>"""

def patch_coins(p, body=False):
    s = open(p, encoding="utf-8").read()
    for a, b in C_TXT:
        s = s.replace('"' + a + '"', '"\u0000' + a + '"')  # keep dict keys
        s = s.replace(a, b)
        s = s.replace('"\u0000' + a + '"', '"' + a + '"')
    if not body:
        s = add_dict(s)
        s = block(s, "tc-ideas", COINS_JS)
    open(p, "w", encoding="utf-8").write(s); print("patched", p)

def migrate_backed(p):
    # 2026-11-28 Gabriele: "Asked for by N people" -> "Backed by N people" on already-patched pages
    t = open(p, encoding="utf-8").read()
    u = t.replace('<span>Asked for by</span> <b>${t.asked}</b>', '<span>Backed by</span> <b>${t.asked}</b>').replace('<span>people</span> · <span>Listeners welcome</span></div>', '<span>people</span> · <span>Anyone can listen and ask</span></div>')
    if u != t: open(p, "w", encoding="utf-8").write(u)

if __name__ == "__main__":
    migrate_backed(AGENDA); migrate_backed(CREATE)
    patch_agenda(AGENDA)
    patch_create(CREATE)
    patch_bell(NOTIF)
    patch_coins(COINS)
    patch_coins(COINS_BODY, body=True)

# ---------- Header bell dropdown on every page: the host invitation on top ----------
BELL_SKIP = ("profile-options/", "invite/pages/", "table-detail/src/", "landing/world-base.html",
             "help/live-pages/notifications.html", "help/live-pages/world.html", "edge-states/",
             "landing/", "world/")  # landing + globe belong to the landing thread
POP = 'data-tchp="ntf" hidden>'

def bell_li(rel, nrel):
    return ('<li class="un tch-rate" data-tci-bell="%s" tabindex="0"><!--tc-ideas-bell--><i class="tch-av k"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="8" fill="currentColor"/><circle cx="12" cy="12" r="5" fill="none" stroke="#20264A" stroke-width="1.5"/></svg></i>'
            '<div class="tch-tx"><b>12 people would like you to host</b><span class="w"><span>“Why do we keep old letters?”</span> <span>Only you can see this</span></span><span class="tci-bact"><a class="tch-cta" href="%s" target="_top">Host it</a><button type="button" class="tci-bno" data-tci-bno>Not this time</button></span></div><time>now</time></li>\n    ') % (nrel, rel)

DROP_JS = """<style>
.tci-bact{display:flex;align-items:center;gap:14px;margin-top:6px;pointer-events:auto}
.tci-bact>*{pointer-events:auto}
#tch .tci-bact .tch-cta,.tci-bact .tch-cta{margin-top:0;text-decoration:none;background:var(--tch-teal,#17C3C8);color:#0E1430}
.tci-bno{background:none;border:0;padding:4px 0;font:inherit;font-size:12.5px;color:var(--tch-mute,#A9B0D6);cursor:pointer}
.tci-bno:hover{color:inherit}
li[data-tci-bell]{cursor:pointer}
</style><script>
document.addEventListener("click",function(e){var li=e.target.closest&&e.target.closest("li[data-tci-bell]");if(!li)return;
  if(e.target.closest("a"))return;
  e.preventDefault();e.stopPropagation();
  if(e.target.closest("[data-tci-bno]")){li.classList.remove("un");li.removeAttribute("data-tci-bell");li.style.cursor="default";
    li.querySelector(".tch-tx").innerHTML='<span class="w"><span>Not this time. Others can still pick it up.</span></span>';return}
  location.href=li.getAttribute("data-tci-bell")},true);
document.addEventListener("keydown",function(e){var li=e.target.matches&&e.target.matches("li[data-tci-bell]")?e.target:null;if(li&&e.key==="Enter"){e.preventDefault();e.stopPropagation();location.href=li.getAttribute("data-tci-bell")}},true);
</script>"""

def patch_dropdowns():
    for dp, dn, fn in os.walk(ROOT):
        if "/.git" in dp: continue
        for f in fn:
            if not f.endswith(".html"): continue
            p = os.path.join(dp, f); r = os.path.relpath(p, ROOT)
            if r.startswith(BELL_SKIP): continue
            s = open(p, encoding="utf-8").read()
            i = s.find(POP)
            if i < 0: continue
            m = s.find("<!--tc-ideas-bell-->")
            if m >= 0:  # replace the previous version of the item
                st = s.rfind("<li", 0, m); en = s.index("</li>\n    ", m) + len("</li>\n    ")
                s = s[:st] + s[en:]
            u = s.find("<ul>\n    ", i)
            if u < 0 or u - i > 400: continue
            d = os.path.dirname(p)
            rel = os.path.relpath(os.path.join(ROOT, "help/live-pages/create.html"), d) + "#asked"
            nrel = os.path.relpath(os.path.join(ROOT, "notifications/notifications.html"), d)
            s = s[:u + len("<ul>\n    ")] + bell_li(rel, nrel) + s[u + len("<ul>\n    "):]
            s = block(s, "tc-ideas-drop", DROP_JS)
            if s.count(CORE) == 1: s = add_dict(s)
            elif '<script id="tc-i18n">' in s:
                o = s.find('<script>' + DICT_MARK)
                if o >= 0: s = s[:o] + s[s.index('</script>', o) + len('</script>'):]
                k = s.index('</script>', s.index('<script id="tc-i18n">')) + len('</script>')
                s = s[:k] + '<script>' + DICT_MARK + '(function(D,N){if(!D)return;for(var k in N)if(!(k in D))D[k]=N[k]})(window.TCI18N_DICT,' + json.dumps(DICT, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + ');\n</script>' + s[k:]
            open(p, "w", encoding="utf-8").write(s); print("bell", r)

if __name__ == "__main__":
    patch_dropdowns()

# ---------- FAQ: "Tables people are asking for" group ----------
FAQ = os.path.join(ROOT, "help/timecapsule-faq.html")
FAQ_HTML = '<section class="grp" id="ideas"><h2>Tables people are asking for</h2>\n <details><summary><span>What are tables people are asking for?</span><svg><use href="#i-plus"/></svg></summary><p>Topics people would like to talk about but don&#39;t want to host. They appear in one row on the Tables page. Anyone who has hosted at least 3 tables with good ratings can pick one up.</p></details>\n <details><summary><span>How do I suggest a topic?</span><svg><use href="#i-plus"/></svg></summary><p>On the Tables page, tap Suggest a topic. Write the subject, put 5 to 20 TimeCoins behind it and, if you like, name someone to host. Only they will know.</p></details>\n <details><summary><span>What does Back it mean?</span><svg><use href="#i-plus"/></svg></summary><p>You&#39;d like that table too, so you set aside 5, 10 or 20 TimeCoins for it. You can cancel any time before someone hosts it, and we&#39;ll notify you as soon as a host sets the date and time.</p></details>\n <details><summary><span>How do I host one?</span><svg><use href="#i-plus"/></svg></summary><p>Tap Host it on the card, or choose it under Asked for in Create a table. If someone named you, the invitation is in your notifications. The subject stays as people asked for it, the table is Open with listeners, and it starts at least a day ahead and within 14 days. There&#39;s no Invite button: the backers are notified and have the first 24 hours to take a chair, then any free chair is open to everyone.</p></details>\n <details><summary><span>When does the host receive the coins?</span><svg><use href="#i-plus"/></svg></summary><p>After the table, each backer who sat or listened for at least 10 minutes answers one question when they rate: Was this the table you backed? Yes sends their coins to the host. Not really keeps them on the topic for the next host, so nobody gains by saying no. No answer within 7 days counts as Yes. The table needs at least 30 minutes and 3 guests, and the host has to be there for most of it. These coins never count toward Trusted.</p></details>\n <details><summary><span>Can a host open a table, close it and keep the coins?</span><svg><use href="#i-plus"/></svg></summary><p>No. Coins stay on hold until the table has really happened, and only the coins of people who came are paid.</p></details>\n <details><summary><span>What if more people back it than there are chairs?</span><svg><use href="#i-plus"/></svg></summary><p>Anyone can take part, backer or not: everyone can listen in and send the host a question. The chairs go to the first backers who take one, until the table is full. Backers who listen still count, so their coins go to the host. If you don&#39;t come at all, your coins stay on hold and the topic can be hosted again.</p></details>\n <details><summary><span>What if nobody hosts it?</span><svg><use href="#i-plus"/></svg></summary><p>After 30 days the topic closes and everyone gets their coins back.</p></details>\n <details><summary><span>Can I tip TimeCoins at a table I backed?</span><svg><use href="#i-plus"/></svg></summary><p>No. At a backed table the rating has no tips: your pledge is the thanks.</p></details>\n <details><summary><span>Can listeners ask a question?</span><svg><use href="#i-plus"/></svg></summary><p>Yes. Listeners can send one written question to the host every 10 minutes. The host decides if it reaches the table. Listeners have no microphone or chat.</p></details>\n</section>\n\n'
def patch_faq(p):
    s = open(p, encoding="utf-8").read()
    a, b = "<!--tc-ideas-faq-->", "<!--/tc-ideas-faq-->"
    if a in s: s = s[:s.index(a)] + s[s.index(b) + len(b):]
    s = s.replace('<a href="#ideas">Tables people are asking for</a>\n   ', '')
    s = rep_once(s, '<section class="grp" id="privacy">', a + FAQ_HTML + b + '<section class="grp" id="privacy">', "\0never")
    s = rep_once(s, '<a href="#coins">TimeCoins and Trusted</a>\n   ', '<a href="#coins">TimeCoins and Trusted</a>\n   <a href="#ideas">Tables people are asking for</a>\n   ', "\0never")
    s = add_dict(s)
    open(p, "w", encoding="utf-8").write(s); print("patched", p)

if __name__ == "__main__":
    patch_faq(FAQ)
