#!/usr/bin/env python3
"""Builds the city search data (Gabriele 2026-12-23: only real places can be saved).

Source: GeoNames (https://www.geonames.org), CC BY 4.0, credited in Terms & Privacy.
About 235,000 places with 500 people or more. Two packages carry it:
  pip download geonamescache --no-deps   (cities500.json: names, other names, population)
  npm pack cities.json                   (admin1.json: names of regions)
Usage: python3 places/build.py <cities500.json> <admin1.json>

One small file per first two letters (places/data/), so the page only loads what is being
typed. Where that is a long list (San..., Bad...), the two-letter file keeps the biggest places
and files per first three letters hold them all. A row is [name, region, country code, latitude, longitude, other spellings], most
people first. Cities over 15,000 people can also be found by their other names in Latin,
Greek and Cyrillic letters (Milano, München, Αθήνα). norm() must match places.js.
"""
import collections, json, os, re, shutil, sys, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "data")
SUB = {"ß": "ss", "ø": "o", "ł": "l", "đ": "d", "ð": "d", "æ": "ae", "œ": "oe", "ı": "i", "þ": "th", "ς": "σ"}
def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9\u0370-\u03ff\u0400-\u04ff]", "", "".join(SUB.get(c, c) for c in s if not "\u0300" <= c <= "\u036f"))
cities = json.load(open(sys.argv[1], encoding="utf8"))
region = {r["code"]: r["name"] for r in json.load(open(sys.argv[2], encoding="utf8"))}
shard = collections.defaultdict(list); seen = set(); taken = set(); n = 0
for c in sorted(cities.values(), key=lambda c: -c["population"]):
    own = norm(c["name"])
    if len(own) < 2 or "(Kreis" in c["name"]: continue  # districts of Zurich and Hamburg are not towns
    reg = region.get(c["countrycode"] + "." + str(c["admin1code"]), "")
    if (own, reg, c["countrycode"]) in seen: continue  # same name, same region: keep the bigger one
    seen.add((own, reg, c["countrycode"])); n += 1
    keys = {own}
    if c["population"] >= 15000:
        keys |= {norm(a) for a in c["alternatenames"] if len(a) <= 40 and not re.fullmatch(r"[A-Z]{3,4}", a)
                 and not re.search(r"[^\u0000-\u04ff\u1e00-\u1fff'’ʻ`-]", a)}
        keys = {own} | ({k for k in keys if own != "jakarta" or k[:7] != "newyork"} - taken); taken |= keys  # an other name belongs to the biggest place that has it
    by = collections.defaultdict(list)
    for k in keys:
        if len(k) >= 2: by[k[:2]].append(k)
    for two, ks in by.items():
        row = [c["name"], reg if norm(reg) != own else "", c["countrycode"], round(c["latitude"], 2), round(c["longitude"], 2)]
        other = sorted(k for k in ks if k != own)
        if other: row.append("|".join(other))
        shard[two].append(row)
shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)
name = lambda k: "".join(ch if ch.isascii() else "%x" % ord(ch) for ch in k)
def put(k, rows): open(os.path.join(OUT, name(k) + ".json"), "w", encoding="utf8").write(json.dumps(rows, ensure_ascii=False, separators=(",", ":")))
have = []
for k, rows in shard.items():
    if len(rows) < 1500: put(k, rows); have.append(name(k)); continue
    three = collections.defaultdict(list)
    for r in rows:
        own = norm(r[0]); al = r[5].split("|") if len(r) > 5 else []
        for x in {y[:3] for y in al + ([own] if own[:2] == k else [])}:
            if len(x) == 3: three[x].append(r[:5] + (["|".join(y for y in al if y[:3] == x)] if any(y[:3] == x for y in al) else []))
    put(k, [r for i, r in enumerate(rows) if i < 300 or norm(r[0]) == k]); have.append(name(k) + "+")
    for x, rr in three.items(): put(x, rr); have.append(name(x))
p = os.path.join(HERE, "places.js"); s = open(p, encoding="utf8").read()
s = re.sub(r'var HAVE=".*?"', 'var HAVE="' + " ".join(sorted(have)) + '"', s); open(p, "w", encoding="utf8").write(s)
print(n, "places,", len(have), "files")
