"""Live Table on phones (bug review 2026-12-14, item 18): notes such as "Now viewing as Gregory, the host"
sat on top of the "End table" / "Leave table" button. On phones they now show below the top bar.
Idempotent, marker "tc-bugtoast". Run after the toast patches, before fouc/.
  python3 bug-review/patch_live.py
"""
import os
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'live-table', 'timecapsule-live-table.html')
t = open(P, encoding='utf-8').read()
if 'tc-bugtoast' in t: print('live table: already patched')
else:
    s = '<style id="tc-bugtoast">@media(max-width:640px){.toast{top:auto!important;bottom:84px!important;max-width:calc(100vw - 32px);text-align:center}}</style>'
    b = t.rindex('</body>'); open(P, 'w', encoding='utf-8').write(t[:b] + s + t[b:]); print('live table: phone notes clear the top bar')
