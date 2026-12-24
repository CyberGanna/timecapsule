/* tc-host-steps v3: Host a table as blocks, one per section, on every screen width. The form, its fields
   and its Host button are the same ones as on desktop; this only lays them out and folds three of them. */
(function(){
var mq=window.matchMedia("(max-width:640px)"),H=document.documentElement,otherOpen=false;
var CH='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5.5l6.5 6.5L9 18.5"/></svg>';
var T=function(s){try{return window.TCI18N&&TCI18N.t?TCI18N.t(s):s}catch(e){return s}};
function pg(){return document.getElementById("cpage")}
function el(tag,cls,txt){var e=document.createElement(tag);if(cls)e.className=cls;if(txt!=null)e.textContent=txt;e.setAttribute("data-noi18n","");return e}
function opt(p,sel){var n=p.querySelector(sel);return n?(n.closest(".opt")||n):null}
function ok(){var q=document.getElementById("ntq");return !!q&&q.value.trim().length>=3}
function fold(o,k){if(!o)return;o.classList.add("hb-b","hb-fold","hb-"+k);
  var b=el("button","hb-row");b.type="button";b.setAttribute("aria-expanded","false");
  b.innerHTML='<span class="hb-l"></span><span class="hb-v"></span>'+CH;o.insertBefore(b,o.firstChild)}
function build(){
  var p=pg();if(!p)return false;var q=p.querySelector("#ntq"),grid=p.querySelector(".cgrid"),cr=p.querySelector("#create");
  if(!q||!grid||!cr)return false;
  if(p.querySelector(".hb-top"))return true;
  var qo=opt(p,"#ntq");qo.classList.add("hb-b","hb-q");
  fold(opt(p,".ntchips"),"topic");fold(opt(p,"[data-nw]"),"when");fold(opt(p,"[data-nv]"),"who");
  var c=opt(p,"#nts");if(c){c.classList.add("hb-b","hb-chairs");var mo=el("p","hb-more",T("Need more? You can add chairs from your table page."));mo.hidden=true;c.appendChild(mo)}
  var pc=opt(p,"#ntcover");if(pc)pc.classList.add("hb-b","hb-pic");
  var as=p.querySelector("#tcasked");if(as)as.classList.add("hb-b");
  var lg=opt(p,"#ntl");if(lg)lg.classList.add("hb-b","hb-lang","hb-offp");
  [".cform>.acts","#nthint",".cprev"].forEach(function(s){var n=p.querySelector(s);if(n)n.classList.add("hb-offp")});
  var top=el("div","hb-top"),x=el("button","hb-close","✕ "+T("Close"));x.type="button";x.setAttribute("data-close","");
  top.appendChild(x);top.appendChild(el("h2","hb-h",T("Host a table")));top.appendChild(el("span"));
  grid.parentNode.insertBefore(top,grid);
  var need=el("p","hs-need",T("Add what you want to discuss to open the table."));need.hidden=true;need.setAttribute("role","status");
  qo.insertAdjacentElement("afterend",need);
  var when=p.querySelector(".hb-when");
  if(when){var tm=el("div","hs-times");tm.setAttribute("role","group");(p.querySelector("#nttime")||when).insertAdjacentElement("afterend",tm)}
  var foot=document.createElement("div");foot.className="hb-foot";p.appendChild(foot);
  foot.addEventListener("click",function(){var b=p.querySelector("#create");if(b&&b.disabled){need.hidden=false;q.focus()}});
  q.addEventListener("input",function(){if(ok())need.hidden=true});
  if(window.tcFormExtra)tcFormExtra(p);   /* real-tables/check.js */
  /* the page element outlives the form inside it: wire it once, or a redrawn form would answer every tap twice */
  if(p.__hbWired)return true;p.__hbWired=true;
  p.addEventListener("click",function(e){
    var t=e.target.closest&&e.target.closest(".hb-row");
    if(t){var o=t.parentNode,was=o.classList.contains("open");
      [].forEach.call(p.querySelectorAll(".hb-fold.open"),function(n){n.classList.remove("open");n.firstChild.setAttribute("aria-expanded","false")});
      /* "Plan it for later" is one tap: it opens the row with Today already chosen */
      if(!was&&e.target.closest(".hb-plan")){var td=o.querySelector('[data-nw="today"]');if(td)td.click()}
      if(!was){o.classList.add("open");t.setAttribute("aria-expanded","true");o.scrollIntoView({block:"nearest"})}
      return}
    t=e.target.closest&&e.target.closest(".hs-times button");
    if(t){var s=document.getElementById("ntt");
      if(t.hasAttribute("data-other")){otherOpen=true;refresh();if(s)s.focus();return}
      otherOpen=false;if(s){s.value=t.getAttribute("data-v");s.dispatchEvent(new Event("change",{bubbles:true}))}refresh();return}
    if(e.target.closest("[data-nw]"))otherOpen=false;
    /* Topic closes after a pick; Who can join stays open so the line under the choice can be read */
    var pick=e.target.closest(".hb-topic .fch");
    setTimeout(function(){if(pick){var f=pick.closest(".hb-fold");if(f){f.classList.remove("open");f.firstChild.setAttribute("aria-expanded","false")}}refresh()},0);
  });
  p.addEventListener("change",function(){setTimeout(refresh,0)});
  return true;
}
function times(p){
  var box=p.querySelector(".hs-times"),s=document.getElementById("ntt"),when=p.querySelector(".hb-when");if(!box||!s||!when)return;
  var on=p.querySelector('[data-nw][aria-pressed="true"]'),k=on?on.getAttribute("data-nw"):"today";
  if(k==="now"){box.hidden=true;when.classList.remove("hs-other");return}
  var v=s.value||"19:00",hh=+v.slice(0,2),onHour=v.slice(3)==="00",base=onHour?hh:19,list=[base-1,base,base+1];
  if(base<1)list=[0,1,2];if(base>22)list=[21,22,23];
  var now=new Date(),min=k==="today"?now.getHours()*60+now.getMinutes():-1;
  list=list.filter(function(x){return x*60>min});
  var inList=onHour&&list.indexOf(hh)>=0,show=otherOpen||!inList;
  box.hidden=!list.length;box.innerHTML="";
  list.forEach(function(x){var val=(x<10?"0":"")+x+":00",o=s.querySelector('option[value="'+val+'"]'),bt=el("button","",o?o.textContent:val);
    bt.type="button";bt.setAttribute("data-v",val);bt.setAttribute("aria-pressed",String(!show&&x===hh));box.appendChild(bt)});
  var ot=el("button","",T("Other"));ot.type="button";ot.setAttribute("data-other","");ot.setAttribute("aria-pressed",String(show));box.appendChild(ot);
  when.classList.toggle("hs-other",show);
}
function txt(n){return n?n.textContent.replace(/\s+/g," ").trim():""}
/* Suggestions come from the person's books and films. My universe saves them in localStorage
   "tc-myuni-readings-v4" as [{n,c,b:[{t,a,k}]}]; with nothing saved the sample person has the sample
   shelf, and a member who has just signed up ("tc-new") has none. Only suggestions whose book or film is
   still there are offered; with none left there is no button at all, unless there are tables people are
   asking for to offer. ?nouniverse shows the empty case. */
function shelf(){
  try{if(/[?&]nouniverse\b/.test(location.search))return [];
    var raw=localStorage.getItem("tc-myuni-readings-v4");
    if(raw){var out=[];(JSON.parse(raw)||[]).forEach(function(g){(g&&g.b||[]).forEach(function(x){if(x&&x.t)out.push(String(x.t).trim().toLowerCase())})});return out}
    if(localStorage.getItem("tc-new")==="1")return []}catch(e){}
  return null;
}
function sugg(p){
  var box=p.querySelector(".hb-q .sparks");if(!box)return;var have=shelf(),left=0;
  [].forEach.call(box.querySelectorAll(".sgl>[data-spark]"),function(n){
    var sm=n.querySelector("small"),t=sm?sm.textContent.split(" · ")[0].trim().toLowerCase():"",keep=!have||have.indexOf(t)>=0;
    n.classList.toggle("hb-nouni",!keep);if(keep)left++});
  var h=box.querySelector(".sgl>.tcu-h");if(h)h.classList.toggle("hb-nouni",!left);
  var asked=box.querySelector("[data-tci-askedgrp]");
  box.classList.toggle("hb-nosug",!left&&!(asked&&!asked.hidden));
}
function refresh(){
  var p=pg();if(!p||!p.querySelector(".hb-top"))return;sugg(p);
  [].forEach.call(p.querySelectorAll(".hb-fold"),function(o){
    var lab=o.querySelector(":scope>label.l"),l=o.querySelector(".hb-l"),v=o.querySelector(".hb-v");if(!l||!v)return;
    l.textContent=txt(lab);
    if(o.classList.contains("hb-topic")){var f=o.querySelector('.fch[aria-pressed="true"]');v.textContent="";
      if(f){var d=document.createElement("i");d.style.background=f.style.getPropertyValue("--c")||"#A9B0D6";v.appendChild(d);v.appendChild(document.createTextNode(txt(f)))}}
    else if(o.classList.contains("hb-when")){var w=o.querySelector('[data-nw][aria-pressed="true"]'),k=w?w.getAttribute("data-nw"):"",s=o.querySelector("#ntt"),
      tt=s&&s.selectedOptions[0]?txt(s.selectedOptions[0]):"";
      v.textContent=k==="now"?txt(w):(k==="date"?txt(o.querySelector("#ntdb")):txt(w))+(tt?", "+tt:"");
      /* Now is the quick way in; the day and time stay behind one quiet line */
      var row=o.querySelector(".hb-row"),pl=row.querySelector(".hb-plan");
      if(!pl){pl=el("span","hb-plan",T("Plan it for later"));row.insertBefore(pl,row.querySelector("svg"))}
      o.classList.toggle("hb-now",k==="now")}
    else if(o.classList.contains("hb-who"))v.textContent=txt(o.querySelector('[data-nv][aria-pressed="true"]'));
  });
  /* at the most chairs this form allows (8), say where more can be added */
  var n=p.querySelector("#nts"),mo=p.querySelector(".hb-more");if(n&&mo)mo.hidden=(+n.textContent||0)<8;
  times(p);
}
function apply(){
  /* fresh = the page drew the form again (a second click on Host a table), so the rows need their text again */
  var p=pg(),open=!!(p&&!p.hidden),had=open&&!!p.querySelector(".hb-top"),show=open&&!!build(),fresh=show&&!had,phone=show&&mq.matches,was=H.classList.contains("tchost");
  H.classList.toggle("tchost",show);H.classList.toggle("tcph",phone);
  if(!p)return;var cr=p.querySelector("#create"),foot=p.querySelector(".hb-foot"),acts=p.querySelector(".cform>.acts"),moved=false;
  if(phone){if(cr&&foot&&cr.parentNode!==foot){foot.appendChild(cr);moved=true}}
  else if(cr&&acts&&cr.parentNode!==acts)acts.appendChild(cr);
  if(show&&!window.__hbNow){window.__hbNow=1;
    var pre=/[#&](asked|again|rd|ppl|at|when)=/.test(location.hash||""),nb=p.querySelector('[data-nw="now"]');
    if(!pre&&nb&&nb.getAttribute("aria-pressed")!=="true")nb.click()}
  if(show&&(!was||moved||fresh)){refresh();setTimeout(refresh,400)}
}
/* A table hosted with Now goes straight into the live table (no table page, no Start table step).
   A planned table still opens its table page. */
window.tcLiveDest=function(q){var u=new URLSearchParams(q),
  d={id:0,title:u.get("q")||"",theme:u.get("th")||"Philosophy",host:"Gabriele",country:"",seats:+u.get("seats")||6,people:[],talk:null,live:1,at:0,pic:null,"in":1};
  return "live-table/timecapsule-live-table.html#as=host&fresh=1&tbd="+btoa(unescape(encodeURIComponent(JSON.stringify(d)))).replace(/\+/g,"-").replace(/\//g,"_").replace(/=+$/,"")};
window.tcHostDest=function(){
  var q=(window.tcNewTable||"")+(window.tcNewExtra||""),later="table-detail/timecapsule-table.html#"+q+"&made=1";
  try{if(new URLSearchParams(q).get("now")!=="1")return later;
    var d=tcLiveDest(q);
    try{sessionStorage.setItem("tc-mylive",JSON.stringify({q:q}))}catch(e){}   /* read by host-alone/alone.js */
    return d}catch(e){return later}
};
function start(){
  apply();
  if(mq.addEventListener)mq.addEventListener("change",apply);else if(mq.addListener)mq.addListener(apply);
  var p=pg();
  if(p&&window.MutationObserver)new MutationObserver(function(){
    var want=!p.hidden;
    if(want!==H.classList.contains("tchost")||(want&&!p.querySelector(".hb-top")))apply();
  }).observe(p,{childList:true,subtree:true,attributes:true,attributeFilter:["hidden"]});
  window.addEventListener("pageshow",function(e){if(e.persisted)apply()});
}
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",start);else start();
})();
