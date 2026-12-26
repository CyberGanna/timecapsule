#!/usr/bin/env python3
"""New member Profile takes the one-column look of the established Profile (Gabriele 2026-12-26).

The "New member" view of profile/timecapsule-profile-v2.html (prototype bar, #new, and #new&me after
sign-up) still had the first Profile layout: cover band, large avatar on the left, a row of numbers,
a filled welcome card and two columns of empty boxes. Now: backdrop, centred photo, name, topics,
Tables / Conversations / Tips, one quiet line with a link, Universe, then the same four tabs.

Idempotent. Run after edge-states/build_inject.py and onboarding-2step/patch.py (it re-adds that
patch's profile.js); before lang-dormant/ and fouc/.
"""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
rd = lambda n: open(os.path.join(HERE, n), encoding="utf8").read()
P = os.path.join(ROOT, "profile/timecapsule-profile-v2.html")
s = open(P, encoding="utf8").read()

a = s.index(" 'new-profile'(){"); b = s.index("\n};\nconst MT=", a)
s = s[:a] + rd("template.js").rstrip("\n") + s[b:]

s = re.sub(r'<style id="tc-np-css">.*?</style>\n?', "", s, flags=re.S)
s = re.sub(r'<script id="tc-2step-pf">.*?</script>\n?', "", s, flags=re.S)
i = s.rindex("</body>")
s = (s[:i] + '<style id="tc-np-css">' + rd("np.css") + "</style>\n"
     + '<script id="tc-2step-pf">' + open(os.path.join(ROOT, "onboarding-2step/profile.js"), encoding="utf8").read() + "</script>\n" + s[i:])

N = {"Your profile fills in as you talk.": ["Il tuo profilo si riempie mentre parli.", "Tu perfil se llena mientras hablas."],
     "After a table, its Conversation appears here for you to revisit.": ["Dopo un tavolo, la sua Conversazione appare qui: puoi tornarci quando vuoi.", "Después de una mesa, su Conversación aparece aquí para que vuelvas a ella."],
     "Add a book or a film you love": ["Aggiungi un libro o un film che ami", "Añade un libro o una película que te encante"]}
key = "window.TCI18N_DICT={"; assert key in s
for k, v in N.items():
    j = json.dumps(k, ensure_ascii=False)
    s = re.sub(re.escape(j) + r':\[[^\]]*\],', "", s)
    s = s.replace(key, key + j + ":" + json.dumps(v, ensure_ascii=False) + ",", 1)
open(P, "w", encoding="utf8").write(s); print("patched profile/timecapsule-profile-v2.html")
