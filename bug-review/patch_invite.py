"""Invite page (bug review 2026-12-14, items 10, 11, 12).
- "Join a table" lists tables that are on the Tables page (tomorrow and Thursday), not invented ones.
- Copy only copies: it no longer adds an "Invite sent" row or uses one of the ten weekly invites.
- Prototype tabs: the mock "Invite" button is teal (colour rule), and the rule text no longer mentions the removed circle of chairs.
Idempotent, marker "tc-buginvite". Run after invite-simple/patch.py, before fouc/.
  python3 bug-review/patch_invite.py
"""
import os
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'invite', 'timecapsule-invite.html')
t = open(P, encoding='utf-8').read()
def sub(t, old, new, n=1):
    assert t.count(old) == n, (t.count(old), old[:90])
    return t.replace(old, new)
if 'tc-buginvite' in t: print('invite: already patched')
else:
    t = sub(t, "{id:'fw',t:'Is free will an illusion?',top:'Philosophy',c:'#F29BD0',when:'Today · 19:00',by:'Hosted by Gregory',left:'3 chairs left'}",
               "/*tc-buginvite: the same tables as the Tables page*/{id:'fw',t:'Small homes, big lives',top:'Home',c:'#5FE0DE',when:'Tomorrow · 19:00',by:'Hosted by Yuki',left:'6 chairs free'}")
    t = sub(t, "{id:'sc',t:'Slow cities, small homes',top:'Cities',c:'#17C3C8',when:'Tomorrow · 18:30',by:'Hosted by Lena',left:'5 chairs left'}",
               "{id:'sc',t:'Can we still disagree without hating each other?',top:'Society',c:'#FFD166',when:'Tomorrow · 20:00',by:'Hosted by Lena',left:'5 chairs free'}")
    t = sub(t, "{id:'em',t:'The ethics of remembering',top:'History',c:'#F2C14E',when:'Thu · 20:00',by:'Hosted by Ruth',left:'2 chairs left'}",
               "{id:'em',t:'Happiness at work, with Camus',top:'Philosophy',c:'#F29BD0',when:'Thu · 19:00',by:'Hosted by Priya',left:'3 chairs free'}")
    t = sub(t, "{n:'Kofi',s:'j',d:'The ethics of remembering · Thu 20:00'}", "{n:'Kofi',s:'j',d:'Happiness at work, with Camus · Thu 19:00'}")
    t = sub(t, "{n:'Ruth',s:'s',d:'Slow cities, small homes · Tomorrow',rem:0}", "{n:'Ruth',s:'s',d:'Small homes, big lives · Tomorrow',rem:0}")
    t = sub(t, "catch(_){}sent('Link copied. Paste it wherever you talk.');return}", "catch(_){}toast('Link copied. Paste it wherever you talk.');return}")
    t = sub(t, "navigator.clipboard.writeText('https://'+$('#url').textContent)}catch(_){}toast(", "navigator.clipboard.writeText('https://'+$('#url').textContent).catch(function(){})}catch(_){}toast(")
    t = sub(t, 'The circle of ten chairs is only on your own page.', 'Your list of invites is only on your own page.')
    t = sub(t, '.rt .nx span.b{flex:none;height:32px;padding:0 12px;border-radius:9px;background:var(--violet);color:#fff;', '.rt .nx span.b{flex:none;height:32px;padding:0 12px;border-radius:9px;background:var(--lamp,#17C3C8);color:var(--lamp-ink,#0E1430);')
    open(P, 'w', encoding='utf-8').write(t); print('invite: real tables, Copy only copies, prototype tabs tidied')
