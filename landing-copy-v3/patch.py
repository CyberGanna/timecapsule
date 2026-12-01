#!/usr/bin/env python3
"""Landing copy v3 (Gabriele 2026-11-30): second pass of the external homepage review. Run after landing-copy-v2,
promises-split and promises-revert. Idempotent."""
import json, re, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
L = R / 'landing'
C = [
("Each table is a small group talking about one topic. Pick a topic, see who is talking right now, or save a chair for later.",
 "Each table is a small group of people talking about one topic. Pick a topic, see who is talking right now, or save a chair for later.",
 "Ogni tavolo è un piccolo gruppo di persone che parla di un solo tema. Scegli un tema, guarda chi sta parlando ora, o tieni un posto per dopo.",
 "Cada mesa es un grupo pequeño de personas que habla de un solo tema. Elige un tema, mira quién está hablando ahora, o reserva un sitio para luego.",
 "Κάθε τραπέζι είναι μια μικρή παρέα ανθρώπων που μιλά για ένα θέμα. Διάλεξε ένα θέμα, δες ποιος μιλάει τώρα, ή κράτα μια καρέκλα για αργότερα."),
("TimeCapsule is a place to meet, exchange ideas and think together. Instead of endless feeds and passing interactions, it makes room for meaningful conversations and people who keep coming back.",
 "TimeCapsule is a place to meet, exchange ideas and think together. Instead of endless feeds and passing interactions, it makes room for thoughtful conversations and relationships that grow over time.",
 "TimeCapsule è un luogo per incontrarsi, scambiarsi idee e pensare insieme. Invece di feed infiniti e interazioni di passaggio, fa spazio a conversazioni ponderate e a relazioni che crescono nel tempo.",
 "TimeCapsule es un lugar para encontrarse, intercambiar ideas y pensar juntos. En lugar de feeds infinitos e interacciones pasajeras, deja espacio a conversaciones reflexivas y a relaciones que crecen con el tiempo.",
 "Το TimeCapsule είναι ένας τόπος για να συναντιέσαι, να ανταλλάσσεις ιδέες και να σκέφτεστε μαζί. Αντί για ατελείωτα feeds και περαστικές αλληλεπιδράσεις, κάνει χώρο για στοχαστικές συζητήσεις και σχέσεις που μεγαλώνουν με τον καιρό."),
("A conversation doesn't end when the table does. Revisit it, pick it up again in a new round and keep it going.",
 "A conversation doesn't end when the table does. Revisit it, explore the ideas further and build on what others have shared.",
 "Una conversazione non finisce quando finisce il tavolo. Riprendila, approfondisci le idee e costruisci su ciò che altri hanno condiviso.",
 "Una conversación no termina cuando termina la mesa. Vuelve a ella, profundiza en las ideas y construye sobre lo que otros han compartido.",
 "Μια συζήτηση δεν τελειώνει όταν τελειώνει το τραπέζι. Ξαναγύρνα σε αυτήν, εμβάθυνε στις ιδέες και χτίσε πάνω σε όσα μοιράστηκαν οι άλλοι."),
("Show appreciation to the people who made the conversation worthwhile. TimeCoins recognize valuable participation and build your reputation over time.",
 "Show appreciation to the people who make a conversation worthwhile. TimeCoins are a way to recognize valuable contributions and build a reputation through participation.",
 "Mostra apprezzamento alle persone che rendono preziosa una conversazione. I TimeCoins sono un modo per riconoscere i contributi di valore e costruire una reputazione partecipando.",
 "Muestra tu aprecio a quienes hacen que una conversación valga la pena. Los TimeCoins son una forma de reconocer las aportaciones valiosas y construir una reputación participando.",
 "Δείξε την εκτίμησή σου σε όσους κάνουν μια συζήτηση να αξίζει. Τα TimeCoins είναι ένας τρόπος να αναγνωρίζεις τις πολύτιμες συνεισφορές και να χτίζεις φήμη μέσα από τη συμμετοχή."),
("Every conversation leaves something to come back to. Revisit what was said, explore the ideas further or start another round on the same topic.",
 "Revisit what was said, line by line, or start another round on the same topic.",
 "Rileggi ciò che è stato detto, riga per riga, o inizia un nuovo round sullo stesso tema.",
 "Repasa lo que se dijo, línea a línea, o empieza otra ronda sobre el mismo tema.",
 "Ξαναδές τι ειπώθηκε, γραμμή γραμμή, ή ξεκίνα νέο γύρο στο ίδιο θέμα."),
("AI can help you follow, translate and understand conversations. What is said always comes from people.",
 "AI can help you follow, translate and understand conversations. The ideas and voices always come from people.",
 "L'IA può aiutarti a seguire, tradurre e capire le conversazioni. Le idee e le voci vengono sempre dalle persone.",
 "La IA puede ayudarte a seguir, traducir y entender las conversaciones. Las ideas y las voces siempre vienen de las personas.",
 "Η AI μπορεί να σε βοηθήσει να παρακολουθείς, να μεταφράζεις και να κατανοείς τις συζητήσεις. Οι ιδέες και οι φωνές προέρχονται πάντα από ανθρώπους."),
("Join with your first name or an alias. No surname needed.",
 "Join with your first name or an alias. No other personal details needed.",
 "Entra con il tuo nome o un alias. Nessun altro dato personale richiesto.",
 "Únete con tu nombre o un alias. No hace falta ningún otro dato personal.",
 "Μπες με το μικρό σου όνομα ή με ψευδώνυμο. Δεν χρειάζονται άλλα προσωπικά στοιχεία."),
("We never sell your personal data or use your conversations for anything you haven't agreed to, and never to train AI.",
 "We never sell your personal data or use your conversations to train AI.",
 "Non vendiamo mai i tuoi dati personali e non usiamo le tue conversazioni per addestrare l'IA.",
 "Nunca vendemos tus datos personales ni usamos tus conversaciones para entrenar a la IA.",
 "Δεν πουλάμε ποτέ τα προσωπικά σου δεδομένα ούτε χρησιμοποιούμε τις συζητήσεις σου για την εκπαίδευση της AI."),
("Anyone at the table can appear anonymously, and change it any time.",
 "Choose whether to appear under your name or anonymously. You can change your choice at any time.",
 "Scegli se apparire con il tuo nome o in forma anonima. Puoi cambiare scelta in qualsiasi momento.",
 "Elige si apareces con tu nombre o de forma anónima. Puedes cambiar tu elección cuando quieras.",
 "Διάλεξε αν θα εμφανίζεσαι με το όνομά σου ή ανώνυμα. Μπορείς να αλλάξεις την επιλογή σου όποτε θέλεις."),
]
for f in ['body.html', 'timecapsule-landing.html', 'timecapsule-landing-artifact.html']:
    p = L / f; s = p.read_text(encoding='utf-8'); o = s
    for old, new, *_ in C:
        s = s.replace('>' + old + '<', '>' + new + '<')
    m = re.search(r'window\.TCI18N_DICT=(\{.*?\});\n', s, re.S)
    if m and f != 'body.html':
        D = json.loads(m.group(1).replace('<\\/', '</'))
        for old, new, it, es, el in C: D[new] = [it, es, el]
        js = json.dumps(D, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
        s = s[:m.start(1)] + js + s[m.end(1):]
    if s != o: p.write_text(s, encoding='utf-8'); print('patched', f)
for p, row in [(L / 'dict-landing.txt', lambda c: f'{c[1]}|{c[2]}|{c[3]}'), (R / 'i18n/dict-el.txt', lambda c: f'{c[1]}|{c[4]}')]:
    s = p.read_text(encoding='utf-8'); have = {l.split('|')[0] for l in s.splitlines()}
    add = ''.join(row(c) + '\n' for c in C if c[1] not in have)
    if add: p.write_text(s.rstrip('\n') + '\n' + add, encoding='utf-8'); print('dict +', p.name)
