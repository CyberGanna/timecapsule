"""Create a table, round N of a Conversation (Gabriele 2026-11-30):
- the question is locked while it is "Round 4 of ..." (Keep it separate unlocks it),
  and the Suggestions menu hides;
- the #again=... address is kept, so a reload keeps the round, the question
  and the invited people (it used to become #new and lose them).
Usage: python3 round-lock/patch.py help/live-pages/create.html [agenda.html]"""
import sys
OLD_PUSH = 'if(on&&push&&location.hash!=="#new")'
NEW_PUSH = 'if(on&&push&&location.hash!=="#new"&&!/again=/.test(location.hash))'
OLD_UPD = "    var c=conv();\n    if(!c){box.hidden=true;inv.hidden=true;round=0;return}"
NEW_UPD = ("    var c=conv();/*tc-round-lock*/var ta=pg.querySelector(\"#ntq\"),sg=pg.querySelector(\".sparks.sgm\"),lk=!!(c&&round);"
           "if(ta){ta.readOnly=lk;ta.classList.toggle(\"tci-locked\",lk);ta.title=lk?(window.TCI18N?TCI18N.t(\"A round keeps the question of its Conversation.\"):\"A round keeps the question of its Conversation.\"):\"\"}if(sg)sg.hidden=lk;\n"
           "    if(!c){box.hidden=true;inv.hidden=true;round=0;return}")
OLD_RS = '  try{history.replaceState(history.state,"",location.pathname+location.search)}catch(e){}\n  const oc=openCreate; openCreate=function(){oc(); const h1'
NEW_RS = '  /*tc-keep-again*/\n  const oc=openCreate; openCreate=function(){oc(); const h1'
DICT = '"A round keeps the question of its Conversation.":["Un round mantiene la domanda della sua conversazione.","Una ronda mantiene la pregunta de su conversación.","Ένας γύρος κρατά την ερώτηση της συζήτησής του."],'
for f in sys.argv[1:]:
    s = open(f, encoding="utf-8").read(); o = s
    if OLD_RS in s: s = s.replace(OLD_RS, NEW_RS)
    if OLD_PUSH in s: s = s.replace(OLD_PUSH, NEW_PUSH)
    if "tc-round-lock" not in s and OLD_UPD in s:
        s = s.replace(OLD_UPD, NEW_UPD)
        s = s.replace('window.TCI18N_DICT={', 'window.TCI18N_DICT={' + DICT, 1)
    if s != o: open(f, "w", encoding="utf-8").write(s); print("patched", f)
    else: print("unchanged", f)
