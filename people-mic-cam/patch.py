"""Live Table, People tab: every person shows a microphone and a camera mark on the right of their row
(Gabriele 2026-12-20, from a screenshot: "in people tabs add mic and camera").
HOST ONLY (Gabriele 2026-12-20, "host only"): guests see no marks, their list stays as it was; the tiles
already show who is muted. The host keeps the mute button in the microphone's place,
followed by the camera mark, then Chat and Remove. Off = the same icon with a line through it, dimmer.
The list now follows your own Mute / Stop video buttons too.
Idempotent, marker "tc-ppmc". Run after the other Live Table patches, before lang-dormant/ and fouc/.
  python3 people-mic-cam/patch.py
"""
import os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'live-table')
OLD = '''      ${me||S.role==="guest"?"":`<button class="act${p.muted?" on":""}" data-a="mute" data-n="${p.n}" aria-label="${p.muted?"Unmute":"Mute"} ${p.n}">${p.muted?I.micOff:I.mic}</button>
'''
NEW = '''      ${S.role==="guest"?"":`<span class="ppmc">${me?`<span class="ppm${muted?" off":""}" role="img" title="${muted?"Microphone off":"Microphone on"}" aria-label="${muted?"Microphone off":"Microphone on"}">${muted?I.micOff:I.mic}</span>`:`<button class="act${p.muted?" on":""}" data-a="mute" data-n="${p.n}" aria-label="${p.muted?"Unmute":"Mute"} ${p.n}">${p.muted?I.micOff:I.mic}</button>`}<span class="ppm${(me?S.myCam:p.cam!==false)?"":" off"}" role="img" title="${(me?S.myCam:p.cam!==false)?"Camera on":"Camera off"}" aria-label="${(me?S.myCam:p.cam!==false)?"Camera on":"Camera off"}">${(me?S.myCam:p.cam!==false)?I.cam:I.camOff}</span></span>`}
      ${me||S.role==="guest"?"":`
'''
TAIL = '''<style id="tc-ppmc">.pp .ppmc{display:flex;align-items:center;gap:12px;flex:none;margin-left:4px}
.pp .ppm{display:grid;place-items:center;width:22px;height:22px;color:var(--soft)}
.pp .ppm svg,.pp .ppm svg.mic{width:20px;height:20px;color:inherit}
.pp .ppm.off{color:var(--mute);opacity:.75}
.pp .ppmc .act{margin:0 -5px}
.pp .ppmc+.act{margin-left:4px}</style>
<script>(function(D,N){if(!D)return;for(var k in N)if(!(k in D))D[k]=N[k]})(window.TCI18N_DICT,{"Microphone on":["Microfono acceso","Micrófono encendido"],"Microphone off":["Microfono spento","Micrófono apagado"],"Camera on":["Videocamera accesa","Cámara encendida"],"Camera off":["Videocamera spenta","Cámara apagada"]});
(function(){try{var rs=renderStage;renderStage=function(){var r=rs.apply(this,arguments);try{renderPeople()}catch(e){}return r}}catch(e){}})();</script>'''
HOST_A = '      <span class="ppmc">${me||S.role==="guest"?`<span class="ppm'
HOST_B = '      ${S.role==="guest"?"":`<span class="ppmc">${me?`<span class="ppm'
HOST_C = '${(me?S.myCam:p.cam!==false)?I.cam:I.camOff}</span></span>\n'
HOST_D = '${(me?S.myCam:p.cam!==false)?I.cam:I.camOff}</span></span>`}\n'
for name in ('timecapsule-live-table.html', 'timecapsule-live-table-real.html'):
    P = os.path.join(R, name); t = open(P, encoding='utf-8').read()
    if 'tc-ppmc' in t:
        if HOST_A in t: open(P, 'w', encoding='utf-8').write(t.replace(HOST_A, HOST_B).replace(HOST_C, HOST_D)); print(name, 'marks now host only')
        else: print(name, 'already patched')
        continue
    assert t.count(OLD) == 1, name
    t = t.replace(OLD, NEW); b = t.rindex('</body>')
    open(P, 'w', encoding='utf-8').write(t[:b] + TAIL + t[b:]); print(name, 'patched')
