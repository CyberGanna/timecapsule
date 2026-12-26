#!/usr/bin/env python3
"""Big cards on the Tables page come alive (Gabriele 2026-12-14, option A "Who is speaking",
chosen from mock-ups in join-card-dynamic/ after "make the big cards more dynamic too. There is space.
Still making sure that there are seats left. More inviting to join").
Tablet and desktop only (min-width 641px); phones have their own live cards (live-cards/).
- Live cards: one line just above the faces: moving sound bars + "<name> is speaking".
  Name only, the face is not repeated (his words).
  The line always sits just above the row of faces, at the same height on every card whatever the
  length of the title ("keep the location of the soundwave line always like the green technology card").
- The speaker's face in the row gets the green ring and is 20% larger (his number). It grows in place
  (scale), so the row never jumps. Prototype: the speaker changes at random every few seconds.
- Free chairs: teal dashed circles, the first one glows softly. NO plus inside ("the + makes it seem
  that you can upload something").
- "N chairs free" reads "N chairs left" in teal, as on the phone rows.
- "Go back in" is a full teal button (gold is for TimeCoins).
- Motion stops for people who ask for reduced motion.
New words: "is speaking" (IT "sta parlando", ES "está hablando"; no Greek, Greek is paused).
Idempotent, marker "tc-bigcards". ORDER after a rebuild of agenda.html: after card-v2/, tables-faces/,
table-card-shadow/, card-hover/; before lang-dormant/ and fouc/.
  python3 big-cards-live/patch.py
"""
import os, re
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'help', 'live-pages', 'agenda.html')
CSS = r""".bc-sp{display:none}
@media (min-width:641px){
main .live article.tbl.cc .bc-sp{display:flex;align-items:center;gap:10px;margin:0 0 12px;font-size:14px;line-height:1.3;color:#C9CFF0;min-width:0}
main .live article.tbl.cc .bc-sp b{color:#EEF1FF;font-weight:500}
main .live article.tbl.cc .bc-sp>span:last-child{min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
main .live article.tbl.cc .bc-bars{display:inline-flex;align-items:center;gap:2.5px;height:16px;flex:0 0 auto}
main .live article.tbl.cc .bc-bars i{display:block;width:3px;border-radius:2px;background:#3DDC84;transform-origin:center;animation:bceq 1.1s ease-in-out infinite}
main .live article.tbl.cc .cc-faces{overflow:visible}
main .live article.tbl.cc .cc-faces>span{position:relative;overflow:visible!important;transition:transform .5s ease,box-shadow .5s ease}
main .live article.tbl.cc .cc-faces>span>svg{border-radius:50%}
main .live article.tbl.cc .cc-faces>span.bc-on{transform:scale(1.2);z-index:2;box-shadow:0 0 0 2px #20264A,0 0 0 4px #3DDC84}
main .live article.tbl.cc .cc-faces>em{border:1.5px dashed rgba(23,195,200,.75)!important}
main .live article.tbl.cc .cc-faces>em.bc-first{background:rgba(23,195,200,.12);box-shadow:0 0 0 5px rgba(23,195,200,.10);animation:bcglow 2.8s ease-in-out infinite}
main .live article.tbl.cc .cc-seats.bc-left{color:#17C3C8;font-weight:500}
html main .live article.tbl.cc .cc-foot button.jbtn.back{background:#17C3C8!important;color:#062A2C!important;box-shadow:none!important}
}
@keyframes bceq{0%,100%{transform:scaleY(.4)}50%{transform:scaleY(1)}}
@keyframes bcglow{0%,100%{box-shadow:0 0 0 4px rgba(23,195,200,.08)}50%{box-shadow:0 0 0 7px rgba(23,195,200,.16)}}
@media (prefers-reduced-motion:reduce){main .live article.tbl.cc .bc-bars i,main .live article.tbl.cc .cc-faces>em.bc-first{animation:none}main .live article.tbl.cc .cc-faces>span{transition:none}}"""
JS = r"""(function(){
var main=document.getElementById("main")||document.querySelector("main");if(!main)return;
var BH=[7,15,10,5],busy=false,W={it:"sta parlando",es:"está hablando"};
function sayw(){var l=window.TCI18N&&TCI18N.lang;return W[l]||"is speaking"}
function esc(x){return String(x).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
function put(c,f){
 var on=c.querySelector(".cc-faces>span.bc-on");if(on&&on!==f)on.classList.remove("bc-on");f.classList.add("bc-on");
 var b=c.querySelector(".bc-sp b");if(b)b.textContent=f.getAttribute("data-u");
}
function deco(){
 busy=true;
 [].forEach.call(main.querySelectorAll(".live article.tbl.cc"),function(c){
  var e=c.querySelector(".cc-faces>em");if(e)e.classList.add("bc-first");
  var s=c.querySelector(".cc-seats");
  if(s&&!s.classList.contains("bc-left")){var m=/^\s*(\d+)\s+chairs?\s+free\s*$/.exec(s.textContent);if(m){s.textContent=m[1]+(+m[1]===1?" chair":" chairs")+" left";s.classList.add("bc-left")}}
  if(!c.querySelector(".cc-live")||c.querySelector(".bc-sp"))return;
  var ppl=c.querySelectorAll(".cc-faces>span[data-u]"),h=c.querySelector(".cc-foot");if(!ppl.length||!h)return;
  h.insertAdjacentHTML("afterbegin",'<div class="bc-sp"><span class="bc-bars" aria-hidden="true">'+BH.map(function(x,i){return '<i style="height:'+x+'px;animation-delay:'+(i*0.14).toFixed(2)+'s"></i>'}).join("")+'</span><span data-noi18n><b></b> '+esc(sayw())+'</span></div>');
  put(c,ppl[Math.min(1,ppl.length-1)]);
 });
 setTimeout(function(){busy=false},0);
}
function speak(){
 if(document.hidden)return;
 [].forEach.call(main.querySelectorAll(".live article.tbl.cc"),function(c){
  if(!c.querySelector(".bc-sp")||Math.random()<.5||c.matches(":hover"))return;
  var ppl=c.querySelectorAll(".cc-faces>span[data-u]");if(ppl.length<2)return;
  var nx=ppl[Math.random()<.35?0:Math.floor(Math.random()*ppl.length)];
  if(!nx.classList.contains("bc-on"))put(c,nx);
 });
}
deco();
new MutationObserver(function(){if(!busy)deco()}).observe(main,{childList:true,subtree:true});
if(!(window.matchMedia("(prefers-reduced-motion:reduce)").matches))setInterval(speak,3200);
})();"""
s = open(P, encoding='utf-8').read()
s = re.sub(r'<style id="tc-bigcards">.*?</style><script id="tc-bigcards-js">.*?</script>', '', s, flags=re.S)
i = s.rfind('</body>'); assert i > 0
out = s[:i] + '<style id="tc-bigcards">' + CSS + '</style><script id="tc-bigcards-js">' + JS + '</script>' + s[i:]
open(P, 'w', encoding='utf-8').write(out); print('patched agenda.html')
