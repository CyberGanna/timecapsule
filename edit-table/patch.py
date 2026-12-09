"""Gabriele 2026-12-09: "In My tables shall I be able to edit upcoming tables? Maybe just the date and time
and not the topic and descriptions? Maybe allow to add or edit the picture since we make it relevant now"
and "What about past tables?". He chose "Lock topic once chairs are saved".

My tables, Edit table (host, upcoming):
- Day, time and the picture can always be changed.
- Chairs (Gabriele 2026-12-09: "if I originally chose 4 chairs and I want to increase to 8 (which is free) how do
  I do that?"): the pop-up has a chairs control for the FREE range, 3 to 8 (never below the people who have a
  chair). More than 8 chairs and more time are paid extras and stay on the Table page; "Add more chairs" there
  only shows once the table has 8.
- The Table page (host view, upcoming) opens the SAME kind of pop-up from Host tools > Edit table instead of the
  Host a table form. For a past table that button still plans the next round.
- Question and topic can be changed only while nobody else has saved a chair. After that they are shown
  as plain text with a short reason.
- New "Picture" field: add or change the table picture.
- Gabriele 2026-12-09: "Check also the edit when I open a round with people already in it." A new round keeps
  its question and topic (it belongs to a conversation), and so does a table whose host already invited people.
  The Host a table page now hands the round number and the invited people to the new table's page (they were
  dropped since the page opens the table directly), so they show on the chairs and Edit table knows about them.
  Chairs cannot go below people with a chair plus people invited.
Past tables the host hosted: three-dot menu gets "Change picture" (the picture is the cover of the conversation).
Nothing else of a past table can be edited.

Pages: help/live-pages/mytables.html, invite/pages/mytables.html, table-detail/timecapsule-table.html
(the other two Table page copies have no host view). Idempotent (marker tc-edittable).
Run after the other My tables patches, before fouc/. New strings EN/IT/ES (Greek paused).
"""
import re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGES = ["help/live-pages/mytables.html", "invite/pages/mytables.html"]
MARK = "tc-edittable"

CSS = """<style id="tc-edittable">
.et-lock{margin:16px 0 0}
.et-lock b{display:block;font:600 16px/1.35 inherit;color:var(--ink,#fff)}
.et-lock .et-tp{display:flex;align-items:center;gap:7px;margin-top:6px;font-size:13.5px;color:var(--soft)}
.et-lock .et-tp i{width:8px;height:8px;border-radius:50%;background:var(--c)}
.et-pic{display:flex;align-items:center;gap:14px}
.et-pic .et-th{width:128px;aspect-ratio:16/9;border-radius:10px;overflow:hidden;flex:none;border:1px dashed var(--line);display:grid;place-items:center;font-size:12px;color:var(--mute);text-align:center;padding:0 8px;box-sizing:border-box}
.et-pic .et-th.has{border-style:solid;padding:0}
.et-pic .et-th img{width:100%;height:100%;object-fit:cover;display:block}
.et-pic .et-side{min-width:0}
.et-pic .et-side p{margin:8px 0 0;font-size:13px;line-height:1.45;color:var(--mute)}
.et-pic input[type=file]{position:absolute;width:1px;height:1px;opacity:0;pointer-events:none}
.et-lnk{background:none;border:0;padding:0;font:inherit;color:var(--lamp,#17C3C8);cursor:pointer;text-decoration:underline;text-underline-offset:3px}
</style>"""

NEW_FN = r'''/* tc-edittable */
document.head.insertAdjacentHTML("beforeend",CSS_JSON);
function etPic(t){
  const has=!!t.pic;
  return `<span class="lbl">Picture</span><div class="et-pic"><div class="et-th${has?" has":""}" id="et-th">${has?`<img src="${t.pic}" alt="">`:`<span>No picture yet</span>`}</div><div class="et-side"><label class="btn" id="et-pb" tabindex="0"><span>${has?"Change picture":"Add a picture"}</span><input type="file" id="et-f" accept="image/*"></label><p>${t.past?"The picture is the cover of this conversation.":"It shows on the table card and later on the conversation."}</p></div></div>`;
}
function etPicWire(st){
  sheet.addEventListener("change",e=>{
    if(e.target.id!=="et-f"||!e.target.files||!e.target.files[0])return;
    const r=new FileReader();
    r.onload=()=>{st.pic=r.result;const th=$("#et-th");if(th){th.classList.add("has");th.innerHTML=`<img src="${st.pic}" alt="">`}const b=document.querySelector("#et-pb span");if(b)b.textContent="Change picture"};
    r.readAsDataURL(e.target.files[0]);
  });
  sheet.addEventListener("keydown",e=>{if((e.key==="Enter"||e.key===" ")&&e.target.id==="et-pb"){e.preventDefault();$("#et-f").click()}});
}
function sheetEdit(t){
  const d=t.at, dv=`${d.getFullYear()}-${pad(d.getMonth()+1)}-${pad(d.getDate())}`;
  const guests=t.people.length-1, invited=t.invites>0, locked=guests>0||invited;
  let h=head("Edit table",locked?"Guests will get a note about what changed.":"");
  if(locked){
    h+=`<div class="et-lock"><b>${esc(t.title)}</b><span class="et-tp" style="--c:${THEMES[t.theme]}"><i></i>${t.theme}</span></div>`;
    h+=`<p class="note" style="margin-top:10px">${guests>0?"People have saved a chair for this question, so the question and topic stay as they are.":"You invited people to this question, so the question and topic stay as they are."}</p>`;
  }else{
    h+=`<span class="lbl">Question</span><div class="fld"><textarea id="ed-q" rows="2" maxlength="120" autofocus>${esc(t.title)}</textarea></div>`;
    h+=`<span class="lbl">Topic</span><div class="tags" id="ed-tags">${Object.keys(THEMES).map(k=>`<button type="button" data-tag="${k}" style="--c:${THEMES[k]}" aria-pressed="${k===t.theme}"><i></i>${k}</button>`).join("")}</div>`;
  }
  h+=`<div class="g2"><label class="fld">Day<input type="date" id="ed-d" value="${dv}"></label><label class="fld">Time<input type="time" id="ed-t" value="${hhmm(d)}" step="300"></label></div>`;
  if(guests>0) h+=`<p class="note" style="margin-top:10px">If you move the day or time, guests can give their chair back and it won't count against them.</p>`;
  h+=etPic(t);
  h+=`<span class="lbl">Chairs</span><div class="step"><button type="button" data-st="-1" aria-label="Fewer chairs">−</button><b id="ed-s"><span data-noi18n>${t.seats}</span> <span>chairs</span></b><button type="button" data-st="1" aria-label="More chairs">+</button></div>`;
  h+=`<p class="note"><span>Up to 8. Add extras from the table page.</span></p>`;
  h+=`<div class="acts"><button class="btn" data-close>Cancel</button><button class="btn go" id="ed-save" data-id="${t.id}">Save changes</button></div>`;
  openSheet(h);
  let theme=t.theme, seats=t.seats; const st={pic:t.pic}, smin=Math.max(3,t.people.length), smax=Math.max(8,t.seats);
  etPicWire(st);
  sheet.addEventListener("click",e=>{
    const tg=e.target.closest("[data-tag]"); if(tg){theme=tg.dataset.tag;sheet.querySelectorAll("[data-tag]").forEach(b=>b.setAttribute("aria-pressed",b===tg))}
    const sb=e.target.closest("[data-st]"); if(sb){seats=Math.min(smax,Math.max(smin,seats+ +sb.dataset.st));$("#ed-s").firstElementChild.textContent=seats;return}
    const go=e.target.closest("[data-et-go]"); if(go){ if(TPAGE(+go.dataset.etGo)) goTable(+go.dataset.etGo); return }
    if(e.target.closest("#ed-save")){
      if(!locked){const q=$("#ed-q").value.trim(); if(!q){$("#ed-q").focus();return} t.title=q; t.theme=theme}
      const [y,m,dd]=($("#ed-d").value||dv).split("-").map(Number), [hh,mm]=($("#ed-t").value||hhmm(d)).split(":").map(Number);
      const nd=new Date(y,m-1,dd,hh,mm);
      t.seats=seats; if(st.pic) t.pic=st.pic; if(!isNaN(nd)&&nd>Date.now()) t.at=nd;
      closeSheet(); render(); toast(guests>0?`Saved. ${guests} guests will be told.`:"Saved.");
    }
  });
}
function sheetPic(t){
  let h=head("Change picture",esc(t.title));
  h+=etPic(t);
  h+=`<div class="acts"><button class="btn" data-close>Cancel</button><button class="btn go" id="et-save">Save changes</button></div>`;
  openSheet(h);
  const st={pic:t.pic}; etPicWire(st);
  sheet.addEventListener("click",e=>{ if(e.target.closest("#et-save")){ if(st.pic) t.pic=st.pic; closeSheet(); render(); toast("Picture saved.") } });
}
'''

DICT = {
 "Picture": ["Immagine", "Imagen"],
 "No picture yet": ["Ancora nessuna immagine", "Aún sin imagen"],
 "Add a picture": ["Aggiungi un'immagine", "Añadir una imagen"],
 "Change picture": ["Cambia immagine", "Cambiar imagen"],
 "The picture is the cover of this conversation.": ["L'immagine è la copertina di questa conversazione.", "La imagen es la portada de esta conversación."],
 "It shows on the table card and later on the conversation.": ["Si vede sulla scheda del tavolo e poi sulla conversazione.", "Se ve en la tarjeta de la mesa y después en la conversación."],
 "People have saved a chair for this question, so the question and topic stay as they are.": ["Ci sono persone che hanno già un posto per questa domanda, quindi domanda e tema restano così.", "Ya hay personas con sitio para esta pregunta, así que la pregunta y el tema se quedan como están."],
 "If you move the day or time, guests can give their chair back and it won't count against them.": ["Se sposti il giorno o l'ora, gli ospiti possono lasciare il posto senza conseguenze.", "Si cambias el día o la hora, los invitados pueden dejar su sitio sin consecuencias."],
 "Picture saved.": ["Immagine salvata.", "Imagen guardada."],
 "You invited people to this question, so the question and topic stay as they are.": ["Hai invitato delle persone a questa domanda, quindi domanda e tema restano così.", "Has invitado a personas a esta pregunta, así que la pregunta y el tema se quedan como están."],
 "This table is a new round of a conversation, so the question and topic stay the same.": ["Questo tavolo è un nuovo giro di una conversazione, quindi domanda e tema restano gli stessi.", "Esta mesa es una nueva ronda de una conversación, así que la pregunta y el tema siguen siendo los mismos."],
 "Up to 8 chairs are free.": ["Fino a 8 posti sono gratuiti.", "Hasta 8 sitios son gratis."],
 "Up to 8. Add extras from the table page.": ["Fino a 8. Aggiungi extra dalla pagina del tavolo.", "Hasta 8. Añade extras desde la página de la mesa."],
 "Up to 8. Add extras under Details.": ["Fino a 8. Aggiungi extra in Dettagli.", "Hasta 8. Añade extras en Detalles."],
 "More than 8, or more time?": ["Più di 8, o più tempo?", "¿Más de 8, o más tiempo?"],
 "For more than 8, or more time, see Details on this page.": ["Per più di 8, o più tempo, guarda Dettagli in questa pagina.", "Para más de 8, o más tiempo, mira Detalles en esta página."],
 "chairs": ["posti", "sitios"],
 "Add them on the table page": ["Aggiungili nella pagina del tavolo", "Añádelos en la página de la mesa"],
 "Question": ["Domanda", "Pregunta"],
 "Day": ["Giorno", "Día"],
 "Time": ["Ora", "Hora"],
 "Edit table": ["Modifica tavolo", "Editar mesa"],
 "Guests will get a note about what changed.": ["Gli ospiti riceveranno una nota su cosa è cambiato.", "Los invitados recibirán una nota con lo que ha cambiado."],
 "Save changes": ["Salva modifiche", "Guardar cambios"],
 "Saved. Your guests will be told.": ["Salvato. I tuoi ospiti verranno avvisati.", "Guardado. Se avisará a tus invitados."],
 "Saved.": ["Salvato.", "Guardado."],
}

def js(v):
    import json; return json.dumps(v, ensure_ascii=False)

def patch(rel):
    p = ROOT / rel; s = p.read_text()
    if MARK in s: print("already", rel); return
    a = s.index("function sheetEdit(t){"); b = s.index("function sheetCancel(t){", a)
    assert s.count("function sheetEdit(t){") == 1, rel
    s = s[:a] + NEW_FN.replace("CSS_JSON", js(CSS).replace("</", "<\\/")) + s[b:]
    old = 'case "edit":return sheetEdit(t);'; assert s.count(old) == 1, rel
    s = s.replace(old, old + '\n    case "pic":return sheetPic(t);')
    old = 'if(isHost(t)) a.push(i("again","again","Host it again"));'; assert s.count(old) == 1, rel
    s = s.replace(old, 'if(isHost(t)){ a.push(i("pic","edit","Change picture")); a.push(i("again","again","Host it again")); }')
    key = "window.TCI18N_DICT={"; assert s.count(key) >= 1, rel  # the Rate and tip template carries a copy
    add = "".join(f"{js(k)}:{js(v)}," for k, v in DICT.items() if f"{js(k)}:[" not in s)
    s = s.replace(key, key + add)
    p.write_text(s); print("patched", rel)

for rel in PAGES: patch(rel)

TP_CSS = """<style id="tc-edittable-css">
.sheet.tedit h2{margin-bottom:4px}
.sheet.tedit .te-sub{margin:0;font-size:14px;color:var(--mute);line-height:1.45}
.sheet.tedit .te-l{display:block;font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--mute);margin:20px 0 8px}
.sheet.tedit .te-n{margin:10px 0 0;font-size:13px;line-height:1.5;color:var(--mute)}
.sheet.tedit textarea,.sheet.tedit input[type=date],.sheet.tedit input[type=time]{width:100%;box-sizing:border-box;background:var(--raise);border:1px solid var(--line);border-radius:12px;color:var(--fg,#fff);font:inherit;font-size:16px;padding:12px 14px;color-scheme:dark}
.sheet.tedit textarea{resize:none;line-height:1.4}
.sheet.tedit .te-tags{display:flex;flex-wrap:wrap;gap:8px}
.sheet.tedit .te-tags button{display:inline-flex;align-items:center;gap:7px;height:36px;padding:0 14px;border-radius:999px;border:1px solid var(--line);background:none;color:var(--soft);font:inherit;font-size:14px;cursor:pointer}
.sheet.tedit .te-tags button i{width:8px;height:8px;border-radius:50%;background:var(--c);display:none}
.sheet.tedit .te-tags button[aria-pressed=true]{border-color:#fff;color:#fff}
.sheet.tedit .te-tags button[aria-pressed=true] i{display:block}
.sheet.tedit .te-g2{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:20px}
.sheet.tedit .te-g2 label{display:block;font-size:14px;color:var(--mute)}
.sheet.tedit .te-g2 input{margin-top:8px}
.sheet.tedit .te-lock{margin:16px 0 0}
.sheet.tedit .te-lock b{display:block;font-weight:600;font-size:16px;line-height:1.35}
.sheet.tedit .te-lock span{display:flex;align-items:center;gap:7px;margin-top:6px;font-size:13.5px;color:var(--soft)}
.sheet.tedit .te-lock span i{width:8px;height:8px;border-radius:50%;background:var(--c)}
.sheet.tedit .te-pic{display:flex;align-items:center;gap:14px}
.sheet.tedit .te-th{width:128px;aspect-ratio:16/9;border-radius:10px;overflow:hidden;flex:none;border:1px dashed var(--line);display:grid;place-items:center;font-size:12px;color:var(--mute);text-align:center;padding:0 8px;box-sizing:border-box}
.sheet.tedit .te-th.has{border-style:solid;padding:0}
.sheet.tedit .te-th img{width:100%;height:100%;object-fit:cover;display:block}
.sheet.tedit .te-pb{display:inline-flex;align-items:center;height:40px;padding:0 16px;border-radius:10px;border:1px solid var(--line);background:var(--raise);color:var(--fg,#fff);font-size:14.5px;font-weight:500;cursor:pointer}
.sheet.tedit .te-pb input{position:absolute;width:1px;height:1px;opacity:0;pointer-events:none}
.sheet.tedit .te-side p{margin:8px 0 0;font-size:13px;line-height:1.45;color:var(--mute)}
.sheet.tedit .te-step{display:flex;align-items:center;justify-content:space-between;height:52px;border:1px solid var(--line);border-radius:12px;background:var(--raise);padding:0 6px}
.sheet.tedit .te-step button{width:44px;height:40px;border:0;background:none;color:var(--fg,#fff);font-size:20px;cursor:pointer}
.sheet.tedit .te-step b{font-weight:500;font-size:16px}
.sheet.tedit .te-acts{display:flex;gap:10px;margin-top:22px}
.sheet.tedit .te-acts .btn{flex:1;width:auto;cursor:pointer;font-family:inherit}
</style>"""

TP_FN = r"""/* tc-edittable */
document.head.insertAdjacentHTML("beforeend",CSS_JSON);
function tcEditTable(){
  const t=T(), d=new Date(st.startAt), p2=n=>String(n).padStart(2,"0"), dv=d.getFullYear()+"-"+p2(d.getMonth()+1)+"-"+p2(d.getDate());
  const guests=(t.people||[]).filter(x=>x!=="You").length, invited=(t.pending||[]).length, round=t.round>=2, locked=guests>0||invited>0||round, e=x=>String(x).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
  let cr={};try{cr=JSON.parse(sessionStorage.getItem("tc-created")||"{}")}catch(x){}
  let pic=cr.img||null, topic=t.topic, seats=t.seats; const smin=Math.max(3,(t.people||[]).length+(t.pending||[]).length), smax=Math.max(8,t.seats);
  let h=`<button class="x" data-close aria-label="Close">×</button><h2 id="sh-t">Edit table</h2>${guests||invited?`<p class="te-sub">Guests will get a note about what changed.</p>`:""}`;
  if(locked){
    h+=`<div class="te-lock"><b>${e(t.title)}</b><span style="--c:${TOPIC_C[t.topic]}"><i></i>${t.topic}</span></div><p class="te-n">${round?"This table is a new round of a conversation, so the question and topic stay the same.":guests?"People have saved a chair for this question, so the question and topic stay as they are.":"You invited people to this question, so the question and topic stay as they are."}</p>`;
  }else{
    h+=`<span class="te-l">Question</span><textarea id="te-q" rows="2" maxlength="120">${e(t.title)}</textarea>`;
    h+=`<span class="te-l">Topic</span><div class="te-tags">${Object.keys(TOPIC_C).filter(k=>k!=="Memoir").map(k=>`<button type="button" data-te-tag="${k}" style="--c:${TOPIC_C[k]}" aria-pressed="${k===t.topic}"><i></i>${k}</button>`).join("")}</div>`;
  }
  h+=`<div class="te-g2"><label><span>Day</span><input type="date" id="te-d" value="${dv}"></label><label><span>Time</span><input type="time" id="te-t" value="${hhmm(d)}" step="300"></label></div>`;
  if(guests) h+=`<p class="te-n">If you move the day or time, guests can give their chair back and it won't count against them.</p>`;
  h+=`<span class="te-l">Picture</span><div class="te-pic"><div class="te-th${pic?" has":""}" id="te-th">${pic?`<img src="${pic}" alt="">`:`<span>No picture yet</span>`}</div><div class="te-side"><label class="te-pb"><span id="te-pl">${pic?"Change picture":"Add a picture"}</span><input type="file" id="te-f" accept="image/*"></label><p>It shows on the table card and later on the conversation.</p></div></div>`;
  h+=`<span class="te-l">Chairs</span><div class="te-step"><button type="button" data-te-st="-1" aria-label="Fewer chairs">−</button><b><span id="te-s" data-noi18n>${t.seats}</span> <span>chairs</span></b><button type="button" data-te-st="1" aria-label="More chairs">+</button></div>`;
  h+=`<p class="te-n"><span>Up to 8. Add extras under Details.</span></p>`;
  h+=`<div class="te-acts"><button type="button" class="btn" data-close>Cancel</button><button type="button" class="btn go" id="te-save">Save changes</button></div>`;
  openScrim("tedit",h,locked?"#te-d":"#te-q");
  const sh=document.getElementById("sheet");
  sh.onchange=ev=>{
    if(ev.target.id!=="te-f"||!ev.target.files||!ev.target.files[0])return;
    const r=new FileReader();
    r.onload=()=>{pic=r.result;const th=document.getElementById("te-th");if(th){th.classList.add("has");th.innerHTML=`<img src="${pic}" alt="">`}const l=document.getElementById("te-pl");if(l)l.textContent="Change picture"};
    r.readAsDataURL(ev.target.files[0]);
  };
  sh.onclick=ev=>{
    if(!sh.classList.contains("tedit"))return;
    const tg=ev.target.closest("[data-te-tag]");
    if(tg){ev.stopPropagation();topic=tg.dataset.teTag;sh.querySelectorAll("[data-te-tag]").forEach(b=>b.setAttribute("aria-pressed",b===tg));return}
    const sb=ev.target.closest("[data-te-st]");
    if(sb){ev.stopPropagation();seats=Math.min(smax,Math.max(smin,seats+ +sb.dataset.teSt));document.getElementById("te-s").textContent=seats;return}
    if(!ev.target.closest("#te-save"))return;
    ev.stopPropagation();
    if(!locked){const q=document.getElementById("te-q").value.trim();if(!q){document.getElementById("te-q").focus();return}t.title=q;t.topic=topic}
    const a=(document.getElementById("te-d").value||dv).split("-").map(Number), b=(document.getElementById("te-t").value||hhmm(d)).split(":").map(Number), nd=new Date(a[0],a[1]-1,a[2],b[0],b[1]);
    t.seats=seats;
    if(!isNaN(nd)&&+nd>Date.now())st.startAt=+nd;
    if(pic){cr.img=pic;try{sessionStorage.setItem("tc-created",JSON.stringify(cr))}catch(x){}}
    closeSheet();render();toast(tt(guests||invited?"Saved. Your guests will be told.":"Saved."));
  };
}
"""

def patch_table(rel):
    p = ROOT / rel; s = p.read_text()
    if MARK in s: print("already", rel); return
    old = 'else if(a==="edit"){const t=T();'; assert s.count(old) == 1, rel
    s = s.replace(old, 'else if(a==="edit"&&T().past==null){tcEditTable()}\n  ' + old)
    paid = 'if(k==="chairs"){var mx=12-t.seats;'; assert s.count(paid) == 1, rel
    s = s.replace(paid, 'if(k==="chairs"&&t.seats<8)return "";/*tc-edittable: the first 8 chairs are free, set in Edit table*/\n  ' + paid)
    new = 'st.kind="host";st.isNew=1;'; assert s.count(new) == 1, rel
    s = s.replace(new, new + 'TABLES.host.round=+h.get("rd")||0;/*tc-edittable*/')
    anchor = 'function openScrim(cls,html,focusSel){'; assert s.count(anchor) == 1, rel
    s = s.replace(anchor, TP_FN.replace("CSS_JSON", js(TP_CSS).replace("</", "<\\/")) + anchor)
    key = "window.TCI18N_DICT={"; assert s.count(key) >= 1, rel
    add = "".join(f"{js(k)}:{js(v)}," for k, v in DICT.items() if f"{js(k)}:[" not in s)
    s = s.replace(key, key + add)
    p.write_text(s); print("patched", rel)

patch_table("table-detail/timecapsule-table.html")

def patch_create(rel):
    """Hand the round number and the invited people to the new table's page."""
    import re
    p = ROOT / rel; s = p.read_text()
    if "tcNewExtra" in s: print("already", rel); return
    nav = 'window.tcNewTable+"&made=1"'; assert s.count(nav) == 1, rel
    m = re.search(r'(names=pg\?[^;]*:\[\];\s*)(dc\(L\);)', s); assert m, rel
    s = s[:m.start(2)] + 'window.tcNewExtra=(names.length?"&inv="+encodeURIComponent(names.join(",")):"")+((c&&c.next&&(r||c.ppl))?"&rd="+c.next:"");/*tc-edittable*/' + s[m.start(2):]
    s = s.replace(nav, 'window.tcNewTable+(window.tcNewExtra||"")+"&made=1"')
    p.write_text(s); print("patched", rel)

patch_create("help/live-pages/create.html")


def patch_round_label(rel):
    """Gabriele 2026-12-09: the Table page of a new round says "Round N" next to the topic."""
    p = ROOT / rel; s = p.read_text()
    if "tc-roundlbl" in s: print("already", rel); return
    old = '<span class="cc-topic"><i></i>${t.topic}</span>${w}'; assert s.count(old) == 1, rel
    s = s.replace(old, '<span class="cc-topic"><i></i>${t.topic}${t.round>=2?`<em class="tc-roundlbl"><span>Round</span> <span data-noi18n>${t.round}</span></em>`:""}</span>${w}')
    css = '<style id="tc-roundlbl-css">.cc-topic .tc-roundlbl{font-style:normal;color:var(--mute);margin-left:2px}.cc-topic .tc-roundlbl::before{content:"·";margin-right:8px}</style>'
    anchor = '/* tc-edittable */\n'; assert s.count(anchor) == 1, rel
    s = s.replace(anchor, anchor + 'document.head.insertAdjacentHTML("beforeend",' + js(css).replace("</", "<\\/") + ');\n')
    key = "window.TCI18N_DICT={"
    if '"Round":[' not in s: s = s.replace(key, key + '"Round":["Giro","Ronda"],')
    p.write_text(s); print("patched", rel)


def patch_seats_label(rel):
    """Gabriele 2026-12-09: Host a table says "Chairs" like the rest of the product (was "Seats")."""
    p = ROOT / rel; s = p.read_text()
    if "tc-chairslbl" in s: print("already", rel); return
    assert s.count(">Seats<") == 1, rel
    s = s.replace(">Seats<", "><!--tc-chairslbl-->Chairs<")
    s = s.replace('aria-label="Fewer seats"', 'aria-label="Fewer chairs"').replace('aria-label="More seats"', 'aria-label="More chairs"')
    assert '"Chairs":[' in s, rel
    p.write_text(s); print("patched", rel)

patch_round_label("table-detail/timecapsule-table.html")
for rel in ("help/live-pages/create.html", "invite/pages/create.html"): patch_seats_label(rel)
