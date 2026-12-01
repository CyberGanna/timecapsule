"""Saved conversation (library page), Transcript tab (Gabriele 2026-12-01).

1. Once the person has answered "How you appear in this Conversation", the box shrinks to one
   quiet line: "You appear as yourself / as Anonymous / as <alias> · Change", with
   "Something you'd rather leave out?" beside it (under it on phone). "Change" opens the same
   two choices inline (no pop-up). While unanswered, the full question stays as before.
2. A tap on As myself / Anonymous applies at once, is remembered (prototype: localStorage per
   Conversation) and shows a brief teal "Saved".
3. The "leave out" panel gets an ending: a line saying what is left out, a brief "Saved"
   after every change, a Done button and an X to close it. Removed passages are remembered too.

Prototype: add &appear=ask to the hash to see the unanswered state again.
Idempotent (marker tc-appear-line). Run after appear/, alias-appear/, leave-out/ and
after-transcript/; fouc/ and pills-scroll/ stay last.
Usage: python3 appear-line/patch.py"""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = os.path.join(ROOT, 'library/timecapsule-library.html')
MARK = 'tc-appear-line'

DICT = {
 "You appear as yourself": ["Appari con il tuo nome", "Apareces con tu nombre", "Εμφανίζεσαι με το όνομά σου"],
 "You appear as Anonymous": ["Appari come Anonimo", "Apareces como Anónimo", "Εμφανίζεσαι ως Ανώνυμος"],
 "Your words are left out": ["Le tue parole sono lasciate fuori", "Tus palabras quedan fuera", "Τα λόγια σου μένουν έξω"],
 "passage left out": ["passaggio lasciato fuori", "pasaje dejado fuera", "απόσπασμα έμεινε έξω"],
 "passages left out": ["passaggi lasciati fuori", "pasajes dejados fuera", "αποσπάσματα έμειναν έξω"],
 "Nothing is left out.": ["Non è stato lasciato fuori nulla.", "No se ha dejado nada fuera.", "Δεν έμεινε τίποτα έξω."],
}

CSS = '''<style id="tc-appear-line-css">
.mineline{display:flex;flex-wrap:wrap;align-items:baseline;gap:6px 14px;margin:14px 0 20px;font-size:13.5px;color:var(--soft)}
.mineline .mlst{display:inline-flex;flex-wrap:wrap;align-items:baseline;gap:0 6px}
.mineline .mldot{color:var(--mute)}
.mlchg{border:0;background:none;padding:0;color:var(--soft);font:inherit;font-size:13.5px;text-decoration:underline;text-underline-offset:3px;cursor:pointer}
.mlchg:hover{color:var(--fg)}
.mineline .rmq{margin:0 0 0 auto}
.mlsaved{color:var(--tch-teal,#17C3C8);font-size:12.5px;opacity:0;transition:opacity .4s}
.mlsaved.on{opacity:1}
.mlsaved::before{content:"\\2713\\00a0"}
#mineBox.mlopen{margin-top:10px}
.rmbox{position:relative}
.rmbox>p:first-child{padding-right:28px}
.rmx{position:absolute;top:8px;right:8px;width:28px;height:28px;border:0;border-radius:8px;background:none;color:var(--mute);font-size:20px;line-height:1;cursor:pointer}
.rmx:hover{color:var(--fg);background:var(--raise)}
.rmfoot{display:flex;flex-wrap:wrap;align-items:center;gap:8px 12px;margin:14px 0 0;padding-top:12px;border-top:1px solid var(--line)}
.rmfoot .rmsum{color:var(--soft)}
.rmfoot .btn{margin-left:auto}
@media (max-width:600px){.mineline .rmq{margin-left:0;flex-basis:100%;text-align:left}}
.mepanel{margin:14px 0 20px;padding:14px 16px;border:1px solid var(--line);border-radius:12px;background:var(--surface)}
.mepanel #mineBox{margin:0;padding:0;border:0;background:none;border-radius:0}
.mepanel #rmRec{margin:12px 0 0}
.mepanel #rmRec .rmq{margin:0}
.mepanel .rmbox{margin:12px 0 0;padding:12px 0 0;border:0;border-top:1px solid var(--line);border-radius:0;background:none}
.mepanel .rmbox .rmx,.mepanel .rmbox [data-rmdone]{display:none}
.mepanel .rmbox>p:first-child{padding-right:0}
.mefoot{display:flex;align-items:center;justify-content:flex-end;gap:12px;margin:14px 0 0;padding-top:12px;border-top:1px solid var(--line)}
.mefoot[hidden]{display:none}
.rmwrap:not(#rmRec) .rmfoot{position:sticky;bottom:0;z-index:2;background:var(--surface);margin:14px -16px -14px;padding:12px 16px 14px;border-radius:0 0 12px 12px}
@media (max-width:640px){.rmwrap:not(#rmRec) .rmfoot{bottom:calc(72px + env(safe-area-inset-bottom,0px))}}
.mepanel .mefoot{position:sticky;bottom:0;z-index:2;background:var(--surface);margin:14px -16px -14px;padding:12px 16px 14px;border-radius:0 0 12px 12px}
@media (max-width:640px){.mepanel .mefoot{bottom:calc(72px + env(safe-area-inset-bottom,0px))}}
/* v2 leave-out list (Gabriele 2026-12-01): list shown at once, calm rows, Remove all as a quiet link */
.rmbox .rmacts{display:none}
.rmbox .rmlist{margin:4px 0 0;padding:0;gap:0}
.rmbox .rmlist li{align-items:center;padding:10px 0;border-top:1px solid var(--line)}
.rmbox .rmlist li:first-child{border-top:0}
.rmbox .rmlist q{font-family:inherit;font-size:14px;line-height:1.45;color:var(--fg);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;cursor:pointer}
.rmbox .rmlist q.full{display:block}
.rmbox .rmlist li:has(button[aria-pressed=true]) q{color:var(--mute);text-decoration:line-through;text-decoration-color:var(--mute)}
.rmbox .rmlist button{border:0;padding:4px 2px;color:var(--soft);text-decoration:underline;text-underline-offset:3px;font-size:13px}
.rmbox .rmlist button:hover{color:var(--fg)}
.rmbox .rmlist button[aria-pressed=true]{color:var(--tch-teal,#17C3C8)}
.rmfoot .rmallq{border:0;background:none;padding:0;color:var(--mute);font:inherit;font-size:13px;text-decoration:underline;text-underline-offset:3px;cursor:pointer}
.rmfoot .rmallq:hover{color:var(--soft)}
.rmfoot .rmsum{flex-basis:100%}.rmfoot .rmsum:empty{display:none}
.rmbox .rmall{margin:4px 0 0}
</style>'''

JS = r'''/* tc-appear-line: one quiet line once answered; saved on tap; leave-out panel can be closed */
(function(){
var OPEN=false,LK=null,LH=null,ST={};
function k(p){return "tc-appear"+p+":"+S.rec}
function get(p){try{return localStorage.getItem(k(p))}catch(e){return ST[k(p)]||null}}
function put(p,v){ST[k(p)]=v;try{v==null?localStorage.removeItem(k(p)):localStorage.setItem(k(p),v)}catch(e){}}
function answered(){return get("")!=null}
function saveRm(){put("-rm",JSON.stringify(Object.keys(RMONE)))}
function flash(el){if(!el)return;el.classList.add("on");clearTimeout(el._t);el._t=setTimeout(function(){el.classList.remove("on")},2400)}
function nOut(){return Object.keys(RMONE).length}
function sumHTML(){if(S.mine=="out")return '<span>Your words are left out</span>';var n=nOut();
 return n?'<span data-noi18n>'+n+' </span><span>'+(n==1?"passage left out":"passages left out")+'</span>':'<span>Nothing is left out.</span>'}
var box=$("mineBox"),rr=$("rmRec");
/* v3 (Gabriele 2026-12-01 "too busy, unify"): ONE line, ONE Change, ONE panel holding both the appear choice and leave-out */
var line=document.createElement("div");line.className="mineline";line.id="mineLine";line.hidden=true;
line.innerHTML='<span class="mlst"><span id="mlTx"></span><span class="mldot">·</span><button type="button" class="mlchg" id="mlChg" aria-controls="mePanel">Change</button><span class="mlsaved" id="mlSaved">Saved</span></span>';
var panel=document.createElement("div");panel.className="mepanel";panel.id="mePanel";
box.parentNode.insertBefore(line,box);box.parentNode.insertBefore(panel,box);panel.appendChild(box);panel.appendChild(rr);
var foot=document.createElement("div");foot.className="mefoot";foot.innerHTML='<span class="mlsaved" id="meSaved">Saved</span><button type="button" class="btn ghost" id="meDone">Done</button>';panel.appendChild(foot);
function lineUI(){
 var g=S.role=="guest";
 if(!g){line.hidden=true;panel.hidden=true;return}
 var a=answered();
 panel.hidden=a&&!OPEN;line.hidden=a?OPEN:true;foot.hidden=false;
 if(!a)return;
 var t=$("mlTx"),n=S.mine=="out"?0:nOut();
 t.innerHTML=(S.mine=="out"?'<span>Your words are left out</span>':S.mine=="anon"?'<span>You appear as Anonymous</span>':S.alias?'<span>You appear as</span><span data-noi18n> '+esc(ALN)+'</span>':'<span>You appear as yourself</span>')+(n?'<span data-noi18n>, '+n+' </span><span>'+(n==1?"passage left out":"passages left out")+'</span>':'');
 if(window.TCI18N&&TCI18N.refresh)try{TCI18N.refresh()}catch(e){}
}
$("mlChg").onclick=function(){OPEN=true;lineUI();try{box.querySelector('[aria-pressed=true]').focus()}catch(e){}};
function back(el){try{var t=el.getBoundingClientRect().top;if(t<90||t>innerHeight-120)scrollTo({top:scrollY+t-110,behavior:"smooth"})}catch(e){}}
$("meDone").onclick=function(){if(!answered())put("",S.mine);OPEN=false;var rb=rr.querySelector(".rmbox");if(rb)rb.hidden=true;lineUI();back(line);try{$("mlChg").focus({preventScroll:true})}catch(e){}};
function load(){
 if(location.hash!==LH){LH=location.hash;if(/[#&]appear=ask\b/.test(location.hash)){put("",null);put("-rm",null)}}
 if(S.rec===LK)return;LK=S.rec;OPEN=false;
 var v=get("");S.mine=v||"in";
 Object.keys(RMONE).forEach(function(x){delete RMONE[x]});
 try{JSON.parse(get("-rm")||"[]").forEach(function(x){RMONE[x]=1})}catch(e){}
 syncMine();
}
var _r4=render;render=function(){load();_r4.apply(this,arguments);try{lineUI();rmUI()}catch(e){}};
document.querySelectorAll("[data-mine]").forEach(function(b){b.onclick=function(){var was=answered();S.mine=b.dataset.mine;put("",S.mine);if(!was)OPEN=true;syncMine();render();flash($("meSaved"))}});
var _gd=$("gDone").onclick;$("gDone").onclick=function(){_gd.apply(this,arguments);put("",S.mine);saveRm()};
/* leave-out panel: summary, Saved, Done and X */
function rmUI(){document.querySelectorAll(".rmbox .rmsum").forEach(function(s){s.innerHTML=S.mine=="out"?"":sumHTML()});if(window.TCI18N&&TCI18N.refresh)try{TCI18N.refresh()}catch(e){}}
document.querySelectorAll(".rmwrap").forEach(function(w){
 var p=w.querySelector(".rmbox"),q=w.querySelector("[data-rmq]");if(!p||p.querySelector(".rmfoot"))return;
 var x=document.createElement("button");x.type="button";x.className="rmx";x.setAttribute("aria-label","Close");x.innerHTML='<span aria-hidden="true">×</span>';p.insertBefore(x,p.firstChild);
 var f=document.createElement("div");f.className="rmfoot";f.innerHTML='<span class="rmsum"></span><button type="button" class="rmallq">Remove all my words</button><span class="mlsaved">Saved</span><button type="button" class="btn ghost" data-rmdone>Done</button>';p.appendChild(f);
 var one=p.querySelector('[data-rm=one]'),all=p.querySelector('[data-rm=all]'),ls=p.querySelector(".rmlist");
 function showList(){if(S.mine!="out"&&ls.hidden)one.click();f.querySelector(".rmallq").hidden=S.mine=="out"}
 f.querySelector(".rmallq").onclick=function(){all.click()};
 q.addEventListener("click",function(){if(!p.hidden)setTimeout(showList,0)});
 ls.addEventListener("click",function(e){var t=e.target.closest("q");if(t)t.classList.toggle("full")});
 function close(){p.hidden=true;back(q);try{q.focus({preventScroll:true})}catch(e){}}
 x.onclick=close;f.querySelector("[data-rmdone]").onclick=close;
 p.addEventListener("click",function(e){if(!e.target.closest("[data-rml],[data-rm=all],[data-rmundo]"))return;
  setTimeout(function(){showList();var onPage=w.id=="rmRec";if(onPage){saveRm();if(S.mine=="out"||answered())put("",S.mine)}rmUI();try{lineUI()}catch(e){}flash(f.querySelector(".mlsaved"))},0)});
});
render();
})();
'''

s = open(F, encoding='utf8').read()
if MARK in s:
    print('already patched')
else:
    i = s.find('function render(){'); jx = s.find('</script>', i); e = s.rfind('})();', i, jx)
    s = s[:e] + JS + s[e:]
    k = s.rfind('</body>'); s = s[:k] + CSS + s[k:]
    add = ''.join(json.dumps(a, ensure_ascii=False) + ':' + json.dumps(b, ensure_ascii=False) + ','
                  for a, b in DICT.items() if json.dumps(a, ensure_ascii=False) + ':[' not in s)
    s = s.replace('window.TCI18N_DICT={', 'window.TCI18N_DICT={' + add, 1)
    open(F, 'w', encoding='utf8').write(s); print('patched library')
d = os.path.join(ROOT, 'i18n/dict-el.txt'); t = open(d, encoding='utf8').read()
add = ''.join(a + '|' + b[2] + '\n' for a, b in DICT.items() if '\n' + a + '|' not in '\n' + t)
if add: open(d, 'a', encoding='utf8').write(('' if t.endswith('\n') else '\n') + add); print('dict-el +', add.count('\n'))
