"""Live Table, Chat tab: the small line at the top is right for each role (Gabriele 2026-12-20, "Yes").
Host: "Only you see these questions until you ask the table." (the host sees guests' questions there).
Guests keep "Only the people you choose see these" (true of their own messages).
Idempotent, marker "tc-hostline". Run after the other Live Table patches, before lang-dormant/ and fouc/.
  python3 host-chat-line/patch.py
"""
import os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'live-table')
TAIL = '''<script id="tc-hostline">(function(D,N){if(!D)return;for(var k in N)if(!(k in D))D[k]=N[k]})(window.TCI18N_DICT,{"Only you see these questions until you ask the table.":["Solo tu vedi queste domande finché non le poni al tavolo.","Solo tú ves estas preguntas hasta que las planteas a la mesa."]});
(function(){try{
 var sp=document.querySelector("#p-msg>.phead>span");if(!sp)return;var G=sp.textContent;
 var T=function(s){try{return typeof window.tr==="function"?window.tr(s):s}catch(e){return s}};
 function sync(){var t=S.role==="mod"?"Only you see these questions until you ask the table.":G;sp.textContent=T(t)}
 window.__tcHostLine=sync;var rq=renderQin;renderQin=function(){var r=rq.apply(this,arguments);try{sync()}catch(e){}return r};sync();
}catch(e){}})();</script>'''
for name in ('timecapsule-live-table.html', 'timecapsule-live-table-real.html'):
    P = os.path.join(R, name); t = open(P, encoding='utf-8').read()
    if 'tc-hostline' in t: print(name, 'already patched'); continue
    b = t.rindex('</body>'); open(P, 'w', encoding='utf-8').write(t[:b] + TAIL + t[b:]); print(name, 'patched')
