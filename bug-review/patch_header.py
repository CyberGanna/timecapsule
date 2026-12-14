"""Top bar fixes on every page that has it (bug review 2026-12-14, items 2, 7, 13).
- 641 to 860px wide (iPad portrait): the bar was about 50px too wide, the avatar was cut off and the page
  scrolled sideways. Now: tighter spacing, "Host a table" becomes its "+" square, and under 721px the wordmark goes.
- One search placeholder on general pages: "Search tables, people, topics" (My tables, My conversations and
  People keep their own).
- Tables page: the header avatar is the drawn one, like every other page.
Idempotent, marker "tc-hdr-tablet". Re-run after rebuilding any page with the header, before fouc/.
  python3 bug-review/patch_header.py
"""
import os, subprocess
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
CSS = ('<style id="tc-hdr-tablet">@media (min-width:641px) and (max-width:860px){#tch .tch-bar{padding-left:16px;padding-right:16px}#tch .tch-logo{margin-right:8px}'
       '#tch .tch-nav{gap:16px}#tch .tch-create{width:38px;padding:0;justify-content:center;margin-left:2px}#tch .tch-create .tch-tx2{display:none}}'
       '@media (min-width:641px) and (max-width:720px){#tch .tch-logo .tch-wm{display:none}}</style>')
NEW = 'Search tables, people, topics'
DIC = ('<script id="tc-hdr-search">(function(D,N){if(D)for(var k in N)if(!(k in D))D[k]=N[k]})(window.TCI18N_DICT,'
       '{"Search tables, people, topics":["Cerca tavoli, persone, temi","Buscar mesas, personas, temas","Αναζήτηση τραπεζιών, ανθρώπων, θεμάτων"]});</script>')
files = subprocess.run(['git', 'ls-files', '*.html'], cwd=ROOT, capture_output=True, text=True).stdout.split()
n = 0
for f in files:
    if 'mockup' in f: continue
    p = os.path.join(ROOT, f); t = open(p, encoding='utf-8').read()
    if '<header id="tch"' not in t or 'tc-hdr-tablet' in t: continue
    t = t.replace('<header id="tch"', CSS + '<header id="tch"', 1)
    k = 0
    for old in ('placeholder="Search a topic, a question, a host"', 'placeholder="Search tables"'):
        k += t.count(old); t = t.replace(old, 'placeholder="%s"' % NEW)
    if k and ('"%s":' % NEW) not in t and ('"%s" :' % NEW) not in t:
        b = t.rfind('</body>'); t = (t[:b] + DIC + t[b:]) if b >= 0 else t + DIC
    if f.endswith('help/live-pages/agenda.html'):
        old = 'document.getElementById("me").innerHTML=av("You")'
        if old in t: t = t.replace(old, 'document.getElementById("me").innerHTML=(typeof avDrawn==="function"?avDrawn:av)("You")')
        else: print('  note: agenda avatar line not found')
    open(p, 'w', encoding='utf-8').write(t); n += 1
print('header patched on', n, 'pages')
