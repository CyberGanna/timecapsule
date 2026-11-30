"""Stop the flash of unstyled content on refresh (Karim 2026-11-30).
Patched pages carry their late styles at the end of a large file, so a browser can paint
a few frames before those styles arrive (huge black headset icons, bare buttons).
This hides the page until the whole file is parsed (DOMContentLoaded), 3 s fallback.
Idempotent. Usage: python3 fouc/patch.py [files...]; default = every served page using tc-i18n."""
import sys,subprocess,re
GATE=('<style id="tc-fouc">html.tc-ld body{visibility:hidden}</style>'
      '<script id="tc-fouc-js">(function(d){d.classList.add("tc-ld");function s(){d.classList.remove("tc-ld")}'
      'document.addEventListener("DOMContentLoaded",s);setTimeout(s,3000)})(document.documentElement)</script>')
SKIP=re.compile(r'(^|/)(body\.html|world-base\.html|timecapsule-signin-src\.html)$|/src/')
files=sys.argv[1:] or [f for f in subprocess.run(['git','grep','-l','TCI18N','--','*.html'],capture_output=True,text=True).stdout.split() if not SKIP.search(f)]
for f in files:
    s=open(f).read()
    if 'id="tc-fouc"' in s: continue
    m=re.search(r'<head(\s[^>]*)?>',s,re.I) if s.lstrip()[:9].lower()=='<!doctype' else None
    s=s[:m.end()]+GATE+s[m.end():] if m else GATE+s
    open(f,'w').write(s); print('patched',f)
