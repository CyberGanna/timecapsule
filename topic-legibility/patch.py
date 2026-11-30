"""Tables page list rows on phones: topic name brighter and bolder, host quieter
(Karim 2026-11-30, option 1). Idempotent; re-run after rebuilding agenda.html."""
import sys
FILES=sys.argv[1:] or ['help/live-pages/agenda.html','invite/pages/agenda.html']
CSS=('<style id="tc-topic-legible">@media (max-width:640px){'
     'article.ev .meta .topic{color:#F1F3FC!important;font-weight:400!important;font-size:14px!important}'
     'article.ev .meta{color:#8F96C2!important}'
     'article.ev .meta b{color:#AEB4DA!important;font-weight:500!important}}</style>')
for f in FILES:
    s=open(f).read()
    if 'id="tc-topic-legible"' in s:
        n=s.replace('.topic{color:#F1F3FC!important;font-weight:600!important','.topic{color:#F1F3FC!important;font-weight:400!important').replace('.topic{color:#F1F3FC!important;font-weight:500!important','.topic{color:#F1F3FC!important;font-weight:400!important')
        if n!=s: open(f,'w').write(n); print('lighter',f)
        else: print('unchanged',f)
        continue
    open(f,'w').write(s.replace('</body>',CSS+'</body>',1)); print('patched',f)
