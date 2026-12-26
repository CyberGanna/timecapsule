"""The photo picked at sign-up stays (Gabriele 2026-12-24: "it doesn't retain the picture I selected").
Every page with the product header shows it there (photo.js). Idempotent, updates its block in place.
Run after onboarding-2step/; before fouc/."""
import glob, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
B = '<script id="tc-myphoto">' + open(os.path.join(HERE, 'photo.js'), encoding='utf8').read() + '</script>'
SKIP = ('profile-options/', 'node_modules/', '.git/', 'landing/')
for f in sorted(glob.glob(os.path.join(ROOT, '**/*.html'), recursive=True)):
    rel = os.path.relpath(f, ROOT).replace(os.sep, '/')
    if rel.startswith(SKIP) or '/src/' in rel: continue
    s = t = open(f, encoding='utf8', errors='surrogateescape', newline='').read()
    if 'class="tch-me"' not in s or 'class="tch-mav"' not in s: continue
    a = s.find('<script id="tc-myphoto">')
    if a >= 0: s = s[:a] + B + s[s.index('</script>', a) + 9:]
    else:
        i = s.find('<script id="tc-coins-sync">')
        t0 = s.find('<template')
        if i < 0 or 0 <= t0 < i < s.find('</template>', t0): i = s.rfind('<header', 0, s.find('class="tch-me"'))  # My tables: that one sits in a pop-up's template
        assert i >= 0, rel
        s = s[:i] + B + s[i:]
    if s != t: open(f, 'w', encoding='utf8', errors='surrogateescape', newline='').write(s); print('patched', rel)
