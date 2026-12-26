#!/usr/bin/env python3
"""Edit table: drag the picture to choose which part shows (as on Host a table).

Idempotent, marker "tc-etpos". Run after edit-table/patch.py, before fouc/.
The position is kept only when the host presses Save: per picture in
sessionStorage "tc-etpos", and on the Table page also in tc-created.pos,
which the header picture already reads.
"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ["help/live-pages/mytables.html", "invite/pages/mytables.html", "table-detail/timecapsule-table.html"]
T = '"Drag the picture to choose what shows.":["Trascina l\'immagine per scegliere cosa si vede.","Arrastra la imagen para elegir qué se ve."],'
OPEN = "window.TCI18N_DICT={"
JS = r'''/* tc-etpos: drag the Edit table picture to choose what shows */
(function(){
  document.head.insertAdjacentHTML("beforeend","<style>.et-th.has img,.te-th.has img{cursor:grab;touch-action:none;-webkit-user-drag:none;user-select:none}body.tcdrag,body.tcdrag *{cursor:grabbing!important}p.et-drag{margin-top:4px}.et-pic .et-th.has,.sheet.tedit .te-th.has{position:relative;width:160px;height:67px;aspect-ratio:auto}/*tc-etwide*/.et-th.has img,.te-th.has img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}</style>");
  const key=s=>s.length+":"+s.slice(-40);
  const map=()=>{try{return JSON.parse(sessionStorage.getItem("tc-etpos")||"{}")}catch(e){return {}}};
  const created=()=>{try{return JSON.parse(sessionStorage.getItem("tc-created")||"{}")}catch(e){return {}}};
  let P=null,d=null;
  function init(){
    const im=document.querySelector("#et-th img,#te-th img");if(!im||im.dataset.pos)return;
    im.dataset.pos="1";im.draggable=false;P=null;
    const c=created(),saved=map()[key(im.src)]||(c.img===im.src&&c.pos)||"50% 50%";
    im.style.objectPosition=saved;
    const side=im.closest(".et-pic,.te-pic").querySelector(".et-side,.te-side");
    if(side&&!side.querySelector(".et-drag")){const p=document.createElement("p");p.className="et-drag";p.textContent="Drag the picture to choose what shows.";side.appendChild(p);}
  }
  new MutationObserver(init).observe(document.body,{childList:true,subtree:true});
  document.addEventListener("pointerdown",e=>{
    const im=e.target.closest&&e.target.closest("#et-th img,#te-th img");if(!im||!im.naturalWidth)return;
    const b=im.getBoundingClientRect(),k=Math.max(b.width/im.naturalWidth,b.height/im.naturalHeight);
    const m=(im.style.objectPosition||"50% 50%").match(/([\d.]+)%\s+([\d.]+)%/);
    d={im,x:e.clientX,y:e.clientY,p:m?[+m[1],+m[2]]:[50,50],ow:im.naturalWidth*k-b.width,oh:im.naturalHeight*k-b.height};
    try{im.setPointerCapture(e.pointerId)}catch(x){}e.preventDefault();document.body.classList.add("tcdrag");
  });
  document.addEventListener("pointermove",e=>{if(!d)return;
    const c=v=>Math.max(0,Math.min(100,v));
    const q=[d.ow>1?c(d.p[0]-(e.clientX-d.x)/d.ow*100):50,d.oh>1?c(d.p[1]-(e.clientY-d.y)/d.oh*100):50].map(v=>Math.round(v*10)/10);
    P=q[0]+"% "+q[1]+"%";d.im.style.objectPosition=P;
  });
  const up=()=>{if(d){d=null;document.body.classList.remove("tcdrag")}};
  document.addEventListener("pointerup",up);document.addEventListener("pointercancel",up);
  document.addEventListener("click",e=>{
    if(!e.target.closest||!e.target.closest("#et-save,#ed-save,#te-save"))return;
    const im=document.querySelector("#et-th img,#te-th img");if(!im)return;
    const src=im.src,pos=P||im.style.objectPosition||"50% 50%";
    try{const m=map();m[key(src)]=pos;sessionStorage.setItem("tc-etpos",JSON.stringify(m))}catch(x){}
    setTimeout(()=>{try{const c=created();if(c.img===src){c.pos=pos;sessionStorage.setItem("tc-created",JSON.stringify(c));if(typeof render==="function")render()}}catch(x){}},0);
  },true);
})();
'''
OLD_TH = '.et-th.has,.te-th.has{position:relative}'
NEW_TH = '.et-pic .et-th.has,.sheet.tedit .te-th.has{position:relative;width:160px;height:67px;aspect-ratio:auto}/*tc-etwide*/'
ANCHOR = "/* tc-edittable */\ndocument.head.insertAdjacentHTML"
for rel in FILES:
    p = os.path.join(ROOT, rel)
    s = open(p, encoding="utf8").read()
    if "tc-etpos" in s:
        # wide preview (the shape the table card and header use), so most pictures can move up and down
        if "tc-etwide" not in s:
            assert s.count(OLD_TH) == 1, rel
            open(p, "w", encoding="utf8").write(s.replace(OLD_TH, NEW_TH))
            print("wide preview", rel)
        continue
    assert s.count(ANCHOR) == 1, rel
    s = s.replace(ANCHOR, JS + ANCHOR)
    if '"Drag the picture to choose what shows.":[' not in s:
        s = s.replace(OPEN, OPEN + T)
    open(p, "w", encoding="utf8").write(s)
    print("patched", rel)
