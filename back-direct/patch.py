"""Tables page, "Tables people are asking for": backing a table takes two steps
(Gabriele 2026-12-09: "First back it. Then back it with 5,10,20. And that's it.").
Tap Back it, choose 5, 10 or 20, tap Back it: the coins are pledged at once. The
"You are pledging N TimeCoins" Cancel / OK pop-up no longer opens for Back it.
The card then shows "You backed it" and "Take them back", so it can still be undone.
Suggest a topic keeps its pop-up (not asked). All screen sizes.
Idempotent. ORDER after rebuilding agenda.html: after table-ideas/, before fouc/.
  python3 back-direct/patch.py
"""
import os
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'help', 'live-pages', 'agenda.html')
BODY = '{const x=IDEAS[open];if(x){x.backed=amt;x.host=host;x.n++}open=-1;paint();say("Backed. Your coins are on hold until the table happens.")}'
old = 'confirmPledge(()=>' + BODY + ');return}'
new = '/*tc-backdirect*/' + BODY + 'return}'
s = open(P, encoding='utf-8').read()
if new not in s:
    assert s.count(old) == 1, s.count(old)
    s = s.replace(old, new)
    open(P, 'w', encoding='utf-8').write(s)
print('patched agenda.html')
