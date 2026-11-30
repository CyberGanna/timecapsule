"""Host again = the next round (Gabriele 2026-11-30). On a past table you hosted,
Host again opens Create a table as round N+1 of the same question: question locked,
"Round N of ...", earlier guests listed and invited, added to the same Conversation.
"Keep it separate" unlocks it and makes it a new table. Run after round-lock.
Usage: python3 again-round/patch.py"""
import json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
IT, ES, EL = "giro", "ronda", "γύρο"
def dict_for():
    d = {}
    for n in range(2, 10):
        d[f"Round {n} of"] = [f"Giro {n} di", f"Ronda {n} de", f"Γύρος {n} του"]
        d[f"This looks like round {n} of"] = [f"Sembra il giro {n} di", f"Parece la ronda {n} de", f"Μοιάζει με τον γύρο {n} του"]
        d[f"Make it round {n}"] = [f"Rendilo il giro {n}", f"Hazla la ronda {n}", f"Κάν' το γύρο {n}"]
        d[f"It goes in the same Conversation, and everyone from round {n-1} is invited."] = [
            f"Va nella stessa Conversazione e chi era al giro {n-1} viene invitato.",
            f"Va en la misma Conversación y se invita a todos los de la ronda {n-1}.",
            f"Μπαίνει στην ίδια Συζήτηση και όλοι από τον γύρο {n-1} προσκαλούνται."]
        d[f"Was at round {n-1}"] = [f"Era al giro {n-1}", f"Estuvo en la ronda {n-1}", f"Ήταν στον γύρο {n-1}"]
    return d
D = dict_for()
EDITS = [
 ('var CONV=[{q:"Is free will an illusion?",next:4}], AC={"Amara":"#E07A5F","Yuki":"#3D9BE9"}, round=0;',
  'var CONV=[{q:"Is free will an illusion?",next:4}], AC={"Amara":"#E07A5F","Yuki":"#3D9BE9"}, round=0;/*tc-again-round*/'
  'try{var H=new URLSearchParams(location.hash.slice(1)),RD=+H.get("rd");if(RD>=2&&RD<=9&&H.get("q"))CONV.unshift({q:H.get("q").replace(/[<>]/g,"").slice(0,90),next:RD,ppl:(H.get("ppl")||"").split(",").filter(Boolean).slice(0,8)})}catch(x){}'
  'var PAL=["#E07A5F","#3D9BE9","#3DBE8B","#C9A0FF","#F2C14E","#FF8A5C","#5FA8E0","#E05FA8"];'),
 ('function asked(){try{', 'function asked(){var cv=conv();if(cv&&cv.ppl)return cv.ppl;try{'),
 ("if(document.getElementById(\"again-note\")&&conv())round=4;", "if(document.getElementById(\"again-note\")&&conv())round=conv().next;"),
 ("round=+b.dataset.rnd?4:0;", "round=+b.dataset.rnd?conv().next:0;"),
 ("'<p class=\"nvh tcr\"><i>✓</i><span>Round 4 of</span> '+q+' <span>It goes in the same Conversation, and everyone from round 3 is invited.</span>",
  "'<p class=\"nvh tcr\"><i>✓</i><span>Round '+c.next+' of</span> '+q+' <span>It goes in the same Conversation, and everyone from round '+(c.next-1)+' is invited.</span>"),
 ("'<p class=\"nvh tcr\"><span>This looks like round 4 of</span> '+q+' <button type=\"button\" data-rnd=\"1\">Make it round 4</button></p>'",
  "'<p class=\"nvh tcr\"><span>This looks like round '+c.next+' of</span> '+q+' <button type=\"button\" data-rnd=\"1\">Make it round '+c.next+'</button></p>'"),
 ("style=\"--a:'+(AC[n]||\"#7C5CFF\")+'\" aria-hidden=\"true\">'+e(n[0])+'</span><span><b data-noi18n>'+e(n)+'</b><small>Asked to join you on this question</small>",
  "style=\"--a:'+(AC[n]||PAL[A.indexOf(n)%8])+'\" aria-hidden=\"true\">'+e(n[0])+'</span><span><b data-noi18n>'+e(n)+'</b><small>'+(c.ppl?'Was at round '+(c.next-1):'Asked to join you on this question')+'</small>"),
 ("if(r&&c)out+='<p class=\"ckwhen\"><span>Round 4 of</span>", "if(r&&c)out+='<p class=\"ckwhen\"><span>Round '+c.next+' of</span>"),
]
PV_OLD = 'm.style.setProperty("--a",AC[x]||"#7C5CFF")'
PV_NEW = 'm.style.setProperty("--a",AC[x]||["#E07A5F","#3D9BE9","#3DBE8B","#C9A0FF","#F2C14E","#FF8A5C","#5FA8E0","#E05FA8"][n.indexOf(x)%8])'
def add_dict(s):
    H = 'window.TCI18N_DICT={'; h = s.index(H) + len(H)
    for k, v in D.items():
        ent = json.dumps(k, ensure_ascii=False) + ':' + json.dumps(v, ensure_ascii=False) + ','
        if json.dumps(k, ensure_ascii=False) + ':' not in s: s = s[:h] + ent + s[h:]
    return s
for rel in ["help/live-pages/create.html", "help/live-pages/agenda.html"]:
    f = root / rel; s = f.read_text(); o = s
    if "tc-again-round" not in s and EDITS[0][0] in s:
        for a, b in EDITS:
            assert s.count(a) >= 1, (rel, a[:60]); s = s.replace(a, b)
        # preview faces: palette by name order (names list is "n" in tc-asked-pv, "names" in doCreate)
        s = s.replace('names.slice(0,ce.length).forEach(function(x,k){var m=ce[k];m.className="tcpi";' + PV_OLD,
                      'names.slice(0,ce.length).forEach(function(x,k){var m=ce[k];m.className="tcpi";' + PV_NEW.replace('n.indexOf', 'names.indexOf'))
        s = s.replace('n.slice(0,ems.length).forEach(function(x,k){var m=ems[k];m.className="tcpi";' + PV_OLD,
                      'n.slice(0,ems.length).forEach(function(x,k){var m=ems[k];m.className="tcpi";' + PV_NEW)
        s = add_dict(s)
    print("patched" if s != o else "unchanged", rel); f.write_text(s)
# Table page: Host again on a past table carries the round and the earlier guests
f = root / "table-detail/timecapsule-table.html"; s = f.read_text(); o = s
A_OLD = 'else if(a==="edit"){const t=T();top.location.href=TCI18N.u("../help/live-pages/create.html#again=1&th="+encodeURIComponent(t.topic)+"&q="+encodeURIComponent(t.title))}'
A_NEW = ('else if(a==="edit"){const t=T();/*tc-again-round*/const pr=t.past!=null?"&rd="+((t.rounds||1)+1)+"&ppl="+encodeURIComponent((t.people||[]).filter(function(x){return x!=="You"}).join(","))+"&seats="+Math.min(8,Math.max(3,(t.people||[]).length)):"";'
         'top.location.href=TCI18N.u("../help/live-pages/create.html#again=1&th="+encodeURIComponent(t.topic)+"&q="+encodeURIComponent(t.title)+pr)}')
if A_OLD in s: s = s.replace(A_OLD, A_NEW)
print("patched" if s != o else "unchanged", f.name); f.write_text(s)
# My tables / Tables I hosted: the Host again button on past hosted rows (Gabriele 2026-11-30)
AG_OLD = 'if(t.at){p.set("tm",hhmm(t.at));p.set("wd",String(t.at.getDay()))}return URLS.create+"#"+p.toString()}'
AG_NEW = ('if(t.at){p.set("tm",hhmm(t.at));p.set("wd",String(t.at.getDay()))}/*tc-again-round*/if(t.past){p.set("rd",String((t.rounds||1)+1));'
          'p.set("ppl",(t.people||[]).filter(function(x){return x!=="You"}).join(","))}return URLS.create+"#"+p.toString()}')
for f in root.rglob("*.html"):
    if "node_modules" in f.parts: continue
    s = f.read_text(encoding="utf-8", errors="ignore")
    if AG_OLD in s and "tc-again-round*/if(t.past)" not in s:
        f.write_text(s.replace(AG_OLD, AG_NEW), encoding="utf-8"); print("patched", f.relative_to(root))
# "Keep it separate" on a Host again round unticks the earlier guests; "Make it round N" ticks them again
KS_OLD = 'round=+b.dataset.rnd?conv().next:0;upd();return'
KS_NEW = ('round=+b.dataset.rnd?conv().next:0;/*tc-sep-untick*/var cv=conv();if(cv&&cv.ppl)[].forEach.call(document.querySelectorAll("#tcasked input"),function(i){i.checked=!!round});'
          'upd();if(typeof ntPreview==="function")ntPreview();return')
for rel in ["help/live-pages/create.html", "help/live-pages/agenda.html"]:
    f = root / rel; s = f.read_text()
    if False and KS_OLD in s:  # superseded by invite-all/patch.py (Tick all / Untick all link)
        f.write_text(s.replace(KS_OLD, KS_NEW)); print("patched", rel, "(keep separate)")
# A round keeps the question, not the people (Gabriele 2026-11-30): earlier guests are ticked
# by default and the host may untick any of them to leave room for others.
RL_OLD = "<span>It goes in the same Conversation, and everyone from round '+(c.next-1)+' is invited.</span>"
RL_NEW = "<span>It goes in the same Conversation.</span>"
RL_D = '"It goes in the same Conversation.":["Va nella stessa Conversazione.","Va en la misma Conversación.","Μπαίνει στην ίδια Συζήτηση."],'
for rel in ["help/live-pages/create.html"]:
    f = root / rel; s = f.read_text()
    if RL_OLD in s:
        s = s.replace(RL_OLD, RL_NEW)
        if '"It goes in the same Conversation.":[' not in s: s = s.replace('window.TCI18N_DICT={', 'window.TCI18N_DICT={' + RL_D, 1)
        f.write_text(s); print("patched", rel, "(round line)")
