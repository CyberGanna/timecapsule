"""My universe: books sit on shelves like in a bookshop, and each book carries hidden table topics for matching.
Gabriele 2026-12-28 11:17 PM ET: "the books topics are not really the same as our topics. That's not how a book
store or library would catalogue them. They would have fiction, non fiction, biographies, etc..." and 11:20 PM ET:
"The whole point of having the universe was to match making and suggest tables, so how do we do the connection?"
- 13 shelves (SHELVES below). No "Non-fiction" shelf (every shelf but Fiction and Poetry is that) and no
  "New topic..." any more. Films keep their genres.
- Each book keeps `tp`: one to three of the 15 table topics. People never see or fill them in: a known book gets
  its own (BOOKS below), any other book takes its shelf's topic. This is the link to tables and people.
- Books already saved in a browser move to their shelf on load (books without `tp`); a topic someone made up
  keeps its own section.
- Profile (profile/timecapsule-profile-v2.html): the Books map and its list use the same shelves ("All shelves",
  "N shelves"; films say genres); two conversations that had slipped into the book list are left out.
- "A table for you ... Because you loved <book>": one table, picked by the same author first, then by topic,
  counting Mind-blowing 3, Pleasant 1, Not so inspiring 0. It opens that table on the Tables page (#table=N).
Idempotent, marker "tc-shelves". Run after topic-saved/ and film-genres/, before lang-dormant/ and fouc/.
When the 15 topics or the sample tables change, update SHELVES / TABLES here.
  python3 book-shelves/patch.py
"""
import json, pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
# shelf, colour, table topic a book takes when we know nothing else about it
SHELVES = [["Fiction", "#FFA8A8", "Books & Films"], ["Poetry & plays", "#9FA8FF", "Books & Films"],
           ["Biography & memoir", "#FF9E8A", "Books & Films"], ["History", "#E8B577", "History"],
           ["Philosophy", "#F4A6D7", "Philosophy"], ["Religion & spirituality", "#C9A7FF", "Religion"],
           ["Science & nature", "#8BE38B", "Science & Tech"], ["Society & politics", "#FFD166", "Society"],
           ["Mind & wellbeing", "#9BE7C4", "Wellbeing"], ["Business & money", "#A9B8D9", "Work & Money"],
           ["Art & design", "#FF6F91", "Art & Design"], ["Travel", "#E9F27A", "Travel"],
           ["Home, food & craft", "#7FF0F2", "Home"]]
# where a book filed under an old table topic goes
OLD = {"philosophy": "Philosophy", "religion": "Religion & spirituality", "home": "Home, food & craft",
       "craft": "Home, food & craft", "travel": "Travel", "science & tech": "Science & nature", "history": "History",
       "society": "Society & politics", "wellbeing": "Mind & wellbeing", "books & films": "Fiction",
       "work & money": "Business & money", "languages": "Society & politics", "sport": "Mind & wellbeing",
       "art & design": "Art & design", "music": "Art & design"}
TOPICS = ["Philosophy", "Religion", "Home", "Craft", "Travel", "Science & Tech", "History", "Society", "Wellbeing",
          "Books & Films", "Work & Money", "Languages", "Sport", "Art & Design", "Music"]
# sample books we know: shelf, table topics
BOOKS = {"the republic": ["Philosophy", ["Philosophy", "Society"]], "the human condition": ["Philosophy", ["Philosophy", "Society"]],
         "meditations": ["Philosophy", ["Philosophy", "Wellbeing"]], "fear and trembling": ["Philosophy", ["Philosophy", "Religion"]],
         "the second sex": ["Philosophy", ["Philosophy", "Society"]], "the myth of sisyphus": ["Philosophy", ["Philosophy", "Wellbeing"]],
         "the origin of the work of art": ["Philosophy", ["Philosophy", "Art & Design"]],
         "discipline and punish": ["Philosophy", ["Philosophy", "Society", "History"]], "i and thou": ["Philosophy", ["Philosophy", "Religion"]],
         "the phenomenon of life": ["Philosophy", ["Philosophy", "Science & Tech"]],
         "the varieties of religious experience": ["Religion & spirituality", ["Religion", "Wellbeing"]],
         "god without being": ["Religion & spirituality", ["Religion", "Philosophy"]],
         "the poetics of space": ["Philosophy", ["Home", "Philosophy"]], "the architecture of happiness": ["Art & design", ["Home", "Art & Design"]],
         "shop class as soulcraft": ["Home, food & craft", ["Craft", "Work & Money"]], "the craftsman": ["Society & politics", ["Craft", "Society"]],
         "energy and civilization": ["History", ["Science & Tech", "History"]],
         "sustainable energy without the hot air": ["Science & nature", ["Science & Tech"]],
         "in patagonia": ["Travel", ["Travel"]], "on the road": ["Fiction", ["Travel", "Society"]],
         "a brief history of time": ["Science & nature", ["Science & Tech"]], "the selfish gene": ["Science & nature", ["Science & Tech"]],
         "the guns of august": ["History", ["History"]], "bowling alone": ["Society & politics", ["Society"]],
         "democracy in america": ["Society & politics", ["Society", "History"]],
         "man's search for meaning": ["Biography & memoir", ["Wellbeing", "Philosophy"]], "ways of seeing": ["Art & design", ["Art & Design"]],
         "the rest is noise": ["Art & design", ["Music", "History"]], "the language instinct": ["Science & nature", ["Languages", "Science & Tech"]],
         "the shallows": ["Science & nature", ["Science & Tech", "Society"]]}
# upcoming sample tables of the Tables page without a chair of yours: id, title, topic, host, days from now, hour, minute, author
TABLES = [[11, "Happiness at work, with Camus", "Philosophy", "Priya", 3, 19, 0, "Camus"],
          [20, "Is happiness a skill?", "Wellbeing", "Mia", 0, 0, 30, ""], [14, "Does travel still change us?", "Travel", "Priya", 0, 0, 20, ""],
          [19, "Learning a craft as an adult", "Craft", "Ana", 0, 0, 10, ""], [9, "Small homes, big lives", "Home", "Yuki", 1, 19, 0, ""],
          [10, "Who writes history?", "History", "Omar", 2, 17, 0, ""],
          [15, "Can we be good without God?", "Religion", "Elif", 0, 0, 45, ""],
          [30, "Can we still disagree without hating each other?", "Society", "Lena", 1, 20, 0, ""],
          [4, "How do minds make decisions?", "Science & Tech", "David", 0, 0, 95, ""]]
TCOL = {"Philosophy": "#F4A6D7", "Religion": "#C9A7FF", "Home": "#7FF0F2", "Craft": "#FF9E8A", "Travel": "#E9F27A", "Science & Tech": "#8BE38B",
        "History": "#E8B577", "Society": "#FFD166", "Wellbeing": "#9BE7C4"}
INTRO_OLD = "The books and films that shape how you think. Books are organized by topic, films by genre. Add a favourite and it becomes part of the map on your profile."
INTRO = "The books and films that shape how you think. Books sit on shelves, like in a bookshop. Films are grouped by genre. What you add helps us find tables and people for you."
DICT = {INTRO: ["I libri e i film che formano il tuo modo di pensare. I libri stanno sugli scaffali, come in libreria. I film sono raggruppati per genere. Quello che aggiungi ci aiuta a trovare tavoli e persone per te.",
                "Los libros y las películas que forman tu manera de pensar. Los libros están en estantes, como en una librería. Las películas se agrupan por género. Lo que añades nos ayuda a encontrar mesas y personas para ti."],
        "Shelf": ["Scaffale", "Estante"], "shelf": ["scaffale", "estante"], "shelves": ["scaffali", "estantes"],
        "Fiction": ["Narrativa", "Ficción"], "Poetry & plays": ["Poesia e teatro", "Poesía y teatro"],
        "Biography & memoir": ["Biografie e memorie", "Biografías y memorias"], "Religion & spirituality": ["Religione e spiritualità", "Religión y espiritualidad"],
        "Science & nature": ["Scienza e natura", "Ciencia y naturaleza"], "Society & politics": ["Società e politica", "Sociedad y política"],
        "Mind & wellbeing": ["Mente e benessere", "Mente y bienestar"], "Business & money": ["Affari e denaro", "Negocios y dinero"],
        "Art & design": ["Arte e design", "Arte y diseño"], "Home, food & craft": ["Casa, cucina e artigianato", "Hogar, cocina y oficios"],
        "A table for you": ["Un tavolo per te", "Una mesa para ti"], "Because you loved": ["Perché hai amato", "Porque te encantó"],
        "Because you read": ["Perché hai letto", "Porque leíste"], "See the table": ["Vedi il tavolo", "Ver la mesa"], "Host": ["Ospita", "Organiza"],
        "Today": ["Oggi", "Hoy"], "Tomorrow": ["Domani", "Mañana"]}
J = lambda x: json.dumps(x, ensure_ascii=False, separators=(",", ":"))
JS = ('/*tc-shelves*/\n(function(D,N){if(D)for(var k in N)if(!(k in D))D[k]=N[k]})(window.TCI18N_DICT,' + J(DICT) + ');\n'
 'const SHELF=' + J(SHELVES) + ',SOLD=' + J(OLD) + ',SBK=' + J(BOOKS) + ',STOP=' + J(TOPICS) + ',STAB=' + J(TABLES) + ',STCOL=' + J(TCOL) + ';\n'
 '/* the hidden table topics of a book: its own when we know the book, else its shelf\'s */\n'
 'function tcTopics(title,shelf){const k=SBK[String(title).trim().toLowerCase()];if(k)return k[1].slice();const s=SHELF.find(x=>x[0]===shelf);return s?[s[2]]:[]}\n'
 '/* shelves in bookshop order, then topics people made up, then film genres */\n'
 'function tcOrder(){const rank=t=>t.g?2000:(i=>i<0?1000:i)(SHELF.findIndex(x=>x[0]===t.n));R=R.map((t,i)=>[t,i]).sort((a,b)=>rank(a[0])-rank(b[0])||a[1]-b[1]).map(x=>x[0])}\n'
 '(function(){let ch=false;const get=n=>{let s=R.find(t=>!t.g&&t.n===n);if(!s){const d=SHELF.find(x=>x[0]===n);s={n:n,c:d[1],b:[]};R.push(s)}return s};\n'
 '  R.slice().forEach(t=>{if(!t||t.g||!Array.isArray(t.b))return;const here=SHELF.find(x=>x[0]===t.n);if(here&&t.c!==here[1]){t.c=here[1];ch=true}\n'
 '    t.b.slice().forEach(b=>{if(!b||(b.k||"book")!=="book"||Array.isArray(b.tp))return;ch=true;const k=SBK[String(b.t).trim().toLowerCase()];\n'
 '      const to=k?k[0]:here?t.n:SOLD[String(t.n).toLowerCase()];b.tp=k?k[1].slice():here?[here[2]]:STOP.filter(x=>x.toLowerCase()===String(t.n).toLowerCase());\n'
 '      if(to&&to!==t.n){t.b.splice(t.b.indexOf(b),1);const s=get(to);if(!s.b.some(x=>x.t===b.t&&x.a===b.a&&(x.k||"book")==="book"))s.b.push(b)}})});\n'
 '  if(ch){R=R.filter(t=>t&&(t.g||t.b.length||SHELF.some(x=>x[0]===t.n)));tcOrder();try{if(localStorage.getItem(KEY))localStorage.setItem(KEY,JSON.stringify(R))}catch(e){}}})();\n'
 '/* one table for you, from your books: same author first, then shared topics; what you loved counts most */\n'
 'function tcSug(){const el=$("tcsug");if(!el)return;const tr=x=>esc(window.TCI18N?TCI18N.t(x):x),W={yes:3,maybe:1,no:0};let best=null;\n'
 '  if(K.kind==="book")STAB.forEach(([id,title,topic,host,dd,hh,mm,au])=>{let sc=0,bk=null,bw=-1;\n'
 '    R.forEach(t=>{if(!t.g)t.b.forEach(b=>{if((b.k||"book")!=="book")return;const w=W[b.imp]==null?1:W[b.imp];if(!w)return;\n'
 '      const same=au&&b.a&&b.a.toLowerCase().includes(au.toLowerCase()),tp=(b.tp||[]).includes(topic);if(!same&&!tp)return;const v=same?w*10:w;sc+=v;if(v>bw){bw=v;bk=b}})});\n'
 '    if(bk&&(!best||sc>best.sc))best={sc,id,title,topic,host,dd,hh,mm,bk}});\n'
 '  if(!best){el.hidden=true;el.innerHTML="";return}\n'
 '  const d=new Date();if(best.dd)d.setDate(d.getDate()+best.dd),d.setHours(best.hh,best.mm,0,0);else d.setTime(Math.ceil((d.getTime()+best.mm*60000)/3e5)*3e5);\n'
 '  const k=Math.round((new Date(d).setHours(0,0,0,0)-new Date().setHours(0,0,0,0))/864e5),day=k===0?tr("Today"):k===1?tr("Tomorrow"):["Sun","Mon","Tue","Wed","Thu","Fri","Sat"][d.getDay()]+" "+d.getDate()+" "+["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"][d.getMonth()];\n'
 '  const tm=(d.getHours()%12||12)+":"+String(d.getMinutes()).padStart(2,"0")+" "+(d.getHours()<12?"AM":"PM");\n'
 '  el.hidden=false;el.innerHTML=`<a class="tcsug" href="agenda.html#table=${best.id}" target="_top"><span class="l">${tr("A table for you")}</span><b data-noi18n>${esc(best.title)}</b>`\n'
 '   +`<span class="m"><i style="background:${STCOL[best.topic]||"#A9B0D6"}"></i><span>${tr(best.topic)}</span> · <span>${tr("Host")}</span> <span data-noi18n>${esc(best.host)}</span> · <span class="tc-noampm">${day} · ${tm}</span></span>`\n'
 '   +`<span class="w"><span>${tr(best.bk.imp==="yes"?"Because you loved":"Because you read")}</span> <em data-noi18n>${esc(best.bk.t)}</em></span><span class="go">${tr("See the table")}</span></a>`}\n'
 '/*end tc-shelves*/\n')
CSS = ('<style id="tc-shelves-css">/* book-shelves: one table suggested from your books */\n'
 '.mu #tcsug{margin:18px 0 0}\n'
 '.mu .tcsug{display:grid;gap:6px;padding:16px 18px;border-radius:14px;background:#20264A;box-shadow:0 8px 22px rgba(6,9,28,.28);text-decoration:none;color:var(--fg);max-width:560px}\n'
 '.mu .tcsug .l{font-size:12.5px;color:var(--mute)}\n'
 '.mu .tcsug b{font-weight:600;font-size:17px;line-height:1.3}\n'
 '.mu .tcsug .m{font-size:13.5px;color:var(--soft,#C9CFF0);display:block}\n'
 '.mu .tcsug .m i{display:inline-block;width:8px;height:8px;border-radius:50%;margin-right:7px}\n'
 '.mu .tcsug .w{font-size:14px;color:var(--mute);margin-top:4px}\n'
 '.mu .tcsug .w em{font-style:italic;color:var(--fg)}\n'
 '.mu .tcsug .go{font-size:14px;font-weight:500;color:#17C3C8;text-decoration:underline;text-underline-offset:3px;margin-top:2px;justify-self:start}\n'
 '.mu .tcsug:focus-visible{outline:2px solid #17C3C8;outline-offset:3px}\n'
 '</style>')
f = root / "help/live-pages/myuniverse.html"; s = o = f.read_text(encoding="utf8")
def once(old, new):
    global s
    assert s.count(old) == 1, old[:70]
    s = s.replace(old, new)
if "/*tc-shelves*/" in s:
    s = re.sub(r"/\*tc-shelves\*/\n.*?/\*end tc-shelves\*/\n", lambda m: JS, s, count=1, flags=re.S)
    s = re.sub(r'<style id="tc-shelves-css">.*?</style>', lambda m: CSS, s, count=1, flags=re.S)
else:
    once("/*end tc-topicsaved*/\n", "/*end tc-topicsaved*/\n" + JS)
    s, n = re.subn(r"const TALL=\[\[.*?\]\];", lambda m: "const TALL=SHELF;", s, count=1); assert n == 1
    once('+(f?"":`<option value="new">New topic…</option>`);$("fTop").innerHTML=o', ';$("fTop").innerHTML=o')
    once('$("fTopL").textContent=f?"Genre":"Topic"', '$("fTopL").textContent=f?"Genre":"Shelf"')
    once('R[ti].b.unshift({t,a:$("fA").value.trim(),k:kind,imp});lastNew=[ti,0];',
         'const nb={t,a:$("fA").value.trim(),k:kind,imp};if(kind==="book")nb.tp=tcTopics(t,R[ti].n);R[ti].b.unshift(nb);{const sx=R[ti];tcOrder();ti=R.indexOf(sx)}lastNew=[ti,0];')
    once('(nt===1?"genre":"genres"):(nt===1?"topic":"topics");', '(nt===1?"genre":"genres"):(nt===1?"shelf":"shelves");')
    once("  lastNew=null;\n}", "  lastNew=null;tcSug();\n}")
    once('<div id="rlist"></div>', '<div id="tcsug" hidden></div>\n    <div id="rlist"></div>')
    once(">" + INTRO_OLD + "<", ">" + INTRO + "<")
    i = s.rfind("</body>"); s = (s[:i] + CSS + "\n" + s[i:]) if i > 0 else s.rstrip("\n") + "\n" + CSS + "\n"
if s != o: f.write_text(s, encoding="utf8")
print("myuniverse", "patched" if s != o else "already patched")
# the Tables page opens one table from a link: agenda.html#table=11
HOOK = 'else if(location.hash==="#new")openCreate();'
for name in ("help/live-pages/agenda.html", "invite/pages/agenda.html"):
    p = root / name; t = p.read_text(encoding="utf8")
    if "/*tc-opentable*/" not in t:
        assert t.count(HOOK) == 1, name
        t = t.replace(HOOK, HOOK + '\n/*tc-opentable*/{const m=(location.hash||"").match(/[#&]table=(\\d+)/),t0=m&&T.find(x=>x.id===+m[1]);if(t0)setTimeout(()=>openSheet(t0),60)}')
        p.write_text(t, encoding="utf8"); print(name, "patched")
    else: print(name, "already patched")

# the profile: the Books map and list by shelf
PJS = ('/*tc-shelves*/(function(){var SH=' + J([x[:2] for x in SHELVES]) + ',OLD=' + J(OLD) + ',BK=' + J({k: v[0] for k, v in BOOKS.items()}) + ',out=[],films=[];'
 'function at(n){for(var i=0;i<SH.length;i++)if(SH[i][0]===n)return i;return -1}'
 'function get(n){var s=out.filter(function(o){return o.n===n})[0];if(!s){s={n:n,c:at(n)<0?"#A9B0D6":SH[at(n)][1],b:[]};out.push(s)}return s}'
 'T.forEach(function(th){var fb=th.b.filter(function(b){return b[3]==="film"});if(fb.length)films.push(Object.assign({},th,{b:fb}));'
 'th.b.forEach(function(b){if(b[3]==="film"||typeof b[3]==="number")return;/* a number there marks a conversation, not a book */'
 'var s=get(BK[String(b[0]).toLowerCase()]||(at(th.n)<0?OLD[String(th.n).toLowerCase()]:th.n)||th.n);if(!s.b.some(function(x){return x[0]===b[0]&&x[1]===b[1]}))s.b.push(b)})});'
 'out=out.map(function(s,i){return [s,i]}).sort(function(a,b){return (at(a[0].n)<0?99:at(a[0].n))-(at(b[0].n)<0?99:at(b[0].n))||a[1]-b[1]}).map(function(x){return x[0]});'
 'T.length=0;T.push.apply(T,out.concat(films))})();/*end tc-shelves*/')
PD = {k: DICT[k] for k in DICT if k in [x[0] for x in SHELVES] or k in ("shelves",)}
PD.update({"All shelves": ["Tutti gli scaffali", "Todos los estantes"], "All genres": ["Tutti i generi", "Todos los géneros"]})
f = root / "profile/timecapsule-profile-v2.html"; s = o = f.read_text(encoding="utf8")
if "/*tc-shelves*/" in s:
    s = re.sub(r"/\*tc-shelves\*/\(function\(\)\{var SH=.*?/\*end tc-shelves\*/", lambda m: PJS, s, count=1, flags=re.S)
else:
    once("/*/orbit-cap-demo*/var RT=window.__RT=T,", "/*/orbit-cap-demo*/" + PJS + "var RT=window.__RT=T,")
    once("""<span>'+T.length+'</span> topics</button>. <button type="button" class="caplink" data-act="all"><span>'+nb+'</span> books""",
         """<span>'+T.length+'</span> '+(window.__tcKind==="film"?"genres":"shelves")+'</button>. <button type="button" class="caplink" data-act="all"><span>'+nb+'</span> books""")
    once("""head.innerHTML='<span>All topics</span>""", """head.innerHTML='<span>'+(window.__tcKind==="film"?"All genres":"All shelves")+'</span>""")
    once("""window.__optMutVerb=k==='film'?'watched':'read'}""",
         """window.__optMutVerb=k==='film'?'watched':'read';window.__tcKind=k;var hh=document.querySelector('.opt-allhead span');if(hh)hh.textContent=k==='film'?'All genres':'All shelves'}""")
    once("window.TCI18N_DICT={", "window.TCI18N_DICT={" + J(PD)[1:-1] + ",")
if s != o: f.write_text(s, encoding="utf8")
print("profile", "patched" if s != o else "already patched")
