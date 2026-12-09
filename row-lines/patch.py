"""Tables page and My tables on phones: the lines between tables are slightly whiter, so each table
reads as its own row (Gabriele 2026-12-09, "make the lines between tables more visible on mobile.
Try slightly whiter", then "Also on my tables").
Phones only (max-width 640px); desktop and tablet unchanged. Colour only: #3A4175 -> #FFFFFF,
half a pixel thick (Gabriele: "A bit thinner lines"; a hairline on phone screens), same position.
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
 'agenda.html':
   # every line is drawn as a half-pixel strip inside its row (borders kept but transparent, so nothing moves)
   "body main#main .agenda{position:relative;border-top-color:transparent}\n"
   "body main#main .agenda:before{content:\"\";position:absolute;left:0;right:0;top:-1px;height:1px;transform:scaleY(.5);background:#FFFFFF;pointer-events:none}\n"
   "body main#main .agenda .ev{position:relative;border-bottom-color:transparent}\n"
   "body main#main .agenda .ev:after{content:\"\";position:absolute;left:0;right:0;bottom:-1px;height:1px;transform:scaleY(.5);background:#FFFFFF;z-index:3;pointer-events:none;transition:left .25s ease,right .25s ease}\n"
   # swipe-to-listen rows run edge to edge: keep their line inside the page margins
   "body.tp2 main#main .agenda .ev.tp2-sw:after{left:20px;right:20px;bottom:0}\n"
   # while a row is swiped (dragging or open on Listening) the line under it and the line above it
   # (the row before's line) grow to the screen edges
   "body.tp2 main#main .agenda .ev.tp2-sw.tp2-open:after,body.tp2 main#main .agenda .ev.tp2-sw.tp2-drag:after,"
   "body.tp2 main#main .agenda .ev.tp2-sw:has(+ .ev.tp2-open):after,body.tp2 main#main .agenda .ev.tp2-sw:has(+ .ev.tp2-drag):after{left:0;right:0}\n"
   "body.tp2 main#main .agenda .ev:not(.tp2-sw):has(+ .ev.tp2-open):after,body.tp2 main#main .agenda .ev:not(.tp2-sw):has(+ .ev.tp2-drag):after{left:-20px;right:-20px}",
 'mytables.html': "body .row{position:relative;border-bottom-color:transparent}\n"
   "body .row:after{content:\"\";position:absolute;left:0;right:0;bottom:-1px;height:1px;transform:scaleY(.5);background:#FFFFFF;pointer-events:none}",
}
for name, rules in RULES.items():
    P = os.path.join(D, name)
    s = open(P, encoding='utf-8').read()
    s = re.sub(r'<style id="tc-rowlines">.*?</style>', '', s, flags=re.S)
    i = s.rfind('</body>'); assert i > 0
    css = '<style id="tc-rowlines">@media (max-width:640px){\n' + rules + '\n}</style>'
    open(P, 'w', encoding='utf-8').write(s[:i] + css + s[i:]); print('patched', name)
