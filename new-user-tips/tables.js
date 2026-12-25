/* tc-nut: tips for a new member on the Tables page.
   1 = welcome, first visits after sign-up.  3 = after their first table, a card at the top.
   Prototype: ?tips=1 or ?tips=3 shows that tip again. */
(function(){
var LS={get:function(k){try{return localStorage.getItem(k)}catch(e){return null}},set:function(k,v){try{localStorage.setItem(k,v)}catch(e){}},del:function(k){try{localStorage.removeItem(k)}catch(e){}}};
var q=null;try{q=new URLSearchParams(location.search).get("tips")}catch(e){}
if(q==="1"){LS.set("tc-new","1");["tc-nut1","tc-nut1-n","tc-first-table","tc-nut3","tc-nut3-n"].forEach(LS.del)}
if(q==="3"){LS.set("tc-new","1");LS.set("tc-first-table","1");LS.set("tc-nut1","1");["tc-nut3","tc-nut3-n","tc-ob"].forEach(LS.del)}
if(!LS.get("tc-new"))return;
var L=(window.TCI18N&&TCI18N.lang)||"en",I={it:0,es:1}[L];
var D={"Welcome, {n}. ":["Ciao, {n}. ","Hola, {n}. "],"Welcome. ":["Ciao. ","Hola. "],
"Swipe a live table left to listen in. Join when you feel like talking.":["Scorri a sinistra un tavolo live per ascoltare. Entra quando hai voglia di parlare.","Desliza a la izquierda una mesa en directo para escuchar. Únete cuando te apetezca hablar."],
"Listen in to a live table. Join when you feel like talking.":["Ascolta un tavolo live. Entra quando hai voglia di parlare.","Escucha una mesa en directo. Únete cuando te apetezca hablar."],
"Find people on your wavelength":["Trova persone sulla tua lunghezza d'onda","Encuentra a personas en tu misma onda"],
"Add a book or a film you love to your profile. It helps the right people find you.":["Aggiungi al tuo profilo un libro o un film che ami. Aiuta le persone giuste a trovarti.","Añade a tu perfil un libro o una película que te encante. Ayuda a que te encuentren las personas adecuadas."],
"You'll receive up to {n} TimeCoins.":["Riceverai fino a {n} TimeCoins.","Recibirás hasta {n} TimeCoins."],"You'll receive 1 TimeCoin.":["Riceverai 1 TimeCoin.","Recibirás 1 TimeCoin."],
"Add to my profile":["Aggiungi al mio profilo","Añadir a mi perfil"],"Not now":["Non ora","Ahora no"],
"My universe":["Il mio universo","Mi universo"]};
function t(s){return I==null?s:((D[s]||[])[I]||s)}
function E(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
function bump(k){var n=+(LS.get(k)||0);if(n<3)LS.set(k,String(n+1));return n}
var main=document.getElementById("main")||document.querySelector("main");
var phone=window.matchMedia("(max-width:640px)").matches;

/* the page's sample person already sits at one table and has a chair at another; someone who has just
   signed up has neither */
try{var kept=JSON.parse(LS.get("tc-saved")||"null");if(kept||!LS.get("tc-first-table")){S.joined.clear();(kept||[]).forEach(function(i){S.joined.add(i)});render()}
/* chairs saved while signing up or here are still there on the next visit */
addEventListener("pagehide",function(){LS.set("tc-saved",JSON.stringify(T.filter(function(t){return S.joined.has(t.id)&&!t.live&&!t.mine}).map(function(t){return t.id})))})}catch(e){}

/* ---- tip 1: welcome ---- */
var show1=!LS.get("tc-nut1")&&!LS.get("tc-first-table")&&bump("tc-nut1-n")<3;
var swiped0=!!LS.get("tc-tp2-swiped");
function text1(){var n=(LS.get("tc-new-name")||"").trim();
  return (n?t("Welcome, {n}. ").replace("{n}",n):t("Welcome. "))+t(phone?"Swipe a live table left to listen in. Join when you feel like talking.":"Listen in to a live table. Join when you feel like talking.")}
function end1(){if(!show1)return;show1=false;LS.set("tc-nut1","1");var o=document.querySelector(".nut.nut1,.tp2-tip.nut1");if(o){o.classList.add("out");setTimeout(function(){o.remove()},300)}}
function apply1(){
  if(!show1||!main)return;
  if(!swiped0&&LS.get("tc-tp2-swiped")){end1();return}
  var tp=main.querySelector(".tp2-tip"),own=main.querySelector(".nut.nut1"),s=text1();
  if(tp){if(own)own.remove();var sp=tp.querySelector("span:not(.tp2-bars)");if(sp&&sp.textContent!==s){sp.textContent=s;tp.classList.add("nut1")}return}
  if(own){place(own);return}
  var sh=main.querySelector("section.sec .sh");if(!sh)return;
  var d=document.createElement("div");d.className="nut nut1 dn";d.setAttribute("role","note");d.setAttribute("data-noi18n","");d.textContent=s;
  sh.insertAdjacentElement("afterend",d);place(d);
}
/* the arrow stands over the first "Listen in" button; the bubble slides along the row with it */
function place(d){
  if(phone){d.style.setProperty("--ar","calc(100% - 28px)");return} /* phones: it points at the right of the card, where the swipe starts and the sound wave appears (Gabriele 2026-12-25) */
  var b=[].filter.call(main.querySelectorAll(".lsn"),function(x){return x.offsetWidth})[0],sec=d.parentNode.getBoundingClientRect();
  if(!b||!sec.width)return;
  var r=b.getBoundingClientRect(),w=d.offsetWidth,x=r.left+r.width/2-sec.left,
    left=Math.round(Math.max(0,Math.min(sec.width-w,x-w/2))),ar=Math.round(Math.max(16,Math.min(w-28,x-left-6)));
  if(d.style.marginLeft!==left+"px")d.style.marginLeft=left+"px";
  if(d.style.getPropertyValue("--ar")!==ar+"px")d.style.setProperty("--ar",ar+"px");
}
if(show1&&main){
  apply1();new MutationObserver(function(){apply1()}).observe(main,{childList:true,subtree:true});
  window.addEventListener("resize",apply1);window.addEventListener("load",apply1);
  document.addEventListener("click",function(e){
    if(!show1)return;var x=e.target.closest?e.target:e.target.parentNode;
    if(x.closest(".nut1")||x.closest("main .ev a,main .ev button"))end1();
  },true);
}

/* ---- after the first table: one quiet card at the top of the page (onboarding-2step/, 2026-12-23).
   Shown until it is used or closed, on three visits at most; it opens the "Who else is on your wavelength?" screen ---- */
var ob={};try{ob=JSON.parse(LS.get("tc-ob")||"{}")||{}}catch(e){}
var paid=ob.paid||{},left=(paid.book?0:2)+(paid.film?0:2)+(paid.photo?0:1);
if(!show1&&main&&left&&LS.get("tc-first-table")&&!LS.get("tc-nut3")&&bump("tc-nut3-n")<3){
  var cd=document.createElement("section");cd.className="ucd";cd.setAttribute("data-noi18n","");cd.setAttribute("aria-label",t("My universe"));
  cd.innerHTML="<p><b>"+E(t("Find people on your wavelength"))+"</b>"+E(t("Add a book or a film you love to your profile. It helps the right people find you."))+' <span class="ucoin">'+E(t(left===1?"You'll receive 1 TimeCoin.":"You'll receive up to {n} TimeCoins.").replace("{n}",left))+'</span></p><a href="../../onboarding/timecapsule-onboarding.html#fill" target="_top">'+E(t("Add to my profile"))+'</a><button type="button" aria-label="'+E(t("Not now"))+'" title="'+E(t("Not now"))+'"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button>';
  var on3=true,put=function(){if(on3&&main.firstChild!==cd)main.insertBefore(cd,main.firstChild)};
  put();new MutationObserver(put).observe(main,{childList:true});
  cd.querySelector("button").addEventListener("click",function(){on3=false;LS.set("tc-nut3","1");cd.classList.add("out");setTimeout(function(){cd.remove()},300)});
}
})();
