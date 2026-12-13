#!/usr/bin/env python3
"""My universe: book and film rows in two columns on wide screens (1000px+).
Topic headings stay full width; phones and narrow windows keep one column.
Idempotent. Run before fouc/."""
import re
FILES=["help/live-pages/myuniverse.html"]
CSS='''<style id="tc-unicols">
@media (min-width:1000px){
.mu #p-read .sec{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:48px;align-items:stretch}
.mu #p-read .sec>*{grid-column:1/-1}
.mu #p-read .sec>.item{grid-column:auto}
}
</style>'''
for f in FILES:
    s=open(f,encoding="utf-8").read()
    s=re.sub(r'<style id="tc-unicols">.*?</style>','',s,flags=re.S)
    i=s.rindex("</body>")
    new=s[:i]+CSS+s[i:]
    open(f,"w",encoding="utf-8").write(new); print("patched",f)
