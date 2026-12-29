#!/usr/bin/env python3
"""A book picked from the title list brings its own shelf and table topics
(Gabriele 2026-12-28 11:45 PM ET, on setting the topics of any book automatically: "can we close it?").

On My universe: picking a suggested book selects its shelf in the form (the person can still change it)
and, when the book is saved, its hidden table topics are the ones the list knows (titles/build_shelves.py).
A book the list knows nothing about still takes the topic of the shelf the person chose.
Run after titles/patch.py and book-shelves/patch.py, before lang-dormant/ and fouc/.
"""
import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "help", "live-pages", "myuniverse.html")
s = open(p, encoding="utf8").read()
if "/*tc-autoshelf*/" in s: raise SystemExit("already patched")
def swap(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)
swap('function tcTopics(title,shelf){const k=SBK[String(title).trim().toLowerCase()];if(k)return k[1].slice();',
     'function tcTopics(title,shelf){const k=SBK[String(title).trim().toLowerCase()];if(k)return k[1].slice();'
     '/*tc-autoshelf*/const w=window.__tcPicked;if(w&&w.tp&&w.tp.length&&w.t===String(title).trim()){'
     'const own=(SHELF.find(x=>x[0]===shelf)||[])[2],was=(SHELF.find(x=>x[0]===w.s)||[])[2];'
     '/* the person moved it to another shelf: that shelf\'s topic leads */'
     'return (w.s===shelf||!own?w.tp:[own].concat(w.tp.filter(x=>x!==own&&x!==was))).slice(0,3)}')
swap(' pick:function(w){$("fA").value=w.a;if(w.g)[].some.call($("fTop").options,function(o){if(o.textContent===w.g||o.textContent===T(w.g)){$("fTop").value=o.value;return true}});',
     ' pick:function(w){$("fA").value=w.a;window.__tcPicked=w;var g=w.g||w.s;if(g)[].some.call($("fTop").options,function(o){if(o.textContent===g||o.textContent===T(g)){$("fTop").value=o.value;return true}});')
open(p, "w", encoding="utf8").write(s); print("patched", p)
