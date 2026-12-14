/*tc-tp2: calmer Tables page on phones (<=640px)*/(function(){
var MQ=window.matchMedia("(max-width:640px)");if(!MQ.matches)return;
var G=function(n){try{return(0,eval)(n)}catch(e){return undefined}};
var LS={get:function(k){try{return localStorage.getItem(k)}catch(e){return null}},set:function(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
var L=(window.TCI18N&&TCI18N.lang)||"en",LI={it:0,es:1,el:2}[L];
var D={
"Host your table today":["Ospita il tuo tavolo oggi","Organiza tu mesa hoy","Φιλοξένησε το τραπέζι σου σήμερα"],
", or ":[", oppure ",", o ",", ή "],
"suggest a table":["suggerisci un tavolo","sugiere una mesa","πρότεινε ένα τραπέζι"],
"See all {n} live tables":["Vedi tutti i {n} tavoli in corso","Ver las {n} mesas en curso","Δες και τα {n} τραπέζια σε εξέλιξη"],
"See all {n} starting soon":["Vedi tutti i {n} che iniziano a breve","Ver las {n} que empiezan pronto","Δες και τα {n} που ξεκινούν σύντομα"],
"Show fewer":["Mostra meno","Ver menos","Δείξε λιγότερα"],
"Tomorrow and this week":["Domani e questa settimana","Mañana y esta semana","Αύριο και αυτή την εβδομάδα"],
"{n} tables":["{n} tavoli","{n} mesas","{n} τραπέζια"],
"1 table":["1 tavolo","1 mesa","1 τραπέζι"],
"Listen in":["Ascolta","Escuchar","Άκου"],
"Listening":["In ascolto","Escuchando","Ακούς"],
"Video":["Video","Vídeo","Βίντεο"],
"Hide":["Nascondi","Ocultar","Απόκρυψη"],
"Have a suggestion for a table?":["Hai un suggerimento per un tavolo?","¿Tienes una sugerencia para una mesa?","Έχεις μια πρόταση για τραπέζι;"],
"Close":["Chiudi","Cerrar","Κλείσιμο"],
"Swipe right to stop":["Scorri a destra per fermare","Desliza a la derecha para parar","Σύρε δεξιά για να σταματήσει"],
"Swipe a live table left to hear it":["Scorri a sinistra un tavolo live per ascoltarlo","Desliza a la izquierda una mesa en directo para escucharla","Σύρε αριστερά ένα ζωντανό τραπέζι για να το ακούσεις"]};
function t(s,n){var r=LI==null?s:((D[s]||[])[LI]||s);return n==null?r:r.replace("{n}",n)}
function E(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
document.body.classList.add("tp2");

/* phones open in the compact list once; the view toggle still works after that */
if(!LS.get("tc-tp2-list")){LS.set("tc-tp2-list","1");LS.set("tc-agenda-view","list");var S0=G("S");if(S0&&S0.view!=="list"){S0.view="list";try{G("render")()}catch(e){}}}

/* hero: the two calls to action as links in the copy */
var hp=document.querySelector(".wrap>.hero p");
if(hp)[].forEach.call(hp.querySelectorAll("br"),function(x){x.parentNode.replaceChild(document.createTextNode(" "),x)});
if(hp&&!document.querySelector(".tp2-cta")){var c=document.createElement("span");c.className="tp2-cta";c.setAttribute("data-noi18n","");
 c.innerHTML='<a role="button" tabindex="0" data-tp2="host">'+E(t("Host your table today"))+'</a>'+E(t(", or "))+'<a role="button" tabindex="0" data-tp2="suggest">'+E(t("suggest a table"))+'</a>.';
 hp.appendChild(document.createTextNode(" "));hp.appendChild(c)}
function act(w){
 if(w==="host"){var b=document.getElementById("create2");if(b)b.click();else{var f=G("openCreate");if(f)f()}return}
 var s=document.getElementById("tc-ideas");if(s)s.scrollIntoView({behavior:"smooth",block:"start"})}
document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest("[data-tp2]");if(a){e.preventDefault();act(a.dataset.tp2)}});
document.addEventListener("keydown",function(e){var a=e.target.closest&&e.target.closest("[data-tp2]");if(a&&(e.key==="Enter"||e.key===" ")){e.preventDefault();act(a.dataset.tp2)}});

/* the tip: first 3 visits, gone for good after the first swipe */
var tipN=+(LS.get("tc-tp2-tip")||0),swiped=!!LS.get("tc-tp2-swiped"),firstVisit=tipN===0;
if(!swiped&&tipN<3)LS.set("tc-tp2-tip",String(tipN+1));
var showTip=!swiped&&tipN<3;
var BARS=function(){return '<span class="tp2-bars" aria-hidden="true">'+[10,18,8,22,14,6].map(function(h,i){return '<i style="height:'+h+'px;animation-delay:'+(i*.12).toFixed(2)+'s"></i>'}).join("")+'</span>'};

var CAM='<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="6.5" width="12.5" height="11" rx="2.5"/><path d="m15.5 10.5 5-3v9l-5-3"/></svg>';
var vidId=null;
var open={live:false,soon:false,fold:true/*tc-weekopen*/},busy=false,peeked=false;
function day(){var S=G("S");return S?S.day:"all"}
function todayHasMore(){try{var T=G("T"),m=G("match"),N=G("NOW"),soon=G("isSoon"),dk=G("dayKey");return T.filter(m).some(function(x){return x.at&&x.at>N&&!soon(x)&&dk(x.at)===0})}catch(e){return true}}
function decorate(){
 var main=document.getElementById("main");if(!main||busy)return;busy=true;
 try{
 var secs=[].slice.call(main.querySelectorAll(":scope>section.sec:not(#tc-ideas)"));
 var all=day()==="all";
 var liveSec=null,soonSec=null,daySecs=[];
 secs.forEach(function(s){if(s.querySelector(".ev .tm.lv,.tbl .lv,.cc")&&!liveSec&&s.querySelector(".sh .lv"))liveSec=s;else if(s.querySelector(".sh .sv"))soonSec=s;else daySecs.push(s)});
 function limit(s,key,label){if(!s||s.querySelector(".tp2-more"))return;var rows=[].slice.call(s.querySelectorAll(".agenda>.ev,.live>*"));if(!all||rows.length<=3)return;
  rows.forEach(function(r,i){r.classList.toggle("tp2-hide",i>=3&&!open[key])});
  var b=document.createElement("button");b.type="button";b.className="tp2-more";b.setAttribute("data-noi18n","");b.dataset.k=key;b.textContent=open[key]?t("Show fewer"):t(label,rows.length);
  (s.querySelector(".agenda,.live")||s).insertAdjacentElement("afterend",b)}
 if(all&&!main.querySelector(".tp2-fold")){var keep=todayHasMore()?1:0,fold=daySecs.slice(keep);
  if(fold.length>1||(fold.length===1&&daySecs.length>1)){var n=0;fold.forEach(function(s){n+=s.querySelectorAll(".ev").length;s.classList.toggle("tp2-hide",!open.fold)});
   if(!open.fold){var b=document.createElement("button");b.type="button";b.className="tp2-fold";b.setAttribute("data-noi18n","");
    b.innerHTML='<span>'+E(t("Tomorrow and this week"))+'</span><span>'+E(n===1?t("1 table"):t("{n} tables",n))+' →</span>';fold[0].parentNode.insertBefore(b,fold[0])}}}
 /* swipe rows: live, not yours (full tables too: listening is their one way in, Gabriele 2026-12-13) */
 var rows=[].slice.call(main.querySelectorAll(".agenda>.ev"));
 rows.forEach(function(r){var a=r.querySelector("a.lsn[data-lid]");if(!a||!r.querySelector(".tm.lv"))return;
  if(!r.classList.contains("tp2-sw")){r.classList.add("tp2-sw");r.insertAdjacentHTML("afterbegin",'<div class="tp2-pan" aria-hidden="true">'+BARS()+'<b data-noi18n>'+E(t("Listen in"))+'</b><small data-noi18n>'+E(t("Swipe right to stop"))+'</small><button type="button" class="tp2-vid" data-noi18n>'+CAM+'<span>'+E(t("Video"))+'</span></button></div>')}});
 var first=main.querySelector(".ev.tp2-sw:not(.tp2-hide)");
 if(showTip&&first&&!main.querySelector(".tp2-tip")){first.insertAdjacentHTML("beforebegin",'<div class="tp2-tip" data-noi18n>'+BARS()+'<span>'+E(t("Swipe a live table left to hear it"))+'</span><em aria-hidden="true">←</em></div>')}
 if(firstVisit&&first&&!peeked){peeked=true;setTimeout(function(){if(first.classList.contains("tp2-open"))return;first.style.setProperty("--dx","-44px");setTimeout(function(){if(!first.classList.contains("tp2-open"))first.style.removeProperty("--dx")},700)},900)}
 sheet();
 sync();
 }finally{busy=false}}
var wasOpen=false;
function unzoom(){var m=document.querySelector('meta[name="viewport"]');if(!m)return;var o=m.getAttribute("content");m.setAttribute("content",o+", maximum-scale=1");setTimeout(function(){m.setAttribute("content",o)},350)}
function sheet(){var c=document.querySelector("#tc-ideas .tci-c.ask.on"),s=document.getElementById("tp2-scrim");document.documentElement.classList.toggle("tp2-lock",!!c);
 if(!c){if(s)s.remove();if(wasOpen){wasOpen=false;if(document.activeElement&&document.activeElement.blur)document.activeElement.blur();unzoom()}return}wasOpen=true;if(!s){document.body.insertAdjacentHTML("beforeend",'<div id="tp2-scrim"></div>')}
 if(!c.querySelector(".tp2-shd"))c.insertAdjacentHTML("afterbegin",'<div class="tp2-grab" aria-hidden="true"></div><div class="tp2-shd" data-noi18n><b>'+E(t("Have a suggestion for a table?"))+'</b><button type="button" class="tp2-shx" data-tci-x aria-label="'+E(t("Close"))+'">×</button></div>')}
function closeSheet(){var x=document.querySelector("#tc-ideas .tci-c.ask.on [data-tci-x]");if(x)x.click()}
document.addEventListener("click",function(e){if(e.target&&e.target.id==="tp2-scrim")closeSheet()});
document.addEventListener("keydown",function(e){if(e.key==="Escape"&&document.querySelector("#tc-ideas .tci-c.ask.on"))closeSheet()});
function lid(r){var a=r.querySelector("a.lsn[data-lid]");return a?a.dataset.lid:null}
function faces(r,on){var nx=r.nextElementSibling,has=nx&&nx.classList.contains("tp2-faces"),bt=r.querySelector(".tp2-vid");if(bt){bt.classList.toggle("on",on);bt.querySelector("span").textContent=on?t("Hide"):t("Video")}
 if(!on){if(has)nx.remove();return}if(has)return;var tb=null;try{var id=lid(r);tb=G("T").filter(function(x){return x.id==id})[0]}catch(e){}if(!tb)return;var av=G("av"),ppl=tb.people.slice(),sp=tb.talk&&ppl.indexOf(tb.talk)>=0?tb.talk:ppl[0];ppl=[sp].concat(ppl.filter(function(x){return x!==sp}));
 r.insertAdjacentHTML("afterend",'<div class="tp2-faces" data-noi18n>'+ppl.map(function(n){var f="";try{f=av(n)}catch(e){f="<span>"+E(n[0])+"</span>"}return '<div class="tp2-face'+(n===sp?" sp":"")+'"><span class="tp2-fa">'+f+'</span><b>'+E(n)+'</b></div>'}).join("")+'</div>')}
function setOpen(r,on){var b=r.querySelector(".tp2-pan b");if(!on){faces(r,false);if(vidId&&vidId==lid(r))vidId=null}else if(vidId&&vidId==lid(r))faces(r,true);r.classList.toggle("tp2-open",on);r.style.removeProperty("--dx");if(on)r.style.setProperty("--dx","-112px");if(b)b.textContent=on?t("Listening"):t("Listen in")}
function sync(){var any=null;[].forEach.call(document.querySelectorAll("#main .ev.tp2-sw"),function(r){var a=r.querySelector("a.lsn[data-lid]"),on=!!(a&&a.classList.contains("tclb-cur"));if(r.classList.contains("tp2-drag"))return;if(on!==r.classList.contains("tp2-open"))setOpen(r,on);if(on)any=r});watch(any);if(!any&&!document.body.classList.contains("tclb-on"))document.body.classList.remove("tp2-swplay")}
var io=null,watched=null;
function watch(r){if(r===watched)return;if(io){io.disconnect();io=null}watched=r;document.body.classList.remove("tp2-away");if(!r||!window.IntersectionObserver)return;
 io=new IntersectionObserver(function(es){document.body.classList.toggle("tp2-away",!es[0].isIntersecting)},{rootMargin:"-56px 0px -80px 0px"});io.observe(r)}
function play(r,on){var a=r.querySelector("a.lsn[data-lid]");if(!a)return;var cur=a.classList.contains("tclb-cur");
 if(on){document.body.classList.add("tp2-swplay");if(!cur)a.click()}
 else{var x=document.querySelector('#tclb [data-lb="x"]');if(document.body.classList.contains("tclb-on")&&x)x.click();else if(cur)a.click()}
 if(on){LS.set("tc-tp2-swiped","1");showTip=false;var tp=document.querySelector(".tp2-tip");if(tp)tp.remove()}
 setTimeout(sync,30)}
/* pointer swipe */
var P=null;
document.addEventListener("dragstart",function(e){if(e.target.closest&&e.target.closest("#main .ev.tp2-sw"))e.preventDefault()},true);
document.addEventListener("pointerdown",function(e){if(e.target.closest&&e.target.closest(".tp2-vid"))return;var r=e.target.closest&&e.target.closest("#main .ev.tp2-sw");if(!r||e.button>0)return;P={r:r,x:e.clientX,y:e.clientY,base:r.classList.contains("tp2-open")?-112:0,dx:0,h:null,id:e.pointerId}},true);
document.addEventListener("pointermove",function(e){if(!P||e.pointerId!==P.id)return;var dx=e.clientX-P.x,dy=e.clientY-P.y;
 if(P.h===null){if(Math.abs(dx)<8&&Math.abs(dy)<8)return;P.h=Math.abs(dx)>Math.abs(dy);if(!P.h){P=null;return}P.r.classList.add("tp2-drag")}
 var v=Math.max(-132,Math.min(0,P.base+dx));P.dx=dx;P.r.style.setProperty("--dx",v+"px")},true);
function end(e){if(!P||(e&&e.pointerId!==P.id))return;var p=P;P=null;if(!p.h)return;p.r.classList.remove("tp2-drag");
 var v=p.base+p.dx,on=v<-56;
 if(on){[].forEach.call(document.querySelectorAll("#main .ev.tp2-open"),function(o){if(o!==p.r)setOpen(o,false)})}
 document.body.classList.remove("tp2-away");setOpen(p.r,on);play(p.r,on);
 var stopClick=function(ev){ev.preventDefault();ev.stopPropagation();document.removeEventListener("click",stopClick,true)};document.addEventListener("click",stopClick,true);setTimeout(function(){document.removeEventListener("click",stopClick,true)},350)}
document.addEventListener("pointerup",end,true);document.addEventListener("pointercancel",function(e){if(P&&P.h)end(e);else P=null},true);
document.addEventListener("click",function(e){var v=e.target.closest&&e.target.closest(".tp2-vid");if(v){e.preventDefault();e.stopPropagation();var r=v.closest(".ev");var on=!v.classList.contains("on");vidId=on?lid(r):null;faces(r,on);return}},true);
document.addEventListener("click",function(e){var b=e.target.closest&&e.target.closest(".tp2-more,.tp2-fold");if(!b)return;
 if(b.classList.contains("tp2-fold")){open.fold=true}else{open[b.dataset.k]=!open[b.dataset.k]}
 var main=document.getElementById("main");[].forEach.call(main.querySelectorAll(".tp2-more,.tp2-fold"),function(x){x.remove()});[].forEach.call(main.querySelectorAll(".tp2-hide"),function(x){x.classList.remove("tp2-hide")});decorate()});
document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest("a.lsn[data-lid]");if(a&&e.isTrusted)document.body.classList.toggle("tp2-swplay",!!a.closest(".ev.tp2-sw"))},true);
/* stop when leaving the page */
window.addEventListener("pagehide",function(){var o=document.querySelector("#main .ev.tp2-open");if(o)play(o,false)});
var main=document.getElementById("main");
if(main){new MutationObserver(function(m){if(busy)return;var re=m.some(function(x){return x.type==="childList"&&x.target===main});if(re){watched=null;decorate()}else requestAnimationFrame(sync)}).observe(main,{childList:true,subtree:true,attributes:true,attributeFilter:["class"]})}
/* Host a table: full screen on phone, title + × top right (like the suggest form) */
var cp=document.getElementById("cpage");
function cpSync(){if(!cp)return;var on=!cp.hidden;document.body.classList.toggle("tp2-cp",on);if(!on)return;
 var h=cp.querySelector(".cwrap > h1");if(h&&!h.parentElement.classList.contains("tp2-cph")){var w=document.createElement("div");w.className="tp2-cph";h.parentNode.insertBefore(w,h);w.appendChild(h);w.insertAdjacentHTML("beforeend",'<button type="button" class="tp2-cpx" data-close aria-label="'+E(t("Close"))+'">×</button>')}}
var cpWas=false;
if(cp){new MutationObserver(function(){var on=!cp.hidden;cpSync();if(cpWas&&!on){if(document.activeElement&&document.activeElement.blur)document.activeElement.blur();unzoom()}cpWas=on}).observe(cp,{attributes:true,attributeFilter:["hidden"],childList:true,subtree:true});cpSync();cpWas=!cp.hidden}
decorate();
})();
