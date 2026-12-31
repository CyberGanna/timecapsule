#!/usr/bin/env python3
"""My universe: a small book icon in front of the "3 books · 3 shelves" line, a film icon in front of
"2 films · 2 genres" (Gabriele 2026-12-30 7:32 PM: "In front of this line I would add film icon and book icon").
Books: three books standing on a shelf, one leaning (7:34 PM: the two-page drawing "doesn't look like books").
Film: the drawing of the Book | Film switch of the Add form. The Book button of that switch takes the same three books
(8:21 PM: "be consistent with icons").
Idempotent, marker tc-cnticon. Run after universe-fold/patch.py, before lang-dormant/ and fouc/.
Then run app/build.py, which builds the test's page from this one."""
import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "help", "live-pages", "myuniverse.html")
A, Z = "<!--tc-cnticon-->", "<!--/tc-cnticon-->"
BLOCK = A + """<style id="tc-cnticon">html body .mu .dcnt{display:flex;align-items:center;flex-wrap:wrap;gap:0 .3em}
html body .mu .dcnt .cic{display:inline-grid;margin-right:.35em;color:#A9B0D6}
html body .mu .dcnt .cic svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}
html body .mu .dcnt .cic svg[hidden]{display:none}</style>
<script>(function(){var l=document.getElementById('n-items-l'),p=l&&l.closest('.dcnt');if(!p||p.querySelector('.cic'))return;
var s=document.createElement('span');s.className='cic';s.setAttribute('aria-hidden','true');
s.innerHTML='<svg viewBox="0 0 24 24" data-k="book"><rect x="3.5" y="4.5" width="4.2" height="15" rx=".9"/><rect x="7.7" y="7.5" width="4.2" height="12" rx=".9"/><rect x="14.2" y="6" width="4.2" height="13.4" rx=".9" transform="rotate(-13 16.3 12.7)"/><path d="M4.9 8h1.4M9.1 11h1.4"/></svg><svg viewBox="0 0 24 24" data-k="film" hidden><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M7 5v14M17 5v14M3 9.5h4M3 14.5h4M17 9.5h4M17 14.5h4"/></svg>';
p.insertBefore(s,p.firstChild);
/* the Book button of the Add form shows the same books (Gabriele 8:21 PM: "be consistent with icons") */
var ab=document.querySelector('#addForm .seg [data-k=book] svg');if(ab)ab.innerHTML=s.querySelector('[data-k=book]').innerHTML;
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
