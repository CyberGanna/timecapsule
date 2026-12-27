"""Empty-state picture of a table ("No tables yet" on My tables, and the same drawing with a + or a ?
on other empty states): a LONG table instead of the round one (Gabriele 2026-12-26: "Since we got
rid of the circular graphic, can we change this one with a long table, kind of Last Supper?").
Seen from the FRONT, like the painting ("I would rather see a frontal view, not aerial view of a
rectangle table. And the faces like the Last Supper."): a long table across the picture and a row of
seven people (head and shoulders, dashed = empty chairs) sitting behind it, facing you. The middle
one is the teal one where the old drawing had a teal chair ("your chair"); where the drawing carries
a + or a ? the middle place is left free for it. Same colours and size (180 x 150).
The drawing is the function `tbl` of the edge-states script that is copied into many pages; this
patch replaces that function in every page that has it, and in edge-states/inject_parts.js and
edge-states/body.html so a rebuild keeps it. Idempotent.
  python3 long-table/patch.py
"""
import os, re, subprocess
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
NEW = r"""const tbl=(o={})=>{/*long-table*/const hi=o.hi!=null,mid=!!o.mid,p=(x,on)=>{const f=on?'rgba(23,195,200,.18)':'#252B52',k=on?'#17C3C8':'#3A4175',d=on?'':'stroke-dasharray="3 3"';return `<path d="M${x-11} 80v-5a11 11 0 0 1 22 0v5z" fill="${f}" stroke="${k}" stroke-width="2" ${d}/><circle cx="${x}" cy="${50}" r="8" fill="${f}" stroke="${k}" stroke-width="2" ${d}/>`};
 const s=[21,44,67,90,113,136,159].map((x,i)=>i===3?(mid?'':p(x,hi)):p(x,false)).join('');
 return `<svg viewBox="0 0 180 150" aria-hidden="true"><ellipse cx="90" cy="140" rx="80" ry="6" fill="rgba(0,0,0,.18)"/>${s}<path d="M30 100v32M150 100v32" stroke="#3A4175" stroke-width="2" stroke-linecap="round"/><rect x="5" y="78" width="170" height="24" rx="5" fill="#20264A" stroke="#3A4175" stroke-width="2"/><path d="M5 86h170" stroke="#3A4175" stroke-width="1" opacity=".6"/>${o.mid||''}</svg>`};"""
OLD = re.compile(r"const tbl=\(o=\{\}\)=>\{.*?\$\{o\.mid\|\|''\}</svg>`\};", re.S)
files = subprocess.run(['git', 'grep', '-l', 'const tbl=(o={})=>', '--', '*.html', '*.js'], capture_output=True, text=True, cwd=ROOT).stdout.split()
for f in files:
    P = os.path.join(ROOT, f); s = open(P, encoding='utf-8').read()
    t, n = OLD.subn(lambda m: NEW, s)
    if n and t != s: open(P, 'w', encoding='utf-8').write(t)
    print(('patched ' if n else 'NOT FOUND ') + f, n)
