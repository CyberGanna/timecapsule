"""Live Table, Notes tab made a plain private notepad (Gabriele 2026-12-20, "Agree": "this all note section
is very complicated", "if I write a note I am assuming I want to keep it").
- A note is its time and its words, with one delete icon. Write, read, delete.
- No Keep button, no All / Kept / Questions filters: every note is kept.
- No "Ask Gregory" on notes: questions to the host are asked from Chat (see guest-question/).
- No quotes: the sample note no longer quotes Mia (quoting needed the old Transcript tab).
- One quiet "Export notes" link exports ALL notes.
- Delete removes at once with a "Note deleted · Undo" note for 10 s (same rule as questions and books).
Replaces renderNotes and the export click. Idempotent, marker "tc-notesimple". Run after the other
Live Table patches, before lang-dormant/ and fouc/.
  python3 notes-simple/patch.py
"""
import os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'live-table')
TAIL = '''<style id="tc-notesimple">#nfilter,#nquote{display:none!important}
.note.ns{display:flex;align-items:flex-start;gap:8px}
.note.ns .nb{flex:1;min-width:0}
.note.ns .nb p{margin:0}
.note.ns .fl.del{margin:-4px -4px 0 0;opacity:.55}
.note.ns:hover .fl.del,.note.ns .fl.del:focus-visible{opacity:1}
.toast .tundo{margin-left:12px;border:0;background:none;color:#0B7F82;font:inherit;font-weight:700;cursor:pointer;padding:0;text-decoration:underline}</style>
<script>(function(D,N){if(!D)return;for(var k in N)if(!(k in D))D[k]=N[k]})(window.TCI18N_DICT,{"Export notes":["Esporta le note","Exportar notas"],"Undo":["Annulla","Deshacer"],"Notes copied to your clipboard":["Note copiate negli appunti","Notas copiadas al portapapeles"],"My notes":["Le mie note","Mis notas"],"Nobody else at the table can see what you write here. Each note keeps the moment you wrote it, so after the table it opens the video right there.":["Nessun altro al tavolo vede quello che scrivi qui. Ogni nota conserva il momento in cui l'hai scritta, così dopo il tavolo apre il video proprio lì.","Nadie más en la mesa ve lo que escribes aquí. Cada nota guarda el momento en que la escribiste, así que después de la mesa abre el vídeo justo ahí."]});
(function(){try{
 if(typeof renderNotes!=="function"||typeof NOTES==="undefined")return;
 var T=function(s){try{return typeof window.tr==="function"?window.tr(s):s}catch(e){return s}};
 var E=function(s){return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;")};
 Object.keys(NOTES).forEach(function(k){NOTES[k].forEach(function(n){n.q=null;n.ask=null})});
 var box=document.getElementById("notes"),ex0=document.getElementById("nexp");if(!box||!ex0)return;
 var ex=ex0.cloneNode(false);ex0.parentNode.replaceChild(ex,ex0);
 renderNotes=function(){var L=myNotes().filter(function(n){return n.t});
  ex.hidden=!L.length;ex.textContent=T("Export notes");
  if(!L.length){box.innerHTML='<div class="nempty"><h3>Your private notebook</h3>'+T("Nobody else at the table can see what you write here. Each note keeps the moment you wrote it, so after the table it opens the video right there.")+'</div>';return}
  box.innerHTML=L.map(function(n){return '<div class="note ns" data-id="'+n.id+'"><div class="nb"><div class="nt" title="Opens the video at this moment after the table">'+E(n.at)+'</div><p>'+E(n.t)+'</p></div><button type="button" class="fl del" data-nsdel title="Delete note" aria-label="Delete note">'+IC.del+'</button></div>'}).join("")};
 var ut=null;
 box.addEventListener("click",function(e){var b=e.target.closest("[data-nsdel]");if(!b)return;e.stopPropagation();e.preventDefault();
  var L=myNotes(),id=+b.closest(".note").dataset.id,i=L.findIndex(function(x){return x.id===id});if(i<0)return;var n=L.splice(i,1)[0];renderNotes();
  var el=document.getElementById("toast");if(!el)return;el.innerHTML='<span>Note deleted</span><button type="button" class="tundo">'+T("Undo")+'</button>';el.hidden=false;el.style.pointerEvents="auto";
  clearTimeout(ut);try{clearTimeout(tt)}catch(x){}
  el.querySelector(".tundo").onclick=function(){L.splice(Math.min(i,L.length),0,n);el.hidden=true;clearTimeout(ut);renderNotes()};
  ut=setTimeout(function(){el.hidden=true},10000)},true);
 ex.addEventListener("click",async function(){var k=myNotes().filter(function(n){return n.t});
  var title=(typeof TBD!=="undefined"&&TBD)?TBD.title:"Is free will an illusion?";
  var txt=title+"\\n"+T("My notes")+"\\n\\n"+k.map(function(n){return "["+n.at+"]\\n  "+n.t}).join("\\n\\n")+"\\n";
  var dl=window.claude&&claude.use?await claude.use("downloads"):null;
  if(dl){try{await dl.save({filename:"my-notes.txt",data:txt});toast("Exported "+k.length+" note"+(k.length>1?"s":""))}catch(err){if(err&&err.code!=="declined")toast("Export isn't available here")}}
  else{try{await navigator.clipboard.writeText(txt);toast(T("Notes copied to your clipboard"))}catch(e){toast("Export isn't available here")}}});
 try{renderNotes()}catch(e){}
}catch(e){}})();</script>'''
for name in ('timecapsule-live-table.html', 'timecapsule-live-table-real.html'):
    P = os.path.join(R, name); t = open(P, encoding='utf-8').read()
    if 'tc-notesimple' in t: print(name, 'already patched'); continue
    b = t.rindex('</body>'); open(P, 'w', encoding='utf-8').write(t[:b] + TAIL + t[b:]); print(name, 'patched')
