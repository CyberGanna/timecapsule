"""Each table opens ITS OWN Table page and its own Live Table room (bug review 2026-12-14, items 1, 3, 4, 8).
The Tables page adds "tbd=<base64 JSON>" to the link (title, topic, host, chairs, people, minutes in,
start time, picture). The Table page and the Live Table read it. The full table's room has no free chair,
so a listener sees "Ask the host", never "Join table".
Idempotent, marker "tc-room". Run after full-table/patch_page.py, listen-bar/ and live-cards/, before fouc/.
  python3 bug-review/patch_room.py
"""
import os
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
def rd(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()
def wr(p, t): open(os.path.join(ROOT, p), 'w', encoding='utf-8').write(t)
def sub(t, old, new, n=1):
    assert t.count(old) == n, (t.count(old), old[:90])
    return t.replace(old, new)
DEC = 'JSON.parse(decodeURIComponent(escape(atob(m[1].replace(/-/g,"+").replace(/_/g,"/")))))'

# ---------- Tables page ----------
A = 'help/live-pages/agenda.html'
a = rd(A)
if 'tc-room' in a: print('agenda: already patched')
else:
    a = sub(a, 'function tdUrl(t){/*tc-fulltbl*/return TD_URL+(t.live?"#live"+(t.people.length>=t.seats?"&tb="+t.id:""):"")}',
        '/*tc-room: the link says which table it is, so the Table page and the room show that table*/\n'
        'function tcRoom(t){try{if(!t||t._new||t.mine||t.id==1)return "";var mine=false;try{mine=S.joined.has(t.id)}catch(e){}\n'
        '  var d={id:t.id,title:t.title,theme:t.theme,host:t.host,country:t.country||"",seats:t.seats,people:t.people,talk:t.talk||null,live:t.live||0,at:t.at?+t.at:0,pic:(typeof TBLPIC!=="undefined"&&TBLPIC[t.id])||null,in:mine?1:0};\n'
        '  return "tbd="+btoa(unescape(encodeURIComponent(JSON.stringify(d)))).replace(/\\+/g,"-").replace(/\\//g,"_").replace(/=+$/,"")}catch(e){return ""}}\n'
        'window.tcRoom=tcRoom;\n'
        'function tdUrl(t){/*tc-fulltbl*/var h=[t.live?"live":"",(t.live&&t.people.length>=t.seats)?"tb="+t.id:"",tcRoom(t)].filter(Boolean).join("&");return TD_URL+(h?"#"+h:"")}')
    old = 'href="../../live-table/timecapsule-live-table.html#listen" target="_top" aria-label="Listen in"'
    a = sub(a, old, 'href="../../live-table/timecapsule-live-table.html#listen${tcRoom(t)?"&"+tcRoom(t):""}" target="_top" aria-label="Listen in"', 4)
    # floating player: its link and its picture belong to the table that is playing
    a = sub(a, 'var sp=speakers(t),href=window.TCLB_HREF||"../../live-table/timecapsule-live-table.html#listen";',
               'var sp=speakers(t),href=window.TCLB_HREF||"../../live-table/timecapsule-live-table.html#listen";/*tc-room*/if(!window.TCLB_HREF&&window.tcRoom&&tcRoom(t))href+="&"+tcRoom(t);')
    a = sub(a, 'function cover(t){var src=t.src||null;try{', 'function cover(t){var src=t.src||null;try{if(!src&&typeof tblU==="function")src=tblU(t,1);')
    wr(A, a); print('agenda: links name their table')

# ---------- Table page ----------
T = 'table-detail/timecapsule-table.html'
t = rd(T)
if 'tc-room' in t: print('table page: already patched')
else:
    anchor = 'function setTimes(){const now=Date.now();'
    block = ('/*tc-room: the Tables page says which table was opened*/\n'
      'const TCR=(function(){try{const m=(location.hash||"").match(/[#&]tbd=([\\w-]+)/);if(!m||st.kind!=="open")return "";\n'
      '  const d=' + DEC + ';if(!d||!d.title||!Array.isArray(d.people))return "";\n'
      '  if(st.tb!==17){TABLES.open=Object.assign({},TABLES.open,{title:d.title,topic:d.theme,host:d.host,seats:d.seats,people:d.people.slice(),talk:d.talk||d.people[1]||d.host,'
      'slug:String(d.title).toLowerCase().replace(/[^a-z0-9]+/g,"-").replace(/^-|-$/g,"").slice(0,40),desc:""});\n'
      '    if(d.pic&&typeof TD_IMG!=="undefined")TD_IMG.open="https://images.unsplash.com/photo-"+d.pic+"?w=1120&h=380&fit=crop&q=70&auto=format"}\n'
      '  if(typeof PROF!=="undefined")d.people.forEach(p=>{if(!PROF[p])PROF[p]=[p===d.host?(d.country||""):"","",[d.theme],2025,false];else if(p===d.host&&d.country)PROF[p]=[d.country].concat(PROF[p].slice(1))});\n'
      '  if(d.live)st.time="live";if(d.in)st.saved=true;st.room=d;return "&tbd="+m[1]}catch(e){return ""}})();\n')
    t = sub(t, anchor, block + anchor)
    t = sub(t, 'st.liveSince=now-41*60000;}', 'st.liveSince=now-((st.room&&st.room.live)||(st.tb===17?17:41))*60000;if(st.room&&st.room.at&&!st.room.live)st.startAt=st.room.at;}')
    t = sub(t, 'href="../live-table/timecapsule-live-table.html#listen" target="_top"', 'href="../live-table/timecapsule-live-table.html#listen${TCR}" target="_top"', 3)
    t = sub(t, 'window.TCLB_HREF="../live-table/timecapsule-live-table.html#listen";', 'window.TCLB_HREF="../live-table/timecapsule-live-table.html#listen"+(typeof TCR==="string"?TCR:"");')
    t = sub(t, 'href="${URL_LIVE}${st.kind==="host"?"#as=host":""}"', 'href="${URL_LIVE}${st.kind==="host"?"#as=host":(TCR?"#"+TCR.slice(1):"")}"')
    wr(T, t); print('table page: shows the table it was opened for')

# ---------- Live Table ----------
L = 'live-table/timecapsule-live-table.html'
l = rd(L)
if 'tc-room' in l: print('live table: already patched')
else:
    l = sub(l, 'let ME="Gabriele"; const MOD="Gregory";',
        '/*tc-room: which table this room belongs to (from the link)*/\n'
        'const TBD=(function(){try{const m=(location.hash||"").match(/[#&]tbd=([\\w-]+)/);if(!m)return null;const d=' + DEC + ';return d&&d.title&&d.host&&Array.isArray(d.people)?d:null}catch(e){return null}})();window.TC_TBD=TBD;\n'
        'let ME="Gabriele"; const MOD=TBD?TBD.host:"Gregory";')
    s_old = 'const who=n=>S.people.find(p=>p.n===n);'
    l = sub(l, s_old,
        'if(TBD){const R0=Object.values(ROOM);TBD.people.forEach((n,i)=>{if(!ROOM[n])ROOM[n]=R0[i%R0.length]});'
        'S.people=TBD.people.concat(["Gabriele"]).map(n=>({n,muted:false,hand:false,out:false}))}\n' + s_old)
    l = sub(l, '];\nlet si=0;',
        '];\nif(TBD){const o=TBD.people.filter(n=>n!==TBD.host),M={Gregory:TBD.host};let k=0;SCRIPT.forEach(x=>{if(x[0]==="Gabriele")return;if(!M[x[0]])M[x[0]]=o.length?o[k++%o.length]:TBD.host;x[0]=M[x[0]]})}\nlet si=0;')
    l = sub(l, 'let T0=41*60; const START=Date.now();', 'let T0=((TBD&&TBD.live)||41)*60; const START=Date.now();')
    l = sub(l, 'var SEATS=8;', 'var SEATS=(window.TC_TBD&&TC_TBD.seats)||8;')
    l = sub(l, '<p class="tt" data-noi18n>Is free will an illusion?</p><p class="sub"><span data-noi18n>\'+n+\'</span> <span>people talking with Gregory</span></p>',
        '<p class="tt" data-noi18n>\'+E(window.TC_TBD?TC_TBD.title:"Is free will an illusion?")+\'</p><p class="sub"><span data-noi18n>\'+n+\'</span> \'+(window.TC_TBD?\'<span>people talking with</span> <span data-noi18n>\'+E(TC_TBD.host)+\'</span>\':\'<span>people talking with Gregory</span>\')+\'</p>')
    l = sub(l, 'const txt=`Is free will an illusion?\\nMy kept notes', 'const txt=`${TBD?TBD.title:"Is free will an illusion?"}\\nMy kept notes')
    tail = ('<script id="tc-room">(function(D,N){if(D)for(var k in N)if(!(k in D))D[k]=N[k]})(window.TCI18N_DICT,{"people talking with":["persone parlano con","personas hablan con"]});'
            '(function(){var d=window.TC_TBD;if(!d)return;function go(){var h=document.querySelector("header.top h1");if(h){h.textContent=d.title;h.setAttribute("data-noi18n","")}'
            'var c=document.getElementById("clock");if(c)c.textContent=(d.live||41)+":00";try{document.title=d.title+" · TimeCapsule"}catch(e){}}'
            'if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",go);else go()})();</script>')
    b = l.rindex('</body>'); l = l[:b] + tail + l[b:]
    wr(L, l); print('live table: the room follows the table')
