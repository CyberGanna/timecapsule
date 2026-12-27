#!/usr/bin/env python3
"""Profile → My tables (Gabriele 2026-12-26: "From the profile I can just see the list, open table page or
read conversation. There is no way to open it to do actions I would do from my table section.").

The Profile shows what you do, My tables is where you act. The Profile gets doors into it, for its owner only:
- current tables: a "Manage" button where the "Scheduled" / "Live" label was (the date tile already says it)
- past tables: a tap on the row opens that table in My tables; "Read" stays
- "My tables ›" at the top of the list, on the "Current tables" line ("See all tables" stays at the bottom)
A visitor sees none of it.

My tables: the Profile's twelve past tables are in its sample data too (ids 21 to 32, under "Earlier"), and
#m-<id> opens the page on that table: right tab, scrolled to its row, lit for a moment. No sheet opens.

Profile: after every other Profile patch. My tables: after controls-rule/. Both before lang-dormant/ and fouc/.
Idempotent, marker tc-profmanage.
  python3 profile-manage/patch.py
"""
import json, pathlib, re
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent
rd = lambda n: (HERE / n).read_text(encoding="utf8")
A, B = "<!--tc-profmanage-->", "<!--/tc-profmanage-->"
PICS = json.loads((ROOT / "profile-list/pictures.json").read_text(encoding="utf8"))[1]
# id on My tables, title, topic, (year, month, day), guests, TimeCoins, conversation, as on the Profile
PAST = [
 (21, "Phenomenology vs. God", "Philosophy", (2026, 10, 27), ["Mia", "Kofi", "Elif"], 34, "phenomenology"),
 (22, "Wind and the future of energy", "Energy", (2026, 10, 20), ["Lena", "David", "Ana", "Kofi", "Omar"], 31, "wind"),
 (23, "Fix it yourself", "Craft", (2026, 10, 13), ["Tom", "Sofia", "Jonas", "Amara"], 28, "fix-it"),
 (24, "Road trips that changed us", "Travel", (2026, 10, 6), ["Yuki", "Priya", "Tom", "Ana", "Mia", "Omar"], 36, "road-trips"),
 (25, "What makes a room feel like home", "Home", (2026, 9, 29), ["Yuki", "Lena", "Jonas"], 30, "room-home"),
 (26, "Is faith a choice?", "Religion", (2026, 9, 22), ["Elif", "Omar", "Amara", "David"], 29, "faith"),
 (27, "Slow travel", "Travel", (2026, 9, 15), ["Priya", "Sofia", "Tom", "Ana", "Kofi"], 33, ""),
 (28, "The ethics of repair", "Philosophy", (2026, 9, 8), ["Mia", "Jonas", "Elif"], 26, "repair-ethics"),
 (29, "Homes that hold us", "Home", (2026, 9, 1), ["Yuki", "Lena", "Amara", "David"], 31, "homes"),
 (30, "Solar on every roof?", "Energy", (2026, 8, 25), ["Lena", "David", "Kofi", "Sofia", "Priya"], 35, ""),
 (31, "Kierkegaard on anxiety", "Philosophy", (2026, 8, 18), ["Mia", "Elif", "Omar"], 27, ""),
 (32, "Walking as thinking", "Travel", (2026, 8, 11), ["Tom", "Ana", "Jonas", "Yuki"], 30, ""),
]
IDS = {"Is free will an illusion?": 1, "Stoics at the kitchen table": 4}
IDS.update({p[1]: p[0] for p in PAST})
DICT_P = {"Manage": ["Gestisci", "Gestionar"], "My tables": ["I miei tavoli", "Mis mesas"]}
DICT_M = {"Earlier": ["Prima", "Antes"]}
js = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":"))

def strip(s):
    while A in s:
        e = s.index(B) + len(B)
        if s[e:e+1] == "\n": e += 1
        s = s[:s.index(A)] + s[e:]
    return s

f = ROOT / "profile/timecapsule-profile-v2.html"; s = strip(f.read_text(encoding="utf8"))
i = s.rindex("</body>")
s = (s[:i] + A + '<style id="tc-profmanage">' + rd("profile.css") + '</style><script id="tc-profmanage-js">'
     + rd("profile.js").replace("__IDS__", js(IDS)).replace("__DICT__", js(DICT_P)) + "</script>" + B + "\n" + s[i:])
f.write_text(s, encoding="utf8"); print("patched", f.relative_to(ROOT))

f = ROOT / "help/live-pages/mytables.html"; s = strip(f.read_text(encoding="utf8"))
past = [list(p) + [PICS.get(p[1], "")] for p in PAST]
i = s.index("<!--/tc-rule-->") + len("<!--/tc-rule-->")
if s[i:i+1] == "\n": i += 1
s = (s[:i] + A + '<style id="tc-profmanage">' + rd("mytables.css") + "</style><script>"
     + rd("mytables.js").replace("__PAST__", js(past)).replace("__DICT__", js(DICT_M)) + "</script>" + B + "\n" + s[i:])
f.write_text(s, encoding="utf8"); print("patched", f.relative_to(ROOT))
