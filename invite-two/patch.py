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
        "Invite a friend to your table": ["Invita un amico al tuo tavolo", "Invita a un amigo a tu mesa"],
        "You have no table coming up.": ["Non hai tavoli in arrivo.", "No tienes ninguna mesa próxima."],
        "Every chair is taken": ["Tutte le sedie sono occupate", "Todas las sillas están ocupadas"],
        "invited you to a table.": ["ti ha invitato a un tavolo.", "te ha invitado a una mesa."],
        "Every chair at this table is taken.": ["Tutte le sedie di questo tavolo sono occupate.", "Todas las sillas de esta mesa están ocupadas."],
        "Join, and sit together at the next one.": ["Iscriviti, e sedetevi insieme al prossimo.", "Únete, y sentaos juntos en la próxima."],
        "Host a table": ["Ospita un tavolo", "Organiza una mesa"],
        "or": ["oppure", "o"],
        "take a chair at one": ["prendi una sedia a un tavolo", "toma una silla en una"],
        "and you can invite a friend from here.": ["e potrai invitare un amico da qui.", "y podrás invitar a un amigo desde aquí."],
        "Once your friend signs in and takes part in a table, you each receive": ["Quando il tuo amico accede e partecipa a un tavolo, ricevete entrambi", "Cuando tu amigo entra y participa en una mesa, cada uno recibe"]}
BLOCK = A + """<style id="tc-invtwo">
#v-me .fo-send .hero h1,#v-me .ft2 h2{font-size:34px;line-height:1.15;letter-spacing:-.6px;font-weight:500;margin:0 0 10px;text-align:center}
#v-me .fo-send .hero{padding-top:72px}
#v-me .ft2{margin:84px auto 0;padding:72px 0 0;border-top:1px solid var(--line,#3A4175);text-align:center;scroll-margin-top:84px}
#v-me .ft2 p{margin:12px auto 0;color:var(--mute,#A9B0D6);font-size:18px;line-height:1.5;max-width:30em;text-align:center}
#v-me .ft2 p b{color:#F2C14E;font-weight:600;white-space:nowrap}
#v-me #ft{margin-top:26px}
#v-me #ft-b,#v-me #ft-m>p:not(.ft-none){display:none!important}
#v-me #ft-m{display:block!important}
/* no preview of the friend's page here (Gabriele 2026-12-30 9:02 PM ET: it only fits the join invite) */
#v-me .fo-see{display:none!important}
#v-me #ft{margin-bottom:44px}
/* a table row: no name box, no "or", no floating menu; the ways to send are four buttons like the first section's */
#v-me .ft-who .ipl,#v-me .ft-who .ipb,#v-me .ft-who .ipor,#v-me .ft-who #ipkl,#v-me .ft-who .ipo{display:none!important}
#v-me .ft-who .ipk,#v-me .ft-who .ipx{display:block!important;width:auto;position:static}
#v-me .ft-who .ipn{display:grid!important;grid-template-columns:repeat(4,1fr);gap:8px;position:static!important;width:auto!important;min-width:0;margin:10px 0 14px;padding:0;border:0;border-radius:0;background:none;box-shadow:none;list-style:none}
#v-me .ft-who .ipn li{border:0;margin:0;padding:0;background:none}
#v-me .ft-who .ipn button{all:unset;box-sizing:border-box;cursor:pointer;width:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;padding:12px 6px;margin:0;border:1px solid var(--line,#3A4175);border-radius:12px;color:var(--fg,#EEF1FF);font-size:13px;font-weight:500;white-space:nowrap}
#v-me .ft-who .ipn button svg{width:22px;height:22px}
#v-me .ft-who .ipn button:hover{border-color:var(--teal,#17C3C8);color:var(--teal,#17C3C8)}
#v-me .ft-who .ipn button:focus-visible{outline:2px solid var(--teal,#17C3C8);outline-offset:2px}
@media(max-width:640px){#v-me .fo-send .hero h1,#v-me .ft2 h2{font-size:28px}#v-me .fo-send .hero{padding-top:44px}#v-me .ft2{margin-top:56px;padding-top:52px;scroll-margin-top:70px}#v-me .ft2 p{font-size:17px}}
/* coins stacking up above the first title (Gabriele 2026-12-30 9:06 PM ET: "a playful animation of coins stacking up") */
#v-me .fo-send .hero{padding-top:48px}
#v-me .coinst{position:relative;width:64px;height:76px;margin:0 auto 40px}
#v-me .coinst i{position:absolute;left:0;bottom:calc(var(--n)*11px);width:64px;height:22px;border-radius:50%;background:radial-gradient(ellipse at 50% 38%,#FFE08A 0 46%,#F2C14E 47% 100%);box-shadow:0 5px 0 #C99622,0 6px 0 rgba(0,0,0,.25);animation:coindrop .55s cubic-bezier(.3,1.5,.5,1) both;animation-delay:calc(var(--n)*.22s + .25s)}
#v-me .coinst i::after{content:"";position:absolute;left:50%;top:50%;width:26px;height:8px;margin:-4px 0 0 -13px;border-radius:50%;border:1.5px solid rgba(160,112,10,.55)}
#v-me .coinst i:nth-child(2){left:3px}#v-me .coinst i:nth-child(4){left:-3px}
#v-me .coinst b{position:absolute;left:50%;top:-6px;width:6px;height:6px;margin-left:26px;border-radius:50%;background:#FFE08A;opacity:0;animation:coinspark 1s ease-out 1.5s both}
#v-me .coinst b+b{margin-left:-34px;top:8px;width:4px;height:4px;animation-delay:1.65s}
@keyframes coindrop{0%{transform:translateY(-70px);opacity:0}60%{opacity:1}100%{transform:none;opacity:1}}
@keyframes coinspark{0%{transform:scale(0);opacity:0}40%{transform:scale(1.6);opacity:1}100%{transform:scale(0) translateY(-10px);opacity:0}}
@media(prefers-reduced-motion:reduce){#v-me .coinst i,#v-me .coinst b{animation:none}#v-me .coinst b{display:none}}
@media(max-width:640px){#v-me .fo-send .hero{padding-top:32px}}
/* a full table: plain words in place of Invite, never a button (prototype: #full) */
#v-me #tbls .ft-full{flex:none;color:var(--mute,#A9B0D6);font-size:13.5px;white-space:nowrap}
/* nothing to invite to yet: one calm line (prototype: #notables) */
#v-me .ft-none{margin:0;padding:22px 0;border-bottom:1px solid var(--line,#3A4175);text-align:center;color:var(--mute,#A9B0D6);font-size:16px;line-height:1.5}
#v-me .ft-none a{font-weight:500;text-decoration:none}#v-me .ft-none a:hover{text-decoration:underline}
#v-me .ft-none .hv{color:#A99BFF}#v-me .ft-none .tl{color:var(--teal,#17C3C8)}
</style>
<script>(function(){var D=window.TCI18N_DICT,N=""" + json.dumps(DICT, ensure_ascii=False, separators=(",", ":")) + """;if(D)for(var k in N)if(!(k in D))D[k]=N[k];
var ft=document.getElementById('ft'),m=document.getElementById('ft-m'),h=document.querySelector('#v-me .fo-send .hero h1');if(!ft||!m||document.querySelector('#v-me .ft2'))return;
if(h)h.textContent='Invite a friend to join';
if(h&&!document.querySelector('#v-me .coinst')){var c=document.createElement('div');c.className='coinst';c.setAttribute('aria-hidden','true');c.innerHTML='<i style="--n:0"></i><i style="--n:1"></i><i style="--n:2"></i><i style="--n:3"></i><i style="--n:4"></i><b></b><b></b>';h.parentNode.insertBefore(c,h)}
var s=document.createElement('section');s.className='hero ft2';
s.innerHTML='<h2>Invite a friend to your table</h2><p><span>Send them your link.</span> <span>Once your friend signs in and takes part in a table, you each receive</span> <b>5 free TimeCoins</b></p>';
ft.parentNode.insertBefore(s,ft);m.hidden=false;m.removeAttribute('hidden');
/* the rule tab: what happens when that table fills up (his "Ok", 2026-12-30 9:19 PM ET) */
[].forEach.call(document.querySelectorAll('#v-rule .lad small'),function(x){if(/^Replaces the 2/.test(x.textContent)&&!/fills up/.test(x.textContent))x.textContent+=' If that table fills up first, it counts the first time you sit at any table together.'});
/* no table of yours and no chair saved: say so, with the two ways to get one */
var ul=document.getElementById('tbls');if(ul&&window.TC_NOTABLES)ul.innerHTML='';
if(ul&&!ul.children.length){ul.hidden=true;var e=document.createElement('p');e.className='ft-none';
e.innerHTML='<span>You have no table coming up.</span> <a class="hv" href="../help/live-pages/create.html" target="_top">Host a table</a> <span>or</span> <a class="tl" href="../help/live-pages/agenda.html" target="_top">take a chair at one</a>, <span>and you can invite a friend from here.</span>';ul.parentNode.insertBefore(e,ul)}
/* the friend's page when the table filled up after the link was sent: no chair to take, the way in stays open */
var isFull=function(i){var x=(typeof T!=='undefined'&&T[i])||{};return !!(x.full||/^(full|no chairs)/i.test(x.left||'')||(window.TC_FULL&&i===1))};
if(typeof friend==='function'){var fr0=friend;friend=function(){
if(window.TC_FULL&&st.view==='friend')window.__ftLast=T[1].id;
fr0();var i=-1;T.forEach(function(t,k){if(t.id===window.__ftLast)i=k});if(st.view!=='friend'||i<0||!isFull(i))return;
var fw=document.getElementById('fw'),h=fw.querySelector('h1 span'),pp=fw.querySelector('.fs-p'),go=fw.querySelector('.fs-go');
if(h)h.textContent='invited you to a table.';if(pp)pp.innerHTML='<span>Every chair at this table is taken.</span> <span>Join, and sit together at the next one.</span>';if(go)go.textContent='Join SitDownSociety'}}
/* a table with every chair taken cannot be invited to */
if(ul)[].forEach.call(ul.children,function(li,i){var b=li.querySelector('[data-tsend]');
if(!b||!isFull(i))return;
var w=document.createElement('span');w.className='ft-full';w.textContent='Every chair is taken';b.parentNode.replaceChild(w,b)});
/* "Invite" on a table brings the table section's title to the top */
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('#tbls [data-tsend]');if(!b)return;
var li=b.closest('li');
setTimeout(function(){var n=li&&li.querySelector('.ipn');if(!n||!n.offsetParent)return;var hd=document.getElementById('tch'),top=(hd?hd.getBoundingClientRect().bottom:0)+24,y=s.getBoundingClientRect().top+(window.pageYOffset||0)-top;
window.scrollTo({top:Math.max(0,y),behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'})},380)});
})();</script>""" + Z
s = open(p, encoding="utf-8").read()
if A in s:
    s = s[:s.index(A)] + s[s.index(Z) + len(Z):]
# the page clears its hash on load, so the prototype switch #notables is read first thing in the head
H1, H2 = "<!--tc-invtwo-h-->", "<!--/tc-invtwo-h-->"
if H1 in s:
    s = s[:s.index(H1)] + s[s.index(H2) + len(H2):]
j = s.index("<head>") + len("<head>")
s = s[:j] + H1 + "<script>window.TC_NOTABLES=/notables/.test(location.hash);window.TC_FULL=/full/.test(location.hash)</script>" + H2 + s[j:]
i = s.rindex("</body>")
s = s[:i] + BLOCK + "\n" + s[i:]
open(p, "w", encoding="utf-8").write(s)
print("tc-invtwo ok")
