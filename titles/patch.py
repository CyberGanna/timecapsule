#!/usr/bin/env python3
"""Real book and film titles (Gabriele 2026-12-24): wherever a book or a film is added, typing
searches the list of well-known titles (titles.js) and picking one fills in the exact title, the
author or director and the year. Unlike a city, a title that is not in the list can still be added as typed.
  - sign-up, the book and film screens opened after the first table
  - My universe, the Add form (a film also gets its genre); the Profile sends people there to add
Idempotent. Run after onboarding-2step/, film-genres/ and universe patches, before lang-dormant/ and fouc/.
The data comes from build.py."""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
def load(p): return open(os.path.join(ROOT, p), encoding="utf8").read()
def put(p, s): open(os.path.join(ROOT, p), "w", encoding="utf8").write(s); print("patched", p)
def clean(s):
    s = re.sub(r'<style id="tc-titles-css">.*?</style>', "", s, flags=re.S)
    s = re.sub(r'<script src="[./]*titles/titles\.js"></script>', "", s)
    return re.sub(r'<script id="tc-titles">.*?</script>\n?', "", s, flags=re.S)

# ---------------- sign-up: the book and film screens ----------------
P = "onboarding/timecapsule-onboarding.html"
s = clean(load(P)); assert "function results(kind){" in s and 'id="tc-2step-js"' in s
s = s.rstrip() + '''<script src="../titles/titles.js"></script><script id="tc-titles">(function(){
/* tc-titles: typing looks in the list of well-known books and films; "add it as you typed it" stays as the last row */
var seq=0,sample=results,key=function(t){return TCTitles.words(t).join(" ")};
/* a work from the list joins BOOKS or FILMS, so the page's own pick does the rest; a sample title keeps its topics */
function slot(kind,w){var list=kind==="book"?BOOKS:FILMS,k=key(w.t),last=function(x){return TCTitles.words(x||"").pop()},i=list.findIndex(function(b){return key(b.t)===k&&(b.y===w.y||last(b.a)===last(w.a))});
 return i<0?list.push({t:w.t,a:w.a,y:w.y,tp:[],g:w.g})-1:i}
results=function(kind){var n=++seq,q=S.q.trim(),isB=kind==="book";if(!q){sample(kind);return}
 function draw(hits){var box=$("#results");if(n!==seq||!box)return;
  box.innerHTML='<ul class="res">'+hits.map(function(w){var i=slot(kind,w);return '<li><button type="button" data-pick="'+i+'">'+cover((isB?BOOKS:FILMS)[i],kind,"sm")+'<span class="t"><b>'+esc(w.t)+'</b><small>'+esc(TCTitles.line(w))+'</small></span></button></li>'}).join("")+
   '<li><button type="button" class="userow" data-custom="1"><span class="t"><b>“'+esc(q)+'”</b><small>Not in the list? Add it as you typed it.</small></span><span class="usebtn">'+(isB?"Add this book":"Add this film")+'</span></button></li></ul>'}
 TCTitles.find(kind,q,6).then(function(r){draw(r||[])},function(){draw([])})};
})();</script>
'''
put(P, s)

# ---------------- My universe: the Add form ----------------
CSS = """<style id="tc-titles-css">
.tctl{list-style:none;margin:-6px 0 0;padding:0;display:grid;gap:2px}.tctl:empty{display:none}
.tctl button{all:unset;box-sizing:border-box;width:100%;display:block;padding:8px 12px;border-radius:10px;cursor:pointer}
.tctl button:hover{background:rgba(238,241,255,.06)}.tctl button:focus-visible{box-shadow:0 0 0 2px #17C3C8}
.tctl span{display:grid;gap:2px;min-width:0}.tctl b{font-weight:500;font-size:15px;color:var(--fg)}.tctl small{font-size:13px;color:var(--mute)}
</style>"""
P = "help/live-pages/myuniverse.html"
s = clean(load(P)).replace('<ul class="tctl full" id="fTl"></ul>', "")
a = '<label class="full"><span>Title</span><input id="fT" required maxlength="120"></label>'; assert s.count(a) == 1
s = s.replace(a, a + '<ul class="tctl full" id="fTl"></ul>')
JS = CSS + '''<script src="../../titles/titles.js"></script><script id="tc-titles">(function(){
/* tc-titles: the Title field suggests well-known books and films; picking one fills the author or director, and a film's genre */
var $=function(i){return document.getElementById(i)},T=function(x){return window.TCI18N&&TCI18N.t?TCI18N.t(x):x};
var field=TCTitles.attach($("fT"),{list:$("fTl"),
 kind:function(){var b=document.querySelector('.mu .seg button[aria-pressed="true"]');return b?b.dataset.k:"book"},
 pick:function(w){$("fA").value=w.a;if(w.g)[].some.call($("fTop").options,function(o){if(o.textContent===w.g||o.textContent===T(w.g)){$("fTop").value=o.value;return true}});
  var b=document.querySelector("#fImp button");if(b)b.focus()}});
["addBtn","fCancel"].forEach(function(i){$(i).addEventListener("click",field.reset)});
document.querySelectorAll(".mu .seg button").forEach(function(b){b.addEventListener("click",field.reset)});
$("addForm").addEventListener("submit",field.reset);
})();</script>'''
i = s.rindex("</body>"); s = s[:i] + JS + s[i:]
put(P, s)
