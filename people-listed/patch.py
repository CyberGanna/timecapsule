#!/usr/bin/env python3
"""People listing (Karim 2026-12-08): no "You're not listed" strip on the People page; the
"Let people find me" switch lives only in Settings > Privacy, ON by default (listed once you've sat
at a table; alias tables never count).
Usage: python3 people-listed/patch.py (patches help/live-pages/people.html, invite/pages/people.html and settings.html; before fouc/). Idempotent."""
import json, re
def add_dict(s, D):
    k = "window.TCI18N_DICT={"
    for en, v in D.items():
        key = json.dumps(en, ensure_ascii=False) + ":"
        if key not in s:
            s = s.replace(k, k + key + json.dumps(v, ensure_ascii=False) + ",", 1)
    return s
# People pages: drop the strip
for P in ("help/live-pages/people.html", "invite/pages/people.html"):
  s = open(P, encoding="utf-8").read()
  s = re.sub(r'\n    <div class="optin" id="optin">.*?</label>\n    </div>', '', s, count=1, flags=re.S)
  s = s.replace('document.getElementById("opt").addEventListener("change",', '(document.getElementById("opt")||{addEventListener(){}}).addEventListener("change",', 1)
  open(P, "w", encoding="utf-8").write(s); print("people-listed: patched", P)
# Settings: on by default, new hint
P = "help/live-pages/settings.html"
s = open(P, encoding="utf-8").read()
OLD = "<span>List me on the People page. Hosts are always listed while they have an open table.</span>"
NEW = "<span>List me on the People page once I've sat at a table. Tables I join under an alias never count.</span>"
s = s.replace(OLD, NEW)
s = s.replace('<input type="checkbox" id="findme" aria-label="Let people find me">', '<input type="checkbox" id="findme" aria-label="Let people find me" checked>')
s = add_dict(s, {"List me on the People page once I've sat at a table. Tables I join under an alias never count.":
    ["Mostrami nella pagina Persone dopo che mi sono seduto a un tavolo. I tavoli a cui partecipo con un alias non contano mai.",
     "Mostrarme en la página Personas cuando me haya sentado a una mesa. Las mesas a las que me uno con un alias nunca cuentan."]})
open(P, "w", encoding="utf-8").write(s); print("people-listed: patched", P)
