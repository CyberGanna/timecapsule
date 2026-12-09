#!/usr/bin/env python3
"""Host a table: Zoom slider next to the uploaded picture, as in Edit table.

Zoomed in, one drag moves the picture up, down, left and right at once.
The zoom travels with the new table (tc-created.zoom): preview, Tables
page card and Table page header.

Idempotent, marker "tc-poszoom". Run after photo-pos/patch.py and
photo-pos/patch_tidy.py, before fouc/.
"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ["help/live-pages/agenda.html", "help/live-pages/create.html", "invite/pages/agenda.html", "invite/pages/create.html"]
OPEN = "window.TCI18N_DICT={"
T = '"Zoom":["Zoom","Zoom"],'
SLIDER = ('<label class="cvzoom"><span>Zoom</span><input type="range" min="1" max="3" step="0.05" '
          'value="${tcZoom()}" oninput="tcSetZoom(this.value)" aria-label="Zoom"></label>')
SWAPS = [
 ('  let P=[50,50];\n',
  '  let P=[50,50],Z=1;/*tc-poszoom*/\n'
  '  window.tcZoom=()=>Z;\n'
  '  window.tcSetZoom=z=>{Z=Math.max(1,Math.min(3,+z||1));document.documentElement.style.setProperty("--tczoom",Z);const i=document.querySelector(".cvzoom input");if(i&&+i.value!==Z)i.value=Z};\n'),
 ('    const b=im.getBoundingClientRect(),k=Math.max(b.width/im.naturalWidth,b.height/im.naturalHeight);\n    d={x:e.clientX',
  '    const r0=im.getBoundingClientRect(),b={width:r0.width/Z,height:r0.height/Z},k=Math.max(b.width/im.naturalWidth,b.height/im.naturalHeight)*Z;\n    d={x:e.clientX'),
 ('/*tc-shrink*/tcSetPos();', '/*tc-shrink*/tcSetPos();tcSetZoom(1);'),
 ('pos:tcPos()}', 'pos:tcPos(),zoom:tcZoom()}'),
 ('tcSetPos(c.pos)}', 'tcSetPos(c.pos);tcSetZoom(c.zoom)}'),
 ('<!--tc-cvtidy--><p>Drag the picture to choose what shows.</p>',
  '<!--tc-cvtidy--><p>Drag the picture to choose what shows.</p>' + SLIDER),
 ('.cvimg img,.pvc-hd img,.ckph img,img[src^="data:image/jpeg"]{object-position:var(--tcpos,50% 50%)}',
  '.cvimg img,.pvc-hd img,.ckph img,img[src^="data:image/jpeg"]{object-position:var(--tcpos,50% 50%);transform:scale(var(--tczoom,1));transform-origin:var(--tcpos,50% 50%)}\n'
  '.cvzoom{display:flex;align-items:center;gap:10px;font-size:13px;color:var(--mute,#A9B0D6);width:100%}\n'
  '.cvzoom input{flex:1;max-width:180px;accent-color:var(--lamp,#17C3C8);margin:0}'),
]
for rel in FILES:
    p = os.path.join(ROOT, rel)
    s = open(p, encoding="utf8").read()
    if "tc-poszoom" in s:
        continue
    for a, b in SWAPS:
        assert s.count(a) == 1, (rel, a[:50], s.count(a))
        s = s.replace(a, b)
    if '"Zoom":[' not in s:
        s = s.replace(OPEN, OPEN + T)
    open(p, "w", encoding="utf8").write(s)
    print("patched", rel)
