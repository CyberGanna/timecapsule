# Makes the gold "● 42 TimeCoins" line at the top of the avatar menu a link to the TimeCoins page,
# on every page with the header. Same look (gold, small), just clickable; underline on hover.
# Run after rebuilding any page with the avatar menu: python3 menu/patch_coins_link.py
import os, glob, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TARGET = 'timecoins/timecapsule-timecoins.html'
OLD = '<small>● 42 TimeCoins</small>'
SKIP = ('profile-options/', 'node_modules/', '.git/')
CSS = ('<style id="tc-coins-link">#tch .tch-who small a.tch-coins,.tch-who small a.tch-coins{display:inline;min-height:0;padding:0;border-radius:0;'
       'font-size:inherit;line-height:inherit;color:var(--tch-gold,#E8C468)!important;background:none!important;box-shadow:none;text-decoration:none}'
       '#tch .tch-who small a.tch-coins:hover,#tch .tch-who small a.tch-coins:focus-visible{text-decoration:underline;text-underline-offset:3px}</style>')
changed = []
for f in glob.glob(os.path.join(ROOT, '**/*.html'), recursive=True):
    rel = os.path.relpath(f, ROOT).replace(os.sep, '/')
    if rel.startswith(SKIP):
        continue
    s = open(f, encoding='utf8').read(); o = s
    if OLD in s and 'class="tch-who"' in s:
        href = os.path.relpath(os.path.join(ROOT, TARGET), os.path.dirname(f)).replace(os.sep, '/')
        s = s.replace(OLD, '<small><a class="tch-coins" href="%s" target="_top">● 42 TimeCoins</a></small>' % href)
    if 'id="tc-coins-link"' in s:
        s = re.sub(r'<style id="tc-coins-link">.*?</style>', lambda m: CSS, s, count=1, flags=re.S)
    elif s != o:
        i = s.find('</head>')
        s = s[:i] + CSS + s[i:] if i >= 0 else CSS + s
    if s != o:
        open(f, 'w', encoding='utf8').write(s); changed.append(rel)
print(len(changed), 'files'); print('\n'.join(sorted(changed)))
