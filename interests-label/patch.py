"""Gabriele 2026-11-30: (1) the "Talks about" label becomes "Interests" everywhere (profile, edit profile, person panels),
IT Interessi / ES Intereses / EL Ενδιαφέροντα; (2) Edit profile backdrop thumbnails crop the thin strip at the top of
the photo backdrops (Alps, Alpenglow, Sea sunset...). Idempotent. Usage: python3 interests-label/patch.py [files]"""
import os, sys, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
FILES = sys.argv[1:] or subprocess.run(['grep', '-rlI', '>Talks about</h', '.', '--exclude-dir=.git',
        '--exclude-dir=profile-options', '--exclude-dir=interests-label'],capture_output=True).stdout.decode().split()
FILES += [f for f in ['profile/timecapsule-profile.html', 'profile/timecapsule-profile-v2.html',
          'help/live-pages/profile.html', 'invite/pages/profile.html'] if f not in FILES]
ENTRY = '"Interests":["Interessi","Intereses","Ενδιαφέροντα"],'
CSS = '<style id="tc-bdthumb">[data-bd]>i[class^="bd-"]{background-size:auto 122%!important;background-position:center 50%!important}</style>'
for rel in FILES:
    p = os.path.join(ROOT, rel); s = o = open(p, encoding='utf8').read()
    s = s.replace('>Talks about</h', '>Interests</h')
    if 'window.TCI18N_DICT={' in s and '"Interests":[' not in s:
        s = s.replace('window.TCI18N_DICT={', 'window.TCI18N_DICT={' + ENTRY, 1)
    if 'data-bd=' in s and 'id="tc-bdthumb"' not in s and '</head>' in s:
        s = s.replace('</head>', CSS + '</head>', 1)
    if s != o: open(p, 'w', encoding='utf8').write(s); print('patched', rel)
    else: print('unchanged', rel)
d = open('i18n/dict-el.txt', encoding='utf8').read()
if '\nInterests|' not in d: open('i18n/dict-el.txt', 'a', encoding='utf8').write('Interests|Ενδιαφέροντα\n')
