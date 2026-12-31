#!/usr/bin/env python3
"""My universe: a small book icon in front of the "3 books · 3 shelves" line, a film icon in front of
"2 films · 2 genres" (Gabriele 2026-12-30 7:32 PM: "In front of this line I would add film icon and book icon").
The same two drawings as the Book | Film switch of the Add form.
Idempotent, marker tc-cnticon. Run after universe-fold/patch.py, before lang-dormant/ and fouc/.
Then run app/build.py, which builds the test's page from this one."""
import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "help", "live-pages", "myuniverse.html")
A, Z = "<!--tc-cnticon-->", "<!--/tc-cnticon-->"
BLOCK = A + """<style id="tc-cnticon">html body .mu .dcnt{display:flex;align-items:center;flex-wrap:wrap;gap:0 .3em}
html body .mu .dcnt .cic{display:inline-grid;margin-right:.35em;color:#A9B0D6}
html body .mu .dcnt .cic svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}
html body .mu .dcnt .cic svg[hidden]{display:none}</style>
<script>(function(){var l=document.getElementById('n-items-l'),p=l&&l.closest('.dcnt');if(!p||p.querySelector('.cic'))return;
var s=document.createElement('span');s.className='cic';s.setAttribute('aria-hidden','true');
s.innerHTML='<svg viewBox="0 0 24 24" data-k="book"><path d="M4 5.5C4 4.7 4.7 4 5.5 4H11v16H5.5A1.5 1.5 0 0 1 4 18.5zM20 5.5c0-.8-.7-1.5-1.5-1.5H13v16h5.5c.8 0 1.5-.7 1.5-1.5z"/></svg><svg viewBox="0 0 24 24" data-k="film" hidden><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M7 5v14M17 5v14M3 9.5h4M3 14.5h4M17 9.5h4M17 14.5h4"/></svg>';
p.insertBefore(s,p.firstChild);
function set(){var t=document.getElementById('sw-film'),film=!!t&&t.getAttribute('aria-selected')==='true';
 s.querySelector('[data-k=book]').toggleAttribute('hidden',film);s.querySelector('[data-k=film]').toggleAttribute('hidden',!film)}
var m=new MutationObserver(set);m.observe(l,{childList:true,characterData:true,subtree:true});var sw=document.querySelector('.mu .sw');if(sw)m.observe(sw,{attributes:true,subtree:true,attributeFilter:['aria-selected']});set()})();</script>""" + Z
s = open(p, encoding="utf-8").read()
if A in s:
    s = s[:s.index(A)] + s[s.index(Z) + len(Z):]
i = s.rindex("</body>")
s = s[:i] + BLOCK + "\n" + s[i:]
open(p, "w", encoding="utf-8").write(s)
print("tc-cnticon ok")
