# Gabriele 2026-11-30: the globe button on the landing (signed out) and World (signed in)
# says just "Join" instead of "Join the conversation". Translations reuse the existing
# "Join" entry (IT Entra, ES Unirse, EL Μπες). Re-run after rebuilding World or the landing.
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ['world/timecapsule-world.html', 'landing/world-base.html', 'landing/timecapsule-landing.html',
         'landing/timecapsule-landing-artifact.html', 'help/live-pages/world.html', 'invite/pages/world.html',
         'landing/build.py', 'landing/patch_viewas.py']
OLD = 'Join the conversation <span aria-hidden="true">'
NEW = 'Join <span aria-hidden="true">'
for rel in FILES:
    p = os.path.join(ROOT, rel)
    if not os.path.exists(p): continue
    s = open(p, encoding='utf-8').read()
    n = s.count(OLD)
    if n:
        open(p, 'w', encoding='utf-8').write(s.replace(OLD, NEW)); print(rel, n)
