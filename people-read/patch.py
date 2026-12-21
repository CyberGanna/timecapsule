"""Live Table, People tab: easier to read (Gabriele 2026-12-21: "Increase size of fonts. Listening might be
confused with people that are listening in. Trusted label just the logo.").
- Larger text: names 16px (17px on phones), the line under the name 14px (15px), the count line 14px; faces 40px.
- No "Listening" under a name: a person who is simply at the table has no second line. "Listening" is kept
  for listeners (people who listen in without a chair). Host, Speaking, Muted and Wants to speak stay.
- Trusted is the shield alone in this list (the word stays as its tooltip). Elsewhere the badge is unchanged.
The same label is removed in live-real.js. Idempotent, marker "tc-ppread".
- Same day, on a picture of the panel's top ("Also here increase fonts"): tab names 15px with a 12px count,
  the "haven't spoken yet" line 14px (15px on phones). Marker "tc-panelread".
Run after people-mic-cam/, people-tips/, people-chat/, people-cam-off/, before lang-dormant/ and fouc/.
  python3 people-read/patch.py
"""
import os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'live-table')
OLD = """:'<small>Listening</small>';"""
NEW = """:'';"""
TAIL = '''<style id="tc-ppread">.pp{gap:12px;padding:11px 0}
.pp .a{width:40px;height:40px}
.pp .i div{font-size:16px;line-height:1.3}
.pp .i small{font-size:14px;line-height:1.3}
.phead,#pphead{font-size:14px}
.pp .tchip{padding:2px 3px;margin-left:6px;margin-right:0;vertical-align:-3px;box-shadow:none}
.pp .tchip em{display:none}
.pp .tchip svg{width:14px;height:14px}
@media (max-width:640px){.pp .i div{font-size:17px}.pp .i small{font-size:15px}.phead,#pphead{font-size:15px}}</style>'''
TAIL2 = '''<style id="tc-panelread">html .tab{font-size:15px;height:40px}
html .tab b{min-width:20px;height:20px;border-radius:10px;font-size:12px}
html .tc-bal{font-size:14px}
@media (max-width:640px){html .tab{font-size:15px}html .tc-bal{font-size:15px}}</style>'''
for name in ('timecapsule-live-table.html', 'timecapsule-live-table-real.html'):
    P = os.path.join(R, name); t = open(P, encoding='utf-8').read(); did = []
    if OLD in t: t = t.replace(OLD, NEW); did.append('label removed')
    if 'tc-ppread' not in t:
        b = t.rindex('</body>'); t = t[:b] + TAIL + t[b:]; did.append('styles added')
    if 'tc-panelread' not in t:
        b = t.rindex('</body>'); t = t[:b] + TAIL2 + t[b:]; did.append('panel styles added')
    if did: open(P, 'w', encoding='utf-8').write(t)
    print(name, ', '.join(did) or 'already patched')
