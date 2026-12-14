"""Stop the flash of unstyled content on refresh (Gabriele 2026-11-30).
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
OLD='<style id="tc-fouc">html.tc-ld body{visibility:hidden}</style>'
def gate(f):
    # v2 (2026-11-30): paint the page colour while hidden, so there is no white frame between pages
    bg='#03050D' if re.search(r'(world|landing)',f) else '#1B2144'
    return '<style id="tc-fouc">html.tc-ld{background:%s}html.tc-ld body{visibility:hidden}</style>'%bg
for f in files:
    s=open(f).read()
    if OLD in s:
        s=s.replace(OLD,gate(f),1); open(f,'w').write(s); print('v2',f); continue
    if 'id="tc-fouc"' in s: continue
    m=re.search(r'<head(\s[^>]*)?>',s,re.I) if s.lstrip()[:9].lower()=='<!doctype' else None
    G=GATE.replace(OLD,gate(f))
    s=s[:m.end()]+G+s[m.end():] if m else G+s
    open(f,'w').write(s); print('patched',f)
