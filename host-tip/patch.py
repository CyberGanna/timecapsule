"""Host tips guests too (Karim 2026-12-08): the host's Leave table opens Rate & tip as host (#as=host),
which skips "How was the conversation?" and starts at the award step with the guests only; Done goes on
to the vote (library #save&as=host), the same order as guests. Run after rate-thanks/patch.py."""
import re
RT = "rate-tip/timecapsule-rate-tip.html"
LIVE = ["live-table/timecapsule-live-table.html", "live-table/timecapsule-live-table-real.html"]
HOSTRE = "/[#&]as=host/.test(location.hash)&&!window.RTCFG"

s = open(RT, encoding="utf-8").read()
# 1. guests only, before the page renders its people list
decl = 'var people=[["Gregory","Host","GP"],["Mia","Participant","M"],["Omar","Participant","O"],["Priya","Participant","P"],["Tom","Participant","T"],["Kofi","Participant","K"],["Ana","Participant","A"]],val=[0,0,0,0,0,0,0],BUD=8,rating=null,step=1;'
host = ('/*host-tip*/if(' + HOSTRE + '){document.documentElement.classList.add("rt-host");'
        'people=[["Mia","Participant","M"],["Omar","Participant","O"],["Priya","Participant","P"],["Gabriele","Participant","G"],["Tom","Participant","T"],["Kofi","Participant","K"],["Ana","Participant","A"]];val=[0,0,0,0,0,0,0];}/*/host-tip*/')
s = re.sub(r'/\*host-tip\*/.*?/\*/host-tip\*/', '', s)
assert decl in s
s = s.replace(decl, decl + host, 1)
# 2. Done goes to the host's vote
old = "location.href='../library/timecapsule-library.html#save&as=guest'"
new = "location.href='../library/timecapsule-library.html#save&as='+(/[#&]as=host/.test(location.hash)?'host':'guest')"
s = s.replace(old, new)
assert new in s
# 3. start at the award step; no Back to the rating; no Conversation tile
s = re.sub(r'<style id="tc-host-tip">.*?</style>', '', s, flags=re.S)
s = re.sub(r'<script id="tc-host-tip-js">.*?</script>', '', s, flags=re.S)
css = '''<style id="tc-host-tip">
html.rt-host #back,html.rt-host #s1{display:none!important}
html.rt-host .person .av.g{background:var(--field,#252B52)!important;color:var(--text,#EEF1FF)!important;box-shadow:none!important}
</style><script id="tc-host-tip-js">(function(){if(!(''' + HOSTRE + '''))return;
var L=(document.documentElement.lang||"en").slice(0,2),T={en:"Award your guests",it:"Premia i tuoi ospiti",es:"Premia a tus invitados"};
function h2(){var q=document.getElementById("q2");if(!q)return;var t=q.firstChild;if(t&&t.nodeType==3){var v=T[(document.documentElement.lang||"en").slice(0,2)]||T.en;if(t.nodeValue!==v)t.nodeValue=v}var k=document.querySelector("#s3 h2"),U={en:"Thank you",it:"Grazie",es:"Gracias"},u=U[(document.documentElement.lang||"en").slice(0,2)]||U.en;if(k&&k.textContent!==u)k.textContent=u}
function start(){if(typeof go=="function"&&typeof step!="undefined"&&step==1){go(2)}h2()}
if(typeof openPop=="function"){var o=openPop;openPop=function(){o.apply(this,arguments);start()}}
start();new MutationObserver(function(){h2()}).observe(document.body,{subtree:true,childList:true,characterData:true});
})();</script>'''
s = s.replace("</body>", css + "</body>", 1) if s.count("</body>") else s
open(RT, "w", encoding="utf-8").write(s)
print("host-tip:", RT)

for F in LIVE:
    t = open(F, encoding="utf-8").read()
    a = "if(role()==='mod'){location.href='../library/timecapsule-library.html#save&as=host'}"
    b = "if(role()==='mod'){location.href='../rate-tip/timecapsule-rate-tip.html#as=host'}"
    if a in t: t = t.replace(a, b)
    assert b in t, F
    open(F, "w", encoding="utf-8").write(t)
    print("host-tip:", F)
