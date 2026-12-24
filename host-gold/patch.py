"""Live Table colours: yellow means the host and nothing else (rule proposed by Claude after Gabriele asked
2026-12-21 "What's the rule with yellow notifications?" for the video conference; he answered "Ok").
- Stays yellow: the "You're hosting" / "Hosted by" tag, the outline of the host's picture, the host's
  On screen message (the box over the video, its bubble in the host's Chat, the "On screen now" line).
- Becomes teal, like every other unread or attention mark: the number on the Chat tab, the raised-hand
  badge and its queue number on a picture, your own hand button while your hand is up, and
  "Wants to speak" in the People tab.
Gold elsewhere on the site still means TimeCoins.
Idempotent, marker "tc-hostgold". Run after people-read/ and panel-type/, before lang-dormant/ and fouc/.
  python3 host-gold/patch.py
"""
import os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'live-table')
TAIL = '''<style id="tc-hostgold">html .tab b.q{background:#2CC5C9;color:#0B1430}
html .hand{background:rgba(44,197,201,.18);color:#2CC5C9}
html .hand .hn{background:#2CC5C9;color:#0B1430}
html .cb.up{background:rgba(44,197,201,.18);border-color:rgba(44,197,201,.55);color:#2CC5C9}
</style>'''
OLD = '''<small style="color:var(--gold)">'''
NEW = '''<small style="color:#2CC5C9">'''
for name in ('timecapsule-live-table.html', 'timecapsule-live-table-real.html'):
    P = os.path.join(R, name); t = open(P, encoding='utf-8').read()
    did = []
    if OLD in t: t = t.replace(OLD, NEW); did.append('hand label teal')
    if 'tc-hostgold' not in t:
        b = t.rindex('</body>'); t = t[:b] + TAIL + t[b:]; did.append('styles added')
    if did: open(P, 'w', encoding='utf-8').write(t)
    print(name, ', '.join(did) or 'already patched')
