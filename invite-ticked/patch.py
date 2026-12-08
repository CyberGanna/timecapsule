"""Host again / next round: earlier participants are listed ALREADY TICKED, and the host
unticks anyone they don't want to invite (Gabriele 2026-12-08, replaces the unticked list of
invite-all/). The link under Invite then reads "Uncheck all" (it turns into "Invite previous
participants" once anything is unticked). People who asked to join stay as they were.
Also: Plan round N on the saved conversation passes the last round's guests (not the host)
to Host again, so they show up in that list.
Usage: python3 invite-ticked/patch.py  (after invite-all/; library part after next-card/, before fouc/)"""
import pathlib
root = pathlib.Path(__file__).resolve().parent.parent
f = root / "help/live-pages/create.html"; s = f.read_text(encoding="utf-8")
OLD = "(!c.ppl&&INV().indexOf(n)>=0)?' checked':''"
NEW = "(c.ppl||INV().indexOf(n)>=0)?' checked':''/*tc-inv-ticked*/"
if NEW not in s:
    assert s.count(OLD) == 1, "create: checkbox rule not found"
    s = s.replace(OLD, NEW)
f.write_text(s, encoding="utf-8")
L = root / "library/timecapsule-library.html"; t = L.read_text(encoding="utf-8")
A = '$("nextRound").href="../help/live-pages/create.html#again=1&th="+encodeURIComponent(r.topic)+"&q="+encodeURIComponent(r.title);'
B = ('$("nextRound").href="../help/live-pages/create.html#again=1&th="+encodeURIComponent(r.topic)'
     '+"&rd="+(r.rounds.length+1)+"&ppl="+encodeURIComponent((last.names||[]).slice(1).filter(function(n){return n&&n!=="Anonymous"}).join(","))'
     '+"&q="+encodeURIComponent(r.title);/*tc-inv-ticked*/')
if B not in t:
    assert t.count(A) == 1, "library: nextRound href not found"
    t = t.replace(A, B)
L.write_text(t, encoding="utf-8")
print("invite-ticked: patched create + library")
