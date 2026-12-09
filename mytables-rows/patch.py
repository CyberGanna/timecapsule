"""My tables on phones: every row has the same shape (Gabriele 2026-12-09, "Need to make this part on
mobile more tidy. Difference in buttons size etc make it messy").
Phones only (max-width 640px); desktop and tablet unchanged. Upcoming and Past rows alike.
- The details line ("5 guests · Not saved · 6 days left") gets the full width, so it no longer
  wraps beside the button.
- The main button sits on its own line under it, on the left edge, ONE size on every row
  (same width and height, label centred, no icon); colours keep their meaning
  (teal = something to do, gold = Rate and tip).
- The ... menu sits at the right end of that line, same place on every row.
- A tapped title no longer stays underlined on touch screens (hover style stuck after a tap).
Replaces the "button on the same line as the people line" layout of mytables-phone/patch.py (PR #133).
Idempotent. ORDER after a rebuild of My tables: my-tabs/, mytables-phone/, then this, before fouc/.
  python3 mytables-rows/patch.py
"""
import os, re
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'help', 'live-pages', 'mytables.html')
CSS = """<style id="tc-mtrows">@media (max-width:640px){
body .row{grid-template-columns:minmax(0,1fr);grid-template-areas:"t" "i" "p" "a"}
body .row{padding:14px 0 16px}
body .row .ppl{margin-top:8px}
body .row .ppl small{display:block;line-height:1.4}
body .row .act{justify-self:stretch;justify-content:space-between;margin:10px 0 0;gap:12px}
body .row .act .btn{min-width:196px;height:36px;padding:0 14px;justify-content:center;box-sizing:border-box}
body .row .act .btn svg{display:none}
body .row .act .more{width:36px;height:36px;margin:0 -9px 0 0}
}
@media (hover:none){.ei:hover h3{text-decoration:none}}</style>"""
s = open(P, encoding='utf-8').read()
s = re.sub(r'<style id="tc-mtrows">.*?</style>', '', s, flags=re.S)
i = s.rfind('</body>'); assert i > 0
assert 'id="tc-mtphone"' in s, 'run mytables-phone/patch.py first'
open(P, 'w', encoding='utf-8').write(s[:i] + CSS + s[i:]); print('patched mytables.html')
