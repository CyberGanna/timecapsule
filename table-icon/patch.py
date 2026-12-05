"""One table icon everywhere (Gabriele 2026-12-05): the old table icon (ring with four small dots) is
replaced by the bottom bar's Tables icon (bottom-nav v5: round table with four chair arcs). Covers the
"Invite to a table" button in the Chats message box and the "seat" icon in the shared icon sets.
Idempotent. Usage: python3 table-icon/patch.py [files]  (default: every page that still has the old icon,
except the old profile-options/ mock-ups)"""
import os, re, sys, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD = '<circle cx="12" cy="12" r="4.5"/><circle cx="12" cy="3.5" r="1.6"/><circle cx="20.5" cy="12" r="1.6"/><circle cx="12" cy="20.5" r="1.6"/><circle cx="3.5" cy="12" r="1.6"/>'
NEW = '<circle cx="12" cy="12" r="4.4"/><path d="M8.34 5.11A7.8 7.8 0 0 1 15.66 5.11M18.89 8.34A7.8 7.8 0 0 1 18.89 15.66M15.66 18.89A7.8 7.8 0 0 1 8.34 18.89M5.11 15.66A7.8 7.8 0 0 1 5.11 8.34"/>'
D = '(?:<circle cx="(?:12|20.5|3.5)" cy="(?:3.5|12|20.5)" r="1.6"/>){4}'
RX = re.compile('<circle cx="12" cy="12" r="4(?:.5)?"/>' + D)  # the old icon, dots in any order
FILES = sys.argv[1:] or [f for f in subprocess.run(['git', 'grep', '-lF', '<circle cx="12" cy="3.5" r="1.6"/>', '--', '*.html'], cwd=ROOT, capture_output=True, text=True).stdout.split() if not f.startswith('profile-options/')]
for rel in FILES:
    p = os.path.join(ROOT, rel); s = open(p, encoding='utf8').read()
    t = RX.sub(NEW, s.replace(OLD, NEW))
    if t != s: open(p, 'w', encoding='utf8').write(t); print('patched', rel)
