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

# Stage 2 (Gabriele 2026-11-30): no dots, no total; say "3 chairs left".
PI='[/^(\\d+) chairs? left$/,function(m){return +m[1]===1?["Resta 1 posto","Queda 1 sitio"]:["Restano "+m[1]+" posti","Quedan "+m[1]+" sitios"]}],\n'
PEI='[/^(\\d+) chairs? left$/,function(m){return +m[1]===1?"Μένει 1 καρέκλα":"Μένουν "+m[1]+" καρέκλες"}],\n'
for f in FILES:
    s=open(f).read();o=s
    s=s.replace('${Array.from({length:t.seats},(_,i)=>i<t.seats-left?"<i></i>":"<i class=\\"o\\"></i>").join("")}','')
    s=s.replace('<span class="cdots" aria-hidden="true"></span>','')
    s=s.replace('<span class="cfn">${left} ${left===1?"chair":"chairs"} free</span>','<span class="cfn">${left} ${left===1?"chair":"chairs"} left</span>')
    if 'chairs? left$/' not in s:
        s=s.replace('var P=[\n','var P=[\n'+PI,1).replace('var PE=[\n','var PE=[\n'+PEI,1)
    if s!=o: open(f,'w').write(s); print('stage2',f)

# Stage 3 (Karim 2026-11-30): "Host Gregory", not "Hosted by Gregory".
for f in FILES:
    s=open(f).read();o=s
    s=s.replace('</span> · Hosted by <b>${t.host}</b>','</span> · Host <b>${t.host}</b>')
    s=s.replace('<span class="sumw"> · Hosted by <em>${t.host}</em></span>','<span class="sumw"> · Host <em>${t.host}</em></span>')
    if s!=o: open(f,'w').write(s); print('stage3',f)
