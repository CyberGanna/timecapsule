"""Every menu on the site: while a menu or small pop-up is open, a tap ANYWHERE outside it only closes
it; nothing underneath reacts to that tap (Gabriele 2026-12-26, first about the three-dots menu on
My tables, where a tap on another table closed the menu AND opened that table, then: "Do the same
for any other menu. If I type outside, it should close it first.").
One shared script (outside.js) before </body> on every served page. It knows a menu by the selectors
in MENUSEL below; a new kind of menu only needs its class added there (or role="menu").
Full-screen sheets and dialogs with a dimmed background are not in the list: their background
already takes the tap.
All widths. Idempotent, marker tc-menuout. ORDER after a rebuild: last, with ampm/, lang-dormant/
and fouc/ (position does not matter).
  python3 menu-outside/patch.py [files...]     default = every served page using tc-i18n
"""
import os, re, sys, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..')
MENUSEL = '[role="menu"],[role="listbox"],.tch-menu,.tch-pop,.bkmenu,.pplpop,.menu,.pop,.sugg,.sgl'
SKIP_FILES = re.compile(r'(^|/)(body\.html|world-base\.html|timecapsule-signin-src\.html)$|/src/|mock')
def files():
    out = subprocess.run(['git', 'grep', '-l', 'TCI18N', '--', '*.html'], capture_output=True, text=True, cwd=ROOT).stdout.split()
    return [f for f in out if not SKIP_FILES.search(f)]
if __name__ == '__main__':
    JS = open(os.path.join(HERE, 'outside.js'), encoding='utf-8').read().replace('MENUSEL', MENUSEL)
    for f in (sys.argv[1:] or files()):
        P = os.path.join(ROOT, f); s = open(P, encoding='utf-8').read()
        s = re.sub(r'<!--tc-menuout-->.*?<!--/tc-menuout-->\n?', '', s, flags=re.S)
        i = s.rfind('</body>')
        if i < 0: i = len(s)
        open(P, 'w', encoding='utf-8').write(s[:i] + '<!--tc-menuout--><script>' + JS + '</script><!--/tc-menuout-->\n' + s[i:]); print('patched', f)
