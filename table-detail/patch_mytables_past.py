"""Gabriele 2026-11-18: every table in My tables opens the Table page, not the pop-up.
Adds past tables (ids 11-14) and the waitlist table (id 5) to the Table page (#t=N), on top of patch_mytables_link.py.

Idempotent, marker "tc-mt2". Run after patch_mytables_link.py:
  python3 table-detail/patch_mytables_link.py && python3 table-detail/patch_mytables_past.py
"""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TP = os.path.join(ROOT, 'table-detail/timecapsule-table.html')
MP = os.path.join(ROOT, 'help/live-pages/mytables.html')


def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:80])
    return s.replace(a, b)


# same ids as My tables; "You" is the signed-in person (Gabriele)
MT2 = {
    5: dict(title='Who writes history?', topic='History', host='Omar', seats=6, lang='English', transcript=True,
            people=['Omar', 'Priya', 'Tom', 'Sofia', 'Kofi', 'Elif'], talk='Omar', slug='who-writes-history', inDays=3, hh=[17, 0],
            you='wait', waitPos=2,
            desc='Winners, archivists, grandmothers at the kitchen table. We ask whose stories get kept, whose get lost, and what we each would want remembered.'),
    11: dict(title='Where is home?', conv='where-home',  topic='Home', host='Yuki', lang='English', transcript=True, saved=True, rated=True, you='in',
             people=['Yuki', 'Lena', 'You', 'Omar', 'Ana', 'Jonas'], slug='where-is-home', past=-1, hh=[20, 0],
             notes=['Home might be a person, not a place. (Lena)', 'Ask Yuki for the name of the tea house in Kyoto.', "Keep: 'You can be homesick for a place you never lived.'"],
             desc='The house you grew up in, the city you chose, the people who make a place feel right. We share where home is for us now, and how it changed.'),
    12: dict(title='Is happiness a skill?', conv='happiness-skill',  topic='Philosophy', host='You', lang='English', transcript=True, saved=True,
             people=['You', 'Mia', 'Kofi', 'Elif', 'Omar', 'Yuki', 'Amara', 'Gregory'], slug='happiness-skill', past=-2, hh=[19, 0], score=4.8, coins=9,
             notes=["Next time open with the 'two lists' exercise.", "Kofi's point about gratitude and envy: follow up."],
             desc='Can we practise being happy, the way we practise an instrument? We try a few small exercises and talk about what really changed for us.'),
    13: dict(title='Green technology versus nuclear', conv='green-nuclear',  topic='Energy', host='Lena', lang='English', transcript=True, saved=True, rated=False, you='in',
             people=['Lena', 'Kofi', 'David', 'Ana', 'You'], slug='green-vs-nuclear', past=-5, hh=[18, 0],
             notes=['Look up the Finnish storage project David mentioned.'],
             desc='Solar, wind, storage or nuclear: what gets us to clean energy fastest? Bring one fact that surprised you.'),
    14: dict(title='Are we free to change who we are?', topic='Philosophy', host='You', lang='English', transcript=True, saved=False, left=6,
             people=['You', 'Mia', 'Kofi', 'Elif', 'Omar', 'Amara'], slug='free-to-change', past=-1, hh=[19, 30], score=4.7, coins=7, notes=[],
             desc='Habits, character, the stories others tell about us. We ask how much of who we are is ours to change, and what it takes.'),
}
STRINGS = {  # English: [it, es, el]
    'No transcript was kept at this table.': ['A questo tavolo non è stata tenuta nessuna trascrizione.', 'En esta mesa no se guardó transcripción.', 'Σε αυτό το τραπέζι δεν κρατήθηκε απομαγνητοφώνηση.'],
    'Ended': ['Concluso', 'Terminada', 'Ολοκληρώθηκε'],
    'Who was there': ["Chi c'era", 'Quién estuvo', 'Ποιοι ήταν εκεί'],
    'Your kept notes': ['Le tue note tenute', 'Tus notas guardadas', 'Οι σημειώσεις που κράτησες'],
    'Only you see these.': ['Le vedi solo tu.', 'Solo tú las ves.', 'Τις βλέπεις μόνο εσύ.'],
    'were at the table': ['erano al tavolo', 'estuvieron en la mesa', 'ήταν στο τραπέζι'],
    'Save to Conversations': ['Salva in Conversazioni', 'Guardar en Conversaciones', 'Αποθήκευση στις Συζητήσεις'],
    'Host again': ['Ospita di nuovo', 'Organizar de nuevo', 'Φιλοξένησε ξανά'],
    'Open the conversation': ['Apri la conversazione', 'Abrir la conversación', 'Άνοιξε τη συζήτηση'],
    'Open in Conversations': ['Apri in Conversazioni', 'Abrir en Conversaciones', 'Άνοιγμα στις Συζητήσεις'],
    'Rate and tip': ['Valuta e premia', 'Valora y premia', 'Βαθμολόγησε και φιλοδώρησε'],
    'Not saved yet.': ['Non ancora salvato.', 'Aún sin guardar.', 'Δεν έχει αποθηκευτεί ακόμα.'],
    "6 days left to save it. We'll remind you the day before.": ['Hai ancora 6 giorni per salvarlo. Te lo ricordiamo il giorno prima.', 'Te quedan 6 días para guardarla. Te lo recordaremos el día antes.', 'Έχεις 6 μέρες για να το αποθηκεύσεις. Θα σου το θυμίσουμε την προηγούμενη μέρα.'],
    'Saved to your Conversations.': ['Salvato nelle tue Conversazioni.', 'Guardada en tus Conversaciones.', 'Αποθηκεύτηκε στις Συζητήσεις σου.'],
    'Last day to rate. Your 8 TimeCoins expire tomorrow.': ['Ultimo giorno per votare. I tuoi 8 TimeCoins scadono domani.', 'Último día para valorar. Tus 8 TimeCoins caducan mañana.', 'Τα 8 TimeCoins σου λήγουν σε 2 μέρες.'],
    'You rated it. Thank you.': ["L'hai valutato. Grazie.", 'Ya la valoraste. Gracias.', 'Το βαθμολόγησες. Ευχαριστούμε.'],
    'Took place': ['Si è svolto', 'Se celebró', 'Πραγματοποιήθηκε'],
    'People': ['Persone', 'Personas', 'Άνθρωποι'],
    'Saved to Conversations': ['Salvato in Conversazioni', 'Guardada en Conversaciones', 'Αποθηκεύτηκε στις Συζητήσεις'],
    'Not saved yet': ['Non ancora salvato', 'Aún sin guardar', 'Δεν έχει αποθηκευτεί ακόμα'],
    'Nothing was recorded or written down.': ['Nulla è stato registrato o scritto.', 'No se grabó ni se escribió nada.', 'Τίποτα δεν καταγράφηκε.'],
    'Received': ['Ricevuti', 'Recibidos', 'Ελήφθησαν'],
    'from guests': ['dagli ospiti', 'de los invitados', 'από τους καλεσμένους'],
    'To give': ['Da dare', 'Para dar', 'Για να δώσεις'],
    'Given': ['Dati', 'Dados', 'Δόθηκαν'],
    'You tipped the people who inspired you.': ['Hai premiato chi ti ha ispirato.', 'Premiaste a quien te inspiró.', 'Φιλοδώρησες όσους σε ενέπνευσαν.'],
    'Tip the people who inspired you.': ['Premia chi ti ha ispirato.', 'Premia a quien te inspiró.', 'Φιλοδώρησε όσους σε ενέπνευσαν.'],
    "You're on the waitlist": ["Sei in lista d'attesa", 'Estás en la lista de espera', 'Είσαι στη λίστα αναμονής'],
    'Leave the waitlist': ["Lascia la lista d'attesa", 'Salir de la lista de espera', 'Φύγε από τη λίστα αναμονής'],
    'Join the waitlist': ["Mettiti in lista d'attesa", 'Apúntate a la lista de espera', 'Μπες στη λίστα αναμονής'],
    "2nd in line. We'll tell you as soon as a chair opens up.": ['Sei 2° in fila. Ti avvisiamo appena si libera una sedia.', 'Eres 2.º en la cola. Te avisamos en cuanto quede una silla libre.', 'Είσαι 2ος στη σειρά. Θα σε ειδοποιήσουμε μόλις αδειάσει μια θέση.'],
    'The table is full. Join the waitlist and we tell you when a chair opens up.': ["Il tavolo è pieno. Mettiti in lista d'attesa e ti avvisiamo quando si libera una sedia.", 'La mesa está llena. Apúntate a la lista de espera y te avisamos cuando quede una silla libre.', 'Το τραπέζι είναι γεμάτο. Μπες στη λίστα αναμονής και θα σε ειδοποιήσουμε όταν αδειάσει μια θέση.'],
    'Table full': ['Tavolo pieno', 'Mesa llena', 'Γεμάτο τραπέζι'],
}

CSS = '''<style id="tc-mt2-css">.epill{display:inline-flex;align-items:center;height:24px;padding:0 10px;border-radius:999px;font-size:12px;font-weight:600;color:#A9B0D6;background:rgba(169,176,214,.12)}
.btn.gold{background:#F2C14E;border-color:#F2C14E;color:#2A1F05;font-weight:600}.amb{color:#F2B25C}
.kn{list-style:none;margin:0;padding:0}.kn li{padding:12px 0;border-top:1px solid rgba(255,255,255,.08);font-size:15px;line-height:1.45;color:#EEF1FF}.kn li:first-child{border-top:0;padding-top:4px}
.knh{margin:-6px 0 10px;font-size:13px;color:#8E96C4}</style>'''


def patch_table():
    s = open(TP, encoding='utf8').read()
    if 'id="tc-mt2-css"' in s:
        print('table page already patched (past)'); return
    add = ''.join('%s:%s,' % (json.dumps(k), json.dumps(v, ensure_ascii=False)) for k, v in STRINGS.items())
    s = rep(s, 'window.TCI18N_DICT={"How do you appear in this Conversation?":["Come appari in questa Conversazione?", "¿Cómo apareces en esta Conversación?", "Πώς εμφανίζεσαι σε αυτή τη Συζήτηση;"],"as a Conversation, with its transcript and video.":["come Conversazione, con trascrizione e video.", "como Conversación, con su transcripción y vídeo.", "ως Συζήτηση, με την απομαγνητοφώνηση και το βίντεο."],"as a Conversation, with its transcript.":["come Conversazione, con la sua trascrizione.", "como Conversación, con su transcripción.", "ως Συζήτηση, με την απομαγνητοφώνησή της."],"As myself":["Con il mio nome", "Con mi nombre", "Με το όνομά μου"],"Your name is on your words, and you're in the video.":["Il tuo nome è sulle tue parole e sei nel video.", "Tu nombre aparece con tus palabras y sales en el vídeo.", "Το όνομά σου είναι στα λόγια σου και εμφανίζεσαι στο βίντεο."],"Anonymous":["Anonimo", "Anónimo", "Ανώνυμα"],"Your words stay, without your name. You're not in the video.":["Le tue parole restano, senza il tuo nome. Non sei nel video.", "Tus palabras se quedan, sin tu nombre. No sales en el vídeo.", "Τα λόγια σου μένουν, χωρίς το όνομά σου. Δεν εμφανίζεσαι στο βίντεο."],"If you don't choose within 7 days, you're saved as Anonymous. You can change this any time from the Conversation.":["Se non scegli entro 7 giorni, vieni salvato come Anonimo. Puoi cambiarlo quando vuoi dalla Conversazione.", "Si no eliges en 7 días, se te guarda como Anónimo. Puedes cambiarlo cuando quieras desde la Conversación.", "Αν δεν επιλέξεις μέσα σε 7 ημέρες, αποθηκεύεσαι ως Ανώνυμα. Μπορείς να το αλλάξεις όποτε θέλεις από τη Συζήτηση."],"Something you'd rather not keep?":["C'è qualcosa che preferisci non conservare?", "¿Algo que prefieres no guardar?", "Κάτι που προτιμάς να μην κρατηθεί;"],"A Conversation relies on every voice in it, so please keep this for what really matters. Others will see “A participant's words are left out”, and the host can add a short line so the exchange still reads.":["Una Conversazione vive di ogni voce, quindi usalo solo per ciò che conta davvero. Gli altri vedranno “Le parole di un partecipante sono escluse” e l'host può aggiungere una breve frase perché lo scambio resti leggibile.", "Una Conversación se apoya en cada voz, así que úsalo solo para lo que de verdad importa. Los demás verán “Las palabras de un participante se han omitido” y el anfitrión puede añadir una frase breve para que el intercambio se siga entendiendo.", "Μια Συζήτηση στηρίζεται σε κάθε φωνή, γι' αυτό κράτησέ το για ό,τι πραγματικά μετράει. Οι άλλοι θα δουν «Τα λόγια ενός συμμετέχοντα έχουν αφαιρεθεί» και ο οικοδεσπότης μπορεί να προσθέσει μια σύντομη φράση ώστε η κουβέντα να διαβάζεται."],"Remove one passage":["Togli un passaggio", "Quitar un fragmento", "Αφαίρεσε ένα απόσπασμα"],"Remove all my words":["Togli tutte le mie parole", "Quitar todas mis palabras", "Αφαίρεσε όλα τα λόγια μου"],"Remove":["Togli", "Quitar", "Αφαίρεσε"],"Removed":["Tolto", "Quitado", "Αφαιρέθηκε"],"Undo":["Annulla", "Deshacer", "Αναίρεση"],"All your words will be left out.":["Tutte le tue parole saranno escluse.", "Todas tus palabras se omitirán.", "Όλα τα λόγια σου θα αφαιρεθούν."],"You appear as yourself, in the transcript and the video.":["Appari con il tuo nome, nella trascrizione e nel video.", "Apareces con tu nombre, en la transcripción y en el vídeo.", "Εμφανίζεσαι με το όνομά σου, στην απομαγνητοφώνηση και στο βίντεο."],"You appear anonymously. You're not in the video.":["Appari in forma anonima. Non sei nel video.", "Apareces de forma anónima. No sales en el vídeo.", "Εμφανίζεσαι ανώνυμα. Δεν εμφανίζεσαι στο βίντεο."],"You haven't chosen yet, so you're saved as Anonymous for now.":["Non hai ancora scelto, quindi per ora sei salvato come Anonimo.", "Aún no has elegido, así que por ahora se te guarda como Anónimo.", "Δεν έχεις επιλέξει ακόμα, οπότε προς το παρόν αποθηκεύεσαι ως Ανώνυμα."],"Your words are left out of the transcript.":["Le tue parole sono escluse dalla trascrizione.", "Tus palabras se han omitido de la transcripción.", "Τα λόγια σου έχουν αφαιρεθεί από την απομαγνητοφώνηση."],"One passage of yours is left out.":["Un tuo passaggio è escluso.", "Se ha omitido un fragmento tuyo.", "Ένα απόσπασμά σου έχει αφαιρεθεί."],"3 of 6 people have chosen so far: 2 as themselves, 1 anonymous.":["Finora hanno scelto 3 persone su 6: 2 con il proprio nome, 1 in forma anonima.", "Hasta ahora han elegido 3 de 6 personas: 2 con su nombre, 1 de forma anónima.", "Μέχρι τώρα έχουν επιλέξει 3 από 6 άτομα: 2 με το όνομά τους, 1 ανώνυμα."],"Anyone who hasn't chosen within 7 days is saved as Anonymous. Where someone's words are left out, you can add one short line so the exchange still reads.":["Chi non sceglie entro 7 giorni viene salvato come Anonimo. Dove le parole di qualcuno sono escluse, puoi aggiungere una breve frase perché lo scambio resti leggibile.", "Quien no elija en 7 días se guarda como Anónimo. Donde se hayan omitido las palabras de alguien, puedes añadir una frase breve para que el intercambio se siga entendiendo.", "Όποιος δεν επιλέξει μέσα σε 7 ημέρες αποθηκεύεται ως Ανώνυμα. Όπου έχουν αφαιρεθεί τα λόγια κάποιου, μπορείς να προσθέσεις μια σύντομη φράση ώστε η κουβέντα να διαβάζεται."],"People who chose Anonymous aren't in the video.":["Chi ha scelto Anonimo non è nel video.", "Quien eligió Anónimo no sale en el vídeo.", "Όσοι επέλεξαν Ανώνυμα δεν εμφανίζονται στο βίντεο."],"How you appear in this Conversation":["Come appari in questa Conversazione", "Cómo apareces en esta Conversación", "Πώς εμφανίζεσαι σε αυτή τη Συζήτηση"],"Your name is on your words.":["Il tuo nome è sulle tue parole.", "Tu nombre aparece con tus palabras.", "Το όνομά σου είναι στα λόγια σου."],"Your words stay, without your name.":["Le tue parole restano, senza il tuo nome.", "Tus palabras se quedan, sin tu nombre.", "Τα λόγια σου μένουν, χωρίς το όνομά σου."],"Your words in Conversations":["Le tue parole nelle Conversazioni", "Tus palabras en las Conversaciones", "Τα λόγια σου στις Συζητήσεις"],"To remove a passage or all your words, open the Conversation and choose “Something you'd rather not keep?”.":["Per togliere un passaggio o tutte le tue parole, apri la Conversazione e scegli “C'è qualcosa che preferisci non conservare?”.", "Para quitar un fragmento o todas tus palabras, abre la Conversación y elige “¿Algo que prefieres no guardar?”.", "Για να αφαιρέσεις ένα απόσπασμα ή όλα τα λόγια σου, άνοιξε τη Συζήτηση και επίλεξε «Κάτι που προτιμάς να μην κρατηθεί;»."],"My conversations":["Le mie conversazioni", "Mis conversaciones", "Οι συζητήσεις μου"],"Gregory will save":["Gregory salverà", "Gregory guardará", "Ο Gregory θα αποθηκεύσει το"],', 'window.TCI18N_DICT={' + add)
    s = rep(s, '</title>', '</title>' + CSS)
    s = rep(s, 'function render(){\n  const t=T(),c=TOPIC_C[t.topic];', 'function render(){\n  Object.assign(TICON,{Home:\'<path d="M4 11l8-7 8 7M6 9.5V20h12V9.5M10 20v-5h4v5"/>\',Energy:\'<path d="M13 3L5 13h6l-1 8 8-10h-6l1-8z"/>\',History:\'<path d="M7 5.5A2.5 2.5 0 0 1 9.5 3H19a2 2 0 0 1 0 4h-2.5v11.5A2.5 2.5 0 0 1 14 21H5a2 2 0 0 1 0-4h2z"/><path d="M5 17h9.5a2 2 0 0 1-.5 4M10.5 8.5h3M10.5 12h3"/>\'});\n  const t=T(),c=TOPIC_C[t.topic];')
    s = rep(s, 'const TOPIC_C={Philosophy:"#F29BD0",', 'const TOPIC_C={Home:"#5FE0DE",Energy:"#6CB8FF",Philosophy:"#F29BD0",')
    # merge the extra tables into MT before the #t=N reader runs, and read past/waitlist
    s = rep(s, '(function(){const m=(location.hash||"").match(/[#&]t=(\\d+)/),d=m&&MT[m[1]];if(!d)return;st.mt=+m[1];',
            'Object.assign(MT,' + json.dumps(MT2) + ''');/* tc-mt2 */
(function(){const m=(location.hash||"").match(/[#&]t=(\\d+)/),d=m&&MT[m[1]];if(!d)return;
  if(d.past!==undefined){d.seats=d.people.length;if(d.host!=="You"){d.people=d.people.filter(p=>p!=="You")}st.past=d;const x=new Date();x.setDate(x.getDate()+d.past);x.setHours(d.hh[0],d.hh[1],0,0);st.pastAt=+x;st.rated=!!d.rated}
  if(d.you==="wait"){st.wait=d.waitPos||1}})();
(function(){const m=(location.hash||"").match(/[#&]t=(\\d+)/),d=m&&MT[m[1]];if(!d)return;st.mt=+m[1];''')
    # status pill, countdown, caption
    s = rep(s, '  if(isLive()) s+=`<span class="lpill"><i></i><span>LIVE</span>',
            '  if(st.past){const d=new Date(st.pastAt);s+=`<span class="epill">${tt("Ended")} · ${dayLabel(d)} · ${hhmm(d)}</span>`}\n  else if(isLive()) s+=`<span class="lpill"><i></i><span>LIVE</span>')
    s = rep(s, '  if(st.kind==="host") s+=st.cancelled?`<span class="cxl">Cancelled</span>`:`<span class="hpill">You host</span>`;',
            '  if(st.kind==="host") s+=st.cancelled?`<span class="cxl">Cancelled</span>`:`<span class="hpill">${st.past?"You hosted":"You host"}</span>`;\n  if(st.wait&&!st.past) s+=`<span class="hpill" style="color:#A9B0D6;background:rgba(169,176,214,.12)">${tt("Table full")}</span>`;')
    s = rep(s, 'function cdHTML(){\n', 'function cdHTML(){\n  if(st.past) return "";\n')
    s = rep(s, '<p class="cap"><b>${people().length}</b> ${tt("at the table")} · ${t.seats-people().length} ${tt("free")}</p>',
            '<p class="cap">${st.past?`<b>${people().length}</b> ${tt("were at the table")}`:`<b>${people().length}</b> ${tt("at the table")} · ${t.seats-people().length} ${tt("free")}`}</p>')
    # facts for a past table
    s = rep(s, 'function factsHTML(){\n', '''function factsHTML(){
  if(st.past){const t=T(),p=st.past,d=new Date(st.pastAt),e=new Date(+d+60*60000),host=st.kind==="host";
    const tr=!t.transcript?`<dd>${tt("Not kept")}<span>${tt("Nothing was recorded or written down.")}</span></dd>`:p.saved?`<dd>${tt("Saved to Conversations")}<span>${tt("Afterwards, everyone chooses to appear as themselves or anonymously.")}</span></dd>`:`<dd class="amb">${tt("Not saved yet")}<span>${tt("6 days left to save it. We'll remind you the day before.")}</span></dd>`;
    const co=host?`<dd><b style="font-weight:inherit">${p.coins}</b> <b style="font-weight:inherit">${tt("Received")}</b><span>★ ${p.score} ${tt("from guests")}</span></dd>`:st.rated?`<dd><b style="font-weight:inherit">8</b> <b style="font-weight:inherit">${tt("Given")}</b><span>${tt("You tipped the people who inspired you.")}</span></dd>`:`<dd class="amb"><b style="font-weight:inherit">8</b> <b style="font-weight:inherit">${tt("To give")}</b><span>${tt("Last day to rate. Your 8 TimeCoins expire tomorrow.")}</span></dd>`;
    return `<dl class="facts2">
   <div>${I.cal}<div><dt>${tt("Took place")}</dt><dd>${longDate(d)}<span>${hhmm(d)} – ${hhmm(e)}</span></dd></div></div>
   <div>${I.seat}<div><dt>${tt("People")}</dt><dd><b style="font-weight:inherit">${people().length}</b> <b style="font-weight:inherit">${tt("were at the table")}</b><span>${t.lang}</span></dd></div></div>
   <div>${I.doc}<div><dt>Transcript</dt>${tr}</div></div>
   <div>${I.coin}<div><dt>TimeCoins</dt>${co}</div></div>
  </dl>`}
''')
    # actions for past and waitlist
    s = rep(s, '  if(st.kind==="host"){\n    if(st.cancelled)', '''  if(st.past){const p=st.past,host=st.kind==="host",U=(window.TCI18N?TCI18N.u:(x=>x));
    const again=host?`<button class="btn" data-act="edit">${tt("Host again")}</button>`:"";
    if(host&&t.transcript&&!p.saved) return `<div class="acts2"><a class="btn go" href="${U("../library/timecapsule-library.html#save&as=host&q="+encodeURIComponent(t.title))}" target="_top">${tt("Save to Conversations")}</a>${again}</div><p class="hint"><span class="amb">${tt("Not saved yet.")}</span> <span>${tt("6 days left to save it. We'll remind you the day before.")}</span></p>`;
    const conv=t.transcript&&p.saved?`<a class="btn${!host&&!st.rated?"":" go"}" href="${U(p.conv?"../library/timecapsule-library.html#r="+p.conv+"&as="+(host?"host":"guest"):"../help/live-pages/myuniverse.html#discussions")}" target="_top">${tt("Open the conversation")}</a>`:"";
    if(!host&&!st.rated) return `<div class="acts2"><a class="btn gold" href="${U("../help/live-pages/mytables.html#rate")}" target="_top">${tt("Rate and tip")}</a>${conv}</div><p class="hint">${tt("Last day to rate. Your 8 TimeCoins expire tomorrow.")}${conv?"":` <span>${tt("No transcript was kept at this table.")}</span>`}</p>`;
    return `<div class="acts2">${conv}${again}</div><p class="hint">${host?(p.saved?tt("Saved to your Conversations."):""):tt("You rated it. Thank you.")}</p>`;
  }
  if(st.wait&&!isOut()){
    if(st.wait>0) return `<div class="acts2"><button class="btn on" aria-pressed="true" style="cursor:default">${I.ok}<span>${tt("You're on the waitlist")}</span></button><button class="lnk" data-act="leavewait">${tt("Leave the waitlist")}</button></div><p class="hint">${tt("2nd in line. We'll tell you as soon as a chair opens up.")}</p>`;
    return `<div class="acts2"><button class="btn go" data-act="joinwait">${tt("Join the waitlist")}</button></div><p class="hint">${tt("The table is full. Join the waitlist and we tell you when a chair opens up.")}</p>`;
  }
  if(st.kind==="host"){
    if(st.cancelled)''')
    s = rep(s, '  else if(a==="start"){', '''  else if(a==="leavewait"){st.wait=-1;render();toast(tt("You left the waitlist"))}
  else if(a==="joinwait"){st.wait=2;render();toast(tt("You're on the waitlist"))}
  else if(a==="start"){''')
    # who was there + kept notes instead of Good to know
    s = rep(s, '  return `<h2>${isLive()?"At the table":"Who\'s coming"} <small>${ppl.length} / ${t.seats}</small></h2><ul class="who2">${rows}${frees}</ul>`;',
            '  if(st.past) return `<h2>${tt("Who was there")} <small>${ppl.length}</small></h2><ul class="who2">${rows}</ul>`;\n  return `<h2>${isLive()?"At the table":"Who\'s coming"} <small>${ppl.length} / ${t.seats}</small></h2><ul class="who2">${rows}${frees}</ul>`;')
    s = rep(s, 'function goodHTML(){\n  const t=T();\n', '''function goodHTML(){
  const t=T();
  if(st.past){const n=st.past.notes||[];return n.length?`<h2>${tt("Your kept notes")} <small>${n.length}</small></h2><p class="knh">${tt("Only you see these.")}</p><ul class="kn">${n.map(x=>`<li data-noi18n>${x.replace(/</g,"&lt;")}</li>`).join("")}</ul>`:""}
''')
    s = rep(s, '<div><b style="cursor:default">You</b><small>${st.kind==="host"?`<i class="mt">Host</i> · `:""}Gabriele</small>',
            '<div><b style="cursor:default">You</b><small>${st.kind==="host"?`<i class="mt">Host</i> · `:""}Gabriele</small>')
    # the base page predates the rename "Discussions" -> "Conversations" (Gabriele 2026-11-18)
    s = re.sub(r'(?<![/#|(\w-])([Dd])iscussion(s?)\b(?!\.html)(?![\w-])', lambda m: ('C' if m.group(1) == 'D' else 'c') + 'onversation' + m.group(2), s)
    s = re.sub(r'(?<!in )([Dd])iscussion([ei])\b', lambda m: ('C' if m.group(1) == 'D' else 'c') + 'onversazion' + m.group(2), s)
    s = re.sub(r'in Discussion([ei])\b', r'in Conversazion\1', s)
    open(TP, 'w', encoding='utf8').write(s)
    print('table page patched (past)')


def patch_mytables():
    s = open(MP, encoding='utf8').read()
    if 'tc-mt2' in s:
        print('my tables already patched (past)'); return
    s = rep(s, 'const TPAGE=id=>[1,2,3,4].includes(id)&&byId(id)&&!byId(id).past&&!byId(id).cancelled;',
            'const TPAGE=id=>[1,2,3,4,5,11,12,13,14].includes(id)&&byId(id)&&!byId(id).cancelled; /* tc-mt2: past and waitlist tables too */')
    open(MP, 'w', encoding='utf8').write(s)
    print('my tables patched (past)')


if __name__ == '__main__':
    patch_table()
    patch_mytables()
