"""Live Table: the logo is a plain mark, not a link (Gabriele 2026-12-20: "In conference mode disable the
logo link to world. Trying to avoid clicking by mistake and leave the room.").
Everywhere else the logo still opens World (logo-world/). The way out of a table stays the back arrow and
"Leave table" / "End table". logo-world/patch_all_logos.py only matches <a class="tc-logo">, so it leaves this alone.
Idempotent. Run after logo-world/, before lang-dormant/ and fouc/.
  python3 live-logo/patch.py
"""
import os, re
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'live-table')
PAT = re.compile(r'<a class="tc-logo" href="[^"]*"(?: target="_top")?(?: aria-label="[^"]*")?>(.*?)</a>', re.S)
for name in ('timecapsule-live-table.html', 'timecapsule-live-table-real.html'):
    P = os.path.join(R, name); t = open(P, encoding='utf-8').read()
    u, n = PAT.subn(lambda m: '<span class="tc-logo" role="img" aria-label="TimeCapsule">' + m.group(1) + '</span>', t, count=1)
    if not n: print(name, 'already a plain mark' if '<span class="tc-logo"' in t else 'logo not found'); continue
    open(P, 'w', encoding='utf-8').write(u); print(name, 'logo link removed')
