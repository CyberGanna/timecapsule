#!/usr/bin/env python3
"""My universe: Book | Film in the Add box and Books | Films on top of the page go together
(Gabriele 2026-12-30 8:23 PM: "If I select film tab the whole page should switch to film mode. Now it stays on books").
Picking Film in the Add box turns the whole page to films (list, count line, genres) and the box stays open;
picking Films on top while the box is open turns the box to Film.
Idempotent, marker tc-addsw. Run after universe-counticon/patch.py, before lang-dormant/ and fouc/.
Then run app/build.py, which builds the test's page from this one."""
import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "help", "live-pages", "myuniverse.html")
A, Z = "<!--tc-addsw-->", "<!--/tc-addsw-->"
BLOCK = A + """<script>(function(){var f=document.getElementById('addForm'),add=document.getElementById('addBtn');if(!f||!add)return;
var seg=function(k){return f.querySelector('.seg [data-k="'+k+'"]')},tab=function(k){return document.getElementById('sw-'+k)};
var on=function(el,a){return !!el&&el.getAttribute(a)==='true'},busy=false;
function both(k){if(busy)return;busy=true;try{
 if(tab(k)&&!on(tab(k),'aria-selected'))tab(k).click();
 if(f.hidden)add.click();
 if(seg(k)&&!on(seg(k),'aria-pressed'))seg(k).click();
}finally{busy=false}}
['book','film'].forEach(function(k){
 if(seg(k))seg(k).addEventListener('click',function(){both(k)});
 /* the page's own switch closes the box: an open box stays open, on the same kind */
 if(tab(k))tab(k).addEventListener('click',function(){if(busy||f.hidden)return;setTimeout(function(){both(k)},0)},true);
});})();</script>""" + Z
s = open(p, encoding="utf-8").read()
if A in s:
    s = s[:s.index(A)] + s[s.index(Z) + len(Z):]
i = s.rindex("</body>")
s = s[:i] + BLOCK + "\n" + s[i:]
open(p, "w", encoding="utf-8").write(s)
print("tc-addsw ok")
