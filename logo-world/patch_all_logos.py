"""Gabriele 2026-12-01: the TimeCapsule logo always opens World, on every page and in every
place it appears: the header (patch.py), the footer logo (tcf-logo), the Live Table logo
(tc-logo) and the Trust meter logo. Pages before sign-in (landing, sign-in, onboarding),
Admin and the video test keep their own targets. Idempotent.
Re-run after rebuilding any page. Usage: python3 logo-world/patch_all_logos.py [files]"""
import os, re, sys, subprocess, posixpath
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = ('landing/', 'auth/', 'onboarding/', 'admin/', 'video-test/', 'help/footer.html')
files = sys.argv[1:] or subprocess.run(['git', 'ls-files', '*.html'], cwd=ROOT, capture_output=True, text=True).stdout.split()
PAT = re.compile(r'(<a class="(?:tcf-logo|tc-logo)" href=")([^"]*)(")|(<a class="logo" href=")([^"]*)("(?= target="_top"))')
for rel in files:
    if rel.startswith(SKIP): continue
    p = os.path.join(ROOT, rel); s = open(p, encoding='utf8').read()
    world = posixpath.relpath('world/timecapsule-world.html', posixpath.dirname(rel))
    def fix(m):
        if m.group(1): return m.group(1) + world + m.group(3)
        return m.group(4) + world + m.group(6)
    t = PAT.sub(fix, s)
    if t != s:
        open(p, 'w', encoding='utf8').write(t); print('patched', rel)
