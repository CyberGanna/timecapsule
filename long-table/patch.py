"""Empty-state picture of a table ("No tables yet" on My tables, and the same drawing with a + or a ?
on other empty states): a LONG table instead of the round one (Gabriele 2026-12-26: "Since we got
rid of the circular graphic, can we change this one with a long table, kind of Last Supper?").
Seen from above: a long table, five chairs along the far side, one at each end, and one chair on the
near side, alone in the middle. That near chair is the teal one where the old drawing had a teal chair
("your chair"). Same colours, same size (180 x 150), same extras in the middle (+ and ?).
The drawing is the function `tbl` of the edge-states script that is copied into many pages; this
patch replaces that function in every page that has it, and in edge-states/inject_parts.js and
edge-states/body.html so a rebuild keeps it. Idempotent.
  python3 long-table/patch.py
"""
import os, re, subprocess
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
NEW = r"""const tbl=(o={})=>{/*long-table*/const hi=o.hi!=null,c=(x,y,on)=>`<circle cx="${x}" cy="${y}" r="10" fill="${on?'rgba(23,195,200,.18)':'#252B52'}" stroke="${on?'#17C3C8':'#3A4175'}" stroke-width="2" ${on?'':'stroke-dasharray="3 3"'}/>`;
 const s=[38,64,90,116,142].map(x=>c(x,49,false)).join('')+c(13,78,false)+c(167,78,false)+c(90,108,hi);
 return `<svg viewBox="0 0 180 150" aria-hidden="true"><ellipse cx="90" cy="140" rx="78" ry="6" fill="rgba(0,0,0,.18)"/>${s}<rect x="27" y="63" width="126" height="30" rx="11" fill="#20264A" stroke="#3A4175" stroke-width="2"/>${o.mid||''}</svg>`};"""
OLD = re.compile(r"const tbl=\(o=\{\}\)=>\{.*?\$\{o\.mid\|\|''\}</svg>`\};", re.S)
files = subprocess.run(['git', 'grep', '-l', 'const tbl=(o={})=>', '--', '*.html', '*.js'], capture_output=True, text=True, cwd=ROOT).stdout.split()
for f in files:
    P = os.path.join(ROOT, f); s = open(P, encoding='utf-8').read()
    t, n = OLD.subn(lambda m: NEW, s)
    if n and t != s: open(P, 'w', encoding='utf-8').write(t)
    print(('patched ' if n else 'NOT FOUND ') + f, n)
