"""Phones: tapping − or + on the tip screen twice quickly zoomed the page
(Gabriele 2026-12-21: "when I click on the - or + more than once it zooms in").
That is the browser's double-tap zoom. touch-action:manipulation switches it off on
everything tappable and on the whole − N + group (.ctr); scrolling and pinch zoom stay.
The same rule is in the site-wide base style (functions/_middleware.js), which covers
every page that has a <head> tag. This patch puts it inside the pages that hold the tip
steppers, because My tables has no <head> tag for the middleware to use.
Idempotent. Re-run after rebuilding these pages, before fouc/.
  python3 tap-zoom/patch.py
"""
import os, re
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
CSS = ('<style id="tc-tapzoom">button,a,label,select,summary,[role=button],.ctr'
       '{touch-action:manipulation}</style>')
for f in ('rate-tip/timecapsule-rate-tip.html', 'help/live-pages/mytables.html',
          'invite/pages/mytables.html'):
    p = os.path.join(R, f)
    s = open(p, encoding='utf-8').read()
    s = re.sub(r'<style id="tc-tapzoom">.*?</style>', '', s, flags=re.S)
    i = s.rfind('</body>')
    if i < 0: i = len(s)
    open(p, 'w', encoding='utf-8').write(s[:i] + CSS + s[i:]); print('patched', f)
