"""Tables page and My tables on phones: the lines between tables are slightly whiter, so each table
reads as its own row (Gabriele 2026-12-09, "make the lines between tables more visible on mobile.
Try slightly whiter", then "Also on my tables").
Phones only (max-width 640px); desktop and tablet unchanged. Colour only: #3A4175 -> white at 82% (Gabriele 2026-12-13, "thinning the lines 18%": 1px is the
thinnest even line a phone draws, so the line is 18% lighter instead),
same 1px, same position.
- agenda.html: the line above the first row and the line under every row, in every list section.
  Every line has the SAME inset length (page margins): swipe-to-listen rows stretch to the screen
  edges, so their line is drawn inside them (Gabriele "Why is it shorter?" ... "Ok").
  While a row is swiped, the line above and below it stretch from edge to edge (his idea).
- mytables.html: the line under every row, Upcoming and Past.
Idempotent. ORDER after a rebuild: agenda.html after tables-phone-v2/, mytables.html after
mytables-rows/; both before fouc/.
  python3 row-lines/patch.py
"""
import os, re
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'help', 'live-pages')
RULES = {
 'agenda.html': "body main#main .agenda{border-top-color:rgba(255,255,255,.82)}\nbody main#main .agenda .ev{border-bottom-color:rgba(255,255,255,.82)}\n"
   # swipe-to-listen rows run edge to edge, so their own border did too: draw their line inset instead
   "body.tp2 main#main .agenda .ev.tp2-sw{border-bottom-color:transparent}\n"
   "body.tp2 main#main .agenda .ev.tp2-sw:after{content:\"\";position:absolute;left:20px;right:20px;bottom:0;height:1px;background:rgba(255,255,255,.82);z-index:3;pointer-events:none;transition:left .25s ease,right .25s ease}\n"
   # while a row is swiped (dragging or open on Listening) its two lines grow to the screen edges
   "body.tp2 main#main .agenda .ev.tp2-sw{transition:box-shadow .25s ease;box-shadow:0 -1px 0 transparent}\n"
   "body.tp2 main#main .agenda .ev.tp2-sw.tp2-open:after,body.tp2 main#main .agenda .ev.tp2-sw.tp2-drag:after{left:0;right:0}\n"
   "body.tp2 main#main .agenda .ev.tp2-sw.tp2-open,body.tp2 main#main .agenda .ev.tp2-sw.tp2-drag{box-shadow:0 -1px 0 rgba(255,255,255,.82)}",
 'mytables.html': "body .row{border-bottom-color:rgba(255,255,255,.82)}",
}
for name, rules in RULES.items():
    P = os.path.join(D, name)
    s = open(P, encoding='utf-8').read()
    s = re.sub(r'<style id="tc-rowlines">.*?</style>', '', s, flags=re.S)
    i = s.rfind('</body>'); assert i > 0
    css = '<style id="tc-rowlines">@media (max-width:640px){\n' + rules + '\n}</style>'
    open(P, 'w', encoding='utf-8').write(s[:i] + css + s[i:]); print('patched', name)
