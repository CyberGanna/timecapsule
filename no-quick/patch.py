"""Live Table Chat: no ready-made phrases for the host (Gabriele 2026-12-21: "Do we need the suggestions
phrases?" My answer: no. The host can type a line faster than reading a row of chips, they sound canned
when everyone gets the same words, and the row pushed the box down on phones.)
The row of quick phrases above the host's message box ("Let's give others a chance to speak", "Closing in
5 minutes", "You're up next" ...) is hidden. The code stays in the page, so removing this block brings it back.
Idempotent, marker "tc-noquick". Run before lang-dormant/ and fouc/.
  python3 no-quick/patch.py
"""
import os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'live-table')
TAIL = '''<style id="tc-noquick">html .panel .quick{display:none!important}</style>'''
for name in ('timecapsule-live-table.html', 'timecapsule-live-table-real.html'):
    P = os.path.join(R, name); t = open(P, encoding='utf-8').read()
    if 'tc-noquick' in t: print(name, 'already patched'); continue
    b = t.rindex('</body>'); open(P, 'w', encoding='utf-8').write(t[:b] + TAIL + t[b:]); print(name, 'patched')
