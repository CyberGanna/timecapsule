/* backed-guard (Gabriele 2026-12-24): a table people asked for and backed with TimeCoins cannot be used for advertising.
   1. No uploaded picture on a backed table: the host picks one of our own pictures (Host a table, Edit table).
   2. Backers can report the table before it starts. At 3 reports it is hidden until someone has looked at it.
      Confirmed: the host can no longer host tables people asked for, the pledges stay on the question for the next host.
   Prototype states on the table page: add &bg=review or &bg=spam to the address, or use the two buttons in the prototype bar. */
(function(){
var ASK=__ASK__,BASE="__BASE__",NEED=3,SAMPLE="Wind and the future of energy";
var D=window.TCI18N_DICT,N=__DICT__;if(D)for(var k in N)if(!(k in D))D[k]=N[k];
function asked(q){q=(q||"").trim();for(var i=0;i<ASK.length;i++)if(ASK[i][0]===q)return ASK[i];return null}
function $(s,r){return (r||document).querySelector(s)}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}

/* ---- our pictures, loaded only when someone opens the choice ---- */
var waiting=null;
function loadSet(cb){
  if(window.TC_BSET)return cb(window.TC_BSET);
  if(waiting){waiting.push(cb);return}
  waiting=[cb];var s=document.createElement("script");s.src=BASE+"set.js";
  s.onload=function(){var w=waiting;waiting=null;w.forEach(function(f){f(window.TC_BSET||[])})};
  s.onerror=function(){waiting=null};
  document.head.appendChild(s);
}
function gridHTML(set){
  return '<p>Tables people asked for use one of our pictures.</p><div class="bg-grid">'+set.map(function(p,i){
    return '<button type="button" data-bg-pic="'+i+'" aria-label="'+esc(p[0])+'"><img src="'+p[1]+'" alt=""></button>'}).join("")+'</div>';
}
function toggleGrid(after){
  var g=after.parentNode.querySelector(".bg-set");if(g){g.remove();return}
  g=document.createElement("div");g.className="bg-set";after.insertAdjacentElement("afterend",g);
  loadSet(function(set){if(g.isConnected)g.innerHTML=gridHTML(set)});
}

/* ---- 1a. Host a table (Host a table page and the Tables page's own copy of the form) ---- */
var ours={};
var askedQ="";
function formLocked(){return !!$("#cpage .tci-note")}
/* the question of a backed table stays as people asked for it: another patch (round-lock/) was unlocking it */
function keepQuestion(){
  var q=$("#cpage #ntq");if(!q)return;
  if(!formLocked()){askedQ="";return}
  if(asked(q.value))askedQ=q.value.trim();
  if(!askedQ)return;
  if(q.value!==askedQ){q.value=askedQ;try{nt.title=askedQ;ntPreview()}catch(e){}}
  if(!q.readOnly)q.readOnly=true;
  if(!q.classList.contains("tci-locked"))q.classList.add("tci-locked");
}
document.addEventListener("input",function(e){if(e.target&&e.target.id==="ntq"&&formLocked()){e.stopImmediatePropagation();keepQuestion()}},true);
function formRun(){
  keepQuestion();
  var cv=$("#cpage #ntcover");if(!cv)return;
  var lock=formLocked(),b=cv.querySelector(".cvdrop");
  if(b){var tn=b.lastChild,want=lock?"Choose a picture":"Add a picture";
    if(tn&&tn.nodeType===3&&tn.nodeValue!==want&&(tn.nodeValue==="Add a picture"||tn.nodeValue==="Choose a picture"))tn.nodeValue=want}
  if(!lock){var g=cv.parentNode.querySelector(".bg-set");if(g)g.remove();return}
  /* a picture uploaded before the question was locked does not stay */
  try{if(nt.img!=null&&!ours[nt.img]){nt.img=null;cv.innerHTML=coverHTML();ntPreview()}}catch(e){}
}
function formPick(i){
  loadSet(function(set){var p=set[i],cv=$("#cpage #ntcover");if(!p||!cv)return;
    try{var at=IMGS.indexOf(p[1]);if(at<0){IMGS.push(p[1]);at=IMGS.length-1}ours[at]=1;
      tcSetPos();tcSetZoom(1);nt.img=at;cv.innerHTML=coverHTML();ntPreview()}catch(e){}
    var g=cv.parentNode.querySelector(".bg-set");if(g)g.remove()});
}
document.addEventListener("click",function(e){
  var t=e.target;if(!t.closest)return;
  var pk=t.closest('#cpage [data-cv="pick"]');
  if(pk&&formLocked()){e.preventDefault();e.stopImmediatePropagation();toggleGrid($("#cpage #ntcover"));return}
  var pc=t.closest("#cpage [data-bg-pic]");
  if(pc){e.preventDefault();e.stopImmediatePropagation();formPick(+pc.dataset.bgPic);return}
},true);
["change","drop"].forEach(function(ev){document.addEventListener(ev,function(e){
  var t=e.target;if(!t.closest||!formLocked())return;
  if(ev==="change"&&t.id==="ntfile"){e.stopImmediatePropagation();t.value=""}
  if(ev==="drop"&&t.closest("#cpage #ntcover")){e.preventDefault();e.stopImmediatePropagation()}
},true)});

/* ---- table page ---- */
var onTable=!!document.getElementById("page")&&typeof st!=="undefined"&&typeof T==="function";
function hashQ(){try{return new URLSearchParams((location.hash||"").slice(1)).get("q")}catch(e){return null}}
function hostBacked(){return onTable&&st.kind==="host"&&asked(hashQ())}
function backerHere(){return onTable&&st.kind==="open"&&st.auth!=="out"&&st.room&&st.room.title===SAMPLE&&st.time!=="live"}

/* 1b. Edit table: the picture comes from our set too */
function editRun(){
  if(!hostBacked())return;
  var sh=$("#sheet.tedit"),side=sh&&sh.querySelector(".te-side");if(!side||side.classList.contains("bg-own"))return;
  side.classList.add("bg-own");
  /* the question and topic stay as people asked for them, even while nobody has a chair yet */
  var q=sh.querySelector("#te-q");
  if(q){q.readOnly=true;q.classList.add("bg-ro");sh.classList.add("bg-lockq");
    q.addEventListener("input",function(){q.value=T().title});
    if(!sh.querySelector(".bg-qn"))q.insertAdjacentHTML("afterend",'<p class="bg-qn">The subject stays as people asked for it.</p>')}
  var has=!!sh.querySelector("#te-th img");
  side.insertAdjacentHTML("afterbegin",'<button type="button" class="bg-pk" data-bg-open>'+(has?"Change picture":"Choose a picture")+'</button>');
}
function editPick(i){
  loadSet(function(set){var p=set[i],f=$("#sheet.tedit #te-f");if(!p||!f)return;
    fetch(p[1]).then(function(r){return r.blob()}).then(function(b){
      var dt=new DataTransfer();dt.items.add(new File([b],"picture.jpg",{type:"image/jpeg"}));f.files=dt.files;
      f.dispatchEvent(new Event("change",{bubbles:true}));
      var g=$("#sheet.tedit .bg-set");if(g)g.remove();var o=$("#sheet.tedit [data-bg-open]");if(o)o.textContent="Change picture"})});
}

/* 2. the backer's line, the report and the hidden states */
var rep=null,open=false,why="";try{rep=sessionStorage.getItem("tc-bg-rep")}catch(e){}
var WHY=[["ad","It's advertising or spam"],["off","It isn't the conversation people asked for"],["other","Something else"]];
function backerHTML(){
  if(rep)return '<p class="bg-you" data-bg-line><span>Thank you, we have your report.</span> <span>When '+NEED+' backers report a table, it is hidden until we have looked at it. Your TimeCoins stay on hold.</span> <button type="button" data-bg-undo>Undo</button></p>';
  if(open)return '<div class="bg-rep" data-bg-line><h4>What is wrong with this table?</h4>'+WHY.map(function(w){
      return '<label><input type="radio" name="bg-why" value="'+w[0]+'"'+(why===w[0]?" checked":"")+'><span>'+w[1]+'</span></label>'}).join("")+
    '<div class="bg-row"><button type="button" class="bg-send" data-bg-send'+(why?"":" disabled")+'>Send report</button><button type="button" class="bg-x" data-bg-cancel>Cancel</button></div>'+
    '<p>Only people who backed this table can report it. The host is not told who did.</p></div>';
  return '<p class="bg-you" data-bg-line><span>You backed this table.</span> <span>Something wrong with it?</span> <button type="button" data-bg-report>Report it</button></p>';
}
function backerRun(force){
  if(!backerHere())return;
  var a=$("#page .tda");if(!a)return;
  var cur=a.querySelector("[data-bg-line]");
  if(cur&&!force)return;
  if(cur)cur.remove();
  a.insertAdjacentHTML("beforeend",backerHTML());
}
var ICON='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l7.5 3v5.5c0 4.6-3.1 8-7.5 9.5-4.4-1.5-7.5-4.9-7.5-9.5V6z"/><path d="M12 8.5v4.5M12 16.2v.1"/></svg>';
function stateHTML(s){
  var host=st.kind==="host",h,p,go='<a class="bg-go" href="../help/live-pages/agenda.html" target="_top">See other tables</a>';
  if(s==="review"){
    if(host){h="Your table is hidden for now";p=["Some of the people who backed it reported it. Until we have looked at it, nobody can see it or take a chair.","If all is well it comes back just as it was, with every chair still saved. We will tell you either way."];go=""}
    else{h="This table is hidden for now";p=["Some of the people who backed it reported it, so we are taking a look.","<b>Your TimeCoins stay on hold</b> and nobody receives them in the meantime. We will tell you what happens next."]}
  }else{
    if(host){h="This table was removed";p=["It was reported as advertising or spam, and we agreed.","You can no longer host tables people asked for. You can still host tables of your own.","The TimeCoins people pledged stay on the question for another host."]}
    else{h="This table was removed";p=["It was reported as advertising or spam, and we agreed. Thank you to those who told us.","<b>Your TimeCoins are still on the question</b>, waiting for another host. You can take them back any time from the Tables page."]}
  }
  return '<div class="bg-ic">'+ICON+'</div><h1>'+h+'</h1>'+p.map(function(x){return "<p>"+x+"</p>"}).join("")+go;
}
var state="";
function setState(s){
  state=s||"";var pg=document.getElementById("page"),box=document.getElementById("bg-state");
  if(!state){if(box)box.remove();if(pg)pg.style.removeProperty("display");sync();return}
  if(!box){box=document.createElement("div");box.id="bg-state";pg.parentNode.insertBefore(box,pg)}
  pg.style.setProperty("display","none","important");box.innerHTML=stateHTML(state);sync();scrollTo(0,0);
}
function sync(){document.querySelectorAll("[data-bgs]").forEach(function(b){b.setAttribute("aria-pressed",String(b.dataset.bgs===state))})}
function protoRun(){
  if(!(hostBacked()||(onTable&&st.room&&st.room.title===SAMPLE)))return;
  var w=$(".proto .wrap");if(!w||w.querySelector("[data-bgs]"))return;
  w.insertAdjacentHTML("beforeend",'<span class="pg" role="group" aria-label="Reports"><button type="button" data-bgs="review" aria-pressed="false">Reported, hidden</button><button type="button" data-bgs="spam" aria-pressed="false">Removed as spam</button></span>');
}
if(onTable){
  document.addEventListener("click",function(e){
    var t=e.target;if(!t.closest)return;
    if(t.closest("#sheet.bg-lockq [data-te-tag]")){e.preventDefault();e.stopImmediatePropagation();return}
    if(t.closest("#sheet [data-bg-open]")){e.stopPropagation();toggleGrid($("#sheet.tedit .te-pic"));return}
    var pc=t.closest("#sheet [data-bg-pic]");if(pc){e.stopPropagation();editPick(+pc.dataset.bgPic);return}
    var s=t.closest("[data-bgs]");if(s){e.preventDefault();setState(state===s.dataset.bgs?"":s.dataset.bgs);return}
    if(state&&t.closest(".proto button"))setState("");
    if(t.closest("[data-bg-report]")){open=true;backerRun(true);return}
    if(t.closest("[data-bg-cancel]")){open=false;why="";backerRun(true);return}
    if(t.closest("[data-bg-undo]")){rep=null;open=false;why="";try{sessionStorage.removeItem("tc-bg-rep")}catch(x){}backerRun(true);return}
    if(t.closest("[data-bg-send]")&&why){rep=why;open=false;try{sessionStorage.setItem("tc-bg-rep",rep)}catch(x){}backerRun(true);return}
  },true);
  document.addEventListener("change",function(e){
    if(e.target&&e.target.name==="bg-why"){why=e.target.value;var b=$("[data-bg-send]");if(b)b.disabled=false}
  },true);
}

/* 3. "Backed by N people" wherever a backed table shows (Gabriele 2026-12-24): the list rows had it, the cards and the
   table's own page did not. */
var BACKED={};BACKED[SAMPLE]=12;
function cardsRun(){
  if(onTable||typeof T==="undefined"||!Array.isArray(T))return;
  var m={},any=false;T.forEach(function(t){if(t&&t.asked){m[t.title]=t.asked;any=true}});if(!any)return;
  document.querySelectorAll("article.tbl").forEach(function(a){
    if(a.querySelector(".tci-asked"))return;
    var h=a.querySelector("h3"),n=h&&m[h.textContent.trim()];if(!n)return;
    var at=a.querySelector(".cc-host")||a.querySelector(".meta")||h;
    at.insertAdjacentHTML("afterend",'<div class="tci-asked bg-card"><span>Backed by</span> <b>'+n+'</b> <span>people</span></div>');
  });
}
function pageLineRun(){
  if(!onTable||st.kind!=="open"||!st.room)return;
  var n=BACKED[st.room.title];if(!n)return;
  var h=$("#page .tdm .cc-host");
  if(h&&!$("#page .tdm .bg-by"))h.insertAdjacentHTML("afterend",'<div class="bg-by"><span>Backed by</span> <b>'+n+'</b> <span>people</span></div>');
  /* no tips at a backed table: the guest's Details said "8 to give" */
  document.querySelectorAll("#page dt").forEach(function(t){var d=t.nextElementSibling,x=d&&d.querySelector("span");
    if(/TimeCoin/.test(t.textContent)&&x&&!d.hasAttribute("data-bg-nt")){d.setAttribute("data-bg-nt","");d.innerHTML='No tips<span>This table was backed. The backers\' TimeCoins go to the host after the table.</span>'}});
}
var busy=false;
function run(){
  if(busy)return;busy=true;
  try{formRun();cardsRun();if(onTable){editRun();backerRun();protoRun();pageLineRun()}}catch(e){}
  busy=false;
}
new MutationObserver(run).observe(document.documentElement,{childList:true,subtree:true});
function start(){run();if(onTable){if(/[#&]bgreport=1\b/.test(location.hash||"")&&backerHere()&&!rep){open=true;backerRun(true);var bl=$("[data-bg-line]");if(bl)bl.scrollIntoView({block:"center"})}var m=(location.hash||"").match(/[#&]bg=(review|spam)\b/);if(m&&(hostBacked()||(st.room&&st.room.title===SAMPLE)))setState(m[1])}}
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",start);else start();
})();
