#!/usr/bin/env python3
"""Video for filmed tables (Gabriele 2026-11-28: "host chooses, keep if agreed").

Idempotent, marker "tc-video". Usage: python3 video-record/patch.py   (patches the three pages below)
- Create a table (create.html and the Tables page, which opens the same form): a "Video recording" switch under "Keep a transcript", with a one-line hint when on.
- Table page: a "Video recording" line in Details for filmed tables (sample: the open table).
- After the table (library): host and guest each choose their own part of the video
  (Face and voice / Voice only / Not in the video), nothing preselected; anyone who doesn't
  choose within 7 days is left out; a separate tick lets people outside the table watch their part.
Then run appear/patch.py (2026-11-29: As myself / Anonymous replaces these video choices).
Re-run after rebuilding any of these pages. Strings carry IT/ES/EL inline (also added to i18n/dict-el.txt).
"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MARK = 'tc-video'

T = [  # English, Italian, Spanish, Greek
 ("Video recording", "Registrazione video", "Grabación de vídeo", "Βιντεοσκόπηση"),
 ("Everyone sees it's recorded before they sit down. After the table, each person decides if their part is kept.",
  "Tutti sanno che viene registrato prima di sedersi. Dopo il tavolo, ognuno decide se la sua parte resta.",
  "Todos ven que se graba antes de sentarse. Después de la mesa, cada persona decide si su parte se guarda.",
  "Όλοι βλέπουν ότι καταγράφεται σε βίντεο πριν καθίσουν. Μετά το τραπέζι, ο καθένας αποφασίζει αν θα κρατηθεί το κομμάτι του."),
 ("This table is recorded", "Questo tavolo viene registrato", "Esta mesa se graba", "Αυτό το τραπέζι βιντεοσκοπείται"),
 ("After the table, you decide if your part is kept.", "Dopo il tavolo, decidi tu se la tua parte resta.",
  "Después de la mesa, decides si tu parte se guarda.", "Μετά το τραπέζι, αποφασίζεις εσύ αν θα κρατηθεί το κομμάτι σου."),
 ("3 of 6 people have chosen so far.", "Finora hanno scelto 3 persone su 6.", "Hasta ahora han elegido 3 de 6 personas.",
  "Μέχρι τώρα έχουν επιλέξει 3 από 6 άτομα."),
 ("Each person decides about their own part. Anyone who hasn't chosen within 7 days is left out of the video.",
  "Ognuno decide sulla propria parte. Chi non sceglie entro 7 giorni resta fuori dal video.",
  "Cada persona decide sobre su propia parte. Quien no elija en 7 días queda fuera del vídeo.",
  "Ο καθένας αποφασίζει για το δικό του κομμάτι. Όποιος δεν επιλέξει μέσα σε 7 ημέρες μένει εκτός βίντεο."),
 ("This table was recorded on video. Nothing of you is kept unless you choose it.",
  "Questo tavolo è stato registrato in video. Di te non resta nulla se non lo scegli.",
  "Esta mesa se grabó en vídeo. No se guarda nada de ti si no lo eliges.",
  "Αυτό το τραπέζι βιντεοσκοπήθηκε. Δεν κρατιέται τίποτα από σένα αν δεν το επιλέξεις."),
 ("Your part in the video", "La tua parte nel video", "Tu parte en el vídeo", "Το κομμάτι σου στο βίντεο"),
 ("Face and voice", "Volto e voce", "Cara y voz", "Πρόσωπο και φωνή"),
 ("You appear as you were at the table.", "Appari come eri al tavolo.", "Apareces como estabas en la mesa.",
  "Εμφανίζεσαι όπως ήσουν στο τραπέζι."),
 ("Voice only", "Solo voce", "Solo voz", "Μόνο φωνή"),
 ("Your face is hidden. Your tile shows your initial.", "Il tuo volto è nascosto. Il tuo riquadro mostra la tua iniziale.",
  "Tu cara se oculta. Tu recuadro muestra tu inicial.", "Το πρόσωπό σου κρύβεται. Το πλαίσιό σου δείχνει το αρχικό σου."),
 ("Not in the video", "Non nel video", "Fuera del vídeo", "Εκτός βίντεο"),
 ("Your face and voice are removed. Your words follow your transcript choice.",
  "Volto e voce vengono tolti. Le tue parole seguono la tua scelta per la trascrizione.",
  "Se quitan tu cara y tu voz. Tus palabras siguen tu elección en la transcripción.",
  "Αφαιρούνται το πρόσωπο και η φωνή σου. Τα λόγια σου ακολουθούν την επιλογή σου για την απομαγνητοφώνηση."),
 ("People outside this table may watch my part", "Anche chi non era al tavolo può vedere la mia parte",
  "Quien no estuvo en la mesa puede ver mi parte", "Όσοι δεν ήταν στο τραπέζι μπορούν να δουν το κομμάτι μου"),
 ("Otherwise only the people at this table can watch it.", "Altrimenti possono vederla solo le persone di questo tavolo.",
  "Si no, solo pueden verla las personas de esta mesa.", "Αλλιώς μπορούν να το δουν μόνο όσοι ήταν σε αυτό το τραπέζι."),
 ("You can change this any time from the conversation page.", "Puoi cambiarlo quando vuoi dalla pagina della conversazione.",
  "Puedes cambiarlo cuando quieras desde la página de la conversación.", "Μπορείς να το αλλάξεις όποτε θέλεις από τη σελίδα της συζήτησης."),
 ("Your face and voice are in the video.", "Volto e voce sono nel video.", "Tu cara y tu voz están en el vídeo.",
  "Το πρόσωπο και η φωνή σου είναι στο βίντεο."),
 ("Your voice is in the video.", "La tua voce è nel video.", "Tu voz está en el vídeo.", "Η φωνή σου είναι στο βίντεο."),
 ("You are not in the video.", "Non sei nel video.", "No estás en el vídeo.", "Δεν είσαι στο βίντεο."),
]

def add_dict(h):
    i = h.find('window.TCI18N_DICT={')
    if i < 0: sys.exit('no TCI18N_DICT')
    j = i + len('window.TCI18N_DICT={')
    head = h[j:j + 300000]
    add = ''
    for en, it, es, el in T:
        k = json.dumps(en, ensure_ascii=False) + ':'
        if k in h[:j + 2000000]: continue
        add += k + json.dumps([it, es, el], ensure_ascii=False) + ','
    return h[:j] + add + h[j:]

def rep(h, old, new, f):
    if old not in h: sys.exit('anchor missing in %s: %r' % (f, old[:80]))
    return h.replace(old, new, 1)

def choice(name):
    return ('<div class="choice">'
     '<label><input type="radio" name="%s" value="face"><span>Face and voice<small>You appear as you were at the table.</small></span></label>'
     '<label><input type="radio" name="%s" value="voice"><span>Voice only<small>Your face is hidden. Your tile shows your initial.</small></span></label>'
     '<label><input type="radio" name="%s" value="out"><span>Not in the video<small>Your face and voice are removed. Your words follow your transcript choice.</small></span></label>'
     '</div>'
     '<label class="chk" style="margin-top:6px"><input type="checkbox" id="%sWide"><span>People outside this table may watch my part<small>Otherwise only the people at this table can watch it.</small></span></label>') % (name, name, name, name)

def create(f):
    h = open(f, encoding='utf8').read()
    if MARK in h: return print('already patched', f)
    h = rep(h, '<label class="tog">Keep a transcript of the conversation<input type="checkbox" id="ntcap" ${nt.capsule?"checked":""}></label>',
        '<label class="tog">Keep a transcript of the conversation<input type="checkbox" id="ntcap" ${nt.capsule?"checked":""}></label>'
        '<!--tc-video--><label class="tog">Video recording<input type="checkbox" id="ntvid" ${nt.video?"checked":""}></label>'
        '<p class="nvh" id="ntvidh" ${nt.video?"":"hidden"}>Everyone sees it\'s recorded before they sit down. After the table, each person decides if their part is kept.</p>', f)
    h = rep(h, 'pg.querySelector("#ntcap").addEventListener("change",e=>{nt.capsule=e.target.checked});',
        'pg.querySelector("#ntcap").addEventListener("change",e=>{nt.capsule=e.target.checked});'
        'pg.querySelector("#ntvid").addEventListener("change",e=>{nt.video=e.target.checked;document.getElementById("ntvidh").hidden=!nt.video});', f)
    h = add_dict(h)
    open(f, 'w', encoding='utf8').write(h); print('patched', f)

def table(f):
    h = open(f, encoding='utf8').read()
    if MARK in h: return print('already patched', f)
    h = rep(h, 'open:{title:"Is free will an illusion?",topic:"Philosophy",host:"Gregory",seats:8,lang:"English",transcript:true,',
        'open:{title:"Is free will an illusion?",topic:"Philosophy",host:"Gregory",seats:8,lang:"English",transcript:true,video:true,/*tc-video*/', f)
    old = '<div>${I.doc}<div><dt>Transcript</dt><dd>${t.transcript?"Kept":"Not kept"}<span>${t.transcript?"Anyone at the table can leave their words out of it.":"Nothing is recorded or written down."}</span></dd></div></div>'
    h = rep(h, old, old + '\n   ${t.video?`<div>${I.cam}<div><dt>Video recording</dt><dd>This table is recorded<span>After the table, you decide if your part is kept.</span></dd></div></div>`:""}', f)
    h = add_dict(h)
    open(f, 'w', encoding='utf8').write(h); print('patched', f)

def library(f):
    h = open(f, encoding='utf8').read()
    if MARK in h: return print('already patched', f)
    # host: Video section after the transcript section
    h = rep(h, '<p class="hint" style="margin:12px 0 0">Anyone at the table can take their words out later, too. Their part then shows as left out.</p>\n      </div>',
        '<p class="hint" style="margin:12px 0 0">Anyone at the table can take their words out later, too. Their part then shows as left out.</p>\n      </div>\n'
        '      <div class="sec"><!--tc-video-->\n        <h2>Video recording</h2>\n'
        '        <p class="status"><i></i><span>3 of 6 people have chosen so far.</span></p>\n'
        '        <p class="hint">Each person decides about their own part. Anyone who hasn\'t chosen within 7 days is left out of the video.</p>\n'
        '        <p class="sublbl" style="margin-top:0">Your part in the video</p>\n        ' + choice('vidH') + '\n      </div>', f)
    # guest: Video section after the transcript choice
    h = rep(h, '<p class="hint" style="margin:12px 0 0">You can change this any time from the conversation page.</p>\n      </div>',
        '<p class="hint" style="margin:12px 0 0">You can change this any time from the conversation page.</p>\n      </div>\n'
        '      <div class="sec">\n        <h2>Your part in the video</h2>\n'
        '        <p class="hint">This table was recorded on video. Nothing of you is kept unless you choose it.</p>\n        ' + choice('vidG') +
        '\n      </div>', f)
    h = rep(h, '<p class="fnote" id="gSavedTx">Your words are in the transcript.</p>',
        '<p class="fnote" id="gSavedTx">Your words are in the transcript.</p><p class="fnote" id="gVidTx" style="margin-top:4px">You are not in the video.</p>', f)
    h = rep(h, '$("gDone").onclick=function(){',
        '$("gDone").onclick=function(){var vg=document.querySelector("input[name=vidG]:checked"),vv=vg?vg.value:"out";'
        '$("gVidTx").textContent=vv=="face"?"Your face and voice are in the video.":vv=="voice"?"Your voice is in the video.":"You are not in the video.";', f)
    h = add_dict(h)
    open(f, 'w', encoding='utf8').write(h); print('patched', f)

def greek_dict():
    p = os.path.join(ROOT, 'i18n/dict-el.txt')
    if not os.path.exists(p): return
    s = open(p, encoding='utf8').read(); have = {ln.split('|', 1)[0] for ln in s.splitlines()}
    add = ''.join('%s|%s\n' % (en, el) for en, it, es, el in T if en not in have)
    if add: open(p, 'a', encoding='utf8').write(('' if s.endswith('\n') else '\n') + add); print('dict-el +', add.count('\n'))

for p in ('help/live-pages/create.html', 'help/live-pages/agenda.html'):
    create(os.path.join(ROOT, p))
table(os.path.join(ROOT, 'table-detail/timecapsule-table.html'))
library(os.path.join(ROOT, 'library/timecapsule-library.html'))
greek_dict()
