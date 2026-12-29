"""People page, "Crossing universes": what you have in common is worked out from YOUR universe, not a fixed list.
Gabriele 2026-12-28 11:32 PM ET, on matching people by their books: "why is not built yet?", then 11:36 PM ET
"built it and then merge" for the same author and the same topics.
- Each sample person has their own books and films (PEOPLE below: kind, title, author, hidden table topics).
  Your side is the list saved by My universe (localStorage tc-myuni-readings-v4), or the sample universe when
  nothing is saved; a new member with nothing saved crosses nobody.
- Three links, strongest first: the same book or film; the same author with another book; books about the
  topics you read most (your top three table topics, from the hidden topics of your books).
  A person who shares only topics is listed last, with "Reads about the same topics".
- Order: a shared title counts 10, a shared author 3, a shared topic 1, each times how much you liked yours
  (Mind-blowing 3, Pleasant 2, Not so inspiring 1; topics count 1 each).
Idempotent, marker "tc-livecross". Both people.html, after wavelength/ and book-shelves/patch.py (it reads the
shelves and book topics from the patched My universe page), before lang-dormant/ and fouc/.
  python3 book-shelves/patch_people.py
"""
import json, pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
PEOPLE = {"Priya": [["b", "The Myth of Sisyphus", "Camus", ["Philosophy", "Wellbeing"]], ["b", "In Patagonia", "Chatwin", ["Travel"]],
                    ["b", "Siddhartha", "Hesse", ["Religion", "Books & Films"]], ["f", "Before Sunrise", "Richard Linklater", []], ["f", "Perfect Days", "Wim Wenders", []]],
          "Gregory": [["b", "Meditations", "Marcus Aurelius", ["Philosophy", "Wellbeing"]], ["b", "Being and Time", "Heidegger", ["Philosophy"]],
                      ["b", "Fear and Trembling", "Kierkegaard", ["Philosophy", "Religion"]], ["f", "The Seventh Seal", "Ingmar Bergman", []]],
          "Yuki": [["b", "The Poetics of Space", "Bachelard", ["Home", "Philosophy"]], ["f", "Spirited Away", "Hayao Miyazaki", []], ["f", "Perfect Days", "Wim Wenders", []]],
          "Amara": [["b", "The Human Condition", "Arendt", ["Philosophy", "Society"]], ["b", "The Overstory", "Powers", ["Science & Tech", "Books & Films"]], ["f", "Arrival", "Denis Villeneuve", []]],
          "Mia": [["b", "Meditations", "Marcus Aurelius", ["Philosophy", "Wellbeing"]], ["b", "The Plague", "Camus", ["Philosophy", "Society"]], ["f", "Paris, Texas", "Wim Wenders", []]],
          "Omar": [["b", "Thinking, Fast and Slow", "Kahneman", ["Science & Tech", "Wellbeing"]], ["b", "Discipline and Punish", "Foucault", ["Philosophy", "Society", "History"]]],
          "Elif": [["f", "The Seventh Seal", "Ingmar Bergman", []], ["b", "The Varieties of Religious Experience", "James", ["Religion", "Wellbeing"]]],
          "Noah": [["b", "The Human Condition", "Arendt", ["Philosophy", "Society"]], ["b", "Eichmann in Jerusalem", "Arendt", ["History", "Society"]],
                   ["b", "The Guns of August", "Tuchman", ["History"]]],
          "Marco": [["b", "The Craftsman", "Sennett", ["Craft", "Society"]], ["b", "Shop Class as Soulcraft", "Crawford", ["Craft", "Work & Money"]]],
          "Lena": [["b", "Sustainable Energy Without the Hot Air", "MacKay", ["Science & Tech"]]],
          "Ana": [["b", "The Golden Bough", "Frazer", ["Religion", "History"]], ["b", "Braiding Sweetgrass", "Kimmerer", ["Science & Tech", "Home"]]],
          "Kofi": [["b", "The Boy Who Harnessed the Wind", "Kamkwamba", ["Science & Tech"]], ["b", "Long Walk to Freedom", "Mandela", ["History", "Society"]]],
          "Tom": [["b", "Zen and the Art of Motorcycle Maintenance", "Pirsig", ["Philosophy", "Craft", "Travel"]]]}
# the sample universe, with the ratings and the hidden topics My universe gives it
mu = (root / "help/live-pages/myuniverse.html").read_text(encoding="utf8")
RT = json.loads(re.search(r"const RT=(\[.*?\]);\n", mu).group(1)); GN = json.loads(re.search(r"const GENRES=(\[.*?\]);", mu).group(1))
SBK = json.loads(re.search(r",SBK=(\{.*?\}),STOP=", mu).group(1))
W = {"yes": 3, "maybe": 2, "no": 1}; SEED = []; seen = set()
for t in RT:
    for j, b in enumerate(t["b"]):
        if b[0].lower() in seen: continue
        seen.add(b[0].lower()); SEED.append([b[0], W[["yes", "yes", "maybe", "yes", "maybe", "no"][j % 6]], b[1], SBK.get(b[0].lower(), [0, [t["n"]]])[1]])
for g in GN:
    for j, b in enumerate(g["f"]): SEED.append([b[0], W[["yes", "maybe", "yes"][j % 3]], b[1], []])
DICT = {"author": ["autore", "autor"], "authors": ["autori", "autores"],
        "Reads about the same topics": ["Legge sugli stessi temi", "Lee sobre los mismos temas"]}
J = lambda x: json.dumps(x, ensure_ascii=False, separators=(",", ":"))
NEW = ('/*tc-livecross*/(function(D,N){if(D)for(var k in N)if(!(k in D))D[k]=N[k]})(window.TCI18N_DICT,' + J(DICT) + ');\n'
 'const PB=' + J(PEOPLE) + ';\n'
 '/* your universe: titles, authors and the topics you read most */\n'
 'const MINE=(function(){let L=' + J(SEED) + ';try{const raw=localStorage.getItem("tc-myuni-readings-v4"),w={yes:3,maybe:2,no:1};\n'
 '  if(raw){L=[];(JSON.parse(raw)||[]).forEach(g=>(g&&g.b||[]).forEach(x=>{if(x&&x.t)L.push([x.t,w[x.imp]||2,x.a||"",Array.isArray(x.tp)?x.tp:[]])}))}else if(localStorage.getItem("tc-new")==="1")L=[]}catch(e){}\n'
 '  const t={},a=[],tw={};L.forEach(([ti,wt,au,tp])=>{t[String(ti).trim().toLowerCase()]=wt;if(au)a.push([String(au).trim().toLowerCase(),wt,String(ti).trim().toLowerCase()]);tp.forEach(x=>{tw[x]=(tw[x]||0)+wt})});\n'
 '  return {t,a,top:Object.keys(tw).sort((x,y)=>tw[y]-tw[x]).slice(0,3)}})();\n'
 'const sameAu=(x,y)=>x===y||x.endsWith(" "+y)||y.endsWith(" "+x);\n'
 'const WLC={},WAC={},WTC={};\n'
 'const wl=u=>WLC[u.n]||(WLC[u.n]=(PB[u.n]||[]).filter(x=>MINE.t[x[1].toLowerCase()]));\n'
 '/* the same author, with a book or film that is not one you share */\n'
 'const wa=u=>WAC[u.n]||(WAC[u.n]=(PB[u.n]||[]).filter(x=>!MINE.t[x[1].toLowerCase()]&&x[2]&&MINE.a.some(m=>sameAu(m[0],x[2].toLowerCase()))).map(x=>x[2]).filter((x,i,A)=>A.indexOf(x)===i));\n'
 'const wt=u=>WTC[u.n]||(WTC[u.n]=MINE.top.filter(t=>(PB[u.n]||[]).some(x=>(x[3]||[]).includes(t))));\n'
 'const wx=u=>wl(u).length||wa(u).length||wt(u).length;\n'
 'const wlScore=u=>wl(u).reduce((s,x)=>s+10*MINE.t[x[1].toLowerCase()],0)+wa(u).reduce((s,n)=>s+3*Math.max(...MINE.a.filter(m=>sameAu(m[0],n.toLowerCase())).map(m=>m[1])),0)+wt(u).length;/*end tc-livecross*/')
WLH = ('function wlHTML(u){const L=wl(u),A=wa(u),T=wt(u),b=L.filter(x=>x[0]==="b").length,f=L.length-b,parts=[],tr=x=>window.TCI18N&&TCI18N.t?TCI18N.t(x):x;'
 'if(b)parts.push(`<b>${b}</b> <span>${b===1?"book":"books"}</span>`);if(f)parts.push(`<b>${f}</b> <span>${f===1?"film":"films"}</span>`);'
 'if(A.length)parts.push(`<b>${A.length}</b> <span>${tr(A.length===1?"author":"authors")}</span>`);const only=!L.length&&!A.length;'
 'return `<div class="wl"><div class="wlh"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2 12c2.5-5 5-5 7.5 0s5 5 7.5 0 3.8-3.4 5-1.5"/></svg>${only?`<span>${tr("Reads about the same topics")}</span>`:parts.join(" · ")+" <span>in common</span>"}</div>'
 '<ul>${L.map(([k,t])=>`<li class="${k}" data-noi18n>${esc(t)}</li>`).join("")}${A.map(a=>`<li class="a" data-noi18n>${esc(a)}</li>`).join("")}${only?T.map(t=>`<li class="tp" style="--c:${C[t]||"#A9B0D6"}">${tr(t)}</li>`).join(""):""}</ul></div>`}/*tc-livecross-html*/')
CSS = ('<style id="tc-livecross-css">/* Crossing universes: a shared author, and shared topics */\n'
 '.wl li.a{font-style:normal}.wl li.a::before{background:#C9A7FF}\n'
 '.wl li.tp{font-style:normal}.wl li.tp::before{background:var(--c)}\n</style>')
OLD_SORT = 'L.sort((a,b)=>wl(b).length-wl(a).length||k(a)-k(b))'
SORT1 = 'L.sort((a,b)=>wlScore(b)-wlScore(a)||wl(b).length-wl(a).length||k(a)-k(b))'
for name in ("help/live-pages/people.html", "invite/pages/people.html"):
    p = root / name; s = o = p.read_text(encoding="utf8")
    if "/*tc-livecross*/" in s:
        s = re.sub(r"/\*tc-livecross\*/.*?/\*end tc-livecross\*/", lambda m: NEW, s, count=1, flags=re.S)
    else:
        s, n = re.subn(r"const WL=\{.*?\};\nconst wl=u=>WL\[u\.n\]\|\|\[\];", lambda m: NEW, s, count=1); assert n == 1, name
    if OLD_SORT in s: s = s.replace(OLD_SORT, SORT1)
    assert s.count(SORT1) == 1, name
    s, n = re.subn(r"function wlHTML\(u\)\{[^\n]*", lambda m: WLH, s, count=1); assert n == 1, name
    s = s.replace('if(S.f==="wave"&&!wl(u).length)return false;', 'if(S.f==="wave"&&!wx(u))return false;'); assert 'S.f==="wave"&&!wx(u)' in s, name
    if '<style id="tc-livecross-css">' in s: s = re.sub(r'<style id="tc-livecross-css">.*?</style>', lambda m: CSS, s, count=1, flags=re.S)
    else: i = s.rfind("</body>"); s = (s[:i] + CSS + "\n" + s[i:]) if i > 0 else s.rstrip("\n") + "\n" + CSS + "\n"
    if s != o: p.write_text(s, encoding="utf8")
    print(name, "patched" if s != o else "already patched")
