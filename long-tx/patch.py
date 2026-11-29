"""Library page: round 3 of "Is free will an illusion?" gets a realistic
58-minute transcript (Gabriele 2026-11-29). Shown on After the table
(#save) and in the saved Conversation. Usage: python3 long-tx/patch.py <page>"""
import json, os, sys
TX = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "tx.json")))
OLD_START = '"tx": [["0:01", "Gregory", "Two rounds in, and luck is still on the table. Tom, you raised it."]'
for f in sys.argv[1:]:
    s = open(f, encoding="utf-8").read()
    if '"tx": [["0:04", "Gregory", "Hi everyone.' in s:
        print(f, "already"); continue
    i = s.index(OLD_START); j = s.index("]]", i) + 2
    s = s[:i] + '"tx": ' + json.dumps(TX, ensure_ascii=False) + s[j:]
    open(f, "w", encoding="utf-8").write(s); print(f, "patched")

# After the table shows the whole round, not only its first 6 lines
for f in sys.argv[1:]:
    s = open(f, encoding="utf-8").read()
    o = 'D.byId["free-will"].rounds[2].tx.slice(0,6).map('
    if o in s:
        s = s.replace(o, 'D.byId["free-will"].rounds[2].tx.map(')
        open(f, "w", encoding="utf-8").write(s); print(f, "full transcript on save")
