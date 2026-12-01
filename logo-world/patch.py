"""Gabriele 2026-11-30: the header bar is calmer. The logo opens World; the World link leaves the
desktop bar (Tables, Conversations, People stay). Phone page menus keep World. Idempotent, marker "tc-logo-world".
Re-run after rebuilding any page with the shared header. Usage: python3 logo-world/patch.py [files]"""
import os, re, sys, subprocess, posixpath
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
files = sys.argv[1:] or subprocess.run(['git', 'grep', '-l', 'class="tch-logo"', '--', '*.html'], cwd=ROOT,
                                       capture_output=True, text=True).stdout.split()
NAVW = re.compile(r'(<nav class="tch-nav"[^>]*>(?:(?!</nav>).)*?)<a href="([^"]*)" target="_top"(?: aria-current="page")?>World</a>', re.S)
LOGO = re.compile(r'<a class="tch-logo" href="[^"]*"([^>]*?)aria-label="[^"]*"')
for rel in files:
    p = os.path.join(ROOT, rel); s = open(p, encoding='utf8').read()
    m = NAVW.search(s)
    if 'tc-logo-world' in s:
        if m:  # v2: World links with any href
            s = s[:m.start()] + m.group(1) + s[m.end():]; open(p, 'w', encoding='utf8').write(s); print('v2', rel)
        else: print('unchanged', rel)
        continue
    if m:
        href = m.group(2); s = s[:m.start()] + m.group(1) + s[m.end():]
    if not m or 'claude.ai' in href:
        href = posixpath.relpath('world/timecapsule-world.html', posixpath.dirname(rel))
    s, n = LOGO.subn(lambda x: '<a class="tch-logo" href="%s"%sdata-tc-logo-world aria-label="TimeCapsule, World"' % (href, x.group(1)), s, count=1)
    if not n: print('no logo', rel); continue
    s = s.replace('data-tc-logo-world', 'data-tc-logo-world="1"', 1).replace('<a class="tch-logo"', '<!--tc-logo-world--><a class="tch-logo"', 1)
    open(p, 'w', encoding='utf8').write(s); print('patched', rel, href)
