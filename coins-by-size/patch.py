#!/usr/bin/env python3
"""Rate & tip: the TimeCoins you get to award follow the size of the table (Gabriele 2026-12-21):
one TimeCoin per person who sat at it, you included, never fewer than 2. A full table of 8 gives 8;
a table whose host added seats gives more, with no fixed top.
Prototype: add &seats=N to the page address (rate-tip#seats=4) to see a smaller or larger table.
Usage: python3 coins-by-size/patch.py [files]. Default: rate-tip page + My tables (both copies).
Idempotent. Run after rate-thanks/ and host-tip/, before lang-dormant/ and fouc/."""
import re, sys
JS = r'''<script id="tc-coins-by-size">/* one TimeCoin per person at the table, you included; at least 2 */
(function(){if(typeof people=="undefined"||typeof render!="function")return;
var m=location.hash.match(/[#&]seats=(\d+)/),box=document.getElementById("people");
if(m&&!window.RTCFG&&box){var n=Math.max(1,+m[1]-1),rows=box.querySelectorAll(".person"),X=["Lena","Sam","Noor","Ivo","Yuki","Dara","Finn","Zoe"];
 for(var i=rows.length-1;i>=n;i--)box.removeChild(rows[i]);
 if(people.length>n){people.length=n;val.length=n}
 while(people.length<n&&rows.length){var k=people.length,p=[X[(k-rows.length)%X.length],"Participant",X[(k-rows.length)%X.length].charAt(0)];people.push(p);val.push(0);
  (function(i,p){var d=rows[rows.length-1].cloneNode(true);d.classList.remove("on");d.querySelector(".av").textContent=p[2];d.querySelector(".av").classList.remove("g");d.querySelector(".pn b").textContent=p[0];d.querySelector(".pn small").textContent=p[1];
   var bs=d.querySelectorAll("button");bs[0].setAttribute("aria-label","One TimeCoin less for "+p[0]);bs[1].setAttribute("aria-label","One TimeCoin more for "+p[0]);
   bs[0].onclick=function(){if(val[i]>0){val[i]--;render()}};bs[1].onclick=function(){if(total()<BUD){val[i]++;render()}};box.appendChild(d)})(k,p)}}
BUD=Math.max(2,people.length+1);
var T={en:["You have "," TimeCoins. Tip whoever inspired you today."],it:["Hai "," TimeCoins. Premia chi ti ha ispirato oggi."],es:["Tienes "," TimeCoins. Da propina a quien te inspiró hoy."]};
function sub(){var p=document.querySelector("#s2 .sub2");if(!p)return;p.setAttribute("data-noi18n","");var t=T[(document.documentElement.lang||"en").slice(0,2)]||T.en,v=t[0]+BUD+t[1],x=p.lastChild;
 if(!x||x.nodeType!=3){x=document.createTextNode("");p.appendChild(x)}if(x.nodeValue!==v)x.nodeValue=v}
sub();document.addEventListener("click",function(){setTimeout(sub,0)},true);render();
})();</script>
'''
OLD = "Join a table, get 8 TimeCoins"
NEW = "Join a table, get one TimeCoin per person"
DOLD = '"Join a table, get 8 TimeCoins":['
DNEW = '"Join a table, get one TimeCoin per person":["Siediti a un tavolo, ricevi un TimeCoin a persona","Únete a una mesa y recibe un TimeCoin por persona",null],'
FILES = sys.argv[1:] or ["rate-tip/timecapsule-rate-tip.html", "help/live-pages/mytables.html", "invite/pages/mytables.html"]
for F in FILES:
    s = open(F, encoding="utf-8").read()
    s = re.sub(r'<script id="tc-coins-by-size">.*?</script>\n', "", s, flags=re.S)
    # after the pop-up's own script (each copy ends with a line "render();" then "</script>")
    s, n = re.subn(r'(\$\("rtx"\)\.onclick=tryClose;[^\n]*\nrender\(\);\n</script>\n)', lambda m: m.group(1) + JS, s)
    assert n >= 1, F
    s = s.replace("<li><b>" + OLD + "</b>", "<li><b>" + NEW + "</b>")
    if DNEW not in s:
        s = s.replace(DOLD, DNEW + DOLD)
    assert DNEW in s, F
    open(F, "w", encoding="utf-8").write(s)
    print("coins-by-size:", F, n)
