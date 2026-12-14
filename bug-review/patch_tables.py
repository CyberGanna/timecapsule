"""Tables page wording (bug review 2026-12-14, items 5 and 6).
- A full LIVE table says "Table full" in the list too (it said "Full · waitlist open"; only upcoming tables have a waitlist).
- "N open tables" counts only live tables that still have a chair.
- One wording: "chairs free" (list said "chairs left"), "Save a chair" on cards (said "Save chair").
Idempotent, marker "tc-bugwording". Run after chairs-free/, listen-row/, live-cards/; before fouc/.
  python3 bug-review/patch_tables.py
"""
import os
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'help', 'live-pages', 'agenda.html')
t = open(P, encoding='utf-8').read()
def sub(t, old, new, n=1):
    assert t.count(old) == n, (t.count(old), old[:90])
    return t.replace(old, new)
if 'tc-bugwording' in t: print('agenda: already patched')
else:
    t = sub(t, '''${left===1?"chair":"chairs"} left</span>`:'<span class="full">Full · waitlist open</span>'}''',
               '''${left===1?"chair":"chairs"} free</span>`:`<span class="full">${/*tc-bugwording*/t.live?"Table full":"Full · waitlist open"}</span>`}''')
    t = sub(t, '${live.length} ${live.length===1?"open table":"open tables"}',
               '${live.filter(x=>x.people.length<x.seats).length} ${live.filter(x=>x.people.length<x.seats).length===1?"open table":"open tables"}')
    t = sub(t, '''left>0?`<button class="jbtn" data-id="${t.id}">Save chair</button>`''', '''left>0?`<button class="jbtn" data-id="${t.id}">Save a chair</button>`''')
    open(P, 'w', encoding='utf-8').write(t); print('agenda: wording unified')

# Table page: on a full live table the prototype bar marks "Full", not "Open table" (item 17)
T = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'table-detail', 'timecapsule-table.html')
t = open(T, encoding='utf-8').read()
if 'tc-bugbar' in t: print('table page: already patched')
else:
    s = ('<script id="tc-bugbar">(function(){function f(){if(!document.querySelector(".tdc .tcfull"))return;var g=document.querySelector(".proto .pg");if(!g)return;'
         'g.querySelectorAll("button").forEach(function(b){b.setAttribute("aria-pressed",b.getAttribute("data-e")==="full")})}'
         'addEventListener("load",function(){setTimeout(f,400)})})();</script>')
    b = t.rindex('</body>'); open(T, 'w', encoding='utf-8').write(t[:b] + s + t[b:]); print('table page: prototype bar marks Full')
