"""Bell works the same everywhere (Gabriele 2026-11-30): on pages built with the older header
(Guides, FAQ, Terms & Privacy, TimeCoins, Invite a friend) the bell was a plain link to the
Notifications page. It now opens the same notifications pop-up as the main pages, copied from
the Tables page with links rewritten for each page's folder. Idempotent."""
import re,posixpath
REF='help/live-pages/agenda.html'
r=open(REF).read();i=r.find('<div class="tch-pop" data-tchp="ntf"');j=r.find('<div class="tch-menu"',i)
POP=r[i:j].rstrip()+'\n'
files=['help/timecapsule-guides.html','help/timecapsule-faq.html','legal/timecapsule-legal.html','timecoins/timecapsule-timecoins.html','invite/timecapsule-invite.html']
def relink(html,dst):
    src=posixpath.dirname(REF);d=posixpath.dirname(dst)
    def fx(m):
        u=m.group(2)
        if re.match(r'[a-z]+:|#|/',u):return m.group(0)
        path,sep,frag=u.partition('#')
        return m.group(1)+posixpath.relpath(posixpath.normpath(posixpath.join(src,path)),d or '.')+sep+frag+'"'
    return re.sub(r'((?:data-)?href=")([^"]*)"',fx,html)
for f in files:
    s=open(f).read();o=s
    m=re.search(r'<a class="tch-ic" href="[^"]*notifications\.html" target="_top" aria-label="Notifications, new">(.*?)</a>',s,re.S)
    if m:
        s=s[:m.start()]+'<button class="tch-ic" type="button" data-tch="ntf" aria-haspopup="true" aria-expanded="false" aria-label="Notifications, new">'+m.group(1)+'</button>'+s[m.end():]
    if '<div class="tch-pop" data-tchp="ntf"' not in s:
        k=s.find('<div class="tch-menu"',s.find('<header id="tch"'))
        s=s[:k]+relink(POP,f)+s[k:]
    if s!=o: open(f,'w').write(s);print('patched',f)
