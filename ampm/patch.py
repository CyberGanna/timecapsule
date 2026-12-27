"""Times as 3:20 PM instead of 15:20 on every page (Gabriele 2026-12-26: "Need the time am pm", then
"Switch to am pm"). All widths. One small script before </body> rewrites clock times in the page text
(also after the page redraws); the page code and sample data keep their 24-hour values.
Lengths (players, transcript marks) are left alone through the SKIP list below; add a class there, or
put class tc-noampm on an element, if a length ever gets read as a clock time.
Idempotent. ORDER after a rebuild: last, with lang-dormant/ and fouc/ (position does not matter).
  python3 ampm/patch.py [files...]     default = every served page using tc-i18n
"""
import os, re, sys, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..')
# lengths, not clock times: listening countdown on the globe, video and player marks
SKIPSEL = '.lb-left,.mono,.vtm,.vbar,.lpill'
# pages where almost every h:mm is a length (transcript marks): only these parts are rewritten
ONLY = {'library/timecapsule-library.html': '.ninfo'}
# pages with lengths only: not patched
NONE = re.compile(r'live-table')
SKIP_FILES = re.compile(r'(^|/)(body\.html|world-base\.html|timecapsule-signin-src\.html)$|/src/|mock')
def files():
    out = subprocess.run(['git', 'grep', '-l', 'TCI18N', '--', '*.html'], capture_output=True, text=True, cwd=ROOT).stdout.split()
    return [f for f in out if not SKIP_FILES.search(f)]
if __name__ == '__main__':
    JS = open(os.path.join(HERE, 'ampm.js'), encoding='utf-8').read().replace('SKIPSEL', SKIPSEL)
    for f in (sys.argv[1:] or files()):
        P = os.path.join(ROOT, f); s = open(P, encoding='utf-8').read()
        s = re.sub(r'<script id="tc-ampm">.*?</script>', '', s, flags=re.S)
        if NONE.search(f): open(P, 'w', encoding='utf-8').write(s); print('left alone', f); continue
        js = JS.replace('ONLYSEL', ONLY.get(f, ''))
        i = s.rfind('</body>')
        if i < 0: i = len(s)
        open(P, 'w', encoding='utf-8').write(s[:i] + '<script id="tc-ampm">' + js + '</script>' + s[i:]); print('patched', f)
