"""Gabriele 2026-12-09: "In My tables shall I be able to edit upcoming tables? Maybe just the date and time
and not the topic and descriptions? Maybe allow to add or edit the picture since we make it relevant now"
and "What about past tables?". He chose "Lock topic once chairs are saved".

My tables, Edit table (host, upcoming):
- Day, time, chairs and the picture can always be changed.
- Question and topic can be changed only while nobody else has saved a chair. After that they are shown
  as plain text with a short reason.
- New "Picture" field: add or change the table picture.
Past tables the host hosted: three-dot menu gets "Change picture" (the picture is the cover of the conversation).
Nothing else of a past table can be edited.

Pages: help/live-pages/mytables.html, invite/pages/mytables.html. Idempotent (marker tc-edittable).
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
  const guests=t.people.length-1, locked=guests>0;
  let h=head("Edit table",locked?"Guests will get a note about what changed.":"");
  if(locked){
    h+=`<div class="et-lock"><b>${esc(t.title)}</b><span class="et-tp" style="--c:${THEMES[t.theme]}"><i></i>${t.theme}</span></div>`;
    h+=`<p class="note" style="margin-top:10px">People have saved a chair for this question, so the question and topic stay as they are.</p>`;
  }else{
    h+=`<span class="lbl">Question</span><div class="fld"><textarea id="ed-q" rows="2" maxlength="120" autofocus>${esc(t.title)}</textarea></div>`;
    h+=`<span class="lbl">Topic</span><div class="tags" id="ed-tags">${Object.keys(THEMES).map(k=>`<button type="button" data-tag="${k}" style="--c:${THEMES[k]}" aria-pressed="${k===t.theme}"><i></i>${k}</button>`).join("")}</div>`;
  }
  h+=`<div class="g2"><label class="fld">Day<input type="date" id="ed-d" value="${dv}"></label><label class="fld">Time<input type="time" id="ed-t" value="${hhmm(d)}" step="300"></label></div>`;
  if(locked) h+=`<p class="note" style="margin-top:10px">If you move the day or time, guests can give their chair back and it won't count against them.</p>`;
  h+=etPic(t);
  h+=`<span class="lbl">Chairs</span><div class="step"><button type="button" data-st="-1" aria-label="Fewer chairs">−</button><b id="ed-s">${t.seats} chairs</b><button type="button" data-st="1" aria-label="More chairs">+</button></div>`;
  if(locked) h+=`<p class="note" id="ed-n">${t.people.length} people have a chair, so you can't go below ${Math.max(4,t.people.length)}.</p>`;
  h+=`<div class="acts"><button class="btn" data-close>Cancel</button><button class="btn go" id="ed-save" data-id="${t.id}">Save changes</button></div>`;
  openSheet(h);
  let seats=t.seats, theme=t.theme; const min=Math.max(4,t.people.length), st={pic:t.pic};
  etPicWire(st);
  sheet.addEventListener("click",e=>{
    const tg=e.target.closest("[data-tag]"); if(tg){theme=tg.dataset.tag;sheet.querySelectorAll("[data-tag]").forEach(b=>b.setAttribute("aria-pressed",b===tg))}
    const sb=e.target.closest("[data-st]"); if(sb){seats=Math.min(12,Math.max(min,seats+ +sb.dataset.st));$("#ed-s").textContent=seats+" chairs"}
    if(e.target.closest("#ed-save")){
      if(!locked){const q=$("#ed-q").value.trim(); if(!q){$("#ed-q").focus();return} t.title=q; t.theme=theme}
      const [y,m,dd]=($("#ed-d").value||dv).split("-").map(Number), [hh,mm]=($("#ed-t").value||hhmm(d)).split(":").map(Number);
      const nd=new Date(y,m-1,dd,hh,mm);
      t.seats=seats; if(st.pic) t.pic=st.pic; if(!isNaN(nd)&&nd>Date.now()) t.at=nd;
      closeSheet(); render(); toast(locked?`Saved. ${guests} guests will be told.`:"Saved.");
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
