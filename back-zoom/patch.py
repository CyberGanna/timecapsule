"""Tables page, "Tables people are asking for", on phones (Gabriele 2026-12-09):
"When I click on Back it, I search and select a host, it automatically zooms in ... I see the
pop up zoomed in." The host search field in an opened Back it card was 13.5px, and iOS Safari
zooms the page on any field under 16px and stays zoomed. Phones only (max-width 640px): every
field in the ideas row (.tci-f) is 16px. The Suggest a topic sheet keeps its own 17px rule.
Desktop unchanged.
Both buttons keep the label "Back it" (Gabriele 2026-12-09: "Just leave it with two back it for now").
Idempotent. ORDER after rebuilding agenda.html: after table-ideas/ and tables-phone-v2/, before fouc/.
  python3 back-zoom/patch.py
"""
import os, re
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'help', 'live-pages', 'agenda.html')
s = open(P, encoding='utf-8').read()
s = re.sub(r'<style id="tc-backzoom">.*?</style>', '', s, flags=re.S)
css = ('<style id="tc-backzoom">@media (max-width:640px){\n'
       '#tc-ideas .tci-f{font-size:16px}\n'
       '#tc-ideas .tci-c:not(.ask) input.tci-f{padding-top:9px;padding-bottom:9px}\n'
       # the 16px placeholder "Search people (optional)" was cut off in the narrow card: the hint is smaller, typed text stays 16px
       '#tc-ideas .tci-c:not(.ask) input.tci-f::placeholder{font-size:14px}\n'
       '}</style>')
i = s.rfind('</body>'); assert i > 0
open(P, 'w', encoding='utf-8').write(s[:i] + css + s[i:]); print('patched agenda.html')
