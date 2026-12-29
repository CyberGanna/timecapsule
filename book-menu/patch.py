#!/usr/bin/env python3
"""My universe: each book or film has three dots instead of the x
(Gabriele 2026-12-29 12:05 AM ET: "Maybe instead of the x to delete it we do three dots with delete and move to another shelf?").

The three dots open a small menu: "Move to another shelf" (films: "Move to another genre"), which lists
the shelves in the same menu, and "Remove". Both keep the Undo note; no confirmation.
A moved book keeps its hidden table topics, led by the topic of its new shelf.
Closes on a tap outside (role="menu", menu-outside/) and on Esc.
Run after book-shelves/patch.py, book-shelves/patch_auto.py and undo-clear/, before menu-outside/, lang-dormant/ and fouc/.
"""
import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "help", "live-pages", "myuniverse.html")
s = open(p, encoding="utf8").read()
if "/*tc-bookmenu*/" in s: raise SystemExit("already patched")
def swap(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)
swap('<button type="button" class="rm" data-rm="${ti}:${bi}" aria-label="Remove ${esc(b.t)}" title="Remove">${XI}</button></div>`',
     '<button type="button" class="rm" data-more="${ti}:${bi}" aria-haspopup="menu" aria-expanded="false" aria-label="More for ${esc(b.t)}" title="More">${DOTS}</button></div>`')
swap("const XI='<svg", """/*tc-bookmenu*/const DOTS='<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="5" cy="12" r="1.7"/><circle cx="12" cy="12" r="1.7"/><circle cx="19" cy="12" r="1.7"/></svg>';
const XI='<svg""")
swap('on("rlist","click",e=>{const b=e.target.closest("[data-rm]");if(!b)return;',
     r'''/*tc-bookmenu: the three dots menu of a book or film*/
(function(){const L=x=>esc(window.TCI18N&&TCI18N.t?TCI18N.t(x):x);let open=null;
function shut(){const m=document.querySelector(".mu .bkm");if(m)m.remove();if(open){open.setAttribute("aria-expanded","false");open.closest(".item").classList.remove("menu-on")}open=null}
function first(m){const b=m.querySelector("button");if(b)b.focus()}
function show(btn){shut();open=btn;btn.setAttribute("aria-expanded","true");const it=btn.closest(".item");it.classList.add("menu-on");
 const[ti,bi]=btn.dataset.more.split(":").map(Number),film=!!R[ti].g;
 const m=document.createElement("div");m.className="bkm";m.setAttribute("role","menu");m.dataset.at=ti+":"+bi;
 m.innerHTML=`<button type="button" role="menuitem" data-do="move">${L(film?"Move to another genre":"Move to another shelf")}</button><button type="button" role="menuitem" data-rm="${ti}:${bi}" class="del">${L("Remove")}</button>`;
 it.appendChild(m);place(m,btn);first(m)}
function place(m,btn){m.classList.remove("up");const r=m.getBoundingClientRect();if(r.bottom>innerHeight-8&&btn.getBoundingClientRect().top>r.height+16)m.classList.add("up");else if(r.bottom>innerHeight-8)m.scrollIntoView({block:"nearest",behavior:"smooth"})}
function shelves(m){const[ti,bi]=m.dataset.at.split(":").map(Number),film=!!R[ti].g;
 const names=film?R.filter(t=>t.g).map(t=>[t.n,t.c]):SHELF.map(x=>[x[0],x[1]]).concat(R.filter(t=>!t.g&&t.b.length&&!SHELF.some(x=>x[0]===t.n)).map(t=>[t.n,t.c]));
 m.innerHTML=`<p>${L(film?"Move to":"Move to")}</p>`+names.filter(x=>x[0]!==R[ti].n).map(x=>`<button type="button" role="menuitem" data-to="${esc(x[0])}" style="--c:${x[1]}"><i></i><span>${L(x[0])}</span></button>`).join("");
 m.classList.add("list");place(m,open);first(m)}
function move(ti,bi,name){const snap=JSON.stringify(R),from=R[ti],film=!!from.g,it=from.b.splice(bi,1)[0];
 let to=R.find(t=>!!t.g===film&&t.n===name);
 if(!to){const x=SHELF.find(x=>x[0]===name);to={n:name,c:x?x[1]:NEWCOL[R.length%NEWCOL.length],b:[]};R.push(to)}
 if(!film){const own=(SHELF.find(x=>x[0]===name)||[])[2],was=(SHELF.find(x=>x[0]===from.n)||[])[2];
  if(own)it.tp=[own].concat((it.tp||[]).filter(x=>x!==own&&x!==was)).slice(0,3)}
 to.b.unshift(it);tcOrder();lastNew=[R.indexOf(to),0];save();renderRead();
 const el=document.querySelector(".mu .item.new");if(el)el.scrollIntoView({behavior:"smooth",block:"center"});
 toast((window.TCI18N&&TCI18N.t?TCI18N.t("Moved to"):"Moved to")+" "+(window.TCI18N&&TCI18N.t?TCI18N.t(name):name),()=>{R=JSON.parse(snap);save();renderRead()})}
$("rlist").addEventListener("click",e=>{const d=e.target.closest("[data-more]");
 if(d){if(open===d)shut();else show(d);return}
 const m=e.target.closest(".bkm");if(!m)return;
 const b=e.target.closest("button");if(!b)return;
 if(b.dataset.do==="move"){e.stopPropagation();shelves(m);return}
 if(b.dataset.to){const[ti,bi]=m.dataset.at.split(":").map(Number);shut();move(ti,bi,b.dataset.to);return}
 if(b.dataset.rm)open=null},true);
document.addEventListener("click",e=>{if(open&&!e.target.closest(".bkm,[data-more]"))shut()});
document.addEventListener("keydown",e=>{if(e.key==="Escape"&&open){const b=open;shut();b.focus()}});
if(window.TCI18N_DICT){const D=window.TCI18N_DICT,N={"Move to another shelf":["Sposta su un altro scaffale","Mover a otro estante"],"Move to another genre":["Sposta in un altro genere","Mover a otro género"],"Move to":["Sposta in","Mover a"],"Moved to":["Spostato in","Movido a"],"More":["Altro","Más"]};for(const k in N)if(!(k in D))D[k]=N[k]}
})();
on("rlist","click",e=>{const b=e.target.closest("[data-rm]");if(!b)return;''')
swap('.mu .rm svg{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round}',
     '''.mu .rm svg{width:18px;height:18px;fill:currentColor;stroke:none}
.mu .rm[aria-expanded="true"]{background:var(--raise);color:var(--fg)}
.mu .item{position:relative}.mu .item.menu-on{z-index:5}
.mu .bkm{scroll-margin:12px 0 96px;position:absolute;right:4px;top:calc(50% + 20px);z-index:40;min-width:220px;max-width:calc(100vw - 32px);max-height:min(60vh,420px);overflow:auto;padding:6px;border-radius:14px;background:#2A3270;border:1px solid rgba(255,255,255,.1);box-shadow:0 14px 36px rgba(6,9,28,.55);display:grid;gap:1px}
.mu .bkm.up{top:auto;bottom:calc(50% + 20px)}
.mu .bkm button{all:unset;box-sizing:border-box;cursor:pointer;display:flex;align-items:center;gap:10px;width:100%;padding:10px 12px;border-radius:9px;font-size:14.5px;color:#EEF1FF}
.mu .bkm button:hover,.mu .bkm button:focus-visible{background:rgba(255,255,255,.09)}
.mu .bkm .del{color:#FF8A8A}
.mu .bkm p{margin:0;padding:8px 12px 4px;font-size:12px;color:#AEB6E3}
.mu .bkm button i{width:8px;height:8px;border-radius:50%;background:var(--c);flex:none}''')
open(p, "w", encoding="utf8").write(s); print("patched", p)
