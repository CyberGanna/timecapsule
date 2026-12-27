"""Rate and tip pop-up: no table picture at the top (Gabriele 2026-12-27: "Maybe we don't need the
picture here."). The screen starts with the table's title, then the question. The picture stays in
the page, hidden, so the earlier banner patches (rate-header/) keep working. Idempotent, marker
"tc-rt-nopic". Run after rate-header/ and patch_clean_top.py, before lang-dormant/ and fouc/.
  python3 rate-tip/patch_no_picture.py"""
import sys
FILES=sys.argv[1:] or ["rate-tip/timecapsule-rate-tip.html","help/live-pages/mytables.html","invite/pages/mytables.html"]
CSS='<style id="tc-rt-nopic">html body .card.tbl .tbanner,html.embed body .card.tbl .tbanner{display:none!important}</style>'
import re
OLD=re.compile(r'<style id="tc-rt-nopic">.*?</style>',re.S)
for f in FILES:
    s=open(f).read()
    o=s; s=OLD.sub('',s)
    a='<header class="ph">'; assert a in s,f
    s=s.replace(a,CSS+a,1)
    if s==o: print('unchanged',f); continue
    open(f,'w').write(s); print('patched',f)
