"""Empty-state picture of a table ("No tables yet" on My tables, and the same drawing with a + or a ?
on other empty states): a LONG table instead of the round one (Gabriele 2026-12-26: "Since we got
rid of the circular graphic, can we change this one with a long table, kind of Last Supper?").
Seen from the FRONT, like the painting, and very basic (his words: "Faces, just circles. The table,
I want a very simple rectangle that the leg is just same width as the table itself. It starts at the
end, not in the middle ... up a straight line, right down a straight line with some thickness, but
nothing fancy"): the table is ONE thick band (16 wide, circles radius 11 after "Slightly thinner and bigger circles"; filled like the cards, thin outline; "thicker, like the one you
drew before, but up, across and down with the same width"), up at the left end, across, down at the right end;
above it a row of FIVE circles, radius 13, well apart ("Just 5 circles, a little bigger and more
spaced out") (dashed = empty chairs). The middle circle is the teal one where the
old drawing had a teal chair ("your chair"); where the drawing carries a + or a ? the middle place
is left free for it. Same colours and size (180 x 150). No shoulders, no cloth, no separate legs.
The drawing is the function `tbl` of the edge-states script that is copied into many pages; this
patch replaces that function in every page that has it, and in edge-states/inject_parts.js and
edge-states/body.html so a rebuild keeps it. Idempotent.
  python3 long-table/patch.py
"""
import os, re, subprocess
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
NEW = r"""const tbl=(o={})=>{/*long-table*/const hi=o.hi!=null,mid=!!o.mid,p=(x,on)=>`<circle cx="${x}" cy="54" r="13" fill="${on?'rgba(23,195,200,.18)':'#252B52'}" stroke="${on?'#17C3C8':'#3A4175'}" stroke-width="2" ${on?'':'stroke-dasharray="3 3"'}/>`;
 const s=[22,56,90,124,158].map((x,i)=>i===2?(mid?'':p(x,hi)):p(x,false)).join('');
 return `<svg viewBox="0 0 180 150" aria-hidden="true"><ellipse cx="90" cy="140" rx="80" ry="6" fill="rgba(0,0,0,.18)"/>${s}<path d="M6 132V74H174V132H158V90H22V132Z" fill="#20264A" stroke="#3A4175" stroke-width="2" stroke-linejoin="miter"/>${o.mid||''}</svg>`};"""
OLD = re.compile(r"const tbl=\(o=\{\}\)=>\{.*?\$\{o\.mid\|\|''\}</svg>`\};", re.S)
files = subprocess.run(['git', 'grep', '-l', 'const tbl=(o={})=>', '--', '*.html', '*.js'], capture_output=True, text=True, cwd=ROOT).stdout.split()
for f in files:
    P = os.path.join(ROOT, f); s = open(P, encoding='utf-8').read()
    t, n = OLD.subn(lambda m: NEW, s)
    if n and t != s: open(P, 'w', encoding='utf-8').write(t)
    print(('patched ' if n else 'NOT FOUND ') + f, n)
