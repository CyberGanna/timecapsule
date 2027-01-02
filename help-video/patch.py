#!/usr/bin/env python3
"""FAQ and Guides reviewed against the site (2027-01-02), plus the same wording on the Terms, the Learn more
pop-up, the Conversations band and the table page. What was out of date:
- a preserved conversation is a video with a summary and chapters, with no transcript to read (PR #781);
- an Anonymous person keeps their voice, without name or face (PR #782);
- a person can leave out single moments (Edit my words) or all of them (Not in it): the video skips them (PR #784);
- shorts of your own words (PR #783), notes can be deleted, questions left open are found by AI and the host
  can reword them, full screen video (PR #787);
- "Never used to train AI"; the email link at sign-up; raising a hand; adding books and films.
Every old sentence is replaced in English, Italian and Spanish wherever it stands (pages, their dormant
dictionaries and the patches that write them), so a re-run of an older patch keeps today's wording.
Greek is paused: the Greek slot of new entries holds the English text.
Idempotent. Run after every other help, library, table and legal patch, before lang-dormant/ and fouc/."""
import os, re, json, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_DIRS = {'.git', 'node_modules', 'help-video', 'app', 'presentations', 'journey', 'manifesto', 'build-plan',
             'brand-identity', 'help-preserve', 'help-review', 'appear'}
EXT = ('.html', '.js', '.py', '.txt')

# (old, new) whole sentences or fragments, one list per language. Order matters: whole sentences first.
EN = [
 ("Not during the table. When it ends, the people who sat for at least a third of it, and at least 15 minutes, answer one question: Is this conversation worth preserving? If most of those who answer within 24 hours say yes, with at least two yes, it goes to Conversations with its transcript and video. The host has one vote and breaks a tie.",
  "Not one to read. When the table ends, the people who sat for at least a third of it, and at least 15 minutes, answer one question: Is this conversation worth preserving? If most of those who answer within 24 hours say yes, with at least two yes, it goes to Conversations as a video with a summary and chapters. The host has one vote and breaks a tie."),
 ("When the table preserves a conversation, we ask how you'd like to appear: as yourself, or anonymously. Anonymously, your words stay without your name, and you're left out of the video. If you don't answer within 7 days, you appear anonymously. You can change it any time, and leave out one passage or all your words.",
  "When the table preserves a conversation, we ask how you'd like to appear: as yourself, or as Anonymous. As Anonymous, your voice stays in the video, without your name or your face. If you don't answer within 7 days, you appear as Anonymous. You can change it any time on the conversation's page."),
 ("If the table still preserves it, your words and your face stay out, and others see that a participant's words aren't included. We ask you once if you'd like to join, as yourself or anonymously. If you don't answer, you stay out.",
  "If the table still preserves it, you aren't in it: the video skips your moments. We ask you once if you'd like to join, as yourself or as Anonymous. If you don't answer, you stay out."),
 ("The conversation isn't preserved and no transcript is made. The video stays visible",
  "The conversation isn't preserved. The video stays visible"),
 ("Never. Your data isn't sold, and it isn't mined for advertising.",
  "Never. Your data isn't sold, it isn't mined for advertising, and your conversations are never used to train AI."),
 ("You need to be 16 or older. Books and films can wait until after your first table.",
  "You need to be 16 or older. If you sign up with email, we send you a link to confirm your address before your first chair. Books and films can wait until after your first table."),
 # Guides
 ("Only then do you choose how you appear: as yourself or anonymously.",
  "Only then do you choose how you appear: as yourself or as Anonymous, with your voice but no name or face."),
 ("the people who sat decide together whether to preserve it. There is no transcript during the table.",
  "the people who sat decide together whether to preserve it."),
 ("Everyone decides whether the conversation is preserved, rates the table and can award you TimeCoins. A table that goes well also brings you a few TimeCoins to use.",
  "Everyone decides whether the conversation is preserved, rates the table and can award you TimeCoins. If it is preserved, you save it to Conversations with the table notes. AI finds the questions the table left open, and you can reword them. A table that goes well also brings you a few TimeCoins to use."),
 ("Your notes wait for you in My tables after the table ends. You can export them as a text file.",
  "Your notes wait for you in My tables after the table ends. If the conversation is preserved, you can add them to it: they sit under My notes on its page, where a tap on a note jumps to that moment in the video. Only you see them, and you can delete any of them."),
 # Conversation page, Learn more pop-up, Conversations band, table page
 ("as a Conversation, with its transcript and video.", "as a Conversation, with its video, summary and chapters."),
 ("alongside the transcript and video, joining", "alongside the video and its summary, joining"),
 ("its video, transcript and notes land here", "its video, summary and notes land here"),
 ("<dt>Transcript</dt><dd>Only if the table preserves it", "<dt>Summary and chapters</dt><dd>Only if the table preserves it"),
 ("It's made from the video after the vote.", "They're made from the video after the vote."),
 ("Video, transcript and TimeCoins", "Video, summary and TimeCoins"),
 ("<dt>Transcript</dt>${tr}", "<dt>Conversation</dt>${tr}"),
 ("No transcript was kept at this table.", "This conversation wasn't preserved."),
 # Terms and Community guidelines
 ("If the table preserves it, we make a transcript and show the conversation in Conversations, with its video, authorship and date. You choose how you appear: as yourself, or anonymously, with no name on your words and your face and voice left out of the video.",
  "If the table preserves it, we show the conversation in Conversations as a video with a summary and chapters, with authorship and date. We make a transcript to write the summary, the chapters and the captions and to let people search the conversation. It isn't shown as a text to read. You choose how you appear: as yourself, or anonymously, with your voice in the video but no name and no face."),
 ("If it is preserved, it goes to Conversations with its transcript and video, and you choose how you appear: as yourself, or anonymously, with no name on your words and your face and voice left out of the video.",
  "If it is preserved, it goes to Conversations as a video with a summary and chapters, and you choose how you appear: as yourself, or anonymously, with your voice in the video but no name and no face."),
 ("We use automatic tools to write the transcripts of preserved conversations, tidy notes and translate.",
  "We use automatic tools to write the transcript, summary, chapters and captions of preserved conversations, find the questions a table left open, tidy notes and translate."),
 ("it goes to Conversations with its transcript and video", "it goes to Conversations as a video with a summary and chapters"),
]
IT = [
 ("Non durante il tavolo. Alla fine, chi è rimasto seduto per almeno un terzo del tempo, e almeno 15 minuti, risponde a una domanda: Vale la pena preservare questa conversazione? Se la maggior parte di chi risponde entro 24 ore dice sì, con almeno due sì, va in Conversazioni con trascrizione e video.",
  "Non una da leggere. Quando il tavolo finisce, chi è rimasto seduto per almeno un terzo del tempo, e almeno 15 minuti, risponde a una domanda: Vale la pena preservare questa conversazione? Se la maggior parte di chi risponde entro 24 ore dice sì, con almeno due sì, va in Conversazioni come video con un riassunto e i capitoli."),
 ("Quando il tavolo preserva una conversazione, ti chiediamo come vuoi apparire: con il tuo nome o in forma anonima. In forma anonima, le tue parole restano senza il tuo nome e tu resti fuori dal video. Se non rispondi entro 7 giorni, appari in forma anonima. Puoi cambiarlo quando vuoi e lasciare fuori un passaggio o tutte le tue parole.",
  "Quando il tavolo preserva una conversazione, ti chiediamo come vuoi apparire: con il tuo nome o come Anonimo. Come Anonimo, la tua voce resta nel video, senza il tuo nome né il tuo volto. Se non rispondi entro 7 giorni, appari come Anonimo. Puoi cambiarlo quando vuoi dalla pagina della conversazione."),
 ("Se il tavolo la preserva comunque, le tue parole e il tuo volto restano fuori, e gli altri vedono che le parole di un partecipante non sono incluse. Ti chiediamo una volta se vuoi esserci, con il tuo nome o in forma anonima.",
  "Se il tavolo la preserva comunque, tu non ci sei: il video salta i tuoi momenti. Ti chiediamo una volta se vuoi esserci, con il tuo nome o come Anonimo."),
 ("La conversazione non viene preservata e non si fa nessuna trascrizione. Il video resta", "La conversazione non viene preservata. Il video resta"),
 ("Mai. I tuoi dati non vengono venduti né analizzati per la pubblicità.",
  "Mai. I tuoi dati non vengono venduti né analizzati per la pubblicità, e le tue conversazioni non vengono mai usate per addestrare l'IA."),
 ("Devi avere almeno 16 anni. Libri e film possono aspettare fino a dopo il primo tavolo.",
  "Devi avere almeno 16 anni. Se ti iscrivi con l'email, ti mandiamo un link per confermare l'indirizzo prima del tuo primo posto. Libri e film possono aspettare fino a dopo il primo tavolo."),
 ("chi si è seduto decide insieme se preservarla. Durante il tavolo non c'è trascrizione.", "chi si è seduto decide insieme se preservarla."),
 ("Ognuno decide se la conversazione viene conservata, valuta il tavolo e può assegnarti TimeCoins. Un tavolo che va bene",
  "Ognuno decide se la conversazione viene preservata, valuta il tavolo e può assegnarti TimeCoins. Se viene preservata, la salvi in Conversazioni con le note del tavolo. L'IA trova le domande che il tavolo ha lasciato aperte, e tu puoi riformularle. Un tavolo che va bene"),
 ("Le tue note ti aspettano in I miei tavoli dopo la fine del tavolo. Puoi esportarle come file di testo.",
  "Le tue note ti aspettano in I miei tavoli dopo la fine del tavolo. Se la conversazione viene preservata, puoi aggiungerle: le trovi in Le mie note nella sua pagina, dove un tocco su una nota porta a quel momento del video. Le vedi solo tu, e puoi eliminarle quando vuoi."),
 ("come Conversazione, con trascrizione e video.", "come Conversazione, con video, riassunto e capitoli."),
 ("insieme alla trascrizione e al video, in una raccolta", "insieme al video e al suo riassunto, in una raccolta"),
 ("il video, la trascrizione e le note arrivano qui", "il video, il riassunto e le note arrivano qui"),
 ("Si fa dal video, dopo il voto.", "Si fanno dal video, dopo il voto."),
 ("Video, trascrizione e TimeCoins", "Video, riassunto e TimeCoins"),
 ("A questo tavolo non è stata tenuta nessuna trascrizione.", "Questa conversazione non è stata preservata."),
 ("Se il tavolo la preserva, creiamo una trascrizione e mostriamo la conversazione in Conversazioni, con video, autori e data. Scegli come apparire: con il tuo nome oppure in forma anonima, senza nome sulle tue parole e con volto e voce esclusi dal video.",
  "Se il tavolo la preserva, mostriamo la conversazione in Conversazioni come video con un riassunto e i capitoli, con autori e data. Creiamo una trascrizione per scrivere il riassunto, i capitoli e i sottotitoli e per permettere di cercare nella conversazione. Non viene mostrata come testo da leggere. Scegli come apparire: con il tuo nome oppure in forma anonima, con la tua voce nel video ma senza nome e senza volto."),
 ("Se viene preservata, va in Conversazioni con trascrizione e video, e scegli come apparire: con il tuo nome oppure in forma anonima, senza nome sulle tue parole e con volto e voce esclusi dal video.",
  "Se viene preservata, va in Conversazioni come video con un riassunto e i capitoli, e scegli come apparire: con il tuo nome oppure in forma anonima, con la tua voce nel video ma senza nome e senza volto."),
 ("Usiamo strumenti automatici per scrivere le trascrizioni delle conversazioni preservate, riordinare le note e tradurre.",
  "Usiamo strumenti automatici per scrivere la trascrizione, il riassunto, i capitoli e i sottotitoli delle conversazioni preservate, trovare le domande che un tavolo ha lasciato aperte, riordinare le note e tradurre."),
 ("va in Conversazioni con trascrizione e video", "va in Conversazioni come video con un riassunto e i capitoli"),
 ("va in Conversazioni con la trascrizione e il video", "va in Conversazioni come video con un riassunto e i capitoli"),
]
ES = [
 ("No durante la mesa. Al terminar, quienes estuvieron sentados al menos un tercio del tiempo, y al menos 15 minutos, responden una pregunta: ¿Merece la pena preservar esta conversación? Si la mayoría de quienes responden en 24 horas dice que sí, con al menos dos síes, va a Conversaciones con su transcripción y su vídeo.",
  "No una para leer. Cuando la mesa termina, quienes estuvieron sentados al menos un tercio del tiempo, y al menos 15 minutos, responden una pregunta: ¿Merece la pena preservar esta conversación? Si la mayoría de quienes responden en 24 horas dice que sí, con al menos dos síes, va a Conversaciones como vídeo con un resumen y capítulos."),
 ("Cuando la mesa preserva una conversación, te preguntamos cómo quieres aparecer: con tu nombre o de forma anónima. De forma anónima, tus palabras se quedan sin tu nombre y tú quedas fuera del vídeo. Si no respondes en 7 días, apareces de forma anónima. Puedes cambiarlo cuando quieras y dejar fuera un fragmento o todas tus palabras.",
  "Cuando la mesa preserva una conversación, te preguntamos cómo quieres aparecer: con tu nombre o como Anónimo. Como Anónimo, tu voz sigue en el vídeo, sin tu nombre ni tu rostro. Si no respondes en 7 días, apareces como Anónimo. Puedes cambiarlo cuando quieras en la página de la conversación."),
 ("Si la mesa la preserva igualmente, tus palabras y tu cara quedan fuera, y los demás ven que las palabras de un participante no están incluidas. Te preguntamos una vez si quieres estar, con tu nombre o de forma anónima.",
  "Si la mesa la preserva igualmente, no estás en ella: el vídeo salta tus momentos. Te preguntamos una vez si quieres estar, con tu nombre o como Anónimo."),
 ("La conversación no se preserva y no se hace ninguna transcripción. El vídeo queda", "La conversación no se preserva. El vídeo queda"),
 ("Nunca. Tus datos no se venden ni se analizan para publicidad.",
  "Nunca. Tus datos no se venden ni se analizan para publicidad, y tus conversaciones nunca se usan para entrenar IA."),
 ("Debes tener al menos 16 años. Los libros y las películas pueden esperar hasta después de tu primera mesa.",
  "Debes tener al menos 16 años. Si te registras con el correo, te enviamos un enlace para confirmar tu dirección antes de tu primera silla. Los libros y las películas pueden esperar hasta después de tu primera mesa."),
 ("quienes se sentaron deciden juntos si preservarla. Durante la mesa no hay transcripción.", "quienes se sentaron deciden juntos si preservarla."),
 ("Cada uno decide si la conversación se conserva, valora la mesa y puede darte TimeCoins. Una mesa que va bien",
  "Cada uno decide si la conversación se preserva, valora la mesa y puede darte TimeCoins. Si se preserva, la guardas en Conversaciones con las notas de la mesa. La IA encuentra las preguntas que la mesa dejó abiertas, y tú puedes reformularlas. Una mesa que va bien"),
 ("Tus notas te esperan en Mis mesas cuando la mesa termina. Puedes exportarlas como archivo de texto.",
  "Tus notas te esperan en Mis mesas cuando la mesa termina. Si la conversación se preserva, puedes añadirlas: están en Mis notas en su página, donde un toque en una nota lleva a ese momento del vídeo. Solo tú las ves, y puedes eliminarlas cuando quieras."),
 ("como Conversación, con su transcripción y vídeo.", "como Conversación, con su vídeo, resumen y capítulos."),
 ("junto con la transcripción y el vídeo, en una colección", "junto con el vídeo y su resumen, en una colección"),
 ("su vídeo, la transcripción y las notas llegan aquí", "su vídeo, el resumen y las notas llegan aquí"),
 ("Se hace a partir del vídeo, después de la votación.", "Se hacen a partir del vídeo, después de la votación."),
 ("Vídeo, transcripción y TimeCoins", "Vídeo, resumen y TimeCoins"),
 ("En esta mesa no se guardó transcripción.", "Esta conversación no se preservó."),
 ("Si la mesa la preserva, hacemos una transcripción y mostramos la conversación en Conversaciones, con su vídeo, autoría y fecha. Eliges cómo apareces: con tu nombre o de forma anónima, sin nombre en tus palabras y con tu rostro y tu voz fuera del vídeo.",
  "Si la mesa la preserva, mostramos la conversación en Conversaciones como vídeo con un resumen y capítulos, con autoría y fecha. Hacemos una transcripción para escribir el resumen, los capítulos y los subtítulos y para poder buscar en la conversación. No se muestra como texto para leer. Eliges cómo apareces: con tu nombre o de forma anónima, con tu voz en el vídeo pero sin nombre ni rostro."),
 ("Si se preserva, va a Conversaciones con su transcripción y su vídeo, y eliges cómo apareces: con tu nombre o de forma anónima, sin nombre en tus palabras y con tu rostro y tu voz fuera del vídeo.",
  "Si se preserva, va a Conversaciones como vídeo con un resumen y capítulos, y eliges cómo apareces: con tu nombre o de forma anónima, con tu voz en el vídeo pero sin nombre ni rostro."),
 ("Usamos herramientas automáticas para escribir las transcripciones de las conversaciones preservadas, ordenar notas y traducir.",
  "Usamos herramientas automáticas para escribir la transcripción, el resumen, los capítulos y los subtítulos de las conversaciones preservadas, encontrar las preguntas que una mesa dejó abiertas, ordenar notas y traducir."),
 ("va a Conversaciones con su transcripción y su vídeo", "va a Conversaciones como vídeo con un resumen y capítulos"),
 ("va a Conversaciones con su transcripción y vídeo", "va a Conversaciones como vídeo con un resumen y capítulos"),
]

# New FAQ questions: (question to place it after, (Q en, it, es), (A en, it, es))
QA = [
 ("Is there a transcript?",
  ("What does a preserved conversation look like?", "Com'è fatta una conversazione preservata?", "¿Cómo es una conversación preservada?"),
  ("A video with a short summary and chapters. Tap a chapter to jump to that moment, or use Find a moment to search for something that was said. You can watch it full screen, with captions. Under the video you find the table notes and the questions the table left open.",
   "Un video con un breve riassunto e i capitoli. Tocca un capitolo per andare a quel momento, oppure usa Trova un momento per cercare qualcosa che è stato detto. Puoi guardarlo a schermo intero, con i sottotitoli. Sotto il video trovi le note del tavolo e le domande che il tavolo ha lasciato aperte.",
   "Un vídeo con un breve resumen y capítulos. Toca un capítulo para ir a ese momento, o usa Buscar un momento para encontrar algo que se dijo. Puedes verlo a pantalla completa, con subtítulos. Bajo el vídeo están las notas de la mesa y las preguntas que la mesa dejó abiertas.")),
 ("How do I appear in a preserved conversation?",
  ("Can I take my words out of a conversation?", "Posso togliere le mie parole da una conversazione?", "¿Puedo quitar mis palabras de una conversación?"),
  ("Yes. On the conversation's page, choose Change next to how you appear. Edit my words leaves out single moments. Not in it removes all of them. The video skips what you remove, with your voice and your picture, and what the others said stays.",
   "Sì. Nella pagina della conversazione, scegli Cambia accanto a come appari. Modifica le mie parole lascia fuori singoli momenti. Non ci sono le toglie tutte. Il video salta ciò che togli, con la tua voce e la tua immagine, e ciò che hanno detto gli altri resta.",
   "Sí. En la página de la conversación, elige Cambiar junto a cómo apareces. Editar mis palabras deja fuera momentos sueltos. No estoy las quita todas. El vídeo salta lo que quitas, con tu voz y tu imagen, y lo que dijeron los demás se queda.")),
 ("What if the table says no?",
  ("Can I share a moment from a conversation?", "Posso condividere un momento di una conversazione?", "¿Puedo compartir un momento de una conversación?"),
  ("Yes, if you were at the table and appear as yourself. On the conversation's page, choose Make a short and pick something you said, up to 60 seconds. A short shows only you, never anyone else at the table. Share it as a link or save the video. The link opens that moment in the full conversation.",
   "Sì, se eri al tavolo e appari con il tuo nome. Nella pagina della conversazione, scegli Crea uno short e prendi qualcosa che hai detto, fino a 60 secondi. Uno short mostra solo te, mai nessun altro del tavolo. Condividilo come link o salva il video. Il link apre quel momento nella conversazione intera.",
   "Sí, si estuviste en la mesa y apareces con tu nombre. En la página de la conversación, elige Crear un short y escoge algo que dijiste, hasta 60 segundos. Un short te muestra solo a ti, nunca a nadie más de la mesa. Compártelo como enlace o guarda el vídeo. El enlace abre ese momento en la conversación completa.")),
 ("Can I share a moment from a conversation?",
  ("Where do the questions left open come from?", "Da dove vengono le domande lasciate aperte?", "¿De dónde salen las preguntas que quedaron abiertas?"),
  ("AI finds them after the table, from what was said. The host can reword or remove them.",
   "Le trova l'IA dopo il tavolo, da ciò che è stato detto. L'host può riformularle o toglierle.",
   "Las encuentra la IA después de la mesa, a partir de lo que se dijo. El anfitrión puede reformularlas o quitarlas.")),
 ("Can I chat with someone privately during a table?",
  ("Do I have to raise my hand to speak?", "Devo alzare la mano per parlare?", "¿Tengo que levantar la mano para hablar?"),
  ("No. A table is an open conversation, with no turns to wait for. If it's hard to get a word in, choose Raise hand and everyone sees that you'd like to speak.",
   "No. Un tavolo è una conversazione aperta, senza turni da aspettare. Se è difficile prendere la parola, scegli Alza la mano e tutti vedono che vorresti parlare.",
   "No. Una mesa es una conversación abierta, sin turnos que esperar. Si cuesta tomar la palabra, elige Levantar la mano y todos ven que quieres hablar.")),
 ("Who can see my notes?",
  ("Can I delete a note after the table?", "Posso eliminare una nota dopo il tavolo?", "¿Puedo eliminar una nota después de la mesa?"),
  ("Yes. The notes you added to a preserved conversation are under My notes on its page, and only you see them. Tap the bin next to a note to delete it. You have a few seconds to undo.",
   "Sì. Le note che hai aggiunto a una conversazione preservata sono in Le mie note nella sua pagina, e le vedi solo tu. Tocca il cestino accanto a una nota per eliminarla. Hai qualche secondo per annullare.",
   "Sí. Las notas que añadiste a una conversación preservada están en Mis notas en su página, y solo tú las ves. Toca la papelera junto a una nota para eliminarla. Tienes unos segundos para deshacer.")),
 ("What is Crossing universes?",
  ("How do I add books and films?", "Come aggiungo libri e film?", "¿Cómo añado libros y películas?"),
  ("Open My universe from your profile and choose Add. Start typing a title and pick it from the list. Books sit on shelves, like in a bookshop, and films are grouped by genre. The three dots on a title move it to another shelf or remove it.",
   "Apri Il mio universo dal tuo profilo e scegli Aggiungi. Inizia a scrivere un titolo e sceglilo dall'elenco. I libri stanno sugli scaffali, come in libreria, e i film sono raggruppati per genere. I tre puntini su un titolo lo spostano su un altro scaffale o lo tolgono.",
   "Abre Mi universo desde tu perfil y elige Añadir. Empieza a escribir un título y elígelo de la lista. Los libros están en estantes, como en una librería, y las películas se agrupan por género. Los tres puntos de un título lo mueven a otro estante o lo quitan.")),
 ("Is my data sold?",
  ("Does SitDownSociety use AI?", "SitDownSociety usa l'IA?", "¿SitDownSociety usa IA?"),
  ("Only to help you find your way in a preserved conversation. AI writes the summary, the chapters and the captions, and finds the questions the table left open. It can make mistakes. Your conversations are never used to train AI.",
   "Solo per aiutarti a orientarti in una conversazione preservata. L'IA scrive il riassunto, i capitoli e i sottotitoli, e trova le domande che il tavolo ha lasciato aperte. Può sbagliare. Le tue conversazioni non vengono mai usate per addestrare l'IA.",
   "Solo para ayudarte a orientarte en una conversación preservada. La IA escribe el resumen, los capítulos y los subtítulos, y encuentra las preguntas que la mesa dejó abiertas. Puede equivocarse. Tus conversaciones nunca se usan para entrenar IA.")),
]
# labels on the table page that are new words
LABELS = [("Summary and chapters", "Riassunto e capitoli", "Resumen y capítulos"), ("Conversation", "Conversazione", "Conversación")]
FAQ_FILES = ['help/faq-body.html', 'help/timecapsule-faq.html']

def variants(a, b):
    """the same pair as plain text, as HTML (two ways to write an apostrophe) and inside a JS/JSON string"""
    out = [(a, b)]
    for q in ('&#39;', '&#x27;', '’', "\\'"):
        if "'" in a: out.append((a.replace("'", q), b.replace("'", q)))
    return out

def swap(h):
    for lst in (EN, IT, ES):
        for a, b in lst:
            for x, y in variants(a, b):
                if x in h: h = h.replace(x, y)
    return h

def esc(t): return html.escape(t, quote=False)

def add_questions(h, is_page):
    for after, q, a in QA:
        if '<summary><span>%s</span>' % esc(q[0]) in h: continue
        k = h.find('<summary><span>%s</span>' % esc(after))
        if k < 0:
            if is_page: print('  ! anchor not found:', after)
            continue
        e = h.index('</details>', k) + len('</details>')
        h = h[:e] + '\n <details><!--tc-helpvideo--><summary><span>%s</span><svg><use href="#i-plus"/></svg></summary><p>%s</p></details>' % (esc(q[0]), esc(a[0])) + h[e:]
    if is_page:
        head = 'window.TCI18N_DICT={'
        k = h.find(head)
        if k >= 0:
            d_end = h.find('</script>', k); d = h[k:d_end]
            add = ''.join(json.dumps(w[0]) + ':' + json.dumps([w[1], w[2], w[0]], ensure_ascii=False) + ','
                          for _, q, a in QA for w in (q, a) if json.dumps(w[0]) + ':' not in d)
            h = h[:k] + head + add + h[k + len(head):]
    return h


n = 0
for base, dirs, files in os.walk(ROOT):
    dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
    for fn in files:
        if not fn.endswith(EXT): continue
        p = os.path.join(base, fn); rel = os.path.relpath(p, ROOT)
        try: h = o = open(p, encoding='utf8').read()
        except UnicodeDecodeError: continue
        h = swap(h)
        if '<dt>Summary and chapters</dt>' in h and 'window.TCI18N_DICT={' in h:
            head = 'window.TCI18N_DICT={'; k = h.find(head); d = h[k:h.find('</script>', k)]
            add = ''.join(json.dumps(w[0]) + ':' + json.dumps([w[1], w[2], w[0]], ensure_ascii=False) + ',' for w in LABELS if json.dumps(w[0]) + ':' not in d)
            h = h[:k] + head + add + h[k + len(head):]
        if rel in FAQ_FILES: h = add_questions(h, rel.endswith('timecapsule-faq.html'))
        if h != o: open(p, 'w', encoding='utf8').write(h); n += 1; print('patched', rel)
p = os.path.join(ROOT, 'help/dict-help.txt'); h = o = open(p, encoding='utf8').read()
for _, q, a in QA:
    for w in (q, a):
        if ('\n' + w[0] + '|') not in h: h = h.rstrip('\n') + '\n' + '|'.join(w) + '\n'
if h != o: open(p, 'w', encoding='utf8').write(h); print('patched help/dict-help.txt')
print(n, 'files changed')
