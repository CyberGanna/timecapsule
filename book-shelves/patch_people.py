"""People page, "Crossing universes": what you have in common is worked out from YOUR universe, not a fixed list.
Gabriele 2026-12-28 11:32 PM ET, on matching people by their books: "why is not built yet?"
- Each sample person has their own books and films (PEOPLE below). A person crosses your universe when one of
  theirs is also in yours: the list saved by My universe (localStorage tc-myuni-readings-v4), or the sample
  universe when nothing is saved; a new member with nothing saved crosses nobody.
- Order: what you loved counts most (Mind-blowing 3, Pleasant 2, Not so inspiring 1), then how many you share.
Idempotent, marker "tc-livecross". Both people.html, after wavelength/, before lang-dormant/ and fouc/.
  python3 book-shelves/patch_people.py
"""
import json, pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
PEOPLE = {"Priya": [["b", "The Myth of Sisyphus"], ["b", "In Patagonia"], ["b", "Siddhartha"], ["f", "Before Sunrise"], ["f", "Perfect Days"]],
          "Gregory": [["b", "Meditations"], ["b", "Being and Time"], ["b", "Fear and Trembling"], ["f", "The Seventh Seal"]],
          "Yuki": [["b", "The Poetics of Space"], ["f", "Spirited Away"], ["f", "Perfect Days"]],
          "Amara": [["b", "The Human Condition"], ["b", "The Overstory"], ["f", "Arrival"]],
          "Mia": [["b", "Meditations"], ["f", "Paris, Texas"]], "Omar": [["b", "Thinking, Fast and Slow"], ["b", "Discipline and Punish"]],
          "Elif": [["f", "The Seventh Seal"], ["b", "The Varieties of Religious Experience"]],
          "Noah": [["b", "The Human Condition"], ["b", "The Guns of August"]], "Marco": [["b", "The Craftsman"], ["b", "Shop Class as Soulcraft"]],
          "Lena": [["b", "Sustainable Energy Without the Hot Air"]]}
# the sample universe, with the same ratings My universe gives it
mu = (root / "help/live-pages/myuniverse.html").read_text(encoding="utf8")
RT = json.loads(re.search(r"const RT=(\[.*?\]);\n", mu).group(1)); GN = json.loads(re.search(r"const GENRES=(\[.*?\]);", mu).group(1))
W = {"yes": 3, "maybe": 2, "no": 1}; SEED = {}
for t in RT:
    for j, b in enumerate(t["b"]): SEED.setdefault(b[0].lower(), W[["yes", "yes", "maybe", "yes", "maybe", "no"][j % 6]])
for g in GN:
    for j, b in enumerate(g["f"]): SEED.setdefault(b[0].lower(), W[["yes", "maybe", "yes"][j % 3]])
J = lambda x: json.dumps(x, ensure_ascii=False, separators=(",", ":"))
NEW = ('/*tc-livecross*/const PB=' + J(PEOPLE) + ';\n'
 'const MINE=(function(){try{const raw=localStorage.getItem("tc-myuni-readings-v4");if(raw){const m={},w={yes:3,maybe:2,no:1};(JSON.parse(raw)||[]).forEach(g=>(g&&g.b||[]).forEach(x=>{if(x&&x.t)m[String(x.t).trim().toLowerCase()]=w[x.imp]||2}));return m}'
 'if(localStorage.getItem("tc-new")==="1")return {}}catch(e){}return ' + J(SEED) + '})();\n'
 'const WLC={},wl=u=>WLC[u.n]||(WLC[u.n]=(PB[u.n]||[]).filter(x=>MINE[x[1].toLowerCase()]));\n'
 'const wlScore=u=>wl(u).reduce((a,x)=>a+MINE[x[1].toLowerCase()],0);/*end tc-livecross*/')
OLD_SORT = 'L.sort((a,b)=>wl(b).length-wl(a).length||k(a)-k(b))'
NEW_SORT = 'L.sort((a,b)=>wlScore(b)-wlScore(a)||wl(b).length-wl(a).length||k(a)-k(b))'
for name in ("help/live-pages/people.html", "invite/pages/people.html"):
    p = root / name; s = o = p.read_text(encoding="utf8")
    if "/*tc-livecross*/" in s:
        s = re.sub(r"/\*tc-livecross\*/.*?/\*end tc-livecross\*/", lambda m: NEW, s, count=1, flags=re.S)
    else:
        s, n = re.subn(r"const WL=\{.*?\};\nconst wl=u=>WL\[u\.n\]\|\|\[\];", lambda m: NEW, s, count=1); assert n == 1, name
        assert s.count(OLD_SORT) == 1, name
        s = s.replace(OLD_SORT, NEW_SORT)
    if s != o: p.write_text(s, encoding="utf8")
    print(name, "patched" if s != o else "already patched")
