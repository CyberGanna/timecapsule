"""Live Table: the host can turn a guest's camera OFF, never on (Gabriele 2026-12-20, "yes" to this rule).
In the host's People tab the camera mark is a button. One click stops that person's video: their tile shows
their avatar, the host gets a note, the table log says the host turned it off. Once off, the button no longer
acts: only the person can start their own video again (tooltip and note say so).
Idempotent, marker "tc-ppcamoff". Run after people-mic-cam/, people-chat/ and people-tips/, before
lang-dormant/ and fouc/.
  python3 people-cam-off/patch.py
"""
import os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'live-table')
CAM_OLD = '''<span class="ppm${(me?S.myCam:p.cam!==false)?"":" off"}" role="img" title="${(me?S.myCam:p.cam!==false)?"Camera on":"Camera off"}" aria-label="${(me?S.myCam:p.cam!==false)?"Camera on":"Camera off"}">${(me?S.myCam:p.cam!==false)?I.cam:I.camOff}</span></span>`}'''
CAM_NEW = '''${me?`<span class="ppm${S.myCam?"":" off"}" role="img" aria-label="${S.myCam?"Camera on":"Camera off"}">${S.myCam?I.cam:I.camOff}</span>`:`<button class="act camb${p.cam===false?" off":""}" data-a="cam" data-n="${p.n}" aria-label="${p.cam===false?p.n+"'s camera is off":"Turn off "+p.n+"'s camera"}">${p.cam===false?I.camOff:I.cam}</button>`}</span>`/*tc-ppcamoff*/}'''
TILE_OLD = '''<div class="face${me&&!S.myCam?" camoff":""}">${me&&!S.myCam?`<div class="offav">${av(p.n)}</div>`:cam(p.n)}</div>'''
TILE_NEW = '''<div class="face${(me?!S.myCam:p.cam===false)?" camoff":""}">${(me?!S.myCam:p.cam===false)?`<div class="offav">${av(p.n)}</div>`:cam(p.n)}</div>'''
ACT_OLD = '''  if(a==="msg"){S.to=n; setTab("msg"); document.getElementById("txt").focus();}'''
ACT_NEW = '''  if(a==="cam"){if(p.cam===false){toast(`Only ${n} can turn their camera back on`)}else{p.cam=false; toast(`You turned off ${n}'s camera`); sys(`${n}'s camera was turned off by the host`); renderStage(); renderPeople();}}
''' + ACT_OLD
TIP_OLD = '''if(a==="msg")return "Chat with "'''
TIP_NEW = '''if(a==="cam")return el.classList.contains("off")?n+"'s camera is off. Only "+n+" can turn it back on.":"Turn "+n+"'s camera off. Only "+n+" can turn it back on.";
  ''' + TIP_OLD
CSS = '''<style id="tc-ppcamoff">.pp .ppmc{gap:6px}.pp .ppmc .act{margin:0}.pp .act.camb.off{color:var(--mute);cursor:default}.pp .act.camb.off:hover{background:var(--raise)}</style>'''
for name in ('timecapsule-live-table.html', 'timecapsule-live-table-real.html'):
    P = os.path.join(R, name); t = open(P, encoding='utf-8').read()
    if 'tc-ppcamoff' in t: print(name, 'already patched'); continue
    for o in (CAM_OLD, TILE_OLD, ACT_OLD, TIP_OLD): assert t.count(o) == 1, (name, o[:40])
    t = t.replace(CAM_OLD, CAM_NEW).replace(TILE_OLD, TILE_NEW).replace(ACT_OLD, ACT_NEW).replace(TIP_OLD, TIP_NEW)
    b = t.rindex('</body>'); open(P, 'w', encoding='utf-8').write(t[:b] + CSS + t[b:]); print(name, 'patched')
