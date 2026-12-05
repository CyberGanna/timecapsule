#!/usr/bin/env python3
"""Calmer saved conversation page (Karim 2026-12-05, mock-up conv-calm/mockup.html approved):
- the whole transcript sits on the page (no "Read the whole transcript", no separate reader);
  each chapter starts with a small heading inside the transcript;
- the tab bar (Transcript, Table notes, My notes) stays at the top while reading and carries one
  "Chapters <current chapter>" button that opens the list; tapping a chapter scrolls there.
  Note timestamps (▸ 28:43) scroll to that line too;
- one column: Share is a small icon next to the title; "Pick it up again" and "More from <host>"
  come after "End of the conversation"; the AI summary shows two lines + More;
- "How you appear" starts as its closed one line (unanswered only with &appear=ask);
- a small round "Back to top" button appears after scrolling down.
The "After the table" screen (save) keeps its own preview and reader.
Usage: python3 conv-calm/patch.py library/timecapsule-library.html
Idempotent. Re-run after rebuilding the library page: after reader-all/, appear-line/,
after-transcript/, before fouc/."""
import re, sys
P = sys.argv[1] if len(sys.argv) > 1 else "library/timecapsule-library.html"
s = open(P, encoding="utf-8").read()

def rep(old, new):
    global s
    if new in s:
        return
    assert s.count(old) == 1, old[:80]
    s = s.replace(old, new, 1)

# 1. inline(): full transcript with chapter headings instead of preview + chapter grid
rep('document.querySelectorAll(".tcch,.tcread[data-tcin]").forEach(function(n){n.remove()});',
    'document.querySelectorAll(".tcch,.tcread[data-tcin],.cchd,#cBar").forEach(function(n){n.remove()});document.querySelectorAll(".has-cchd").forEach(function(n){n.classList.remove("has-cchd")});')
rep('if(S.scr!="save")list.classList.toggle("txclip",!!c);',
    'if(S.scr!="save")list.classList.toggle("txclip",!!c&&!window.tcCalm);')
rep('''box.insertAdjacentHTML("beforebegin",'<div class="tcch">''',
    '''if(S.scr!="save"&&window.tcCalm)tcCalm(c,tx,chList,T);else box.insertAdjacentHTML("beforebegin",'<div class="tcch">''')
rep('''if(S.scr!="save")list.insertAdjacentHTML("afterend",'<button type="button" class="tcread"''',
    '''if(S.scr!="save"&&!window.tcCalm)list.insertAdjacentHTML("afterend",'<button type="button" class="tcread"''')
# 2. clicks on chapters / note timestamps scroll inside the page
rep('if(t.matches("[data-tcline]")){open(0,+t.dataset.tcline);return}',
    'if(t.matches("[data-tcline]")){if(S.scr!="save"&&window.tcCalmLine&&tcCalmLine(+t.dataset.tcline))return;open(0,+t.dataset.tcline);return}')
rep('if(t.matches("[data-tcch]")){if(!inR){open(+t.dataset.tcch);return}',
    'if(t.matches("[data-tcch]")){if(!inR){if(S.scr!="save"&&window.tcCalmGo&&tcCalmGo(+t.dataset.tcch))return;open(+t.dataset.tcch);return}')
# 3. old #...&read=N links land on the page at that chapter
rep('var m=location.hash.match(/&read=(\\d+)/);if(m&&!document.body.classList.contains("tc-read"))',
    'var m=location.hash.match(/&read=(\\d+)/);if(m&&S.scr!="save"&&window.tcCalmGo){close();history.replaceState(null,"",location.hash.replace(/&read=\\d+/,""));var mk=+m[1];setTimeout(function(){tcCalmGo(mk)},60)}else if(m&&!document.body.classList.contains("tc-read"))')
rep('try{inline();var m0=location.hash.match(/&read=(\\d+)/);if(m0){',
    'try{inline();var m0=location.hash.match(/&read=(\\d+)/);if(m0&&S.scr!="save"&&window.tcCalmGo){history.replaceState(null,"",location.hash.replace(/&read=\\d+/,""));var mk0=+m0[1];setTimeout(function(){tcCalmGo(mk0)},60)}else if(m0){')
# 4. "How you appear": answered (As myself) unless the prototype asks (&appear=ask)
rep('var v=get("");S.mine=v||"in";',
    'var v=get("");if(v==null&&!/[#&]appear=ask\\b/.test(location.hash)){v="in";put("","in")}S.mine=v||"in";')

# 5. the functions (defined before the reader script runs)
JS = r'''/*tc-conv-calm*/(function(){
var $=function(i){return document.getElementById(i)},TT=function(k){return k},CH=null,WHO="";
function hdr(){var h=$("tch");if(!h)return 0;var p=getComputedStyle(h).position;return p=="sticky"||p=="fixed"?h.offsetHeight:0}
function barH(){var b=$("cBar");return hdr()+(b&&b.offsetParent?b.offsetHeight:0)}
function txOn(){var t=$("vt-tx");return !t||t.getAttribute("aria-selected")=="true"}
function showTx(){var t=$("vt-tx");if(t&&t.getAttribute("aria-selected")!="true")t.click()}
function to(el,center){if(!el)return false;var y=Math.max(0,el.getBoundingClientRect().top+scrollY-barH()-(center?Math.max(0,(innerHeight-barH())/2-80):14));scrollTo({top:y,behavior:Math.abs(y-scrollY)>innerHeight*2.5?"instant":"smooth"});return true}
function closeAll(){document.querySelectorAll("#cBar .cpanel").forEach(function(p){p.hidden=true});document.querySelectorAll("#cBar .cdd").forEach(function(b){b.setAttribute("aria-expanded","false")});var b=$("cBar");if(b)b.classList.remove("open")}
function vis(el){return el&&el.getClientRects().length>0}
window.tcCalmGo=function(k){var h=$("cch-"+k);if(!h)return false;closeAll();showTx();setTimeout(function(){if(!vis(h))setWho("");to(h)},0);return true};
window.tcCalmLine=function(i){var l=$("rTx"),li=l&&l.children[i];if(!li||!$("cBar"))return false;showTx();setTimeout(function(){if(!vis(li))setWho("");to(li,true);li.classList.add("hit");setTimeout(function(){li.classList.remove("hit")},2600)},0);return true};
function esc(s){return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;")}
var CHEV='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>';
function nameOf(li){var b=li.querySelector(".who b");if(!b)return "";var f=b.firstElementChild||b;return (f.textContent||"").trim()}
window.tcCalm=function(c,tx,chList,T){TT=T||TT;var list=$("rTx");if(!list)return;setup();WHO="";
 var names=[],cnt={};[].forEach.call(list.children,function(li){var n=nameOf(li);li.dataset.cwho=n;if(!n)return;if(!cnt[n]){cnt[n]=0;names.push(n)}cnt[n]++});
 var chap=c.length>1;CH=chap?c:null;
 if(chap)c.forEach(function(h,k){var li=list.children[h[0]];if(!li)return;li.classList.add("has-cchd");li.dataset.cch=k;
  li.insertAdjacentHTML("afterbegin",'<div class="cchd" id="cch-'+k+'"><time data-noi18n>'+esc(tx[h[0]][0])+'</time><b data-noi18n>'+esc(h[1])+'</b></div>')});
 if(!chap&&names.length<2)return;
 var anon=function(n){return n=="Anonymous"||n==TT("Anonymous")};
 var html='<div class="cbar" id="cBar"><div class="ctl">'+
  (chap?'<button type="button" class="cdd cchb" data-dd="cchList" aria-expanded="false" aria-controls="cchList"><svg class="cic" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 6h12M8 12h12M8 18h12M4 6h.01M4 12h.01M4 18h.01" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg><span class="cl1">Chapters</span><b class="cchcur" data-noi18n></b>'+CHEV+'</button>':'')+
  (names.length>1?'<button type="button" class="cdd cwho" data-dd="cWhoList" aria-expanded="false" aria-controls="cWhoList"><svg class="cic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="9" cy="8" r="3.2" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M3.5 19c.6-3.2 2.8-5 5.5-5s4.9 1.8 5.5 5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/><circle cx="17" cy="9" r="2.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M16 14.2c2.4-.3 4.2 1.3 4.6 4.3" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg><span class="cl1">People</span><b class="cwhocur"><span>Everyone</span></b>'+CHEV+'</button>':'')+
  '</div>'+(chap?'<ol class="cpanel cchl" id="cchList" hidden>'+chList(c,tx)+'</ol>':'')+
  (names.length>1?'<ul class="cpanel cwhol" id="cWhoList" hidden><li><button type="button" data-cwho="" aria-current="true"><b><span>Everyone</span></b><small data-noi18n>'+list.querySelectorAll("li[data-cwho]:not([data-cwho=''])").length+'</small></button></li>'+
   names.map(function(n){return '<li><button type="button" data-cwho="'+esc(n)+'"><b'+(anon(n)?'':' data-noi18n')+'>'+esc(n)+'</b><small data-noi18n>'+cnt[n]+'</small></button></li>'}).join("")+'</ul>':'')+'</div>';
 list.insertAdjacentHTML("beforebegin",html);
 spy();if(window.TCI18N&&TCI18N.refresh)try{TCI18N.refresh()}catch(e){}};
function setWho(n){WHO=n;var list=$("rTx");if(!list)return;list.classList.toggle("cfilt",!!n);
 var kids=list.children;[].forEach.call(kids,function(li){li.classList.toggle("cfo",!!n&&li.dataset.cwho!==n);li.classList.remove("cnone")});
 var cb=document.querySelectorAll("#cchList [data-tcch]");
 if(CH)CH.forEach(function(h,k){var a=h[0],z=k+1<CH.length?CH[k+1][0]:kids.length,any=!n;for(var i=a;i<z&&!any;i++)if(!kids[i].classList.contains("cfo"))any=true;
  if(kids[a]&&!any)kids[a].classList.add("cnone");if(cb[k])cb[k].disabled=!any});
 document.querySelectorAll("#cWhoList [data-cwho]").forEach(function(b){if(b.dataset.cwho===n)b.setAttribute("aria-current","true");else b.removeAttribute("aria-current")});
 var w=document.querySelector(".cwho");if(w){w.classList.toggle("on",!!n);var cur=w.querySelector(".cwhocur");
  cur.innerHTML=n?'<span'+(n=="Anonymous"?'':' data-noi18n')+'>'+esc(n)+'</span>':'<span>Everyone</span>';if(window.TCI18N&&TCI18N.refresh)try{TCI18N.refresh()}catch(e){}}
 spy()}
var done=false;
function setup(){if(done)return;done=true;document.body.classList.add("conv-calm");
 var h=$("rTitle");if(h&&!$("cShare")){var row=document.createElement("div");row.className="ctrow";h.parentNode.insertBefore(row,h);row.appendChild(h);
  row.insertAdjacentHTML("beforeend",'<button type="button" class="cshare" id="cShare" aria-haspopup="dialog"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 15V4M8 8l4-4 4 4M5 13v5a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-5" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="uh-sr">Share this conversation</span></button>');
  $("cShare").onclick=function(){var b=$("rShare");if(b)b.click()};
  var lab=TT("Share this conversation");$("cShare").setAttribute("aria-label",lab);$("cShare").title=lab}
 var st=$("sumTx");if(st&&!$("cMore")){st.classList.add("cclip");st.insertAdjacentHTML("afterend",'<button type="button" class="cmore" id="cMore" aria-expanded="false"><span>More</span></button>');
  $("cMore").onclick=function(){var o=st.classList.toggle("cclip");this.setAttribute("aria-expanded",!o);this.innerHTML="<span>"+(o?"More":"Less")+"</span>";if(window.TCI18N&&TCI18N.refresh)try{TCI18N.refresh()}catch(e){}}}
  var g=document.querySelector("#vrec .grid>aside");if(g&&!$("cEnd"))g.insertAdjacentHTML("beforebegin",'<p class="cend" id="cEnd"><span>End of the conversation</span></p>');
 if(!$("cTop")){document.body.insertAdjacentHTML("beforeend",'<button type="button" class="ctop" id="cTop"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 19V5M5 12l7-7 7 7" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></button>');
  $("cTop").onclick=function(){scrollTo({top:0,behavior:"smooth"})}}
 document.addEventListener("click",function(e){if(!e.target.closest)return;
  var b=e.target.closest("#cBar .cdd");
  if(b){var p=$(b.dataset.dd);if(!p)return;var o=p.hidden;closeAll();if(o){p.hidden=false;b.setAttribute("aria-expanded","true");$("cBar").classList.add("open");var r=$("cBar").getBoundingClientRect();if(r.top>hdr()+innerHeight*.45)to($("cBar"))}return}
  var w=e.target.closest("#cWhoList [data-cwho]");if(w){closeAll();setWho(w.dataset.cwho);var l=$("rTx");if(l&&l.getBoundingClientRect().top<barH())to($("cBar"));return}
  if(!e.target.closest("#cBar"))closeAll();
  if(e.target.closest("#vrec .vtabs [role=tab]"))setTimeout(spy,0)});
 addEventListener("keydown",function(e){if(e.key=="Escape")closeAll()});
 addEventListener("scroll",spy,{passive:true});addEventListener("resize",spy);
}
function spy(){var bar=$("cBar"),hh=hdr();
 var vr=$("vrec"),on=vr&&!vr.hidden&&vr.offsetParent!==null;
 var t=$("cTop");if(t){t.classList.toggle("show",on&&scrollY>innerHeight*1.5);t.setAttribute("aria-label",TT("Back to top"));t.title=TT("Back to top")}
 var e=$("cEnd");if(e)e.hidden=!txOn();
 if(!bar)return;if(bar._t!==hh){bar._t=hh;bar.style.top=hh+"px"}
 bar.classList.toggle("stuck",on&&txOn()&&bar.getBoundingClientRect().top<=hh+0.5);
 var b=bar.querySelector(".cchb");if(!b)return;
 var hs=[].filter.call(document.querySelectorAll(".cchd"),vis),k=-1,lim=barH()+60;hs.forEach(function(h,i){if(h.getBoundingClientRect().top<lim)k=i});
 var hk=hs[Math.max(0,k)];var cur=hk?hk.querySelector("b").textContent:"";var cb=b.querySelector(".cchcur");if(cb.textContent!==cur)cb.textContent=cur;
 var idx=hk?hk.id.replace("cch-",""):"";
 document.querySelectorAll("#cchList [data-tcch]").forEach(function(x){if(x.dataset.tcch===idx)x.setAttribute("aria-current","true");else x.removeAttribute("aria-current")})}
})();
'''
DICT = ('(function(D,N){if(!D)return;for(var k in N)if(!(k in D))D[k]=N[k]})(window.TCI18N_DICT,'
        '{"End of the conversation":["Fine della conversazione","Fin de la conversación","Τέλος της συζήτησης"],'
        '"More":["Altro","Más","Περισσότερα"],"Less":["Meno","Menos","Λιγότερα"],'
        '"Back to top":["Torna su","Volver arriba","Επιστροφή στην αρχή"],"People":["Persone","Personas","Άνθρωποι"],"Everyone":["Tutti","Todos","Όλοι"]});')
s = re.sub(r'/\*tc-conv-calm\*/.*?/\*tc-conv-calm-end\*/\n', '', s, flags=re.S)
anchor = '/*tc-reader*/(function(){'
assert s.count(anchor) == 1
s = s.replace(anchor, JS + DICT + '\n/*tc-conv-calm-end*/\n' + anchor, 1)

CSS = r'''<style id="tc-conv-calm">
body.conv-calm #vrec{max-width:760px;margin-left:auto;margin-right:auto}
body.conv-calm #vrec .grid{display:block!important}
body.conv-calm #vrec .ctrow{display:flex;align-items:flex-start;gap:14px}
body.conv-calm #vrec .ctrow h1{flex:1;min-width:0}
.cshare{flex:none;width:40px;height:40px;margin-top:4px;border:1px solid var(--line,#3A4175);border-radius:10px;background:none;color:var(--soft,#C9CFF0);display:grid;place-items:center;cursor:pointer}
.cshare:hover{border-color:var(--lamp,#17C3C8);color:var(--lamp,#17C3C8)}
.cshare svg{width:18px;height:18px}
body.conv-calm #vrec .grid>aside .rshwrap{display:none!important}
#sumTx.cclip{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.cmore{border:0;background:none;padding:0;margin:4px 0 0;color:var(--lamp,#17C3C8);font:inherit;font-family:Sora,system-ui,sans-serif;font-size:13.5px;cursor:pointer}
.cbar{position:sticky;top:0;z-index:25;background:var(--bg,#1B2144);margin:6px -14px 10px;padding:10px 14px}
.cbar.stuck{box-shadow:0 10px 18px -12px rgba(0,0,0,.65);border-bottom:1px solid var(--line,#3A4175)}
#vrec .vtabs [role=tab]:focus,#vrec .vtabs [role=tab]:focus-visible{outline:none!important;box-shadow:none!important}
.ctl{display:flex;gap:10px;flex-wrap:wrap}
body.conv-calm #vrec #vp-tx,body.conv-calm #vrec #vp-nt,body.conv-calm #vrec #vp-my{padding-top:22px}
body.conv-calm #vrec .cend[hidden]+aside{margin-top:48px}
body.conv-calm #vrec .vhd{display:none!important}
body.conv-calm #vrec .sum{margin-bottom:0!important;padding-bottom:0!important}
body.conv-calm #vrec .rounds{display:inline-flex;flex-wrap:nowrap;gap:0;padding:3px;border:1px solid var(--line,#3A4175);border-radius:12px;margin:18px 0 0;max-width:100%;overflow-x:auto;scrollbar-width:none}
body.conv-calm #vrec .rounds::-webkit-scrollbar{display:none}
body.conv-calm #vrec .rounds .rline{display:none}
body.conv-calm #vrec .rounds button{flex:none;border:0!important;border-radius:9px!important;background:none!important;padding:7px 14px!important;font-size:13.5px!important;color:var(--soft,#C9CFF0)!important;box-shadow:none!important;white-space:nowrap}
body.conv-calm #vrec .rounds button small{margin-left:6px;font-size:12px;color:var(--mute,#A9B0D6)}
body.conv-calm #vrec .rounds button[aria-pressed=true]{background:rgba(23,195,200,.12)!important;color:var(--fg,#EEF1FF)!important}
body.conv-calm #vrec .rounds button[aria-pressed=true] small{color:var(--soft,#C9CFF0)}
body.conv-calm #vrec .rounds button:hover:not([aria-pressed=true]){color:var(--fg,#EEF1FF)!important}
body.conv-calm #vrec .people{display:flex;align-items:center;gap:10px;margin:14px 0 0;font-size:13px;color:var(--mute,#A9B0D6)}
body.conv-calm #vrec .people .stack>span{width:24px!important;height:24px!important;font-size:10.5px!important;border-width:2px!important;margin-left:-7px}
body.conv-calm #vrec .people .stack>span:first-child{margin-left:0}
body.conv-calm #vrec .vplay{margin-top:18px}
body.conv-calm #vrec .notes{gap:20px}
body.conv-calm #vrec .notes>div{background:var(--surface,#20264A);border:1px solid var(--line,#3A4175);border-radius:14px;padding:4px 22px 6px}
body.conv-calm #vrec .notes .by,body.conv-calm #vrec .notes h2{display:flex;align-items:center;gap:8px;margin:0;padding:16px 0 12px;border-bottom:1px solid var(--line,#3A4175);font-family:Sora,system-ui,sans-serif;font-size:12px;font-weight:600;letter-spacing:.09em;text-transform:uppercase;color:var(--soft,#C9CFF0)}
body.conv-calm #vrec .notes .privnote svg{width:13px;height:13px;color:var(--mute,#A9B0D6)}
body.conv-calm #vrec .notes ul{list-style:none;padding:0;gap:0;font-size:17px;line-height:1.55}
body.conv-calm #vrec .notes li{padding:14px 0;border-bottom:1px solid rgba(58,65,117,.6)}
body.conv-calm #vrec .notes li:last-child{border-bottom:0}
body.conv-calm #vrec #hN::before,body.conv-calm #vrec #vp-nt .notes h2::before{content:"";flex:none;width:16px;height:16px;background:var(--lamp,#17C3C8);-webkit-mask:url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2024%2024%22%20fill%3D%22none%22%20stroke%3D%22%23000%22%20stroke-width%3D%221.9%22%20stroke-linecap%3D%22round%22%20stroke-linejoin%3D%22round%22%3E%3Cpath%20d%3D%22M5%204h10l4%204v12H5z%22/%3E%3Cpath%20d%3D%22M9%2012h6M9%2016h4%22/%3E%3Cpath%20d%3D%22M15%204v4h4%22/%3E%3C/svg%3E") center/contain no-repeat;mask:url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2024%2024%22%20fill%3D%22none%22%20stroke%3D%22%23000%22%20stroke-width%3D%221.9%22%20stroke-linecap%3D%22round%22%20stroke-linejoin%3D%22round%22%3E%3Cpath%20d%3D%22M5%204h10l4%204v12H5z%22/%3E%3Cpath%20d%3D%22M9%2012h6M9%2016h4%22/%3E%3Cpath%20d%3D%22M15%204v4h4%22/%3E%3C/svg%3E") center/contain no-repeat}
body.conv-calm #vrec #vp-nt .notes h2::before{background:var(--gold,#F2C14E);-webkit-mask-image:url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2024%2024%22%20fill%3D%22none%22%20stroke%3D%22%23000%22%20stroke-width%3D%221.9%22%20stroke-linecap%3D%22round%22%20stroke-linejoin%3D%22round%22%3E%3Ccircle%20cx%3D%2212%22%20cy%3D%2212%22%20r%3D%229%22/%3E%3Cpath%20d%3D%22M9.5%209.3a2.6%202.6%200%200%201%205%20.9c0%201.7-2.5%202.3-2.5%203.8M12%2017.2v.1%22/%3E%3C/svg%3E");mask-image:url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2024%2024%22%20fill%3D%22none%22%20stroke%3D%22%23000%22%20stroke-width%3D%221.9%22%20stroke-linecap%3D%22round%22%20stroke-linejoin%3D%22round%22%3E%3Ccircle%20cx%3D%2212%22%20cy%3D%2212%22%20r%3D%229%22/%3E%3Cpath%20d%3D%22M9.5%209.3a2.6%202.6%200%200%201%205%20.9c0%201.7-2.5%202.3-2.5%203.8M12%2017.2v.1%22/%3E%3C/svg%3E")}
body.conv-calm #vrec .notes .nic{width:16px;height:16px;flex:none;color:var(--lamp,#17C3C8)}
body.conv-calm #vrec .notes .nic.nask{color:var(--gold,#F2C14E)}
body.conv-calm #vrec .notes .privnote svg{width:15px!important;height:15px!important;color:var(--lamp,#17C3C8)!important}
body.conv-calm #vrec .notes .open li{position:relative;padding-left:36px}
body.conv-calm #vrec .notes .open li::marker{content:""}
body.conv-calm #vrec .notes .open li::before{content:"";position:absolute;left:0;top:16px;width:20px;height:20px;background:var(--gold,#F2C14E);-webkit-mask:url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2024%2024%22%20fill%3D%22none%22%20stroke%3D%22%23000%22%20stroke-width%3D%221.9%22%20stroke-linecap%3D%22round%22%20stroke-linejoin%3D%22round%22%3E%3Ccircle%20cx%3D%2212%22%20cy%3D%2212%22%20r%3D%229%22/%3E%3Cpath%20d%3D%22M9.5%209.3a2.6%202.6%200%200%201%205%20.9c0%201.7-2.5%202.3-2.5%203.8M12%2017.2v.1%22/%3E%3C/svg%3E") center/contain no-repeat;mask:url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2024%2024%22%20fill%3D%22none%22%20stroke%3D%22%23000%22%20stroke-width%3D%221.9%22%20stroke-linecap%3D%22round%22%20stroke-linejoin%3D%22round%22%3E%3Ccircle%20cx%3D%2212%22%20cy%3D%2212%22%20r%3D%229%22/%3E%3Cpath%20d%3D%22M9.5%209.3a2.6%202.6%200%200%201%205%20.9c0%201.7-2.5%202.3-2.5%203.8M12%2017.2v.1%22/%3E%3C/svg%3E") center/contain no-repeat}
body.conv-calm #vrec #rMy li{position:relative;padding-left:32px}
body.conv-calm #vrec #rMy li::before{content:"";position:absolute;left:0;top:17px;width:17px;height:17px;background:var(--lamp,#17C3C8);-webkit-mask:url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2024%2024%22%20fill%3D%22none%22%20stroke%3D%22%23000%22%20stroke-width%3D%221.9%22%20stroke-linejoin%3D%22round%22%3E%3Cpath%20d%3D%22M6%203h12v18l-6-4-6%204z%22/%3E%3C/svg%3E") center/contain no-repeat;mask:url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2024%2024%22%20fill%3D%22none%22%20stroke%3D%22%23000%22%20stroke-width%3D%221.9%22%20stroke-linejoin%3D%22round%22%3E%3Cpath%20d%3D%22M6%203h12v18l-6-4-6%204z%22/%3E%3C/svg%3E") center/contain no-repeat}
body.conv-calm #vrec .notes .nmo{display:inline-flex;align-items:center;gap:3px;margin-left:10px;padding:1px 9px;border:1px solid rgba(23,195,200,.4);border-radius:999px;font-size:12px;line-height:20px;color:var(--lamp,#17C3C8);vertical-align:2px;transition:background .15s}
body.conv-calm #vrec .notes .nmo:hover{background:rgba(23,195,200,.12)}
body.conv-calm #vrec #vp-my .xdl{margin-top:16px}
@media (max-width:760px){body.conv-calm #vrec .rounds{display:flex}body.conv-calm #vrec .rounds button{flex:1;padding:7px 8px!important}body.conv-calm #vrec .rounds button small{display:none}body.conv-calm #vrec .notes>div{padding:2px 16px 4px}body.conv-calm #vrec .notes ul{font-size:16.5px}}
.cdd{display:inline-flex;align-items:center;gap:8px;max-width:320px;min-width:0;border:1px solid var(--line,#3A4175);border-radius:999px;background:none;padding:7px 12px 7px 14px;color:var(--soft,#C9CFF0);font:inherit;font-family:Sora,system-ui,sans-serif;font-size:13px;cursor:pointer}
.cdd .cl1{color:var(--mute,#A9B0D6);flex:none}
.cdd svg.cic{width:16px;height:16px;color:var(--mute,#A9B0D6);transform:none!important;margin-left:0!important}
.cdd[aria-label]{}
.cdd b{color:var(--fg,#EEF1FF);font-weight:500;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}
.cdd svg{flex:none;width:14px;height:14px;transition:transform .2s}
.cdd[aria-expanded=true]{border-color:var(--lamp,#17C3C8)}
.cdd[aria-expanded=true] svg{transform:rotate(180deg)}
.cdd:hover{border-color:var(--lamp,#17C3C8)}
.cwho.on{border-color:var(--lamp,#17C3C8);background:rgba(23,195,200,.1)}
.cwho.on b{color:var(--lamp,#17C3C8)}
.cpanel{list-style:none;margin:10px 0 0;padding:4px 16px 8px;background:var(--surface,#20264A);border:1px solid var(--line,#3A4175);border-radius:14px;max-height:min(56vh,440px);overflow-y:auto;overscroll-behavior:contain}
.cchl{columns:2;column-gap:28px}
.cpanel li{break-inside:avoid}
.cpanel button{display:flex;align-items:baseline;gap:12px;width:100%;text-align:left;background:none;border:0;border-bottom:1px solid rgba(58,65,117,.55);padding:10px 0;color:var(--fg,#EEF1FF);font:inherit;font-family:Sora,system-ui,sans-serif;font-size:14.5px;cursor:pointer}
.cpanel li:last-child button{border-bottom:0}
.cchl button time{flex:none;width:46px;color:var(--mute,#A9B0D6);font-size:13px;font-variant-numeric:tabular-nums}
.cpanel button b{font-weight:500}
.cwhol button small{margin-left:auto;color:var(--mute,#A9B0D6);font-size:12.5px}
.cpanel button[aria-current=true] b{color:var(--lamp,#17C3C8)}
.cpanel button:hover b{color:var(--lamp,#17C3C8)}
.cpanel button:disabled{opacity:.35;cursor:default}
.cpanel button:disabled:hover b{color:inherit}
#rTx>li.cfo:not(.has-cchd),#rTx>li.cfo.has-cchd.cnone{display:none}
#rTx>li.cfo.has-cchd>:not(.cchd){display:none}
.cchd{grid-column:1/-1;display:flex;align-items:baseline;gap:12px;margin:22px 0 12px;font-family:Sora,system-ui,sans-serif}
#rTx>li.has-cchd:first-child .cchd{margin-top:6px}
.cchd time{font-size:12px;color:var(--mute,#A9B0D6);font-variant-numeric:tabular-nums}
.cchd b{font-size:12.5px;letter-spacing:.09em;text-transform:uppercase;font-weight:600;color:var(--soft,#C9CFF0)}
.cchd::after{content:"";flex:1;height:1px;background:var(--line,#3A4175);align-self:center}
#rTx>li.hit{background:rgba(23,195,200,.08);border-radius:10px;transition:background .6s}
.cend{display:flex;align-items:center;gap:14px;margin:44px 0 22px;color:var(--mute,#A9B0D6);font-size:12.5px;letter-spacing:.09em;text-transform:uppercase}
.cend::before,.cend::after{content:"";flex:1;height:1px;background:var(--line,#3A4175)}
body.conv-calm #vrec .grid>aside{display:grid;grid-template-columns:1fr 1fr;gap:16px;align-items:start;margin-top:0;position:static}
body.conv-calm #vrec .grid>aside>.card{margin:0}
.ctop{position:fixed;right:24px;bottom:24px;z-index:28;width:44px;height:44px;border-radius:50%;border:1px solid var(--line,#3A4175);background:var(--raise,#252B52);color:var(--soft,#C9CFF0);display:grid;place-items:center;cursor:pointer;opacity:0;pointer-events:none;transition:opacity .25s}
.ctop svg{width:18px;height:18px}
.ctop.show{opacity:1;pointer-events:auto}
body.tc-read .ctop{display:none}
@media (max-width:760px){
 .cbar{margin:6px -16px 10px;padding:10px 16px}
 .ctl{flex-wrap:nowrap}
 .cdd{flex:1 1 0;max-width:none;border-radius:12px;padding:9px 12px}
 .cdd svg{margin-left:auto}
 .cdd .cl1{display:none}
 body.conv-calm #vrec #vp-tx{padding-top:8px}
 .cchl{columns:1}
 body.conv-calm #vrec .grid>aside{grid-template-columns:1fr}
 .ctop{right:16px;bottom:calc(84px + env(safe-area-inset-bottom,0px))}
}
</style>'''
s = re.sub(r'<style id="tc-conv-calm">.*?</style>', '', s, flags=re.S)
i = s.rfind('</body>')
s = s[:i] + CSS + s[i:]
open(P, 'w', encoding='utf-8').write(s)
print('conv-calm: patched', P)
