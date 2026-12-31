#!/usr/bin/env python3
"""Gives every book of the title list a shelf and table topics, from what Wikidata says about it
(Gabriele 2026-12-28 11:45 PM ET, on setting the topics of any book automatically: "can we close it?").

For each book: its kinds ("instance of"), its genres and its main subjects. From those words:
- the shelf (one of the 13 of My universe, SHELVES below), when the words are clear enough;
- one to three of the 15 table topics, used only to suggest tables and people, never shown.
Written into the book rows of titles/data/b as row[3] = "shelf.topic.topic" (numbers in SHELVES and TOPICS),
which titles.js gives back as {s: shelf, tp: [topics]}. A book Wikidata says too little about stays without.
The title list itself (build.py) is not rebuilt: the same books, the same files. Run this again after build.py, which leaves books without.

Usage: python3 titles/build_shelves.py <folder for the downloaded answers>   (a stopped run picks up where it was)
SHELVES and TOPICS must match titles.js and book-shelves/patch.py.
"""
import collections, concurrent.futures, glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import ask, name, CLASS, MIN, OUT
SHELVES = ["Fiction", "Poetry & plays", "Biography & memoir", "History", "Philosophy", "Religion & spirituality", "Science & nature",
           "Society & politics", "Mind & wellbeing", "Business & money", "Art & design", "Travel", "Home, food & craft"]
TOPICS = ["Philosophy", "Religion", "Home", "Craft", "Travel", "Science & Tech", "History", "Society", "Wellbeing", "Books & Films",
          "Work & Money", "Languages", "Sport", "Art & Design", "Music"]
# the topic a book takes from its shelf alone
SHELF_TOPIC = [9, 9, 9, 6, 0, 1, 5, 7, 8, 10, 13, 4, 2]
VERSE = {"Q25379", "Q5185279", "Q37484"}                       # play, poem, epic poem
STORY = {"Q8261", "Q1667921", "Q49084", "Q21198342", "Q14406742", "Q725377"}   # novel, novel series, short story, manga, comics, graphic novel
# the first line that matches the genres decides the shelf; subjects are only asked when the genres say nothing
SHELF_WORDS = [
 (2, r"memoir|autobiography\b|\bdiar(y|ies)"),
 (12, r"cookbook|cook|culinary|cuisine|gastronom|gardening|recipe|household"),
 (11, r"travel|guide book|guidebook"),
 (1, r"\bpoe(m|try|tic)|\bplay\b|traged|theat(re|er)|\bverse\b|\bepic\b|sonnet|\bdrama\b|libretto|haiku|\bode\b"),
 (0, r"novel|fiction|short stor|fantasy|thriller|\bcrime\b|romance|fairy tale|manga|comic|children|young adult|horror|mystery|dystop|adventure|fable|saga|bildungsroman|picaresque|folklore|\btale\b|gothic|detective|western|isekai|sh[oō]nen|sh[oō]jo|seinen|magic realism|magical realism|juvenile"),
 (2, r"biograph|memoir|diar(y|ies)|\bletters\b|epistolar|hagiograph|autobiograph"),
 (5, r"relig|theolog|scripture|\bsutra\b|gospel|sacred|spiritual|christian|islam|buddh|hindu|\bbible\b|mystic|sermon|devotional|apocalyp"),
 (4, r"philosoph|stoic|existential|ethics\b|metaphysic|\blogic\b|epistemolog|aesthetics"),
 (6, r"popular science|\bscience\b|scientific|natural history|mathemat|physics|biolog|medic|astronom|nature writing|chemistry|geolog|zoolog|botan|ecolog"),
 (3, r"\bwar\b|military"),
 (9, r"econom|business|financ|management|\bmoney\b|invest"),
 (8, r"self-help|psycholog|psychoanal|personal development|mindfulness"),
 (3, r"histor|chronicle|\bannals\b"),
 (7, r"politic|sociolog|\blaw\b|feminis|journalis|reportage|pamphlet|manifesto|anthropolog|social critic|polemic|educat"),
 (10, r"\bart\b|architectur|\bmusic|photograph|\bdesign\b|art history|film theory"),
 (11, r"travel|guide book|guidebook"),
 (12, r"cook|culinary|gardening|\bcraft|recipe|household"),
]
# words that only say "not a story": the shelf then follows the book's strongest topic
PLAIN = r"essay|treatise|non-fiction|nonfiction|monograph|textbook|lecture|dialogue|reference work|encyclop|handbook|manual"
TOPIC_SHELF = {0: 4, 1: 5, 2: 12, 3: 12, 4: 11, 5: 6, 6: 3, 7: 7, 8: 8, 10: 9, 11: 7, 12: 8, 13: 10, 14: 10}
# what a person does, for the topics of a biography or memoir
JOB_WORDS = [(7, r"politic|activist|president|statesman|stateswoman|revolutionar|lawyer|diplomat|monarch|\bking\b|queen|emperor|journalist|judge"),
 (5, r"physicist|scientist|mathematic|biolog|chemist|inventor|engineer|astronaut|physician|computer|astronom|naturalist|surgeon|programmer"),
 (10, r"entrepreneur|business|banker|investor|economist|executive|industrialist"), (14, r"musician|composer|singer|guitarist|rapper|pianist|conductor|songwriter"),
 (13, r"painter|sculptor|architect|photograph|designer|\bartist|illustrator"), (12, r"athlete|footballer|player|boxer|cyclist|mountaineer|coach|racing|swimmer|runner|skier|gymnast|wrestler"),
 (0, r"philosoph"), (1, r"priest|theolog|\bmonk\b|\bnun\b|rabbi|\bimam|missionar|bishop|\bpope\b|mystic|preacher"), (4, r"explorer|travel|navigator|sailor"),
 (8, r"psycholog|psychiatr|psychoanal"), (6, r"soldier|military|officer|historian|resistance fighter|partisan")]
TOPIC_WORDS = [
 (0, r"philosoph|ethic|existential|stoic|metaphysic|meaning of life|free will"), (1, r"relig|christ|islam|buddh|hindu|\bgod\b|bible|theolog|spiritual|myth|sacred|\bfaith\b|judais"),
 (2, r"\bhome\b|\bhouse|famil|domestic|cook|cuisine|gastronom|\bfood\b|garden|childhood|parent"), (3, r"\bcraft|woodwork|repair|handicraft|carpentr|knitting"),
 (4, r"travel|journey|voyage|explor|road trip|pilgrim|expedition"),
 (5, r"scien|technolog|physics|biolog|mathemat|astronom|\bspace\b|evolution|medic|computer|artificial intelligence|robot|\bnature\b|ecolog|climate|energy|cosmolog|cyberpunk|time travel"),
 (6, r"histor|\bwar\b|ancient|medieval|revolution|holocaust|empire|colonial|slavery"),
 (7, r"politic|societ|social|sociolog|feminis|racism|\blaw\b|justice|democra|dystop|totalitarian|migration|journalis|satire|utopia|gender|poverty|crime|capitalism|communism"),
 (8, r"psycholog|self-help|happiness|mental|mindful|health|grief|coming.of.age|bildungsroman|personal development|depression|addiction"),
 (10, r"econom|business|\bmoney\b|financ|\bwork\b|management|capital|labou?r|invest|entrepreneur"),
 (11, r"\blanguage|linguist|grammar|dictionar|translat"), (12, r"\bsport|football|soccer|mountaineer|running|chess|baseball|boxing|olympic|cycling"),
 (13, r"\bart\b|painting|architectur|\bdesign\b|photograph|aesthetic|sculpt|fashion"), (14, r"\bmusic|opera|jazz|\bsong|composer|\brock\b"),
]

def fetch(folder):
    known = {}; cls = collections.defaultdict(set)
    for c in CLASS["book"].split():
        for r in ask(folder, "SELECT ?w ?n WHERE{?w wdt:P31 wd:%s;wikibase:sitelinks ?n FILTER(?n>=%d)}" % (c, MIN["book"])):
            i = r["w"]["value"].rsplit("/", 1)[1]; known[i] = int(r["n"]["value"]); cls[i].add(c)
        # and the less known books with an English article, as build.py keeps them (the same question, so the same saved answer)
        for r in ask(folder, "SELECT ?w ?n WHERE{?w wdt:P31 wd:%s;wikibase:sitelinks ?n FILTER(?n<%d) ?p schema:about ?w;schema:isPartOf <https://en.wikipedia.org/>}" % (c, MIN["book"])):
            i = r["w"]["value"].rsplit("/", 1)[1]; known[i] = int(r["n"]["value"]); cls[i].add(c)
    ids = sorted(known, key=lambda i: (-known[i], i)); print(len(ids), "books to ask about")
    en = lambda item, var: 'OPTIONAL{%s rdfs:label %s FILTER(LANG(%s)="en")}' % (item, var, var)
    qs = ["""SELECT ?w ?l (GROUP_CONCAT(DISTINCT ?ml;separator="|") AS ?m) (GROUP_CONCAT(DISTINCT ?gl;separator="|") AS ?g) (GROUP_CONCAT(DISTINCT ?sl;separator="|") AS ?s) WHERE{VALUES ?w{%s} %s
 OPTIONAL{?w wdt:P50 ?mk. %s}
 OPTIONAL{?w wdt:P136 ?gg. %s}
 OPTIONAL{?w wdt:P921 ?ss. %s}}GROUP BY ?w ?l""" % (" ".join("wd:" + x for x in ids[i:i + 250]), name("?w", "?l") + " FILTER(BOUND(?l))", name("?mk", "?ml"), en("?gg", "?gl"), en("?ss", "?sl"))
          for i in range(0, len(ids), 250)]
    works = []
    with concurrent.futures.ThreadPoolExecutor(4) as ex:
        for n, rows in enumerate(ex.map(lambda q: ask(folder, q), qs)):
            for r in rows:
                v = lambda k: r[k]["value"] if k in r else ""; i = v("w").rsplit("/", 1)[1]
                works.append({"id": i, "n": known[i], "c": cls[i], "t": v("l").strip(), "m": v("m"), "g": v("g").lower(), "s": v("s").lower()})
            if n % 10 == 0: print(" ", n * 250, "of", len(ids), flush=True)
    # for lives: what the person the book is about does, or else its author
    lives = [w for w in works if code(w).startswith("2")]; job = {}
    for i in range(0, len(lives), 200):
        q = """SELECT ?w (GROUP_CONCAT(DISTINCT ?sl;separator="|") AS ?s) (GROUP_CONCAT(DISTINCT ?al;separator="|") AS ?a) WHERE{VALUES ?w{%s}
 OPTIONAL{?w wdt:P921 ?p. ?p wdt:P31 wd:Q5;wdt:P106 ?so. ?so rdfs:label ?sl FILTER(LANG(?sl)="en")}
 OPTIONAL{?w wdt:P50 ?b. ?b wdt:P106 ?ao. ?ao rdfs:label ?al FILTER(LANG(?al)="en")}}GROUP BY ?w""" % " ".join("wd:" + w["id"] for w in lives[i:i + 200])
        for r in ask(folder, q):
            v = lambda k: r[k]["value"] if k in r else ""; job[v("w").rsplit("/", 1)[1]] = (v("s") or v("a")).lower()
    for w in lives: w["o"] = job.get(w["id"], "")
    print(len(lives), "lives asked about")
    return works

def clean(x):
    """Words that would be read wrongly: "non-fiction" is not fiction, "political science" is not science."""
    return re.sub(r"science fiction", "sci-fi", re.sub(r"non-?fiction|political science|social science|art of \w+|military art|martial art|state of the art", lambda m: {"non-fiction": "plainbook", "nonfiction": "plainbook"}.get(m.group(0), ""), x))

def code(w):
    """ "shelf.topic.topic" for one book, or "" when Wikidata says too little."""
    g = clean(w["g"]); sub = clean(w["s"]); text = g + "|" + sub; count = collections.Counter()
    for t, pat in TOPIC_WORDS: count[t] = len(re.findall(pat, text))
    if re.search(r"sci-fi", text): count[5] += 1
    best = [t for t, n in count.most_common() if n]
    plain = re.search(PLAIN + "|plainbook", g)
    shelf = 1 if w["c"] & VERSE else None
    for words in (g, sub):
        if shelf is None and words:
            for s, pat in SHELF_WORDS:
                if s == 0 and words is sub: continue          # a book about novels is not a novel
                if re.search(pat, words): shelf = s; break
        if shelf is None and words is g and w["c"] & STORY and not plain: shelf = 0
    if shelf is None and plain: shelf = next((TOPIC_SHELF[t] for t in best if t in TOPIC_SHELF), 7)
    if shelf is None: return ""
    own = SHELF_TOPIC[shelf]
    if shelf == 2:                                             # a life: the topics of what that person did
        jobs = collections.Counter()
        for t, pat in JOB_WORDS: jobs[t] = len(re.findall(pat, w.get("o", "")))
        best = [t for t, n in jobs.most_common() if n] + best
    found = []
    for t in best:
        if t != own and t not in found: found.append(t)
    if shelf == 2 and found: return ".".join(str(x) for x in [shelf] + found[:3])   # a life is about what the person did, not about books
    return ".".join(str(x) for x in [shelf, own] + found[:2])

def main(folder):
    works = fetch(folder); by = {}; title = collections.defaultdict(list)
    for w in sorted(works, key=lambda w: -w["n"]):
        c = code(w)
        if not c: continue
        makers = frozenset(m for m in w["m"].split("|") if m); by.setdefault((w["t"], makers), c); title[w["t"]].append(c)
    done = total = 0; shelves = collections.Counter()
    for f in sorted(glob.glob(os.path.join(OUT, "b", "*.json"))):
        rows = json.load(open(f, encoding="utf8"))
        for r in rows:
            total += 1; a = frozenset(x.strip() for x in (r[1] if len(r) > 1 else "").split(", ") if x.strip())
            c = by.get((r[0], a)) or (title[r[0]][0] if len(set(title[r[0]])) == 1 else "")
            while len(r) < 4: r.append("")
            r[3] = c
            while r and r[-1] == "": r.pop()
            if c: done += 1; shelves[SHELVES[int(c.split(".")[0])]] += 1
        open(f, "w", encoding="utf8").write(json.dumps(rows, ensure_ascii=False, separators=(",", ":")))
    print(done, "of", total, "rows have a shelf"); print(shelves.most_common())

if __name__ == "__main__":
    if len(sys.argv) != 2: raise SystemExit(__doc__)
    os.makedirs(sys.argv[1], exist_ok=True); main(sys.argv[1])
