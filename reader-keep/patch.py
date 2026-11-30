"""Saved conversation reader (library page, #read=N): changing chapter keeps you in reading
position (left column locked, transcript top just under the header) instead of jumping back
to the big title; also stops the phone reader overflowing sideways. Only scrolls up to the transcript start if you were further down; never
pulls you down. Gabriele 2026-11-30. Idempotent."""
import sys
FILES=sys.argv[1:] or ['library/timecapsule-library.html']
OLD='d.open=false;scrollTo(0,0);return}'
NEW='d.open=false;(window.tcKeepRead||function(){scrollTo(0,0)})();return}'
JS=('<script id="tc-reader-keep">window.tcKeepRead=function(){var m=document.querySelector("#tcReader .rmain");if(!m){scrollTo(0,0);return}'
    'var sd=document.querySelector("#tcReader .rside"),cs=sd&&getComputedStyle(sd),off=cs&&cs.position==="sticky"?parseFloat(cs.top)||84:((document.getElementById("tch")||{}).offsetHeight||64)+8;'
    'var y=Math.max(0,m.getBoundingClientRect().top+scrollY-off);if(scrollY>y)scrollTo(0,y)};</script>'
    '<style id="tc-reader-fit">@media (max-width:760px){#tcReader .rgrid{grid-template-columns:minmax(0,1fr)!important}#tcReader .rside,#tcReader .rmain{min-width:0}}</style>')
for f in FILES:
    s=open(f).read();o=s
    s=s.replace(OLD,NEW)
    if 'id="tc-reader-keep"' not in s: s=s.replace('</body>',JS+'</body>',1) if '</body>' in s else s+JS
    if s!=o: open(f,'w').write(s);print('patched',f)
    else: print('unchanged',f)
