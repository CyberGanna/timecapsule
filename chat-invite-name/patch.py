"""Chats: the "Invite to a table" pop-up names the person you are chatting with
(Gabriele 2026-12-05): "Invite Gregory to a table". Re-runnable; run after
rebuilding help/live-pages/chats.html (before fouc/).
Usage: python3 chat-invite-name/patch.py help/live-pages/chats.html"""
import sys
p = sys.argv[1]; h = open(p, encoding="utf-8").read()
OLD = 'document.getElementById("invbtn").onclick=()=>{\n'
NEW = OLD + ('  /*tc-inv-name*/{const c=conv(S.cur),n=esc(c&&c.name||""),L=(window.TCI18N&&TCI18N.lang)||"en",'
             'T={en:"Invite {n} to a table",it:"Invita {n} a un tavolo",es:"Invita a {n} a una mesa",el:"Κάλεσε {n} σε τραπέζι"},'
             'k=document.getElementById("pkt");k.setAttribute("data-noi18n","");'
             'k.innerHTML=n?(T[L]||T.en).replace("{n}","<b data-noi18n>"+n+"</b>"):"Invite to a table";}\n')
if "/*tc-inv-name*/" not in h:
    assert OLD in h, "invite button handler not found"
    h = h.replace(OLD, NEW, 1)
open(p, "w", encoding="utf-8").write(h); print("chat-invite-name: ok")
