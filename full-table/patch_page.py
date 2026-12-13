"""The full sample table on the Tables page opens ITS OWN Table page (Gabriele 2026-12-13,
"Link that table to its full page"): a live table with no chair left links to
table-detail/timecapsule-table.html#live&tb=<id>, and the Table page then shows that table
("Do we still need to own a home?", 6 of 6 chairs taken): Table full, Listen in as the one
button (no Join table), and the listening player says "Enter as listener".
Idempotent, marker "tc-fulltbl". Run after full-table/patch.py and after rebuilding either page,
before fouc/.
  python3 full-table/patch_page.py
"""
import os
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
A = os.path.join(ROOT, 'help', 'live-pages', 'agenda.html')
T = os.path.join(ROOT, 'table-detail', 'timecapsule-table.html')

# 1. Tables page: the link of a full live table names the table
a = open(A, encoding='utf-8').read()
if 'tc-fulltbl' in a: print('agenda: already linked')
else:
    old = 'function tdUrl(t){return TD_URL+(t.live?"#live":"")}'
    new = 'function tdUrl(t){/*tc-fulltbl*/return TD_URL+(t.live?"#live"+(t.people.length>=t.seats?"&tb="+t.id:""):"")}'
    assert a.count(old) == 1, 'tdUrl not found'
    out = a.replace(old, new)
    open(A, 'w', encoding='utf-8').write(out); print('agenda: full table links to its page')

# 2. Table page: #live&tb=17 shows that table, full
t = open(T, encoding='utf-8').read()
if 'tc-fulltbl' in t: print('table page: already patched')
else:
    anchor = 'function setTimes(){const now=Date.now();'
    data = ('/*tc-fulltbl*/(function(){const m=(location.hash||"").match(/[#&]tb=(\\d+)/);if(!m||m[1]!=="17"||st.kind!=="open")return;'
            'st.time="live";st.tb=17;TABLES.open=Object.assign({},TABLES.open,{title:"Do we still need to own a home?",topic:"Home",host:"Yuki",seats:6,'
            'people:["Yuki","Tom","Ana","Jonas","Priya","Kofi"],talk:"Tom",slug:"own-a-home-yuki",'
            'desc:"Renting used to be the step before buying. For many of us it is now the plan. We ask what a home gives us that a lease cannot, and what owning one costs beyond the price."});'
            'if(typeof TD_IMG!=="undefined")TD_IMG.open="https://images.unsplash.com/photo-1470770841072-f978cf4d019e?w=1120&h=380&fit=crop&q=70&auto=format";'
            'if(typeof PROF!=="undefined"&&!PROF.Priya)PROF.Priya=["India","Architect. Draws before she talks.",["Home"],2024,false];})();\n')
    assert t.count(anchor) == 1, 'state anchor not found'
    out = t.replace(anchor, data + anchor)
    live = '  if(isLive()){\n    return `<div class="acts2"><button class="btn go" data-act="join">Join table</button>'
    assert out.count(live) == 1, 'live actions not found'
    i = out.index(live)
    j = out.index('<a class="btn lsn" data-lid="td"', i); k = out.index('</a>', j) + 4
    lsn = out[j:k].replace('class="btn lsn"', 'class="btn go lsn"')
    full = ('  if(isLive()&&!hasChair()&&t.seats-people().length<=0){/*tc-fulltbl: no chair left, listening is the way in*/\n'
            '    return `<div class="acts2">' + lsn + '${share}</div>\n'
            '      <p class="hint tcfull"><span>All chairs are taken.</span> <span>You can still listen in.</span></p>`;\n  }\n')
    out = out[:i] + full + out[i:]
    dic = ('<script id="tc-fulltbl-i18n">(function(D,N){if(!D)return;for(var k in N)if(!(k in D))D[k]=N[k]})(window.TCI18N_DICT,'
           '{"All chairs are taken.":["Tutti i posti sono occupati.","Todos los sitios están ocupados."],'
           '"You can still listen in.":["Puoi comunque ascoltare.","Aún puedes escuchar."]});</script>')
    css = '<style id="tc-fulltbl">.acts2 a.btn.go.lsn{background:var(--lamp)!important;border-color:var(--lamp)!important;color:var(--lamp-ink)!important}.acts2 a.btn.go.lsn svg{color:inherit}.tdc p.hint.tcfull{display:block!important;margin-top:12px;color:#A9B0D6;font-size:14px}.acts2 a.btn.go.lsn.tclb-cur{background:transparent!important;border-color:rgba(95,224,222,.45)!important;color:#5FE0DE!important}</style>'
    b = out.rindex('</body>')
    out = out[:b] + css + out[b:]
    # the dictionary goes before the page's own script, so the first render already finds it
    da = '<script>Object.assign(window.TCI18N_DICT,{"Join TimeCapsule"'
    assert out.count(da) == 1, 'dictionary anchor not found'
    out = out.replace(da, dic + da)
    open(T, 'w', encoding='utf-8').write(out); print('table page: full table state added')
