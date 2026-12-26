"""Live Table side panel: Chat and Notes use the same two type sizes as the People tab
(Gabriele 2026-12-21: "Use consistent type size in chat too.").
Two sizes only, everywhere in the panel:
- main text 16px (17px on phones): messages, notes, names, what you type;
- small text 14px (15px on phones): who a message is to and when, the To menu, quick replies, hints,
  the top line, Export notes, empty states.
Idempotent, marker "tc-paneltype". Run after people-read/ and private-chat/, before lang-dormant/ and fouc/.
  python3 panel-type/patch.py
"""
import os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'live-table')
TAIL = '''<style id="tc-paneltype">.panel{--tc-t1:16px;--tc-t2:14px}
@media (max-width:640px){.panel{--tc-t1:17px;--tc-t2:15px}}
html .panel .bub,html .panel .nb p,html .panel .inrow input,html .panel .inrow textarea,html .panel .pvbar .pvi{font-size:var(--tc-t1)}
html .panel .bub small,html .panel .bub .qfrom,html .panel .nb .nt,html .panel .compose .to,html .panel .compose .to select,html .panel .quick button,html .panel .oshint,html .panel .empty,html .panel .phead,html .panel .phead .link,html .panel .pvbar .pvi small,html .panel .pvbar .pvback,html .panel .undo,html .panel .nundo{font-size:var(--tc-t2)}
html .panel .bub small{opacity:.85}
html .panel .quick button{padding:7px 12px}</style>'''
for name in ('timecapsule-live-table.html', 'timecapsule-live-table-real.html'):
    P = os.path.join(R, name); t = open(P, encoding='utf-8').read()
    if 'tc-paneltype' in t: print(name, 'already patched'); continue
    b = t.rindex('</body>'); open(P, 'w', encoding='utf-8').write(t[:b] + TAIL + t[b:]); print(name, 'patched')
