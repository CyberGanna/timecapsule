"""Tables page, "Tables people are asking for", on phones (Gabriele 2026-12-09):
1. "When I click on Back it, I search and select a host, it automatically zooms in ... I see the
   pop up zoomed in." The host search field in an opened Back it card was 13.5px, and iOS Safari
   zooms the page on any field under 16px and stays zoomed. Phones only (max-width 640px): every
   field in the ideas row (.tci-f) is 16px. The Suggest a topic sheet keeps its own 17px rule.
   Desktop unchanged.
2. "Is it ok that the button says twice Back it?" The button inside the opened card (the one that
   leads to the "You are pledging N TimeCoins" pop-up) now says "Pledge" (IT Impegna, ES
   Compromete; Greek paused). The first button on the card stays "Back it". All screen sizes.
Idempotent. ORDER after rebuilding agenda.html: after table-ideas/ and tables-phone-v2/, before fouc/.
  python3 back-zoom/patch.py
"""
import os, re
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'help', 'live-pages', 'agenda.html')
LABEL = 'Pledge'
TR = '"%s":["Impegna","Compromete"],' % LABEL
s = open(P, encoding='utf-8').read()

# 1. 16px fields on phones
s = re.sub(r'<style id="tc-backzoom">.*?</style>', '', s, flags=re.S)
css = ('<style id="tc-backzoom">@media (max-width:640px){\n'
       '#tc-ideas .tci-f{font-size:16px}\n'
       '#tc-ideas .tci-c:not(.ask) input.tci-f{padding-top:9px;padding-bottom:9px}\n'
       '}</style>')
i = s.rfind('</body>'); assert i > 0
s = s[:i] + css + s[i:]

# 2. second button label
old = '${asking?"Suggest":"Back it"}</button>'
new = '${asking?"Suggest":"%s"}</button>' % LABEL
if new not in s:
    assert s.count(old) == 1, s.count(old)
    s = s.replace(old, new)
if TR not in s:
    k = '"Back it":['
    assert s.count(k) >= 1
    s = s.replace(k, TR + k)
open(P, 'w', encoding='utf-8').write(s); print('patched agenda.html')
