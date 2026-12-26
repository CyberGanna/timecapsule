"""Gabriele 2026-12-26, after the "Chair saved." note (seat-note-calm/): "Make it consistent with the others
tooltips or popups etc", then "Ok" to giving every page's short bottom note the same look.

Every short note at the bottom of a page (.toast, .bktoast, .e-toast) takes the look of the site's tip
bubbles: #2A3270, light text, soft shadow, teal action words. It was white with dark text.
Not touched: Admin, the old profile-options mock-ups, body.html sources.
Run after the other patches of a page, before lang-dormant/ and fouc/. Idempotent, marker "tc-notelook".
"""
import os, re, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS = '''<style id="tc-notelook">
.toast,.bktoast,.e-toast{background:#2A3270!important;color:#EEF1FF!important;box-shadow:0 12px 32px rgba(6,9,28,.5)}
.toast button,.toast .tundo,.bktoast button,.e-toast button,.toast a,.bktoast a,.e-toast a{color:#17C3C8!important}
</style>'''
HAS = re.compile(r'\.(toast|bktoast|e-toast)\{')
files = subprocess.check_output(['git', 'ls-files', '*.html'], cwd=ROOT, text=True).split()
for rel in files:
    if rel.startswith(('admin/', 'profile-options/')) or rel.endswith('body.html'): continue
    p = os.path.join(ROOT, rel); s = open(p, encoding='utf8').read()
    if not HAS.search(s) or '</body>' not in s: continue
    if 'tc-notelook' in s: print('already', rel); continue
    k = s.rfind('</body>'); s = s[:k] + CSS + s[k:]
    open(p, 'w', encoding='utf8').write(s); print(rel)
