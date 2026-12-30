#!/usr/bin/env python3
"""My universe: bigger genre and shelf headings that fold their list (Gabriele 2026-12-29 8:30 PM:
"make the title topics on top of the movies bigger and make topics collapsable").
Tap a heading to fold or open it; the choice is remembered in the browser. A search, a single genre
picked above, or a just-added title always shows the list. Books and films alike.
On wide screens the genres sit in two columns, one list each (8:38 PM "yes").
Idempotent, marker tc-fold. Run after book-shelves/patch.py, before lang-dormant/ and fouc/."""
import os, re
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "help", "live-pages", "myuniverse.html")
CSS = """html body .mu #rlist .sec>.sh{cursor:pointer;user-select:none;-webkit-user-select:none;justify-content:flex-start;align-items:center;gap:10px;min-height:44px}
html body .mu #rlist .sec>.sh h2{font-size:20px;line-height:1.3;font-weight:600;color:var(--fg,#EEF1FF);margin:0;text-transform:none;letter-spacing:0}
html body .mu #rlist .sec>.sh h2 span{font-size:inherit;color:inherit;font-weight:inherit;text-transform:none;letter-spacing:0}
html body .mu #rlist .sec>.sh h2 i{width:10px;height:10px}
html body .mu #rlist .sec>.sh>span{font-size:16px}
html body .mu #rlist .sec>.sh>svg{width:14px;height:14px;flex:none;color:#9AA3CF;transition:transform .2s}
html body .mu #rlist .sec.shut>.sh>svg{transform:rotate(-90deg)}
html body .mu #rlist .sec>.sh:focus-visible{outline:2px solid #17C3C8;outline-offset:2px;border-radius:6px}
html body .mu #rlist .sec.shut>.item{display:none}
html body .mu #rlist .sec.shut>.sh{margin-bottom:0;padding-bottom:0}
html body .mu #rlist .sec.shut{margin-bottom:0;padding-bottom:0}
@media(min-width:900px){
html body .mu #rlist.cols{display:block;columns:2;column-gap:64px;column-fill:auto;padding-top:14px}
html body .mu #rlist.cols>.sec{display:block;break-inside:avoid;margin:0 0 26px}
html body .mu #rlist.cols>.sec.shut{margin-bottom:8px}
html body .mu #rlist.cols>.sec.brk{break-before:column}
}"""
JS = r"""(function(){var L=document.getElementById('rlist');if(!L||L.__fold)return;L.__fold=1;var KEY0='tc-myuni-folded',F={},K0;try{K0=K}catch(e){}
try{F=JSON.parse(localStorage.getItem(KEY0))||{}}catch(e){}
var save=function(){try{localStorage.setItem(KEY0,JSON.stringify(F))}catch(e){}};
var kind=function(){try{return K0.kind}catch(e){return 'book'}};
var key=function(s){return kind()+'|'+s.querySelector('.sh h2').textContent.trim()};
function split(){var a=[].slice.call(L.querySelectorAll(':scope>.sec'));L.classList.toggle('cols',a.length>1);if(a.length<2)return;
 var w=a.map(function(s){return s.querySelectorAll('.item').length+1}),sum=w.reduce(function(x,y){return x+y},0),l=0,best=1,h=1e9;
 for(var i=1;i<a.length;i++){l+=w[i-1];var m=Math.max(l,sum-l);if(m<h){h=m;best=i}}
 a.forEach(function(s,i){s.classList.toggle('brk',i===best)})}
function dress(){var all=!document.querySelector('#rpills button[aria-pressed="true"][data-t]:not([data-t=""])'),q=false;try{q=!!S.q.trim()}catch(e){}
 L.querySelectorAll('.sec').forEach(function(s){var h=s.querySelector(':scope>.sh');if(!h||h.__f)return;h.__f=1;var k=key(s);
  if(s.querySelector('.item.new')&&F[k]){delete F[k];save()}
  var shut=!!F[k]&&all&&!q;s.classList.toggle('shut',shut);h.setAttribute('role','button');h.setAttribute('tabindex','0');h.setAttribute('aria-expanded',String(!shut));
  h.insertAdjacentHTML('beforeend','<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 6l4 4 4-4"/></svg>')});split()}
function flip(h){var s=h.parentNode,shut=s.classList.toggle('shut');h.setAttribute('aria-expanded',String(!shut));var k=key(s);if(shut)F[k]=1;else delete F[k];save()}
L.addEventListener('click',function(e){var h=e.target.closest('.sh');if(h)flip(h)});
L.addEventListener('keydown',function(e){var h=e.target.closest('.sh');if(h&&(e.key==='Enter'||e.key===' ')){e.preventDefault();flip(h)}});
new MutationObserver(dress).observe(L,{childList:true});dress()})();"""
s = open(p, encoding="utf8").read()
new = re.sub(r'<!--tc-fold-->.*?<!--/tc-fold-->\n', "", s, flags=re.S)
i = new.rindex("</body>")
new = new[:i] + '<!--tc-fold--><style id="tc-fold">' + CSS + '</style><script>' + JS + '</script><!--/tc-fold-->\n' + new[i:]
if new != s:
    open(p, "w", encoding="utf8").write(new); print("patched")
