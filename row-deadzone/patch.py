"""Gabriele 2026-12-09: "many times I click slightly outside the buttons and it takes me to the table page.
I would make inactive the redirect to table space around the buttons."

Tables page: a table card or list row is clickable as a whole and opens the Table page. Now a click near
its buttons does nothing:
- list rows (article.ev): the whole strip that holds the buttons, from 24px left of them to the row's edge,
  over the full height of the row
- cards (article.tbl): the footer (chairs, "N chairs free", buttons) and anything within 24px of a button
The rest of the row or card (picture, title, host) still opens the Table page. Buttons work as before.
Idempotent, marker "tc-deadzone". Re-run after rebuilding agenda.html, before fouc/.
"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ['help/live-pages/agenda.html', 'invite/pages/agenda.html']
OLD = '''if(!card||e.target.closest("button,a,input,select,label,[data-u],.ucard"))return;
  if(window.getSelection'''
NEW = '''if(!card||e.target.closest("button,a,input,select,label,[data-u],.ucard"))return;
  /*tc-deadzone*/{const P=24,x=e.clientX,y=e.clientY,bs=[...card.querySelectorAll("button,a.jbtn,.lsw")].filter(b=>b.offsetParent).map(b=>b.getBoundingClientRect());
   if(e.target.closest(".cc-foot"))return;
   if(bs.some(r=>x>=r.left-P&&x<=r.right+P&&y>=r.top-P&&y<=r.bottom+P))return;
   if(card.matches("article.ev")&&bs.length){const cr=card.getBoundingClientRect(),l=Math.min(...bs.map(r=>r.left)),t=Math.min(...bs.map(r=>r.top)),b=Math.max(...bs.map(r=>r.bottom));
    if(l>cr.left+cr.width*.5?x>=l-P:(y>=t-P&&y<=b+P))return;}}
  if(window.getSelection'''
for rel in FILES:
    p = os.path.join(ROOT, rel); s = open(p, encoding='utf8').read()
    if 'tc-deadzone' in s: print('already', rel); continue
    assert s.count(OLD) == 1, rel
    open(p, 'w', encoding='utf8').write(s.replace(OLD, NEW)); print(rel)
