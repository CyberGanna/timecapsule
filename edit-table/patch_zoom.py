#!/usr/bin/env python3
"""Edit table: zoom slider next to the picture, so it can be moved in every direction.

Without zoom a picture only moves where part of it is cut off (up and down, or
left and right). Zoomed in, it moves both ways at once.

Idempotent, marker "tc-etzoom". Run after edit-table/patch_pos.py, before fouc/.
Zoom is kept on Save next to the position ("x% y%|zoom" in sessionStorage
tc-etpos; tc-created.zoom for the Table page header).
"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ["help/live-pages/mytables.html", "invite/pages/mytables.html", "table-detail/timecapsule-table.html"]
OPEN = "window.TCI18N_DICT={"
T = '"Zoom":["Zoom","Zoom"],'
SWAPS = [
 # state + helper
 ('  let P=null,d=null;\n  function init(){',
  '  let P=null,d=null,Z=1;/*tc-etzoom*/\n'
  '  const show=im=>{im.style.transformOrigin=im.style.objectPosition||"50% 50%";im.style.transform=Z>1?"scale("+Z+")":""};\n'
  '  function init(){'),
 # read saved zoom
 ('const c=created(),saved=map()[key(im.src)]||(c.img===im.src&&c.pos)||"50% 50%";\n    im.style.objectPosition=saved;',
  'const c=created(),sv=String(map()[key(im.src)]||(c.img===im.src&&c.pos&&(c.pos+"|"+(c.zoom||1)))||"50% 50%|1").split("|");\n'
  '    im.style.objectPosition=sv[0];Z=Math.max(1,Math.min(3,+sv[1]||1));show(im);'),
 # slider
 ('p.textContent="Drag the picture to choose what shows.";side.appendChild(p);}',
  'p.textContent="Drag the picture to choose what shows.";side.appendChild(p);}\n'
  '    if(side){let z=side.querySelector(".et-zoom");if(!z){z=document.createElement("label");z.className="et-zoom";z.innerHTML=\'<span>Zoom</span><input type="range" min="1" max="3" step="0.05" aria-label="Zoom">\';side.appendChild(z);'
  'z.querySelector("input").addEventListener("input",ev=>{Z=+ev.target.value;const i=document.querySelector("#et-th img,#te-th img");if(i)show(i)})}z.querySelector("input").value=Z}'),
 # drag range grows with zoom
 ('const b=im.getBoundingClientRect(),k=Math.max(b.width/im.naturalWidth,b.height/im.naturalHeight);',
  'const r0=im.getBoundingClientRect(),zc=Z>1?Z:1,b={width:r0.width/zc,height:r0.height/zc},k=Math.max(b.width/im.naturalWidth,b.height/im.naturalHeight)*zc;'),
 ('P=q[0]+"% "+q[1]+"%";d.im.style.objectPosition=P;', 'P=q[0]+"% "+q[1]+"%";d.im.style.objectPosition=P;show(d.im);'),
 # save
 ('try{const m=map();m[key(src)]=pos;', 'try{const m=map();m[key(src)]=pos+"|"+Z;'),
 ('if(c.img===src){c.pos=pos;', 'const zz=Z;if(c.img===src){c.pos=pos;c.zoom=zz;'),
]
CSS_OLD = 'p.et-drag{margin-top:4px}'
CSS_NEW = ('p.et-drag{margin-top:4px}'
           '.et-zoom{display:flex;align-items:center;gap:10px;margin-top:8px;font-size:13px;color:var(--mute,#A9B0D6)}'
           '.et-zoom input{flex:1;max-width:180px;accent-color:var(--lamp,#17C3C8);margin:0}')
HDR_OLD = 'im=c.img;ps=c.pos||ps}catch(e){}/*tc-pos*/\n   return im?`<img src="${im}" alt="" style="object-position:${ps}">`'
HDR_NEW = ('im=c.img;ps=c.pos||ps;var zm=+c.zoom||1}catch(e){}/*tc-pos*/\n'
           '   return im?`<img src="${im}" alt="" style="object-position:${ps}${zm>1?`;transform:scale(${zm});transform-origin:${ps}`:""}">`')
for rel in FILES:
    p = os.path.join(ROOT, rel)
    s = open(p, encoding="utf8").read()
    if "tc-etzoom" in s:
        continue
    assert "tc-etpos" in s, rel
    for a, b in SWAPS + [(CSS_OLD, CSS_NEW)]:
        assert s.count(a) == 1, (rel, a[:50], s.count(a))
        s = s.replace(a, b)
    if rel.startswith("table-detail"):
        assert s.count(HDR_OLD) == 1, rel
        s = s.replace(HDR_OLD, HDR_NEW)
    if '"Zoom":[' not in s:
        s = s.replace(OPEN, OPEN + T)
    open(p, "w", encoding="utf8").write(s)
    print("patched", rel)
