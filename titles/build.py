#!/usr/bin/env python3
"""Builds the book and film title search data (Gabriele 2026-12-24: a menu of real titles,
like the one for cities; a title that is not in the list can still be typed by hand).

Source: Wikidata (https://www.wikidata.org), structured data, CC0: free to use, no credit line needed.
Well-known works only: a book or film is kept when it has an article in at least MIN[kind]
languages of Wikipedia, and that number is also the order of the suggestions (best known first).
A book is also kept when it has an article in the English Wikipedia.

Usage: python3 titles/build.py <empty folder for the downloaded answers>
The folder keeps every answer of the Wikidata query service, so a stopped run picks up where it was.

One small file per first two letters of each word of a title or name (titles/data/b and /f), so the
page only loads what is being typed; a work is in the file of each of its words. Long lists are split
by three letters, and the two-letter file keeps the best known. A row is
[title, author or director, year, film genre (number in GENRES), other titles], trailing blanks left out.
Other titles are the original title and the Italian and Spanish ones, for the search only.
words() must match titles.js.
"""
import collections, hashlib, json, os, re, shutil, sys, time, unicodedata, urllib.parse, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "data")
API = "https://query.wikidata.org/sparql"
MIN = {"book": 6, "film": 8}
# what counts as a book or a film: "instance of" one of these
CLASS = {
    "book": "Q7725634 Q47461344 Q571 Q8261 Q277759 Q1667921 Q25379 Q5185279 Q49084 Q21198342 Q14406742 Q725377 Q37484 Q179461 Q116476516",
    "film": "Q11424 Q24869 Q202866 Q20650540 Q93204 Q24862 Q29168811 Q226730 Q506240",
}
MAKER = {"book": "P50", "film": "P57"}
GENRES = ["Drama", "Comedy", "Documentary", "Sci-fi & fantasy", "Thriller & crime", "Romance", "Animation", "History & war"]
# each Wikidata genre name of a film counts for the first line it matches ("romantic comedy" is a comedy)
GENRE_WORDS = [(2, "documentar"), (6, "animat|anime|cartoon"), (3, "science fiction|sci-fi|fantasy|superhero|dystopia|space|cyberpunk|monster|supernatural"),
               (7, r"\bwar\b|histor|biograph|biopic|peplum|western|samurai"), (4, "thriller|crime|noir|mystery|heist|gangster|horror|detective|spy|slasher|giallo|action|disaster"),
               (1, "comedy|comedi|parody|satire|slapstick|mockumentary"), (5, "romanc|romantic|melodrama|love"), (0, "drama")]
# the genre with most names wins; when they are level, the first of these
GENRE_FIRST = [2, 6, 7, 3, 4, 1, 5, 0]
# "instance of" that settles the genre by itself
GENRE_CLASS = {"Q93204": 2, "Q202866": 6, "Q20650540": 6, "Q29168811": 6}
STOP = set("the a an of and in to le la il lo i gli el los las les un una une del della dei delle al en con por para per da der die das und von van de du di des y e et".split())
SUB = {"ß": "ss", "ø": "o", "ł": "l", "đ": "d", "ð": "d", "æ": "ae", "œ": "oe", "ı": "i", "þ": "th", "ς": "σ"}

def words(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(SUB.get(c, c) for c in s if not "\u0300" <= c <= "\u036f" and c not in "'’ʼ`")
    return [w for w in re.split(r"[^a-z0-9\u0370-\u03ff\u0400-\u04ff]+", s) if w]

def ask(folder, q):
    """One question to the Wikidata query service; the answer is kept in `folder`."""
    p = os.path.join(folder, hashlib.sha1(q.encode()).hexdigest() + ".json")
    if os.path.exists(p): return json.load(open(p, encoding="utf8"))
    for wait in (5, 20, 60, 120, 240):
        try:
            req = urllib.request.Request(API, urllib.parse.urlencode({"query": q, "format": "json"}).encode(),
                                         {"User-Agent": "title-list-builder/1.0", "Accept": "application/sparql-results+json"})
            rows = json.load(urllib.request.urlopen(req, timeout=120))["results"]["bindings"]
            json.dump(rows, open(p, "w", encoding="utf8")); time.sleep(1); return rows
        except Exception as e:
            print("  again in", wait, "s:", e, file=sys.stderr); time.sleep(wait)
    raise SystemExit("Wikidata did not answer")

def name(item, var):
    """The English name of an item, or the name it has in every language ("mul": Wikidata keeps a
    name there when it is the same everywhere, and then often has no English one)."""
    return 'OPTIONAL{%s rdfs:label %s1 FILTER(LANG(%s1)="en")} OPTIONAL{%s rdfs:label %s2 FILTER(LANG(%s2)="mul")} BIND(COALESCE(%s1,%s2) AS %s)' % (item, var, var, item, var, var, var, var, var)

def fetch(folder, kind):
    """Every work of this kind that is known in enough languages, with its details."""
    known = {}; sure = {}
    for cls in CLASS[kind].split():
        for r in ask(folder, "SELECT ?w ?n WHERE{?w wdt:P31 wd:%s;wikibase:sitelinks ?n FILTER(?n>=%d)}" % (cls, MIN[kind])):
            i = r["w"]["value"].rsplit("/", 1)[1]; known[i] = int(r["n"]["value"])
            if cls in GENRE_CLASS: sure[i] = GENRE_CLASS[cls]
        # a book with an article in the English Wikipedia is kept whatever the number of languages (Gabriele 2026-12-30:
        # "books of Thomas Sowell are missing": his best known one has five articles; the launch is in English)
        if kind == "book":
            for r in ask(folder, "SELECT ?w ?n WHERE{?w wdt:P31 wd:%s;wikibase:sitelinks ?n FILTER(?n<%d) ?p schema:about ?w;schema:isPartOf <https://en.wikipedia.org/>}" % (cls, MIN[kind])):
                known[r["w"]["value"].rsplit("/", 1)[1]] = int(r["n"]["value"])
    ids = sorted(known, key=lambda i: (-known[i], i)); print(kind, len(ids), "works known in", MIN[kind], "languages or more" + (", or with an English article" if kind == "book" else ""))
    works = []
    for i in range(0, len(ids), 250):
        q = """SELECT ?w ?l (MIN(YEAR(?d)) AS ?y) (MIN(YEAR(?i)) AS ?y2) (GROUP_CONCAT(DISTINCT ?ml;separator="|") AS ?m) (GROUP_CONCAT(DISTINCT ?gl;separator="|") AS ?g)
 (GROUP_CONCAT(DISTINCT ?o;separator="|") AS ?alt) WHERE{VALUES ?w{%s} %s
 OPTIONAL{?w wdt:P577 ?d}
 OPTIONAL{?w wdt:P571 ?i}
 OPTIONAL{?w wdt:%s ?mk. %s}
 OPTIONAL{?w wdt:P136 ?gg. %s}
 OPTIONAL{{?w wdt:P1476 ?o}UNION{?w rdfs:label ?o FILTER(LANG(?o)="it"||LANG(?o)="es")}}}GROUP BY ?w ?l""" % (
            " ".join("wd:" + x for x in ids[i:i + 250]), name("?w", "?l") + " FILTER(BOUND(?l))", MAKER[kind], name("?mk", "?ml"), name("?gg", "?gl"))
        for r in ask(folder, q):
            v = lambda k: r[k]["value"] if k in r else ""
            works.append({"n": known[v("w").rsplit("/", 1)[1]], "sure": sure.get(v("w").rsplit("/", 1)[1]), "t": v("l").strip(), "y": v("y") or v("y2"), "m": v("m"), "g": v("g"), "alt": v("alt")})
        if i % 5000 == 0: print(" ", i, "of", len(ids))
    return works

def genre(names):
    count = collections.Counter()
    for n in names.lower().split("|"):
        for g, pat in GENRE_WORDS:
            if re.search(pat, n): count[g] += 1; break
    return max(GENRE_FIRST, key=lambda g: (count[g], -GENRE_FIRST.index(g)))

def rows_of(kind, works):
    """Works as rows, best known first, one per title + maker + year. The year is the first
    publication or release; only without one, the year the work was made."""
    seen = set(); rows = []
    for w in sorted(works, key=lambda w: -w["n"]):
        t = w["t"]; tw = words(t)
        if not tw or len(t) > 90 or re.fullmatch(r"Q\d+", t): continue
        makers = [m for m in w["m"].split("|") if m and not re.fullmatch(r"Q\d+", m) and not re.search(r"(?i)various|anonymous|unknown|group of", m)]
        a = ", ".join(makers[:2]); y = int(w["y"]) if re.fullmatch(r"\d{1,4}", w["y"]) else ""
        if (" ".join(tw), a, y) in seen or y == "" and (" ".join(tw), a) in seen: continue  # a series after its first book
        seen.update([(" ".join(tw), a, y), (" ".join(tw), a)])
        alt = []
        for o in w["alt"].split("|"):
            ow = words(o)
            if o and ow and ow != tw and len(o) <= 90 and not re.search(r"[^\u0000-\u04ff\u1e00-\u1fff\u2010-\u2027]", o) and all(words(x) != ow for x in alt): alt.append(o.strip())
        row = [t, a, y, (w["sure"] if w["sure"] is not None else genre(w["g"])) if kind == "film" else "", "|".join(alt[:3])]
        while row and row[-1] == "": row.pop()
        rows.append(row)
    return rows

def write(kind, rows):
    """The small files of one kind; gives back the list of them for titles.js."""
    out = os.path.join(OUT, kind[0]); shutil.rmtree(out, ignore_errors=True); os.makedirs(out)
    shard = collections.defaultdict(list)
    for r in rows:
        ws = set(words(r[0]) + words(r[1] if len(r) > 1 else "") + [x for a in (r[4].split("|") if len(r) > 4 else []) for x in words(a)])
        keys = {w for w in ws if len(w) > 1 and w not in STOP} or {w for w in ws if len(w) > 1}
        r = (r, keys)
        for two in {k[:2] for k in keys}: shard[two].append(r)
    name = lambda k: "".join(ch if ch.isascii() else "%x" % ord(ch) for ch in k)
    put = lambda k, rr: open(os.path.join(out, name(k) + ".json"), "w", encoding="utf8").write(json.dumps([r for r, _ in rr], ensure_ascii=False, separators=(",", ":")))
    have = []
    for k, rr in shard.items():
        if len(rr) < 1500: put(k, rr); have.append(name(k)); continue
        three = collections.defaultdict(list)
        for r in rr:
            for x in {w[:3] for w in r[1] if w[:2] == k and len(w) > 2}: three[x].append(r)
        put(k, [r for i, r in enumerate(rr) if i < 300 or k in r[1]]); have.append(name(k) + "+")
        for x, r3 in three.items(): put(x, r3); have.append(name(x))
    return " ".join(sorted(have))

def main(folder):
    have = {}
    for kind in ("book", "film"):
        rows = rows_of(kind, fetch(folder, kind)); have[kind] = write(kind, rows)
        print(kind, len(rows), "titles,", len(have[kind].split()), "files")
    p = os.path.join(HERE, "titles.js"); s = open(p, encoding="utf8").read()
    s, n = re.subn(r'var HAVE=\{.*?\};', lambda m: "var HAVE=" + json.dumps(have, ensure_ascii=False, separators=(",", ":")) + ";", s, count=1); assert n
    open(p, "w", encoding="utf8").write(s)

if __name__ == "__main__":
    if len(sys.argv) != 2: raise SystemExit(__doc__)
    os.makedirs(sys.argv[1], exist_ok=True); main(sys.argv[1])
