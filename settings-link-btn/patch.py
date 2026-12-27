"""Settings: a link that looks like a button ("My conversations" under Your data) has its words
centred in the box and not underlined, like the real buttons beside it (Gabriele 2026-12-26:
"Fix text in box"). Idempotent, marker tc-linkbtn. Run after appear/patch.py and the other
Settings patches, before lang-dormant/ and fouc/.
Usage: python3 settings-link-btn/patch.py [files]  (default: help/live-pages/settings.html)"""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = sys.argv[1:] or ['help/live-pages/settings.html']
MARK = 'tc-linkbtn'
STYLE = ('<style id="' + MARK + '">a.btn{display:inline-flex;align-items:center;justify-content:center;'
         'text-decoration:none;line-height:1}</style>')
OLD = re.compile(r'<style id="' + MARK + r'">.*?</style>', re.S)
for rel in FILES:
    p = os.path.join(ROOT, rel); s = o = open(p, encoding='utf8').read()
    s = OLD.sub('', s)
    at = s.find('<style id="tc-fouc')
    if at < 0: at = s.rfind('</body>')
    assert at >= 0, rel
    s = s[:at] + STYLE + s[at:]
    if s != o: open(p, 'w', encoding='utf8').write(s)
    print('patched' if s != o else 'unchanged', rel)
