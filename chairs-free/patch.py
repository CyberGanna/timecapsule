"""Tables page list rows: 'Hosted by' instead of 'with', and an at-a-glance chairs line.
'3 of 8 chairs free' becomes '3 chairs free' in teal; on phones (no avatars) a row of
small chair dots shows taken (filled) and free (open teal) chairs. Idempotent."""
import sys
FILES=sys.argv[1:] or ['help/live-pages/agenda.html','invite/pages/agenda.html']
OLD='<span>${left>0?`${left} of ${t.seats} chairs free`:\'<span class="full">Full · waitlist open</span>\'}</span></div>`;'
NEW=('<span class="cfr">${left>0?`<span class="cdots" aria-hidden="true">${Array.from({length:t.seats},(_,i)=>i<t.seats-left?"<i></i>":"<i class=\\"o\\"></i>").join("")}</span>'
     '<span class="cfn">${left} ${left===1?"chair":"chairs"} free</span>`:\'<span class="full">Full · waitlist open</span>\'}</span></div>`;')
CSS=('<style id="tc-chairs-free">article.ev .chairs .cfr{display:inline-flex;max-width:100%;align-items:center;gap:8px}'
     'article.ev .chairs .cfn{color:#17C3C8;font-weight:600}'
     'article.ev .chairs .cdots{display:none;gap:3px}'
     'article.ev .chairs .cdots i{width:7px;height:7px;border-radius:50%;background:#5A6194;display:block}'
     'article.ev .chairs .cdots i.o{background:transparent;box-shadow:inset 0 0 0 1.4px #17C3C8}'
     '@media (max-width:640px){article.ev .chairs{min-width:0;white-space:normal}article.ev .chairs .cdots{display:inline-flex}article.ev .chairs .cfn{white-space:nowrap}}</style>')
for f in FILES:
    s=open(f).read();o=s
    if OLD in s: s=s.replace(OLD,NEW)
    s=s.replace('</span> · with <b>${t.host}</b>','</span> · Hosted by <b>${t.host}</b>')
    s=s.replace('<span class="sumw"> · with <em>${t.host}</em></span>','<span class="sumw"> · Hosted by <em>${t.host}</em></span>')
    if 'id="tc-chairs-free"' not in s: s=s.replace('</body>',CSS+'</body>',1)
    if s!=o: open(f,'w').write(s); print('patched',f)
    else: print('unchanged',f)
