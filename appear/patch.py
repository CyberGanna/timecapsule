#!/usr/bin/env python3
"""How you appear in a Conversation (Gabriele 2026-11-29).

One question after every table: "How do you appear in this Conversation?" with two answers,
"As myself" (name on your words; on a filmed table, in the video) or "Anonymous" (words stay
without your name; not in the video). Not answering within 7 days = Anonymous. "Voice only" and
the separate video step are gone. Removing words is no longer an equal option: a quiet link
"Something you'd rather not keep?" opens a short panel (remove one passage / all my words),
also reachable from Settings > Your data. Texts on the table page, Create a table, landing,
FAQ, Guides and Conversations now say this; all four languages.

Idempotent (marker "tc-appear"). Run AFTER video-record/patch.py and video-record/patch_conv.py.
Usage: python3 appear/patch.py
"""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MARK = 'tc-appear'

# ---------- 1. sentences that change everywhere (old English -> new, it, es, el) ----------
CH = [
 ("Anyone at the table can leave their words out of it.",
  "Afterwards, everyone chooses to appear as themselves or anonymously.",
  "Dopo, ognuno sceglie se apparire con il proprio nome o in forma anonima.",
  "Después, cada persona elige aparecer con su nombre o de forma anónima.",
  "Μετά, ο καθένας επιλέγει αν θα εμφανίζεται με το όνομά του ή ανώνυμα."),
 ("After the table, you decide if your part is kept.",
  "If you choose Anonymous, you're not in the video.",
  "Se scegli Anonimo, non sei nel video.", "Si eliges Anónimo, no sales en el vídeo.",
  "Αν επιλέξεις Ανώνυμα, δεν εμφανίζεσαι στο βίντεο."),
 ("Everyone sees it's recorded before they sit down. After the table, each person decides if their part is kept.",
  "Everyone sees it before they sit down. Afterwards, each person appears as themselves, or anonymously and out of the video.",
  "Tutti lo vedono prima di sedersi. Dopo, ognuno appare con il proprio nome, oppure in forma anonima e fuori dal video.",
  "Todos lo ven antes de sentarse. Después, cada persona aparece con su nombre, o de forma anónima y fuera del vídeo.",
  "Όλοι το βλέπουν πριν καθίσουν. Μετά, ο καθένας εμφανίζεται με το όνομά του ή ανώνυμα και εκτός βίντεο."),
 ("Kept · you can leave your words out", "Kept · you can stay anonymous",
  "Conservata · puoi restare anonimo", "Guardada · puedes quedarte en el anonimato", "Κρατιέται · μπορείς να μείνεις ανώνυμος"),
 ("The transcript is kept, every line with its author and its context, for whoever comes next. Anyone can leave their words out of it.",
  "The transcript is kept, every line with its author and its context, for whoever comes next. Anyone can take part anonymously.",
  "La trascrizione viene conservata, ogni frase con il suo autore e il suo contesto, per chi verrà dopo. Chiunque può partecipare in forma anonima.",
  "La transcripción se guarda, cada frase con su autor y su contexto, para quien venga después. Cualquiera puede participar de forma anónima.",
  "Η απομαγνητοφώνηση κρατιέται, κάθε φράση με τον συγγραφέα και το πλαίσιό της, για όποιον έρθει μετά. Ο καθένας μπορεί να συμμετέχει ανώνυμα."),
 ("Anyone at the table can leave their words out of a transcript, any time.",
  "Anyone at the table can appear anonymously, and change it any time.",
  "Chiunque al tavolo può apparire in forma anonima, e cambiarlo in qualsiasi momento.",
  "Cualquiera en la mesa puede aparecer de forma anónima, y cambiarlo cuando quiera.",
  "Όποιος είναι στο τραπέζι μπορεί να εμφανίζεται ανώνυμα και να το αλλάξει όποτε θέλει."),
 ("Choose up to eight chairs and the language you will speak. Decide whether to keep a transcript of the conversation. Anyone at the table can leave their words out of it.",
  "Choose up to eight chairs and the language you will speak. Decide whether to keep a transcript and a video recording. Afterwards, everyone chooses to appear as themselves or anonymously.",
  "Scegli fino a otto posti e la lingua in cui parlerete. Decidi se conservare una trascrizione e una registrazione video. Dopo, ognuno sceglie se apparire con il proprio nome o in forma anonima.",
  "Elige hasta ocho sillas y el idioma en que hablaréis. Decide si guardar una transcripción y una grabación de vídeo. Después, cada persona elige aparecer con su nombre o de forma anónima.",
  "Διάλεξε έως οκτώ θέσεις και τη γλώσσα που θα μιλήσετε. Αποφάσισε αν θα κρατήσεις απομαγνητοφώνηση και βιντεοσκόπηση. Μετά, ο καθένας επιλέγει αν θα εμφανίζεται με το όνομά του ή ανώνυμα."),
 ("Only when the host turns it on, and the table page tells you before you sit down. If you'd rather not be in it, leave your words out: your part is removed and shows only as left out. You can change this any time.",
  "Only when the host turns it on, and the table page tells you before you sit down. If you'd rather not be named, choose Anonymous: your words stay without your name, and you're not in any video. You can change this any time.",
  "Solo se l'host la attiva, e la pagina del tavolo te lo dice prima che ti sieda. Se preferisci non apparire con il tuo nome, scegli Anonimo: le tue parole restano senza nome e non sei in nessun video. Puoi cambiarlo in qualsiasi momento.",
  "Solo si el anfitrión la activa, y la página de la mesa te lo dice antes de sentarte. Si prefieres no aparecer con tu nombre, elige Anónimo: tus palabras se quedan sin tu nombre y no sales en ningún vídeo. Puedes cambiarlo cuando quieras.",
  "Μόνο αν την ενεργοποιήσει ο οικοδεσπότης, και η σελίδα του τραπεζιού σού το λέει πριν καθίσεις. Αν δεν θέλεις να εμφανίζεσαι με το όνομά σου, επίλεξε Ανώνυμα: τα λόγια σου μένουν χωρίς όνομα και δεν εμφανίζεσαι σε κανένα βίντεο. Μπορείς να το αλλάξεις όποτε θέλεις."),
 ("At the end of a table, the host can save the transcript and notes here. Anyone can leave their words out.",
  "At the end of a table, the host can save the transcript and notes here. Anyone can appear anonymously.",
  "Alla fine di un tavolo, l'host può salvare qui la trascrizione e le note. Chiunque può apparire in forma anonima.",
  "Al final de una mesa, el anfitrión puede guardar aquí la transcripción y las notas. Cualquiera puede aparecer de forma anónima.",
  "Στο τέλος ενός τραπεζιού, ο οικοδεσπότης μπορεί να αποθηκεύσει εδώ την απομαγνητοφώνηση και τις σημειώσεις. Ο καθένας μπορεί να εμφανίζεται ανώνυμα."),
 ("Gabriele can include his words or leave them out. Others then see “A participant’s words are left out”.",
  "Gabriele chooses to appear as himself or anonymously. Rarely, he can take a passage out; others then see “A participant’s words are left out”.",
  None, None, None),
 ("If you don't choose within 7 days, you're saved as Anonymous. You can change this any time from the Conversation.",
  "If you don't choose within 7 days, you're saved as Anonymous. You can change this any time from My conversations.",
  "Se non scegli entro 7 giorni, vieni salvato come Anonimo. Puoi cambiarlo quando vuoi da Le mie conversazioni.",
  "Si no eliges en 7 días, se te guarda como Anónimo. Puedes cambiarlo cuando quieras desde Mis conversaciones.",
  "Αν δεν επιλέξεις μέσα σε 7 ημέρες, αποθηκεύεσαι ως Ανώνυμα. Μπορείς να το αλλάξεις όποτε θέλεις από τις Συζητήσεις μου."),
 ("Your words stay, without your name. You're not in the video.",
  "Your words stay in the transcript, without your name. Your face and voice are left out of the video.",
  "Le tue parole restano nella trascrizione, senza il tuo nome. Volto e voce vengono tolti dal video.",
  "Tus palabras se quedan en la transcripción, sin tu nombre. Tu cara y tu voz se quitan del vídeo.",
  "Τα λόγια σου μένουν στην απομαγνητοφώνηση, χωρίς το όνομά σου. Το πρόσωπο και η φωνή σου αφαιρούνται από το βίντεο."),
 ("If you don't choose within 7 days, you're saved as Anonymous. You can change this any time from My conversations.",
  "If you don't confirm within 7 days, you're saved as Anonymous. You can change this any time from My conversations.",
  "Se non confermi entro 7 giorni, vieni salvato come Anonimo. Puoi cambiarlo quando vuoi da Le mie conversazioni.",
  "Si no confirmas en 7 días, se te guarda como Anónimo. Puedes cambiarlo cuando quieras desde Mis conversaciones.",
  "Αν δεν επιβεβαιώσεις μέσα σε 7 ημέρες, αποθηκεύεσαι ως Ανώνυμα. Μπορείς να το αλλάξεις όποτε θέλεις από τις Συζητήσεις μου."),
]

# ---------- 2. new strings (en, it, es, el) ----------
NEW = [
 ("How do you appear in this Conversation?", "Come appari in questa Conversazione?", "¿Cómo apareces en esta Conversación?", "Πώς εμφανίζεσαι σε αυτή τη Συζήτηση;"),
 ("as a Conversation, with its transcript and video.", "come Conversazione, con trascrizione e video.", "como Conversación, con su transcripción y vídeo.", "ως Συζήτηση, με την απομαγνητοφώνηση και το βίντεο."),
 ("as a Conversation, with its transcript.", "come Conversazione, con la sua trascrizione.", "como Conversación, con su transcripción.", "ως Συζήτηση, με την απομαγνητοφώνησή της."),
 ("As myself", "Con il mio nome", "Con mi nombre", "Με το όνομά μου"),
 ("Your name is on your words, and you're in the video.", "Il tuo nome è sulle tue parole e sei nel video.", "Tu nombre aparece con tus palabras y sales en el vídeo.", "Το όνομά σου είναι στα λόγια σου και εμφανίζεσαι στο βίντεο."),
 ("Anonymous", "Anonimo", "Anónimo", "Ανώνυμα"),
 ("Your words stay in the transcript, without your name. Your face and voice are left out of the video.", "Le tue parole restano nella trascrizione, senza il tuo nome. Volto e voce vengono tolti dal video.", "Tus palabras se quedan en la transcripción, sin tu nombre. Tu cara y tu voz se quitan del vídeo.", "Τα λόγια σου μένουν στην απομαγνητοφώνηση, χωρίς το όνομά σου. Το πρόσωπο και η φωνή σου αφαιρούνται από το βίντεο."),
 ("If you don't confirm within 7 days, you're saved as Anonymous. You can change this any time from My conversations.",
  "Se non confermi entro 7 giorni, vieni salvato come Anonimo. Puoi cambiarlo quando vuoi da Le mie conversazioni.",
  "Si no confirmas en 7 días, se te guarda como Anónimo. Puedes cambiarlo cuando quieras desde Mis conversaciones.",
  "Αν δεν επιβεβαιώσεις μέσα σε 7 ημέρες, αποθηκεύεσαι ως Ανώνυμα. Μπορείς να το αλλάξεις όποτε θέλεις από τις Συζητήσεις μου."),
 ("Something you'd rather not keep?", "C'è qualcosa che preferisci non conservare?", "¿Algo que prefieres no guardar?", "Κάτι που προτιμάς να μην κρατηθεί;"),
 ("A Conversation relies on every voice in it, so please keep this for what really matters. Others will see “A participant's words are left out”, and the host can add a short line so the exchange still reads.",
  "Una Conversazione vive di ogni voce, quindi usalo solo per ciò che conta davvero. Gli altri vedranno “Le parole di un partecipante sono escluse” e l'host può aggiungere una breve frase perché lo scambio resti leggibile.",
  "Una Conversación se apoya en cada voz, así que úsalo solo para lo que de verdad importa. Los demás verán “Las palabras de un participante se han omitido” y el anfitrión puede añadir una frase breve para que el intercambio se siga entendiendo.",
  "Μια Συζήτηση στηρίζεται σε κάθε φωνή, γι' αυτό κράτησέ το για ό,τι πραγματικά μετράει. Οι άλλοι θα δουν «Τα λόγια ενός συμμετέχοντα έχουν αφαιρεθεί» και ο οικοδεσπότης μπορεί να προσθέσει μια σύντομη φράση ώστε η κουβέντα να διαβάζεται."),
 ("Remove one passage", "Togli un passaggio", "Quitar un fragmento", "Αφαίρεσε ένα απόσπασμα"),
 ("Remove all my words", "Togli tutte le mie parole", "Quitar todas mis palabras", "Αφαίρεσε όλα τα λόγια μου"),
 ("Remove", "Togli", "Quitar", "Αφαίρεσε"),
 ("Removed", "Tolto", "Quitado", "Αφαιρέθηκε"),
 ("Undo", "Annulla", "Deshacer", "Αναίρεση"),
 ("All your words will be left out.", "Tutte le tue parole saranno escluse.", "Todas tus palabras se omitirán.", "Όλα τα λόγια σου θα αφαιρεθούν."),
 ("You appear as yourself, in the transcript and the video.", "Appari con il tuo nome, nella trascrizione e nel video.", "Apareces con tu nombre, en la transcripción y en el vídeo.", "Εμφανίζεσαι με το όνομά σου, στην απομαγνητοφώνηση και στο βίντεο."),
 ("You appear anonymously. You're not in the video.", "Appari in forma anonima. Non sei nel video.", "Apareces de forma anónima. No sales en el vídeo.", "Εμφανίζεσαι ανώνυμα. Δεν εμφανίζεσαι στο βίντεο."),
 ("You haven't chosen yet, so you're saved as Anonymous for now.", "Non hai ancora scelto, quindi per ora sei salvato come Anonimo.", "Aún no has elegido, así que por ahora se te guarda como Anónimo.", "Δεν έχεις επιλέξει ακόμα, οπότε προς το παρόν αποθηκεύεσαι ως Ανώνυμα."),
 ("Your words are left out of the transcript.", "Le tue parole sono escluse dalla trascrizione.", "Tus palabras se han omitido de la transcripción.", "Τα λόγια σου έχουν αφαιρεθεί από την απομαγνητοφώνηση."),
 ("One passage of yours is left out.", "Un tuo passaggio è escluso.", "Se ha omitido un fragmento tuyo.", "Ένα απόσπασμά σου έχει αφαιρεθεί."),
 ("3 of 6 people have chosen so far: 2 as themselves, 1 anonymous.", "Finora hanno scelto 3 persone su 6: 2 con il proprio nome, 1 in forma anonima.", "Hasta ahora han elegido 3 de 6 personas: 2 con su nombre, 1 de forma anónima.", "Μέχρι τώρα έχουν επιλέξει 3 από 6 άτομα: 2 με το όνομά τους, 1 ανώνυμα."),
 ("Anyone who hasn't chosen within 7 days is saved as Anonymous. Where someone's words are left out, you can add one short line so the exchange still reads.",
  "Chi non sceglie entro 7 giorni viene salvato come Anonimo. Dove le parole di qualcuno sono escluse, puoi aggiungere una breve frase perché lo scambio resti leggibile.",
  "Quien no elija en 7 días se guarda como Anónimo. Donde se hayan omitido las palabras de alguien, puedes añadir una frase breve para que el intercambio se siga entendiendo.",
  "Όποιος δεν επιλέξει μέσα σε 7 ημέρες αποθηκεύεται ως Ανώνυμα. Όπου έχουν αφαιρεθεί τα λόγια κάποιου, μπορείς να προσθέσεις μια σύντομη φράση ώστε η κουβέντα να διαβάζεται."),
 ("People who chose Anonymous aren't in the video.", "Chi ha scelto Anonimo non è nel video.", "Quien eligió Anónimo no sale en el vídeo.", "Όσοι επέλεξαν Ανώνυμα δεν εμφανίζονται στο βίντεο."),
 ("How you appear in this Conversation", "Come appari in questa Conversazione", "Cómo apareces en esta Conversación", "Πώς εμφανίζεσαι σε αυτή τη Συζήτηση"),
 ("Your name is on your words.", "Il tuo nome è sulle tue parole.", "Tu nombre aparece con tus palabras.", "Το όνομά σου είναι στα λόγια σου."),
 ("Your words stay, without your name.", "Le tue parole restano, senza il tuo nome.", "Tus palabras se quedan, sin tu nombre.", "Τα λόγια σου μένουν, χωρίς το όνομά σου."),
 ("Your words in Conversations", "Le tue parole nelle Conversazioni", "Tus palabras en las Conversaciones", "Τα λόγια σου στις Συζητήσεις"),
 ("To remove a passage or all your words, open the Conversation and choose “Something you'd rather not keep?”.",
  "Per togliere un passaggio o tutte le tue parole, apri la Conversazione e scegli “C'è qualcosa che preferisci non conservare?”.",
  "Para quitar un fragmento o todas tus palabras, abre la Conversación y elige “¿Algo que prefieres no guardar?”.",
  "Για να αφαιρέσεις ένα απόσπασμα ή όλα τα λόγια σου, άνοιξε τη Συζήτηση και επίλεξε «Κάτι που προτιμάς να μην κρατηθεί;»."),
 ("My conversations", "Le mie conversazioni", "Mis conversaciones", "Οι συζητήσεις μου"),
 ("Gregory will save", "Gregory salverà", "Gregory guardará", "Ο Gregory θα αποθηκεύσει το"),
]

def j(s): return json.dumps(s, ensure_ascii=False)

def change_html(h):
    for old, new, it, es, el in CH:
        if it is None:
            h = h.replace(old, new); continue
        def sub(m):
            n = len(json.loads('[' + m.group(1) + ']'))
            return j(new) + ':' + j([it, es, el][:n]) if n else m.group(0)
        h = re.sub(re.escape(j(old)) + r':\s?\[([^\]]*)\]', sub, h)
        h = h.replace(old, new)
        h = h.replace(old.replace("'", "\\'"), new.replace("'", "\\'"))
    return h

def change_txt(s):
    out = []
    for ln in s.split('\n'):
        p = ln.split('|')
        for old, new, it, es, el in CH:
            if p[0] == old and it is not None:
                p = [new] + ([it, es] if len(p) == 3 else [el] if len(p) == 2 else p[1:]); break
        out.append('|'.join(p))
    return '\n'.join(out)

def add_dict(h):
    i = h.find('window.TCI18N_DICT={')
    if i < 0: return h
    k = i + len('window.TCI18N_DICT={'); end = h.find('</script>', k)
    m = re.search(r'":\s?\[("[^"]*"(?:,\s?"[^"]*")*)\]', h[k:end]); n = len(json.loads('[' + m.group(1) + ']')) if m else 3
    add = ''
    for en, it, es, el in NEW:
        if (j(en) + ':') in h[k:end] or (j(en) + ': ') in h[k:end]: continue
        add += j(en) + ':' + j([it, es, el][:n]) + ','
    return h[:k] + add + h[k:]

def rep(h, old, new, f):
    if h.count(old) != 1: sys.exit('anchor %d times in %s: %r' % (h.count(old), f, old[:100]))
    return h.replace(old, new, 1)

def rd(rel): return open(os.path.join(ROOT, rel), encoding='utf8').read()
def wr(rel, s, o):
    if s != o: open(os.path.join(ROOT, rel), 'w', encoding='utf8').write(s); print('patched', rel)
    else: print('unchanged', rel)

# ---------- 3. the library page (after the table + saved Conversation) ----------
RM_HTML = ('<button type="button" class="rmq" data-rmq>Something you\'d rather not keep?</button>'
  '<div class="rmbox" hidden><p>A Conversation relies on every voice in it, so please keep this for what really matters. '
  'Others will see “A participant\'s words are left out”, and the host can add a short line so the exchange still reads.</p>'
  '<div class="rmacts"><button type="button" class="btn ghost" data-rm="one">Remove one passage</button>'
  '<button type="button" class="btn ghost" data-rm="all">Remove all my words</button></div>'
  '<ul class="rmlist" hidden></ul><p class="rmall" hidden><span>All your words will be left out.</span> <button type="button" class="rmq" data-rmundo>Undo</button></p></div>')

CHOICE = ('<div class="choice">'
  '<label><input type="radio" name="me" value="in" checked><span>As myself<small>Your name is on your words, and you\'re in the video.</small></span></label>'
  '<label><input type="radio" name="me" value="anon"><span>Anonymous<small>Your words stay in the transcript, without your name. Your face and voice are left out of the video.</small></span></label>'
  '</div>')

CSS = '''<style id="tc-appear-css">
.rmq{border:0;background:none;padding:0;margin:14px 0 0;color:var(--mute);font:inherit;font-size:13px;text-decoration:underline;text-underline-offset:3px;cursor:pointer}
.rmq:hover{color:var(--soft)}
.rmbox{margin:12px 0 0;padding:14px 16px;border:1px solid var(--line);border-radius:12px;background:var(--surface);font-size:13.5px;color:var(--soft);line-height:1.5}
.rmbox>p{margin:0 0 12px}
.rmacts{display:flex;flex-wrap:wrap;gap:8px}
.rmacts .btn[aria-pressed=true]{border-color:var(--lamp)}
.rmlist{list-style:none;margin:12px 0 0;padding:0;display:grid;gap:8px}
.rmlist li{display:flex;gap:12px;align-items:flex-start;justify-content:space-between;padding-top:8px;border-top:1px solid var(--line)}
.rmlist q{font-family:'Newsreader',Georgia,serif;font-size:15px;color:var(--fg)}
.rmlist button{flex:none;border:1px solid var(--line);background:none;color:var(--fg);border-radius:8px;font:inherit;font-size:12.5px;padding:4px 10px;cursor:pointer}
.rmlist button[aria-pressed=true]{color:var(--mute)}
.rmall{margin:12px 0 0}
#rmRec{margin:-6px 0 20px}#rmRec .rmq{margin-top:0}
</style>'''

JS = r'''/* tc-appear: As myself / Anonymous, quiet removal */
function isAnon(n){try{var r=rec();if((ANON[r.id]||[]).indexOf(n)>=0)return true}catch(e){}return n=="Gabriele"&&S.role=="guest"&&S.mine=="anon"}
function rmWire(box){
 var q=box.querySelector("[data-rmq]"),p=box.querySelector(".rmbox"),ls=p.querySelector(".rmlist"),al=p.querySelector(".rmall");
 q.onclick=function(){p.hidden=!p.hidden};
 function mine(){var r=D.byId["free-will"];try{r=rec()}catch(e){}return r.rounds[r.rounds.length-1].tx.filter(function(l){return l[1]=="Gabriele"})}
 function draw(){ls.innerHTML=mine().map(function(l){var on=!!RMONE[l[2]];return '<li><q data-noi18n>'+esc(l[2])+'</q><button type="button" data-rml="'+esc(l[2])+'" aria-pressed="'+on+'">'+(on?'<span>Undo</span>':'<span>Remove</span>')+'</button></li>'}).join("");
  ls.querySelectorAll("[data-rml]").forEach(function(b){b.onclick=function(){var k=b.getAttribute("data-rml");if(RMONE[k])delete RMONE[k];else RMONE[k]=1;draw();try{render()}catch(e){}}})}
 p.querySelector('[data-rm="one"]').onclick=function(){ls.hidden=!ls.hidden;al.hidden=true;if(!ls.hidden)draw()};
 p.querySelector('[data-rm="all"]').onclick=function(){S.mine="out";ls.hidden=true;al.hidden=false;syncMine();try{render()}catch(e){}};
 p.querySelector("[data-rmundo]").onclick=function(){S.mine="anon";al.hidden=true;syncMine();try{render()}catch(e){}};
}
function syncMine(){document.querySelectorAll("[data-mine]").forEach(function(x){x.setAttribute("aria-pressed",x.dataset.mine==S.mine)});
 var hi=$("mineHint");if(hi)hi.textContent=S.mine=="in"?"Your name is on your words.":S.mine=="anon"?"Your words stay, without your name.":"All your words will be left out."}
document.querySelectorAll(".rmwrap").forEach(rmWire);
'''

def library():
    f = 'library/timecapsule-library.html'; h = rd(f); o = h
    if MARK in h: return print('already patched', f)
    # guest: header + one question
    h = rep(h, '<h1>Your words in the transcript</h1>', '<h1>How do you appear in this Conversation?</h1><!--tc-appear-->', f)
    h = rep(h, '</span> as a Conversation. Choose how you appear in it.</p>', '</span> as a Conversation, with its transcript and video.</p>', f)
    h = re.sub(r'(<div id="gForm">\s*<div class="sec">)\s*<div class="choice">.*?</div>\s*<p class="hint" style="margin:12px 0 0">You can change this any time from the conversation page.</p>',
               lambda m: m.group(1) + '\n        ' + CHOICE + '\n        <p class="hint" style="margin:12px 0 0">If you don\'t confirm within 7 days, you\'re saved as Anonymous. You can change this any time from My conversations.</p>\n        <div class="rmwrap">' + RM_HTML + '</div>',
               h, count=1, flags=re.S)
    # guest: drop the separate video step
    h, nn = re.subn(r'\s*<div class="sec">\s*<h2>Your part in the video</h2>.*?(?=\s*<div class="sec">\s*<h2>Your notes</h2>)', '', h, count=1, flags=re.S)
    if not nn: sys.exit('guest video step not found')
    h = rep(h, '<p class="fnote" id="gSavedTx">Your words are in the transcript.</p><p class="fnote" id="gVidTx" style="margin-top:4px">You are not in the video.</p>',
            '<p class="fnote" id="gSavedTx">You appear as yourself, in the transcript and the video.</p><p class="fnote" id="gVidTx" style="margin-top:4px" hidden></p>', f)
    h = re.sub(r'\$\("gDone"\)\.onclick=function\(\)\{.*?scrollTo\(0,0\)\};',
               lambda m: '$("gDone").onclick=function(){var c=document.querySelector("input[name=me]:checked");if(S.mine!="out")S.mine=c?c.value:"anon";syncMine();'
                         'var n=Object.keys(RMONE).length;$("gSavedTx").textContent=S.mine=="out"?"Your words are left out of the transcript.":!c?"You haven\'t chosen yet, so you\'re saved as Anonymous for now.":S.mine=="in"?"You appear as yourself, in the transcript and the video.":"You appear anonymously. You\'re not in the video.";'
                         '$("gVidTx").hidden=!n;$("gVidTx").textContent="One passage of yours is left out.";$("gForm").hidden=true;$("gHead").hidden=true;$("gSaved").hidden=false;scrollTo(0,0)};',
               h, count=1, flags=re.S)
    # host: status + one hint; the video section only says who is not in it
    h = rep(h, '<p class="status"><i></i><span>5 of 6 people are in the transcript. 1 person chose to leave their words out.</span></p>',
            '<p class="status"><i></i><span>3 of 6 people have chosen so far: 2 as themselves, 1 anonymous.</span></p>', f)
    h = rep(h, '<p class="hint" style="margin:12px 0 0">Anyone at the table can take their words out later, too. Their part then shows as left out.</p>',
            '<p class="hint" style="margin:12px 0 0">Anyone who hasn\'t chosen within 7 days is saved as Anonymous. Where someone\'s words are left out, you can add one short line so the exchange still reads.</p>', f)
    h = re.sub(r'(<div class="sec"><!--tc-video-->\s*<h2>Video recording</h2>).*?(</div>\s*<div class="sec">\s*<h2>Notes</h2>)',
               lambda m: m.group(1) + '\n        <p class="hint" style="margin:0">People who chose Anonymous aren\'t in the video.</p>\n      ' + m.group(2), h, count=1, flags=re.S)
    # saved Conversation: one control, same two answers, quiet removal link
    h = re.sub(r'<div class="mine" id="mineBox">.*?</span>\s*</div>',
               lambda m: '<div class="mine" id="mineBox">\n          <p>How you appear in this Conversation<small id="mineHint">Your name is on your words.</small></p>\n'
                         '          <span class="seg2" role="group" aria-label="How you appear in this Conversation"><button type="button" data-mine="in" aria-pressed="true">As myself</button><button type="button" data-mine="anon" aria-pressed="false">Anonymous</button></span>\n        </div><div class="rmwrap" id="rmRec">' + RM_HTML + '</div>',
               h, count=1, flags=re.S)
    h = re.sub(r'document\.querySelectorAll\("\[data-mine\]"\)\.forEach\(function\(b\)\{b\.onclick=function\(\)\{S\.mine=b\.dataset\.mine;.*?render\(\)\}\}\);',
               lambda m: 'document.querySelectorAll("[data-mine]").forEach(function(b){b.onclick=function(){S.mine=b.dataset.mine;syncMine();render()}});', h, count=1, flags=re.S)
    # transcript lines: anonymous people and removed passages
    h = rep(h, ' if(you&&S.mine=="out")return \'<li class="out"><div><span>A participant\\\'s words are left out</span></div></li>\';\n var sp=who(l[1]);',
            ' if(you&&(S.mine=="out"||RMONE[l[2]]))return \'<li class="out"><div><span>A participant\\\'s words are left out</span></div></li>\';\n var sp=isAnon(l[1])?"Anonymous":who(l[1]);', f)
    h = rep(h, '<span data-noi18n>\'+esc(sp)+\'</span>\'+(you?', '<span \'+(sp=="Anonymous"?"":"data-noi18n")+\'>\'+esc(sp)+\'</span>\'+(you?', f)
    h = rep(h, ' $("mineBox").hidden=S.role!="guest";', ' $("mineBox").hidden=S.role!="guest";$("rmRec").hidden=S.role!="guest";', f)
    # video player: Anonymous = not in the video; no separate video control
    h = h.replace('"Tom": ["voice", 1]', '"Tom": ["out", 1]').replace('"Gabriele": ["face", 0]', '"Gabriele": ["face", 1]').replace('"Ana": ["face", 0]', '"Ana": ["face", 1]')
    h = rep(h, '[i==rd.names.length-1&&!v.parts?"voice":"face",1]', '[i==rd.names.length-1&&!v.parts?"out":"face",1]', f)
    h = rep(h, 'if(S.role=="guest"&&P.Gabriele&&ME[r.id])P.Gabriele=[ME[r.id],P.Gabriele[1]];', 'if(S.role=="guest"&&P.Gabriele)P.Gabriele=[S.mine=="in"&&!RMONE.x?"face":"out",1];', f)
    h = rep(h, "c=L[1]?'<b data-noi18n>'+esc(who(L[1]))+'</b>", "c=L[1]&&RMONE[L[2]]&&L[1]==\"Gabriele\"&&S.role==\"guest\"?'<span>A participant\\'s words are left out</span>':L[1]?'<b'+(isAnon(L[1])?'':' data-noi18n')+'>'+esc(isAnon(L[1])?\"Anonymous\":who(L[1]))+'</b>", f)
    h = re.sub(r'\$\("vNote"\)\.innerHTML=S\.role=="visitor"\?.*?;\n', lambda m: '$("vNote").innerHTML=\'<span>People who chose Anonymous aren\\\'t in the video.</span>\';\n', h, count=1, flags=re.S)
    h = rep(h, '$("vMine").hidden=S.role!="guest"||!parts(r).Gabriele;', '$("vMine").hidden=true;', f)
    # JS helpers inside the page closure, before its last "})();"
    i = h.find('function render(){'); jx = h.find('</script>', i); e = h.rfind('})();', i, jx)
    h = h[:e] + JS + h[e:]
    h = rep(h, '<script>\n(function(){\nvar D={"byId"', '<script>\n(function(){\nvar ANON={"free-will":["Tom"]},RMONE={};/*tc-appear*/\nvar D={"byId"', f)
    k = h.rfind('</body>'); h = h[:k] + CSS + h[k:]
    h = change_html(h); h = add_dict(h)
    wr(f, h, o)

# ---------- 4. Settings: where removal lives ----------
def settings():
    f = 'help/live-pages/settings.html'; h = rd(f); o = h
    if MARK in h: return print('already patched', f)
    h = rep(h, '<div class="row"><div class="tx"><b>Download your data</b>',
            '<div class="row"><!--tc-appear--><div class="tx"><b>Your words in Conversations</b><span>To remove a passage or all your words, open the Conversation and choose “Something you\'d rather not keep?”.</span></div><a class="btn" href="myconversations.html" target="_top">My conversations</a></div>\n          <div class="row"><div class="tx"><b>Download your data</b>', f)
    h = add_dict(h); wr(f, h, o)

# ---------- 5. every other page and source that carries the old sentences ----------
SKIP = ('profile-options/', '/pages/', 'presentations/', 'legal/content.txt', 'legal/dict-legal.txt', 'legal/body.html', 'video-record/', 'appear/', '.git/')
def everywhere():
    for d, _, fs in os.walk(ROOT):
        for fn in fs:
            p = os.path.join(d, fn); rel = os.path.relpath(p, ROOT)
            if any(s in rel for s in SKIP) or not fn.endswith(('.html', '.txt', '.py', '.json', '.js')) or fn.endswith('.bak'): continue
            try: s = open(p, encoding='utf8').read()
            except Exception: continue
            if not any(c[0] in s or c[0].replace("'", "\\'") in s for c in CH): continue
            n = change_txt(s) if fn.endswith('.txt') else change_html(s)
            if n != s:
                if 'TCI18N_DICT' in n and not fn.endswith('.py'): n = add_dict(n)
                open(p, 'w', encoding='utf8').write(n); print('text', rel)

def greek():
    p = os.path.join(ROOT, 'i18n/dict-el.txt'); s = open(p, encoding='utf8').read(); have = {l.split('|', 1)[0] for l in s.splitlines()}
    add = ''.join('%s|%s\n' % (e, el) for e, it, es, el in NEW if e not in have)
    add += ''.join('%s|%s\n' % (c[1], c[4]) for c in CH if c[4] and c[1] not in have and c[1] not in add)
    if add: open(p, 'a', encoding='utf8').write(('' if s.endswith('\n') else '\n') + add); print('dict-el +', add.count('\n'))

# ---------- 6. joined with an alias (Gabriele 2026-11-29: show only the one that applies) ----------
ALIAS_NEW = [
 ("Sat as", "Seduto come", "Sentado como", "Κάθισε ως"),
 ("Name", "Nome", "Nombre", "Όνομα"),
 ("Alias", "Alias", "Alias", "Ψευδώνυμο"),
 ("Your alias", "Il tuo alias", "Tu alias", "Το ψευδώνυμό σου"),
 ("is on your words, and you're in the video.", "è sulle tue parole e sei nel video.", "aparece con tus palabras y sales en el vídeo.", "είναι στα λόγια σου και εμφανίζεσαι στο βίντεο."),
 ("You appear as", "Appari come", "Apareces como", "Εμφανίζεσαι ως"),
 (", in the transcript and the video.", ", nella trascrizione e nel video.", ", en la transcripción y en el vídeo.", ", στην απομαγνητοφώνηση και στο βίντεο."),
 ("Your alias is on your words.", "Il tuo alias è sulle tue parole.", "Tu alias aparece con tus palabras.", "Το ψευδώνυμό σου είναι στα λόγια σου."),
]
ALIAS_JS = r"""/* tc-alias: guest who sat under an alias */
S.alias=/[#&]alias=1\b/.test(location.hash);var ALN="Quiet Heron";AC[ALN]="#6F7FA8";
function aliasUI(){var g=S.role=="guest";$("aliasLbl").hidden=!g;document.querySelectorAll("[data-al]").forEach(function(x){x.setAttribute("aria-pressed",String(x.dataset.al=="1")==String(S.alias))});
 var sm=document.querySelector('#gForm input[name=me][value=in]');sm=sm&&sm.parentNode.querySelector("small");
 if(sm)sm.innerHTML=S.alias?'<span>Your alias</span><span data-noi18n>, '+ALN+', </span><span>is on your words, and you\'re in the video.</span>':'<span>Your name is on your words, and you\'re in the video.</span>';
 if(window.TCI18N&&TCI18N.refresh)try{TCI18N.refresh()}catch(e){}}
document.querySelectorAll("[data-al]").forEach(function(b){b.onclick=function(){S.alias=b.dataset.al=="1";aliasUI();syncMine();render()}});
var _r2=render;render=function(){_r2.apply(this,arguments);try{aliasUI()}catch(e){}};
var _sm=syncMine;syncMine=function(){_sm();var hi=$("mineHint");if(hi&&S.alias&&S.mine=="in")hi.textContent="Your alias is on your words."};
aliasUI();
"""
def alias_variant():
    f = 'library/timecapsule-library.html'; h = rd(f); o = h
    if 'tc-alias' in h: return print('already patched (alias)', f)
    h = rep(h, '<button type="button" data-role="visitor" aria-pressed="false">Gabriele (wasn\'t there)</button></span></label>',
            '<button type="button" data-role="visitor" aria-pressed="false">Gabriele (wasn\'t there)</button></span></label>\n  <label id="aliasLbl" hidden>Sat as <span class="pseg"><button type="button" data-al="0" aria-pressed="true">Name</button><button type="button" data-al="1" aria-pressed="false">Alias</button></span></label>', f)
    h = rep(h, 'function who(n){return n=="Gabriele"&&S.role=="visitor"?"Elias":n}',
            'function who(n){return n=="Gabriele"&&S.role=="visitor"?"Elias":n=="Gabriele"&&S.role=="guest"&&S.alias?"Quiet Heron":n}', f)
    h = re.sub(r'S\.mine=="in"\?"You appear as yourself, in the transcript and the video\."',
               lambda m: 'S.mine=="in"&&S.alias?"":S.mine=="in"?"You appear as yourself, in the transcript and the video."', h, count=1)
    h = rep(h, '$("gVidTx").hidden=!n;', 'if(S.mine=="in"&&S.alias&&c)$("gSavedTx").innerHTML=\'<span>You appear as</span><span data-noi18n> \'+ALN+\'</span><span>, in the transcript and the video.</span>\';$("gVidTx").hidden=!n;', f)
    i = h.find('function render(){'); jx = h.find('</script>', i); e = h.rfind('})();', i, jx)
    h = h[:e] + ALIAS_JS + h[e:]
    global NEW
    keep = NEW; NEW = ALIAS_NEW; h = add_dict(h); NEW = keep
    wr(f, h, o)

def greek_alias():
    p = os.path.join(ROOT, 'i18n/dict-el.txt'); s = open(p, encoding='utf8').read(); have = {l.split('|', 1)[0] for l in s.splitlines()}
    add = ''.join('%s|%s\n' % (e, el) for e, it, es, el in ALIAS_NEW if e not in have)
    if add: open(p, 'a', encoding='utf8').write(('' if s.endswith('\n') else '\n') + add)

library(); alias_variant(); settings(); everywhere(); greek(); greek_alias()
