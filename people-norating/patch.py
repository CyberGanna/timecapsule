"""People cards (Gabriele 2026-11-30): no star rating (cards show tables and TimeCoins, like the Profile), no "Best rated" sort,
and Follow uses the person-plus icon like the Profile instead of a bell. Idempotent. Usage: python3 people-norating/patch.py [files]"""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = sys.argv[1:] or ['help/live-pages/people.html', 'invite/pages/people.html']
ADD = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
       '<circle cx="10" cy="8" r="3.5"/><path d="M3.5 19.5c.8-3.4 3.4-5 6.5-5s5.7 1.6 6.5 5M19 8v6M16 11h6"/></svg>')
R = [('<span>★ <b>${u.r.toFixed(1)}</b></span>', ''),
     ('<option value="rating">Best rated</option>', ''),
     ('CHECK+"Following":BELL+"Follow', 'CHECK+"Following":FADD+"Follow'),
     ('const CHECK=', "const FADD='" + ADD + "';const CHECK=")]
for rel in FILES:
    p = os.path.join(ROOT, rel); s = o = open(p, encoding='utf8').read()
    for a, b in R:
        if a == 'const CHECK=' and 'const FADD=' in s: continue
        s = s.replace(a, b)
    open(p, 'w', encoding='utf8').write(s); print('patched' if s != o else 'unchanged', rel)
