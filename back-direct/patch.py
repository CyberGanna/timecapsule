"""Tables page, "Tables people are asking for": backing a table takes two steps
(Gabriele 2026-12-09: "First back it. Then back it with 5,10,20. And that's it.").
Tap Back it, choose 5, 10 or 20, tap Back it: the coins are pledged at once. The
"You are pledging N TimeCoins" Cancel / OK pop-up no longer opens for Back it.
The card then shows "You backed it" and "Take them back", so it can still be undone.
Suggest a topic keeps its pop-up (not asked). All screen sizes.
Idempotent. ORDER after rebuilding agenda.html: after table-ideas/, before fouc/.
  python3 back-direct/patch.py
"""
import os, re
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'help', 'live-pages', 'agenda.html')
# the Back it branch (not the Suggest one): confirmPledge(()=>{const x=IDEAS[open]; ... });return}
RX = re.compile(r'confirmPledge\(\(\)=>(\{const x=IDEAS\[open\];.*?say\("Backed\.[^"]*"\)\})\);return\}')
s = open(P, encoding='utf-8').read()
if '/*tc-backdirect*/' not in s:
    s, n = RX.subn(lambda m: '/*tc-backdirect*/' + m.group(1) + 'return}', s)
    assert n == 1, n
    open(P, 'w', encoding='utf-8').write(s)
print('patched agenda.html')
