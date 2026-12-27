"""Sport as a table topic (Gabriele 2026-12-27: "Add sport everywhere").
Adds Sport after Languages wherever the topic list lives: colour, icon, IT/ES names in each page's
embedded dictionary, the dictionary source, one sample table on the Tables page, and the real
sign-up, tables and service (app/, server/). Idempotent.
Re-run after topics-more/patch.py whenever a page with the topic list is rebuilt, then app/build.py."""
import os, re, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COL = "#FFA24C"
ICON = '<circle cx="12" cy="12" r="8.5"/><path d="M5.6 6.4c3 2.7 3 8.5 0 11.2M18.4 6.4c-3 2.7-3 8.5 0 11.2M3.5 12h17"/>'
LANG_ICON = '''Languages:'<path d="M3.5 4.5h10v7.5H8.5l-3 2.5V12h-2z"/><path d="M15.5 8.5h5v8h-1.5V19l-3-2.5H11V14"/>\''''
D_LANG = '"Languages":["Lingue","Idiomas","Γλώσσες"]'
ROW = ',{id:37,title:"What does sport teach us about losing?",theme:"Sport",host:"Tom",country:"United Kingdom",lang:"English",at:at(4,18,0),seats:8,people:["Tom","Kofi","Ana"]}'

def patch(s, rel):
    if 'Sport:"' + COL not in s and 'Sport: "' + COL not in s:
        s = s.replace('Languages:"#E8E4D8"', 'Languages:"#E8E4D8",Sport:"%s"' % COL)
        s = s.replace('Languages: "#E8E4D8"', 'Languages: "#E8E4D8", Sport: "%s"' % COL)
    if "Sport:'<circle" not in s:
        s = s.replace(LANG_ICON, LANG_ICON + ",Sport:'" + ICON + "'")
    if '"Sport":["Sport"' not in s:
        s = s.replace(D_LANG, D_LANG + ',"Sport":["Sport","Deporte","Sport"]')  # Greek is paused: the English word stands in
    if rel == "help/live-pages/agenda.html" and 'theme:"Sport"' not in s:
        m = re.search(r'\{id:36,[^}]*\}', s)
        if m: s = s[:m.end()] + ROW + s[m.end():]
    return s

files = subprocess.run(['grep', '-rlE', 'Languages', '--include=*.html', '--include=*.js', '--exclude-dir=node_modules', '--exclude-dir=.wrangler', '--exclude-dir=.git', '.'], cwd=ROOT, capture_output=True, text=True).stdout.split()
for rel in sorted(files):
    rel = rel[2:]
    if rel.startswith(("profile-options/", "topics-more/", "topic-sport/", "host-steps/")): continue
    p = os.path.join(ROOT, rel); s = open(p, encoding='utf8').read(); n = patch(s, rel)
    if n != s: open(p, 'w', encoding='utf8').write(n); print(rel)

# the real service's list of topics
p = os.path.join(ROOT, "server/account.js"); s = open(p, encoding='utf8').read()
if '"Sport"' not in s:
    n = s.replace('"Languages", "Art", "Music"]', '"Languages", "Sport", "Art", "Music"]'); assert n != s
    open(p, 'w', encoding='utf8').write(n); print("server/account.js")
p = os.path.join(ROOT, "i18n/dict1.txt"); s = open(p, encoding='utf8').read()
if not re.search(r'^Sport\|', s, re.M):
    open(p, 'a', encoding='utf8').write(("" if s.endswith("\n") else "\n") + "Sport|Sport|Deporte\n"); print("i18n/dict1.txt")
