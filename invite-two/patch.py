#!/usr/bin/env python3
"""Invite page: two sections, each with its own sentence (Gabriele 2026-12-30 8:50 PM ET):
 1. "Invite a friend to join": Send them your link. Once your friend signs in, you each receive 2 free TimeCoins.
 2. "Invite a friend to a table": Send them your link. Once your friend signs in and takes part in a table,
    you each receive 5 free TimeCoins.
The reward is for a NEW friend only, so the table rows no longer have the "Type a name ... or" box ("Lose the line"):
people already here are invited by name from the table's own page, with no TimeCoins. The table list is always open
(no "Invite them to a table" switch) and the 5 TimeCoins line under it is gone: the section's sentence says it.
Idempotent, marker tc-invtwo. Run after invite-byname/ (and every other invite-* patch), before lang-dormant/ and fouc/."""
import json, os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "invite", "timecapsule-invite.html")
A, Z = "<!--tc-invtwo-->", "<!--/tc-invtwo-->"
DICT = {"Invite a friend to join": ["Invita un amico a iscriversi", "Invita a un amigo a unirse"],
        "Invite a friend to a table": ["Invita un amico a un tavolo", "Invita a un amigo a una mesa"],
        "Once your friend signs in and takes part in a table, you each receive": ["Quando il tuo amico accede e partecipa a un tavolo, ricevete entrambi", "Cuando tu amigo entra y participa en una mesa, cada uno recibe"]}
BLOCK = A + """<style id="tc-invtwo">
#v-me .fo-send .hero h1,#v-me .ft2 h2{font-size:26px;line-height:1.2;letter-spacing:-.4px;font-weight:500;margin:0 0 8px}
#v-me .ft2{margin:44px 0 0;padding-top:34px;border-top:1px solid var(--line,#3A4175);text-align:inherit}
#v-me .ft2 p{margin:0;color:var(--mute,#A9B0D6);font-size:16px;line-height:1.5}
#v-me .ft2 p b{color:#F2C14E;font-weight:500}
#v-me #ft{margin-top:14px}
#v-me #ft-b,#v-me #ft-m>p{display:none!important}
#v-me #ft-m{display:block!important}
/* a table row: only the ways to send its link, as plain rows in the page (no name box, no "or", no floating menu) */
#v-me .ft-who .ipl,#v-me .ft-who .ipb,#v-me .ft-who .ipor,#v-me .ft-who #ipkl,#v-me .ft-who .ipo{display:none!important}
#v-me .ft-who .ipk,#v-me .ft-who .ipx{display:block!important;width:auto;position:static}
#v-me .ft-who .ipn{display:block!important;position:static!important;width:auto!important;min-width:0;margin:6px 0 4px;padding:0;border:0;border-radius:0;background:none;box-shadow:none;list-style:none;text-align:left}
#v-me .ft-who .ipn li{border-top:1px solid rgba(255,255,255,.08)}
#v-me .ft-who .ipn button{width:100%;min-height:46px;padding:0 4px;border-radius:0;background:none;display:flex;align-items:center;gap:12px}
#v-me .ft-who .ipn button:hover{color:var(--teal,#17C3C8);background:none}
#v-me .ft2{text-align:center}
</style>
<script>(function(){var D=window.TCI18N_DICT,N=""" + json.dumps(DICT, ensure_ascii=False, separators=(",", ":")) + """;if(D)for(var k in N)if(!(k in D))D[k]=N[k];
var ft=document.getElementById('ft'),m=document.getElementById('ft-m'),h=document.querySelector('#v-me .fo-send .hero h1');if(!ft||!m||document.querySelector('#v-me .ft2'))return;
if(h)h.textContent='Invite a friend to join';
var s=document.createElement('section');s.className='hero ft2';
s.innerHTML='<h2>Invite a friend to a table</h2><p><span>Send them your link.</span> <span>Once your friend signs in and takes part in a table, you each receive</span> <b>5 free TimeCoins</b></p>';
ft.parentNode.insertBefore(s,ft);m.hidden=false;m.removeAttribute('hidden');
})();</script>""" + Z
s = open(p, encoding="utf-8").read()
if A in s:
    s = s[:s.index(A)] + s[s.index(Z) + len(Z):]
i = s.rindex("</body>")
s = s[:i] + BLOCK + "\n" + s[i:]
open(p, "w", encoding="utf-8").write(s)
print("tc-invtwo ok")
