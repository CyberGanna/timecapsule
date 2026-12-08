#!/usr/bin/env python3
"""Live Table notes without a live transcript (Karim ok 2026-12-08):
Keep + Ask only (no "Transcript" flag, filter or quote hint); notes keep their table time, so they open the video
at that moment; kept notes go to My notes if the table preserves the conversation, otherwise to My tables.
Usage: python3 preserve-vote/patch_notes.py [live table html...]. Idempotent string replacements."""
import sys, json, re
R = [
 ('r=L.filter(n=>n.tr).length;', 'r=0;'),
 (',["tr","Transcript",r]', ''),
 ('Nobody else at the table can see what you write here. Tap the note icon on any line of the transcript to quote it. Then flag a note if you want to do more with it:',
  'Nobody else at the table can see what you write here. Each note keeps the moment you wrote it, so after the table it opens the video right there. Flag a note to do more with it:'),
 ('<span><b>Keep</b>: export it and keep it for yourself after the table.</span>',
  '<span><b>Keep</b>: it stays with you after the table, in My notes if the table preserves the conversation, otherwise in My tables.</span>'),
 ('<div><span class="fl tr">${IC.tr}</span><span><b>Transcript</b>: add it to the table\'s transcript, next to what was said.</span></div>', ''),
 ('<button type="button" class="fl tr${n.tr?" on":""}" data-fl="tr" aria-pressed="${n.tr}" title="${n.tr?"Take out of the transcript":"Add to the transcript"}">${IC.tr}<span>In transcript</span></button>', ''),
 ('if(n.tr)stat.push(`<em>In the transcript.</em> You can take it out until the table ends.`);', ''),
 ('<div class="nt">${n.at}</div>', '<div class="nt" title="Opens the video at this moment after the table">${n.at}</div>'),
 ('toast(n.keep?"Kept. It stays in your profile after the table.":"No longer kept")',
  'toast(n.keep?"Kept. It stays with you after the table.":"No longer kept")'),
 ('if(f==="del"){\n    if(n.tr)', 'if(f==="del-no")N.del=null;\n  if(f==="del"&&N.del!==id){N.del=id;N.confirm=null;renderNotes();return}\n  if(f==="del"){N.del=null;\n    if(n.tr)'),
 ('<button type="button" class="gold" data-fl="ask-yes">${askLabel()}</button></div></div>`:""}',
  '<button type="button" class="gold" data-fl="ask-yes">${askLabel()}</button></div></div>`:""}${N.del===n.id?`<div class="ask-c">${"Delete this note?"}<div class="row"><button type="button" class="ghost" data-fl="del-no">${"Cancel"}</button><button type="button" class="ghost delgo" data-fl="del">${"Delete"}</button></div></div>`:""}')
]
D = {"Each note keeps the moment you wrote it, so after the table it opens the video right there.":
       ["Ogni nota conserva il momento in cui l'hai scritta, così dopo il tavolo apre il video proprio lì.", "Cada nota guarda el momento en que la escribiste, así que después de la mesa abre el vídeo justo ahí."],
     "Nobody else at the table can see what you write here. Each note keeps the moment you wrote it, so after the table it opens the video right there. Flag a note to do more with it:":
       ["Nessun altro al tavolo vede quello che scrivi qui. Ogni nota conserva il momento in cui l'hai scritta, così dopo il tavolo apre il video proprio lì. Segna una nota per farne di più:", "Nadie más en la mesa ve lo que escribes aquí. Cada nota guarda el momento en que la escribiste, así que después de la mesa abre el vídeo justo ahí. Marca una nota para hacer más con ella:"],
     ": it stays with you after the table, in My notes if the table preserves the conversation, otherwise in My tables.":
       [": resta con te dopo il tavolo, in Le mie note se il tavolo conserva la conversazione, altrimenti in I miei tavoli.", ": se queda contigo después de la mesa, en Mis notas si la mesa conserva la conversación, si no en Mis mesas."],
     "Kept. It stays with you after the table.": ["Tenuta. Resta con te dopo il tavolo.", "Guardada. Se queda contigo después de la mesa."],
     "Delete this note?": ["Eliminare questa nota?", "¿Borrar esta nota?"],
     "Opens the video at this moment after the table": ["Dopo il tavolo apre il video a questo momento", "Después de la mesa abre el vídeo en este momento"]}
for P in (sys.argv[1:] or ["live-table/timecapsule-live-table.html", "live-table/timecapsule-live-table-real.html"]):
    s = open(P, encoding="utf-8").read(); miss = []
    for a, b in R:
        if b and b in s: continue
        if a in s: s = s.replace(a, b)
        elif b not in s: miss.append(a[:50])
    k = "window.TCI18N_DICT={"
    for e, v in D.items():
        key = json.dumps(e, ensure_ascii=False) + ":"
        if key not in s: s = s.replace(k, k + key + json.dumps(v, ensure_ascii=False) + ",", 1)
    s = re.sub(r'<style id="tc-notedel">.*?</style>', "", s, flags=re.S); i = s.rfind("</body>")
    s = s[:i] + '<style id="tc-notedel">.note .delgo{background:rgba(255,107,107,.16);border:1px solid rgba(255,107,107,.45);color:#FF8A8A}.note .ask-c:has(.delgo){border-color:rgba(255,255,255,.14)}</style>' + s[i:]
    open(P, "w", encoding="utf-8").write(s); print("notes:", P, "missing:", miss)
