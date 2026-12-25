"""Tables page on phones: live tables are CARDS WITH FACES (Gabriele 2026-12-13, option A, chosen from
mock-ups in tables-list-alt/ after "list view still feels static" and a Clubhouse screenshot).
Phones only (max-width 640px), list view only, "Happening now" rows only (rows with .tm.lv).
Upcoming tables keep their compact rows and lines.
- Each live table is its own card (card rule: #20264A, no border, one shadow, 16px corners), 12px apart,
  no lines between them.
- Top line: LIVE, minutes in, and small moving sound bars. Then the question (18px, not cut short),
  topic and host, and a cluster of up to four faces: host largest and on top, "+N" for the rest.
  A green ring sits on the person speaking and moves every few seconds (prototype: random).
- Bottom line: chairs left and the one button.
- Swipe left to listen still works: the card slides and the Listening panel shows inside the card.
- Motion stops for people who ask their phone for reduced motion.
- NO CARD VIEW ON PHONES (Gabriele 2026-12-13, "Do we need card view now?" ... "Remove"): phones always
  show the list and the view switch is hidden; a saved desktop choice is left alone. Desktop keeps the switch.
- Video faces (swiped card, Video): the strip is part of the SAME card box, no line between, the card extends down
  (Gabriele 2026-12-13, "When open make it part of the same box. Extend"); the green ring in the strip
  follows the ring in the card's cluster.
- Faces on the cards are a picture only: no person pop-up on tap (Gabriele 2026-12-13).
No new words, so nothing to translate. Idempotent.
ORDER after a rebuild of agenda.html: after tables-phone-v2/, tables-faces/ and row-lines/; before fouc/.
  python3 live-cards/patch.py
"""
import os, re
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'help', 'live-pages', 'agenda.html')
CSS = r""".lc-faces,.lc-bars{display:none}
@media (max-width:640px){
body.tp2 main#main .sh .vsw{display:none!important}
body.tp2 main#main .agenda.lc-ag{border-top:0!important;padding-top:2px}
body.tp2 main#main .agenda .ev.lc{display:grid!important;grid-template-columns:minmax(0,1fr) 104px!important;grid-template-areas:"tm tm" "ei fc" "ft ft"!important;column-gap:10px!important;row-gap:0!important;align-items:start!important;margin:0 0 12px!important;padding:15px 16px 14px!important;border:0!important;border-radius:16px;box-shadow:0 14px 28px rgba(4,6,20,.5)!important;position:relative;overflow:hidden}
body.tp2 main#main .agenda .ev.lc:not(.tp2-sw){background:#20264A!important}
body.tp2 main#main .agenda .ev.lc.tp2-sw{background:#1F3A44!important}
body.tp2 main#main .agenda .ev.lc.tp2-sw:before{background:#20264A;border-radius:16px}
body.tp2 main#main .agenda .ev.lc.tp2-sw:after{display:none!important}
body.tp2 main#main .agenda .ev.lc>.tm{grid-area:tm!important;display:flex!important;align-items:center;gap:8px;align-self:start!important}
body.tp2 main#main .agenda .ev.lc>.tm.lv b{font-size:12.5px!important}
body.tp2 main#main .agenda .ev.lc>.tm span{font-size:12.5px!important;margin:0!important;white-space:nowrap!important;display:inline!important}
body.tp2 main#main .agenda .ev.lc>.tm .lc-bars{display:inline-flex!important;align-items:center;gap:2.5px;height:16px;margin-left:auto!important}
body.tp2 main#main .agenda .ev.lc .lc-bars i{display:block;width:2.5px;border-radius:2px;background:#3DDC84;opacity:.9;transform-origin:center;animation:tp2eq 1.1s ease-in-out infinite}
body.tp2 main#main .agenda .ev.lc>.ei{grid-area:ei!important;align-self:start!important;margin-top:10px!important}
body.tp2 main#main .agenda .ev.lc h3{font-size:18px!important;line-height:1.3!important;font-weight:600!important;display:block!important;overflow:visible!important;text-wrap:wrap!important}
body.tp2 main#main .agenda .ev.lc .meta{font-size:14px!important;margin-top:8px!important;white-space:normal!important;overflow:visible!important;line-height:1.45}
body.tp2 main#main .agenda .ev.lc>.chairs{display:contents!important}
body.tp2 main#main .agenda .ev.lc>.chairs>.cfr{grid-area:ft;align-self:center;justify-self:start;margin-top:8px!important;position:relative;z-index:2;transform:translateX(var(--dx,0));transition:transform .25s ease}
body.tp2 main#main .agenda .ev.lc>.chairs>.cfr,body.tp2 main#main .agenda .ev.lc>.chairs>.cfr *{font-size:14px!important}
body.tp2 main#main .agenda .ev.lc>.chairs .full{max-width:none!important;display:inline!important}
body.tp2 main#main .agenda .ev.lc>.lc-faces{display:block!important;pointer-events:none;grid-area:fc;position:relative;width:104px;height:92px;margin:4px -4px 0 0;flex:none}
body.tp2 main#main .agenda .ev.lc.tp2-drag>.chairs>.cfr{transition:none!important}
body.tp2 main#main .agenda .ev.lc .lc-faces .f{position:absolute;border-radius:50%;overflow:hidden;box-shadow:0 0 0 2.5px #20264A;transition:box-shadow .5s ease;margin:0;padding:0}
body.tp2 main#main .agenda .ev.lc .lc-faces .f svg{width:100%;height:100%;display:block}
body.tp2 main#main .agenda .ev.lc .lc-faces .f.sp{box-shadow:0 0 0 2.5px #20264A,0 0 0 4.5px #3DDC84,0 0 14px 3px rgba(61,220,132,.35)}
body.tp2 main#main .agenda .ev.lc .lc-faces .f:nth-child(1){left:38px;top:22px;width:50px;height:50px;z-index:5}
body.tp2 main#main .agenda .ev.lc .lc-faces .f:nth-child(2){left:4px;top:6px;width:34px;height:34px;z-index:4}
body.tp2 main#main .agenda .ev.lc .lc-faces .f:nth-child(3){left:70px;top:0;width:32px;height:32px;z-index:3}
body.tp2 main#main .agenda .ev.lc .lc-faces .f:nth-child(4){left:8px;top:52px;width:30px;height:30px;z-index:2}
body.tp2 main#main .agenda .ev.lc .lc-faces .more{position:absolute;left:74px;top:60px;width:30px;height:30px;z-index:6;border-radius:50%;background:#2C3360;color:#B9C0E6;font-size:11.5px;font-weight:600;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 2.5px #20264A}
body.tp2 main#main .agenda .ev.lc>.jbtn,body.tp2 main#main .agenda .ev.lc>.lsw{grid-area:ft!important;justify-self:end!important;align-self:center!important;margin-top:8px!important}
body.tp2 main#main .agenda .ev.lc>.jbtn,body.tp2 main#main .agenda .ev.lc>.lsw .jbtn{width:auto!important;min-width:104px;height:40px!important;min-height:40px!important;padding:0 22px!important;font-size:15px!important}
/* full live table: "Enter as listener" is a calm teal link with an arrow, not a button (Gabriele 2026-12-13) */
body.tp2 main#main .agenda .ev.lc>.lsw a.jbtn.lsn.solo{background:none!important;border:0!important;box-shadow:none!important;border-radius:0!important;min-width:0!important;padding:0 2px!important;color:#5FE0DE!important;font-weight:600!important;font-size:15px!important;gap:6px!important}
body.tp2 main#main .agenda .ev.lc>.lsw a.jbtn.lsn.solo svg{display:none!important}
body.tp2 main#main .agenda .ev.lc>.lsw a.jbtn.lsn.solo span:after{content:" \2192"}
body.tp2 main#main .agenda .ev.lc.tp2-open,body.tp2 main#main .agenda .ev.lc.tp2-drag{box-shadow:0 14px 28px rgba(4,6,20,.5)!important}
body.tp2 main#main .agenda .ev.lc:has(+.tp2-faces){margin-bottom:0!important;border-bottom-left-radius:0;border-bottom-right-radius:0;box-shadow:none!important}
body.tp2 main#main .agenda .ev.lc.tp2-sw:has(+.tp2-faces):before{border-bottom-left-radius:0;border-bottom-right-radius:0}
body.tp2 main#main .agenda .ev.lc+.tp2-faces{margin:0 0 12px;padding:4px 16px 16px;background:#20264A;border:0;border-radius:0 0 16px 16px;box-shadow:0 14px 28px rgba(4,6,20,.5)}
body.tp2 main#main .agenda .ev.lc+.tp2-faces .tp2-face{background:#2C3360}
body.tp2 main#main .agenda .ev.lc+.tp2-tip,body.tp2 main#main .agenda .tp2-tip{margin:0 0 16px}
}
@media (max-width:640px) and (prefers-reduced-motion:reduce){body.tp2 main#main .agenda .ev.lc .lc-bars i{animation:none}}"""
JS = r"""(function(){
var main=document.getElementById("main");if(!main)return;
var mq=window.matchMedia("(max-width:640px)"),BH=[7,14,9,16,11,5];
var LCW={"Table full":["Tavolo pieno","Mesa llena"],"Enter as listener":["Entra in ascolto","Entra a escuchar"]};
function lt(k){var i={it:0,es:1}[window.TCI18N&&TCI18N.lang];return i!=null&&LCW[k]?LCW[k][i]:k}
function listOnly(){if(!mq.matches)return;try{if(typeof S!=="undefined"&&S.view!=="list"){S.view="list";render()}}catch(e){}}
function deco(){
 if(!mq.matches)return;
 [].forEach.call(main.querySelectorAll(".agenda"),function(ag){
  var rows=ag.querySelectorAll(".ev"),n=0;
  [].forEach.call(rows,function(r){
   var tm=r.querySelector(":scope>.tm.lv");if(!tm)return;n++;
   if(r.classList.contains("lc"))return;r.classList.add("lc");
   if(!tm.querySelector(".lc-bars"))tm.insertAdjacentHTML("beforeend",'<span class="lc-bars" aria-hidden="true">'+BH.map(function(h,i){return '<i style="height:'+h+'px;animation-delay:'+(i*0.13).toFixed(2)+'s"></i>'}).join("")+'</span>');
   var ppl=[].slice.call(r.querySelectorAll(".chairs .fc>span[data-u]")),k=Math.min(ppl.length,4),h="";
   for(var i=0;i<k;i++){var s=ppl[i].querySelector("svg");h+='<span class="f" data-n="'+ppl[i].getAttribute("data-u").replace(/"/g,"&quot;")+'">'+(s?s.outerHTML:"")+'</span>'}
   if(ppl.length>k)h+='<span class="more">+'+(ppl.length-k)+'</span>';
   var ch=r.querySelector(":scope>.chairs"),old=r.querySelector(":scope>.lc-faces");if(old)old.remove();
   if(ch)ch.insertAdjacentHTML("beforebegin",'<div class="lc-faces">'+h+'</div>');
   var f=r.querySelector(".lc-faces .f");if(f)f.classList.add("sp");
   /* full live table: its one button goes INTO the table as a listener (Gabriele 2026-12-13); listening in place is the swipe */
   var fl=r.querySelector(".cfr .full");if(fl){fl.setAttribute("data-noi18n","");fl.textContent=lt("Table full")} /* a live table has no waitlist */
   var en=r.querySelector(".lsw a.lsn.solo span");if(en){en.setAttribute("data-noi18n","");en.textContent=lt("Enter as listener")}
  });
  ag.classList.toggle("lc-ag",n>0&&n===rows.length);
  [].forEach.call(ag.querySelectorAll(".ev.lc"),strip);
 });
}
function strip(r){
 var nx=r.nextElementSibling;if(!nx||!nx.classList.contains("tp2-faces"))return;
 var f=r.querySelector(".lc-faces .f.sp"),nm=f&&f.getAttribute("data-n");if(!nm)return;
 [].forEach.call(nx.querySelectorAll(".tp2-face"),function(x){var b=x.querySelector("b");x.classList.toggle("sp",!!b&&b.textContent===nm)});
}
function speak(){
 if(document.hidden)return;
 [].forEach.call(main.querySelectorAll(".ev.lc .lc-faces"),function(c){
  if(Math.random()<.45)return;var fs=c.querySelectorAll(".f");if(fs.length<2)return;
  var cur=c.querySelector(".f.sp"),nx=fs[Math.random()<.4?0:Math.floor(Math.random()*fs.length)];
  if(nx===cur)return;if(cur)cur.classList.remove("sp");nx.classList.add("sp");strip(c.closest(".ev"));
 });
}
window.addEventListener("click",function(e){
 if(!mq.matches||!e.isTrusted)return;var a=e.target.closest&&e.target.closest("#main .ev.lc .lsw a.lsn.solo");if(!a)return;
 e.preventDefault();e.stopImmediatePropagation();
 var u=a.getAttribute("href");top.location.href=(window.TCI18N&&TCI18N.u?TCI18N.u:function(x){return x})(u);
},true);
listOnly();deco();
/* every redraw counts, also two right after each other: a redraw missed here left plain rows whose "Listen in" did not go in
   (Gabriele 2026-12-24). deco() leaves finished cards alone, so it cannot call itself again and again. */
new MutationObserver(function(m){if(m.some(function(x){return x.target===main||(x.target.classList&&x.target.classList.contains("agenda"))}))deco()}).observe(main,{childList:true,subtree:true});
if(mq.addEventListener)mq.addEventListener("change",function(){listOnly();deco()});
if(!(window.matchMedia("(prefers-reduced-motion:reduce)").matches))setInterval(speak,2600);
})();"""
s = open(P, encoding='utf-8').read()
s = re.sub(r'<style id="tc-livecards">.*?</style><script id="tc-livecards-js">.*?</script>', '', s, flags=re.S)
i = s.rfind('</body>'); assert i > 0
out = s[:i] + '<style id="tc-livecards">' + CSS + '</style><script id="tc-livecards-js">' + JS + '</script>' + s[i:]
open(P, 'w', encoding='utf-8').write(out); print('patched agenda.html')
