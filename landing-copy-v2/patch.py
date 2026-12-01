#!/usr/bin/env python3
"""Landing copy v2 (Gabriele 2026-11-30): applies the external homepage review.
Rewrites copy in landing/body.html, build.py, both built landing pages, dict-landing.txt and i18n/dict-el.txt,
and moves "Find a table" right after the hero. Idempotent."""
import json, re, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
L = R / 'landing'
# (old EN, new EN, IT, ES, EL)
C = [
("Small tables, real people, every corner of the world. Talk, listen and share ideas.",
 "Small tables. Real people. Ideas worth sharing.",
 "Piccoli tavoli. Persone vere. Idee che vale la pena condividere.",
 "Mesas pequeñas. Gente real. Ideas que vale la pena compartir.",
 "Μικρά τραπέζια. Αληθινοί άνθρωποι. Ιδέες που αξίζει να μοιραστείς."),
("Pick a topic. See who is talking right now, or save a chair for later.",
 "Each table is a small group talking about one topic. Pick a topic, see who is talking right now, or save a chair for later.",
 "Ogni tavolo è un piccolo gruppo che parla di un solo tema. Scegli un tema, guarda chi sta parlando ora, o tieni un posto per dopo.",
 "Cada mesa es un grupo pequeño que habla de un solo tema. Elige un tema, mira quién está hablando ahora, o reserva un sitio para luego.",
 "Κάθε τραπέζι είναι μια μικρή παρέα που μιλά για ένα θέμα. Διάλεξε ένα θέμα, δες ποιος μιλάει τώρα, ή κράτα μια καρέκλα για αργότερα."),
("Happening now", "Live now", "Live ora", "Live ahora", "Live τώρα"),
("Everyone here carries a small universe", "Everyone carries a small universe",
 "Ognuno porta con sé un piccolo universo", "Cada persona lleva consigo un pequeño universo", "Ο καθένας κουβαλά ένα μικρό σύμπαν"),
("On your profile you can have fun adding your favourite books or films and connect with people on your same wavelength.",
 "The books and films you love say something about you. Add your favourites to your profile and discover people who share your interests, or who introduce you to something new.",
 "I libri e i film che ami dicono qualcosa di te. Aggiungi i tuoi preferiti al profilo e scopri persone che condividono i tuoi interessi, o che ti fanno conoscere qualcosa di nuovo.",
 "Los libros y las películas que amas dicen algo de ti. Añade tus favoritos a tu perfil y descubre personas que comparten tus intereses, o que te descubren algo nuevo.",
 "Τα βιβλία και οι ταινίες που αγαπάς λένε κάτι για σένα. Πρόσθεσε τα αγαπημένα σου στο προφίλ σου και ανακάλυψε ανθρώπους που μοιράζονται τα ενδιαφέροντά σου, ή που σου δείχνουν κάτι καινούργιο."),
("Add a few favourites", "Share what moves you", "Condividi ciò che ti emoziona", "Comparte lo que te emociona", "Μοιράσου ό,τι σε συγκινεί"),
("The books and films that moved you become stars around your name.",
 "Your favourite books and films become part of your profile.",
 "I tuoi libri e film preferiti diventano parte del tuo profilo.",
 "Tus libros y películas favoritos pasan a formar parte de tu perfil.",
 "Τα αγαπημένα σου βιβλία και οι ταινίες γίνονται μέρος του προφίλ σου."),
("Meet your wavelength", "Find common ground", "Trova punti in comune", "Encuentra puntos en común", "Βρες κοινό έδαφος"),
("Where your orbits cross someone else's, it's an opportunity for an exchange.",
 "Find people whose interests overlap with yours, and discover new perspectives along the way.",
 "Trova persone con interessi vicini ai tuoi, e scopri nuovi punti di vista lungo la strada.",
 "Encuentra personas cuyos intereses se cruzan con los tuyos, y descubre nuevas perspectivas por el camino.",
 "Βρες ανθρώπους με ενδιαφέροντα κοντά στα δικά σου και ανακάλυψε νέες οπτικές στην πορεία."),
("Real people, never bots", "People first, AI as support", "Prima le persone, l'IA come supporto", "Primero las personas, la IA como apoyo", "Πρώτα οι άνθρωποι, η AI ως βοήθεια"),
("AI helps you follow, translate and find. It never speaks for anyone.",
 "AI can help you follow, translate and understand conversations. What is said always comes from people.",
 "L'IA può aiutarti a seguire, tradurre e capire le conversazioni. Ciò che viene detto viene sempre dalle persone.",
 "La IA puede ayudarte a seguir, traducir y entender las conversaciones. Lo que se dice siempre viene de las personas.",
 "Η AI μπορεί να σε βοηθήσει να παρακολουθείς, να μεταφράζεις και να κατανοείς τις συζητήσεις. Ό,τι λέγεται προέρχεται πάντα από ανθρώπους."),
("A first name is enough", "No surname required", "Il cognome non serve", "No hace falta apellido", "Δεν χρειάζεται επώνυμο"),
("Join with your first name or an alias. No surname needed.",
 "Join with your first name or an alias. Share only as much about yourself as you choose.",
 "Entra con il tuo nome o un alias. Condividi di te solo quanto vuoi.",
 "Únete con tu nombre o un alias. Comparte de ti solo lo que quieras.",
 "Μπες με το μικρό σου όνομα ή με ψευδώνυμο. Μοιράσου για τον εαυτό σου μόνο όσα θέλεις."),
("Your data is never sold", "Your conversations are yours", "Le tue conversazioni sono tue", "Tus conversaciones son tuyas", "Οι συζητήσεις σου είναι δικές σου"),
("We never sell or mine what you share.",
 "We never sell your personal data or use your conversations for anything you haven't agreed to, and never to train AI.",
 "Non vendiamo mai i tuoi dati personali e non usiamo le tue conversazioni per nulla che tu non abbia accettato, né per addestrare l'IA.",
 "Nunca vendemos tus datos personales ni usamos tus conversaciones para nada que no hayas aceptado, ni para entrenar a la IA.",
 "Δεν πουλάμε ποτέ τα προσωπικά σου δεδομένα ούτε χρησιμοποιούμε τις συζητήσεις σου για κάτι που δεν έχεις αποδεχτεί, ούτε για την εκπαίδευση της AI."),
("Your words, your choice", "Choose how you appear", "Scegli come apparire", "Elige cómo apareces", "Διάλεξε πώς εμφανίζεσαι"),
("Anyone at the table can appear anonymously, and change it any time.",
 "Use your name or take part anonymously. You can change your choice at any time.",
 "Usa il tuo nome o partecipa in forma anonima. Puoi cambiare scelta in qualsiasi momento.",
 "Usa tu nombre o participa de forma anónima. Puedes cambiar tu elección cuando quieras.",
 "Χρησιμοποίησε το όνομά σου ή πάρε μέρος ανώνυμα. Μπορείς να αλλάξεις την επιλογή σου όποτε θέλεις."),
("TimeCapsule comes from the team behind TimeRepublik, the largest time bank in the world, founded in 2012. We carry the same belief here: everyone's time is worth the same, and the best of it is what we give each other.",
 "TimeCapsule comes from the team behind TimeRepublik, founded in 2012 around a simple belief: everyone's time has equal value. We bring that belief into a new space, where people exchange ideas, share knowledge and give their time to one another.",
 "TimeCapsule nasce dal team di TimeRepublik, fondata nel 2012 attorno a una convinzione semplice: il tempo di ognuno ha lo stesso valore. Portiamo questa convinzione in un nuovo spazio, dove le persone si scambiano idee, condividono conoscenze e si dedicano tempo a vicenda.",
 "TimeCapsule nace del equipo de TimeRepublik, fundado en 2012 en torno a una idea sencilla: el tiempo de cada persona tiene el mismo valor. Llevamos esa idea a un nuevo espacio, donde las personas intercambian ideas, comparten conocimiento y se dedican tiempo unas a otras.",
 "Το TimeCapsule προέρχεται από την ομάδα πίσω από το TimeRepublik, που ιδρύθηκε το 2012 γύρω από μια απλή πεποίθηση: ο χρόνος του καθενός έχει την ίδια αξία. Φέρνουμε αυτή την πεποίθηση σε έναν νέο χώρο, όπου οι άνθρωποι ανταλλάσσουν ιδέες, μοιράζονται γνώση και δίνουν ο ένας στον άλλον από τον χρόνο τους."),
("TimeCapsule is a digital place with a different relationship with technology. It makes room for reflection, dialogue and people who keep coming back.",
 "TimeCapsule is a place to meet, exchange ideas and think together. Instead of endless feeds and passing interactions, it makes room for meaningful conversations and people who keep coming back.",
 "TimeCapsule è un luogo per incontrarsi, scambiarsi idee e pensare insieme. Invece di feed infiniti e interazioni di passaggio, fa spazio a conversazioni che contano e a persone che tornano.",
 "TimeCapsule es un lugar para encontrarse, intercambiar ideas y pensar juntos. En lugar de feeds infinitos e interacciones pasajeras, deja espacio a conversaciones que importan y a personas que vuelven.",
 "Το TimeCapsule είναι ένας τόπος για να συναντιέσαι, να ανταλλάσσεις ιδέες και να σκέφτεστε μαζί. Αντί για ατελείωτα feeds και περαστικές αλληλεπιδράσεις, κάνει χώρο για συζητήσεις που έχουν σημασία και για ανθρώπους που επιστρέφουν."),
("Read what TimeCapsule is", "Discover the idea behind TimeCapsule", "Scopri l'idea dietro TimeCapsule", "Descubre la idea detrás de TimeCapsule", "Ανακάλυψε την ιδέα πίσω από το TimeCapsule"),
("Get the conversation started. Talk, listen, brainstorm live!",
 "Get the conversation started. Talk, listen and brainstorm live.",
 "Fai partire la conversazione. Parla, ascolta e scambia idee dal vivo.",
 "Pon en marcha la conversación. Habla, escucha y comparte ideas en directo.",
 "Ξεκίνα τη συζήτηση. Μίλα, άκου και ανταλλάξτε ιδέες ζωντανά."),
("Useful tools", "Tools that help ideas grow", "Strumenti che fanno crescere le idee", "Herramientas que hacen crecer las ideas", "Εργαλεία που βοηθούν τις ιδέες να μεγαλώσουν"),
("TimeCapsule also offers unique tools to transcribe, take notes or summarize the conversation.",
 "Follow the conversation, take notes, create summaries and keep track of the ideas that emerge.",
 "Segui la conversazione, prendi appunti, crea riassunti e tieni traccia delle idee che emergono.",
 "Sigue la conversación, toma notas, crea resúmenes y no pierdas de vista las ideas que surgen.",
 "Παρακολούθησε τη συζήτηση, κράτα σημειώσεις, φτιάξε περιλήψεις και μην χάνεις τις ιδέες που αναδύονται."),
("Rate and tip", "Recognize good conversations", "Riconosci le buone conversazioni", "Reconoce las buenas conversaciones", "Αναγνώρισε τις καλές συζητήσεις"),
("When the table ends, give TimeCoins to the people who made it worth it. The coins you receive become your reputation, and reputation can never be bought.",
 "Show appreciation to the people who made the conversation worthwhile. TimeCoins recognize valuable participation and build your reputation over time.",
 "Mostra apprezzamento alle persone che hanno reso la conversazione preziosa. I TimeCoins riconoscono la partecipazione di valore e costruiscono la tua reputazione nel tempo.",
 "Muestra tu aprecio a quienes hicieron que la conversación valiera la pena. Los TimeCoins reconocen la participación valiosa y construyen tu reputación con el tiempo.",
 "Δείξε την εκτίμησή σου σε όσους έκαναν τη συζήτηση να αξίζει. Τα TimeCoins αναγνωρίζουν την πολύτιμη συμμετοχή και χτίζουν τη φήμη σου με τον καιρό."),
("Pick up the thread", "Keep the conversation going", "Porta avanti la conversazione", "Sigue con la conversación", "Συνέχισε τη συζήτηση"),
("Revisit the conversation line by line, or pick it up again in a new round with the same table.",
 "Every conversation leaves something to come back to. Revisit what was said, explore the ideas further or start another round on the same topic.",
 "Ogni conversazione lascia qualcosa a cui tornare. Rileggi ciò che è stato detto, approfondisci le idee o inizia un nuovo round sullo stesso tema.",
 "Cada conversación deja algo a lo que volver. Repasa lo que se dijo, profundiza en las ideas o empieza otra ronda sobre el mismo tema.",
 "Κάθε συζήτηση αφήνει κάτι για να επιστρέψεις. Ξαναδές τι ειπώθηκε, εμβάθυνε στις ιδέες ή ξεκίνα νέο γύρο στο ίδιο θέμα."),
]
for c in C: assert len(c) == 5 and all(c), c[0]

def esc_variants(t):
    v = {t, t.replace("'", "&#39;"), t.replace("'", "&rsquo;"), t.replace("'", "’")}
    return v

def swap_text(s):
    for old, new, *_ in C:
        for o in esc_variants(old):
            n = new.replace("'", "&#39;") if "&#39;" in o else new.replace("'", "’") if "’" in o else new
            s = s.replace('>' + o + '<', '>' + n + '<').replace("'" + o + "'", "'" + n + "'") if "'" not in old else s.replace('>' + o + '<', '>' + n + '<')
    return s

def move_find(s):
    a = s.find('<section class="lp-find" id="find"')
    b = s.find('<section class="lp-about" id="about"')
    if a < 0 or b < 0 or a < b: return s
    e = s.index('</section>', a) + len('</section>')
    blk = s[a:e]; s = s[:a] + s[e:]
    b = s.find('<section class="lp-about" id="about"')
    return s[:b] + blk + '\n' + s[b:]

def dict_json(s):
    m = re.search(r'window\.TCI18N_DICT=(\{.*?\});\n', s, re.S)
    if not m: return s
    D = json.loads(m.group(1).replace('<\\/', '</'))
    for old, new, it, es, el in C:
        D[new] = [it, es, el] if len(next(iter(D.values()))) >= 3 else [it, es]
    js = json.dumps(D, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    return s[:m.start(1)] + js + s[m.end(1):]

# "Happening now" also sits inside JS strings in the built pages
def swap_js(s):
    return s.replace("'>Happening now<", "'>Live now<").replace(">Happening now<", ">Live now<")

for f in ['body.html', 'timecapsule-landing.html', 'timecapsule-landing-artifact.html']:
    p = L / f; s = p.read_text(encoding='utf-8'); o = s
    s = move_find(swap_js(swap_text(s)))
    s = s.replace('<a class="lp-down" href="#about"><span>What is TimeCapsule</span>', '<a class="lp-down" href="#find"><span>Find a table</span>')  # hero arrow points at the first section
    s = s.replace('<em class="tch-cta">Recognize good conversations</em>', '<em class="tch-cta">Rate and tip</em>')  # bell item keeps its action
    if f != 'body.html': s = dict_json(s)
    if s != o: p.write_text(s, encoding='utf-8'); print('patched', f)
# build.py hero line
p = L / 'build.py'; s = p.read_text(encoding='utf-8')
s2 = s.replace(C[0][0], C[0][1])
if s2 != s: p.write_text(s2, encoding='utf-8'); print('patched build.py')
# dictionaries for future rebuilds
p = L / 'dict-landing.txt'; s = p.read_text(encoding='utf-8'); have = {l.split('|')[0] for l in s.splitlines()}
add = ''.join(f'{n}|{i}|{e}\n' for _, n, i, e, _ in C if n not in have)
if add: p.write_text(s.rstrip('\n') + '\n' + add, encoding='utf-8'); print('dict-landing +', add.count('\n'))
p = R / 'i18n/dict-el.txt'; s = p.read_text(encoding='utf-8'); have = {l.split('|')[0] for l in s.splitlines()}
add = ''.join(f'{n}|{g}\n' for _, n, _, _, g in C if n not in have)
if add: p.write_text(s.rstrip('\n') + '\n' + add, encoding='utf-8'); print('dict-el +', add.count('\n'))
