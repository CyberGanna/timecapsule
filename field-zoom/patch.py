"""iPhones: a page must not stay zoomed in after typing (Gabriele 2026-12-24: "When I send a message to host
on mobile, after I click send it brings me back to conference zoomed in").
iOS zooms the page when a field with letters under 16px gets the cursor, and never zooms back.
Two parts:
1. Live Table: the message to the host and the report box have 16px letters on phones.
2. Every page of the product (not the sample emails, slides and old mock-ups): on iPhone and iPad only, the viewport says maximum-scale=1. That switches off the zoom on
   fields; iOS lets people keep zooming with two fingers anyway. Android would lose that, so it is left alone.
The old long home page (landing/timecapsule-home.html) is frozen and not touched.
Idempotent. ORDER: after everything else on a rebuilt page, before fouc/.
  python3 field-zoom/patch.py [files...]
"""
import os, re, subprocess, sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
SKIP = re.compile(r'(^|/)(body\.html|world-base\.html|timecapsule-signin-src\.html|timecapsule-home\.html|timecapsule-landing-artifact\.html)$|/src/|^(emails|presentations|journey|conv-calm|edge-states|profile-options|table-ideas|thanks-card|thanks-mock|video-test)/|guides-live|^index')
JS = ('<script id="tc-fieldzoom">(function(){if(!/iPhone|iPad|iPod/.test(navigator.userAgent)&&!(navigator.platform==="MacIntel"&&navigator.maxTouchPoints>1))return;'
      'function f(){var m=document.querySelector(\'meta[name="viewport"]\');if(m&&!/maximum-scale/.test(m.content))m.content+=", maximum-scale=1"}'
      'f();document.addEventListener("DOMContentLoaded",f)})()</script>')
CSS = '<style id="tc-fieldzoom-css">@media (max-width:900px){#lform textarea#lq,textarea#why,select#to{font-size:16px!important}}</style>'
files = sys.argv[1:] or [f for f in subprocess.run(['git', 'grep', '-l', '-E', 'name="?viewport', '--', '*.html'], capture_output=True, text=True).stdout.split() if not SKIP.search(f)]
n = 0
for f in files:
    s = o = open(f, encoding='utf-8').read()
    s = re.sub(r'<script id="tc-fieldzoom">.*?</script>', '', s, flags=re.S)
    s = re.sub(r'<style id="tc-fieldzoom-css">.*?</style>', '', s, flags=re.S)
    m = re.search(r'<meta name="?viewport"?[^>]*>', s)
    if not m: continue
    s = s[:m.end()] + JS + s[m.end():]
    if f.startswith('live-table/'):
        i = s.rfind('</body>'); i = i if i > 0 else len(s)
        s = s[:i] + CSS + s[i:]
    if s != o: open(f, 'w', encoding='utf-8').write(s); n += 1
print('patched', n, 'of', len(files))
