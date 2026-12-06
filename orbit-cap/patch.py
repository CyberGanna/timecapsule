"""Universe map shows at most 8 orbits (Karim 2026-12-06).
Up to 8 topics: one orbit each. More than 8: the 7 biggest keep their orbits and the rest share one
faint outer orbit "Other"; tapping a planet on it opens the full list of topics (same as the photo).
Only the drawing is capped: the topic list under the map and the photo list still show every topic.
Idempotent. Usage: python3 orbit-cap/patch.py (Profile v2; after film-genres/, before fouc/). Gregory shows 14 book topics; ?few shows his original 6."""
import re,pathlib,json
root=pathlib.Path(__file__).resolve().parent.parent
p=root/'profile/timecapsule-profile-v2.html'; s=p.read_text()
CAP=('/*orbit-cap*/window.__tcCap=function(A){var S=A&&A.__src?A.__src:A;if(!S||S.length<=8)return S;'
 'var idx=S.map(function(x,i){return i}).sort(function(p,q){return S[q].b.length-S[p].b.length||p-q});'
 'var keep=idx.slice(0,7).sort(function(p,q){return p-q}),rest=idx.slice(7).sort(function(p,q){return p-q});'
 'var out=keep.map(function(i){return S[i]});var ob=[];rest.forEach(function(i){ob=ob.concat(S[i].b)});'
 'out.push({n:"Other",c:"#8A90B8",b:ob,other:1});out.__src=S;return out};'
 'document.addEventListener("click",function(e){var g=e.target&&e.target.closest&&e.target.closest("#uni g.bk");if(!g)return;'
 'var l=g.getAttribute("aria-label")||"";if(l.slice(-7)!==", Other")return;e.stopImmediatePropagation();e.preventDefault();'
 'var sun=document.querySelector("#uni .sunav");if(sun)sun.dispatchEvent(new MouseEvent("click",{bubbles:true,cancelable:true}))},true);/*/orbit-cap*/')
s=re.sub(r'/\*orbit-cap\*/.*?/\*/orbit-cap\*/','',s,flags=re.S)
OLD='var ROWS=function(n){'
assert s.count(OLD)==1
s=s.replace(OLD,CAP+OLD,1)
U='function universe(){\n base();'
if 'function universe(){T=window.__tcCap?window.__tcCap(T):T;' not in s:
    assert s.count(U)==1; s=s.replace(U,'function universe(){T=window.__tcCap?window.__tcCap(T):T;\n base();',1)
# Other in four languages
D={"Other":["Altro","Otros","Άλλα"]}
DIN='/*tc-ocap-dict*/(function(D,N){if(!D)return;for(var k in N)if(!(k in D))D[k]=N[k]})(window.TCI18N_DICT,'+json.dumps(D,ensure_ascii=False)+');/*/tc-ocap-dict*/'
s=re.sub(r'/\*tc-ocap-dict\*/.*?/\*/tc-ocap-dict\*/','',s,flags=re.S)
m=re.search(r'\(function\(\)\{\s*var W=window;if\(W\.TCI18N\)return;',s); assert m
s=s[:m.start()]+DIN+s[m.start():]
p.write_text(s);print('orbit cap ok')
# "Other" is always the outermost orbit
s=p.read_text()
O='RK=T.map(function(x,i){return i}).sort(function(p,q){return T[p].b.length-T[q].b.length||p-q})'
N='RK=T.map(function(x,i){return i}).sort(function(p,q){return (T[p].other?1e9:T[p].b.length)-(T[q].other?1e9:T[q].b.length)||p-q})'
if O in s: s=s.replace(O,N,1); p.write_text(s)
assert N in s; print('other outermost')
# Gregory's books have 14 topics so the Other orbit shows (Karim 2026-12-06); ?few hides the extra 8
s=p.read_text()
DEMO=('/*orbit-cap-demo*/if(!/[?&]few\\b/.test(location.search))T.push.apply(T,'+json.dumps([
 {"n":"Science","c":"#8BE38B","b":[["A Brief History of Time","Hawking"],["The Selfish Gene","Dawkins"]]},
 {"n":"History","c":"#E8C07A","b":[["The Guns of August","Tuchman"]]},
 {"n":"Society","c":"#FFD166","b":[["Bowling Alone","Putnam"],["Democracy in America","Tocqueville"]]},
 {"n":"Wellbeing","c":"#9BE7C4","b":[["Man's Search for Meaning","Frankl"]]},
 {"n":"Art","c":"#FF6F91","b":[["Ways of Seeing","Berger"]]},
 {"n":"Music","c":"#9FA8FF","b":[["The Rest Is Noise","Ross"]]},
 {"n":"Languages","c":"#E8E4D8","b":[["The Language Instinct","Pinker"]]},
 {"n":"Work & Tech","c":"#A9B8D9","b":[["The Shallows","Carr"]]}])+');/*/orbit-cap-demo*/')
s=re.sub(r'/\*orbit-cap-demo\*/.*?/\*/orbit-cap-demo\*/','',s,flags=re.S)
A='var RT=window.__RT=T,'
assert s.count(A)==1
s=s.replace(A,DEMO+A,1);p.write_text(s);print('gregory 14 topics')
