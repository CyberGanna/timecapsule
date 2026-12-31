#!/usr/bin/env python3
"""Typed names: people you follow first, then people you sat with, then the others
(Gabriele 2026-12-30 9:04 PM ET: "If I type Tom and the platform has 30 Toms I should see the Tom I follow
first, then the Tom I sat with and then the other Toms"; 9:22 PM ET "Do it" for the mock-up).

1. The shared invite picker (invite-picker/picker.py) gets the order, a few sample people you follow and two
   members you never sat with, and is refreshed on every page that carries it.
2. The reward rule for a table that fills up (his "Ok", 9:19 PM ET): you both still receive the 5 TimeCoins the
   first time you sit at any table together. Added to the FAQ, the Guides and their source texts.
Idempotent. Run after invite-byname/, before invite-two/, lang-dormant/ and fouc/."""
import os, re, sys, json, importlib
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
def load(f): return open(os.path.join(ROOT, f), encoding="utf8").read()
def save(f, s): open(os.path.join(ROOT, f), "w", encoding="utf8").write(s); print("patched", f)

# ---- 1. the picker
f = "invite-picker/picker.py"; s = load(f)
if "tc-nameorder" not in s:
    a = "    ('Marco', '#81C784', 'Stoicism for hard times'),"
    assert s.count(a) == 1
    s = s.replace(a, "    # tc-nameorder: a 4th value 'f' = someone you follow; an empty table = a member you never sat with\n"
                     "    ('Tomas', '#9BE7C4', '', 'f'), ('Tommy', '#FFD166', ''),\n" + a)
    for n in ("Mia", "Priya", "Lena"):
        m = re.search(r"\('%s', '#[0-9A-Fa-f]{6}', '[^']*'\)" % n, s); assert m, n
        s = s.replace(m.group(0), m.group(0)[:-1] + ", 'f')")
    a = ".sort(function(a,b){return a[0].toLowerCase().indexOf(v)-b[0].toLowerCase().indexOf(v)}).slice(0,5);"
    assert s.count(a) == 1
    s = s.replace(a, ".sort(function(a,b){var k=function(p){return (p[3]?0:p[2]?1:2)*100+p[0].toLowerCase().indexOf(v)};return k(a)-k(b)||a[0].localeCompare(b[0])}).slice(0,5);")
    a = """'</span><small><span>Met at</span> <span data-noi18n>'+esc(p[2])+'</span></small></span></li>'"""
    assert s.count(a) == 1
    s = s.replace(a, """'</span>'+(p[2]?'<small><span>Met at</span> <span data-noi18n>'+esc(p[2])+'</span></small>':p[3]?'<small>Following</small>':'')+'</span></li>'""")
    a = "    'Met at': ["
    assert s.count(a) == 1
    s = s.replace(a, "    'Following': ['Segui', 'Sigues', None],\n" + a)
    save(f, s)
sys.path.insert(0, os.path.join(ROOT, "invite-picker"))
import picker
importlib.reload(picker)
BLOCK = re.compile(r'<style id="tc-ipk-css">.*?<script id="tc-ipk">.*?</script>', re.S)
for f in ["table-detail/timecapsule-table.html", "help/live-pages/create.html", "help/live-pages/agenda.html", "invite/timecapsule-invite.html"]:
    s = load(f); new = picker.snippet()
    assert len(BLOCK.findall(s)) == 1, f
    t = BLOCK.sub(lambda m: new, s)
    if t != s: save(f, t)

# ---- 2. the reward when the table fills up
OLD = "Invite up to 10 friends a week to join SitDownSociety. They'll gain 2 TimeCoins, and you, too! Invite up to 10 friends a week to sit at your tables. They'll gain 5 TimeCoins, and you, too!"
ADD = " If that table fills up first, you both still receive them the first time you sit at a table together."
TR = [" Se quel tavolo si riempie prima, li ricevete comunque la prima volta che vi sedete insieme a un tavolo.",
      " Si esa mesa se llena antes, los recibís igualmente la primera vez que os sentéis juntos en una mesa."]
for f in ["help/timecapsule-faq.html", "help/timecapsule-guides.html", "help/faq-body.html", "help/guides-body.html"]:
    s = load(f)
    if OLD + ADD in s: continue
    a = OLD + "</p>"
    assert s.count(a) == 1, f
    t = s.replace(a, OLD + ADD + "</p>")
    k = json.dumps(OLD) + ":"
    if k in t:  # the page dictionary: the longer paragraph gets its own line
        i = t.index(k) + len(k); val, _ = json.JSONDecoder().raw_decode(t[i:])
        new = [val[0] + TR[0], val[1] + TR[1]] + val[2:3]
        if len(new) == 3: new[2] = None  # Greek is paused
        t = t[:t.index(k)] + json.dumps(OLD + ADD, ensure_ascii=False) + ":" + json.dumps(new, ensure_ascii=False) + "," + t[t.index(k):]
    save(f, t)
print("name-order ok")
