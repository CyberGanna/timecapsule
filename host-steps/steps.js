/* tc-host-steps: Host a table as three steps on phones. The form, its fields and its Host button are the
   same ones as on desktop; this only shows them a few at a time. */
(function(){
var mq=window.matchMedia("(max-width:640px)"),H=document.documentElement,step=1,otherOpen=false;
var T=function(s){try{return window.TCI18N&&TCI18N.t?TCI18N.t(s):s}catch(e){return s}};
var TITLES=["What would you like to talk about?","When, and who can join?","Here is your table"];
var SUBS=["A question or a subject is enough.","",""];
function pg(){return document.getElementById("cpage")}
function el(tag,cls,txt){var e=document.createElement(tag);if(cls)e.className=cls;if(txt!=null)e.textContent=txt;e.setAttribute("data-noi18n","");return e}
function mark(node,n,cls){var o=node&&(node.closest(".opt")||node);if(!o)return null;o.setAttribute("data-hs",n);if(cls)o.classList.add(cls);return o}
function ok(){var q=document.getElementById("ntq");return !!q&&q.value.trim().length>=3}
function build(){
  var p=pg();if(!p)return false;var q=p.querySelector("#ntq"),grid=p.querySelector(".cgrid"),cr=p.querySelector("#create");
  if(!q||!grid||!cr)return false;
  if(p.querySelector(".hs-top"))return true;
  mark(q,1,"hs-q");mark(p.querySelector(".ntchips"),1,"hs-topic");
  var when=mark(p.querySelector("[data-nw]"),2,"hs-when");mark(p.querySelector("[data-nv]"),2);mark(p.querySelector("#nts"),2);
  mark(p.querySelector("#ntcover"),3,"hs-pic");mark(p.querySelector("#ntl"),0);mark(p.querySelector("[data-as]"),3);
  mark(p.querySelector("#tcasked"),3);mark(p.querySelector(".cprev"),3);
  [].forEach.call(p.querySelectorAll(".cform>label.tog,.cform>#ntvidh"),function(n){n.setAttribute("data-hs",3)});
  [".cform>.acts","#nthint"].forEach(function(s){var n=p.querySelector(s);if(n)n.setAttribute("data-hs",0)});
  var top=el("div","hs-top"),x=el("button","hs-close","✕ "+T("Close"));x.type="button";x.setAttribute("data-close","");
  top.appendChild(x);top.appendChild(el("span","hs-count"));
  var prog=el("div","hs-prog");prog.innerHTML="<i></i><i></i><i></i>";prog.setAttribute("aria-hidden","true");
  var h=el("h2","hs-title");h.tabIndex=-1;var sub=el("p","hs-sub");
  [top,prog,h,sub].forEach(function(n){grid.parentNode.insertBefore(n,grid)});
  var need=el("p","hs-need",T("Add what you want to discuss to open the table."));need.hidden=true;need.setAttribute("data-hs",1);need.setAttribute("role","status");
  q.closest(".opt").insertAdjacentElement("afterend",need);
  if(when){var tm=el("div","hs-times");tm.setAttribute("role","group");(p.querySelector("#nttime")||when).insertAdjacentElement("afterend",tm)}
  var foot=document.createElement("div");foot.className="hs-foot";var b=el("button","hs-back","← "+T("Back")),n=el("button","hs-next",T("Next"));b.type=n.type="button";
  foot.appendChild(b);foot.appendChild(n);p.appendChild(foot);
  b.addEventListener("click",function(){go(step-1)});
  n.addEventListener("click",function(){
    if(step===1&&!ok()){need.hidden=false;q.focus();return}
    go(step+1)});
  q.addEventListener("input",sync);
  p.addEventListener("click",function(e){
    var t=e.target.closest&&e.target.closest(".hs-times button");
    if(t){var s=document.getElementById("ntt");
      if(t.hasAttribute("data-other")){otherOpen=true;times();if(s)s.focus();return}
      otherOpen=false;if(s){s.value=t.getAttribute("data-v");s.dispatchEvent(new Event("change",{bubbles:true}))}times();return}
    if(e.target.closest("[data-nw]")){otherOpen=false;setTimeout(times,0)}
  });
  p.addEventListener("change",function(e){if(e.target&&e.target.id==="ntt")times()});
  return true;
}
function times(){
  var p=pg(),box=p&&p.querySelector(".hs-times"),s=document.getElementById("ntt"),when=p&&p.querySelector(".hs-when");if(!box||!s||!when)return;
  var on=p.querySelector('[data-nw][aria-pressed="true"]'),k=on?on.getAttribute("data-nw"):"today";
  if(k==="now"){box.hidden=true;when.classList.remove("hs-other");return}
  var v=s.value||"19:00",hh=+v.slice(0,2),onHour=v.slice(3)==="00",base=onHour?hh:19,list=[base-1,base,base+1];
  if(base<1)list=[0,1,2];if(base>22)list=[21,22,23];
  var now=new Date(),min=k==="today"?now.getHours()*60+now.getMinutes():-1;
  list=list.filter(function(x){return x*60>min});
  var inList=onHour&&list.indexOf(hh)>=0,show=otherOpen||!inList;
  box.hidden=false;box.innerHTML="";
  list.forEach(function(x){var val=(x<10?"0":"")+x+":00",o=s.querySelector('option[value="'+val+'"]'),bt=el("button","",o?o.textContent:val);
    bt.type="button";bt.setAttribute("data-v",val);bt.setAttribute("aria-pressed",String(!show&&x===hh));box.appendChild(bt)});
  var ot=el("button","",T("Other"));ot.type="button";ot.setAttribute("data-other","");ot.setAttribute("aria-pressed",String(show));box.appendChild(ot);
  if(!list.length)box.hidden=true;
  when.classList.toggle("hs-other",show);
}
function sync(){
  var p=pg();if(!p)return;var n=p.querySelector(".hs-next"),need=p.querySelector(".hs-need");
  if(n)n.setAttribute("aria-disabled",String(step===1&&!ok()));
  if(need&&ok())need.hidden=true;
}
function go(n,quiet){
  step=Math.max(1,Math.min(3,n));var p=pg();if(!p)return;
  H.setAttribute("data-hs",step);
  var c=p.querySelector(".hs-count"),h=p.querySelector(".hs-title"),s=p.querySelector(".hs-sub"),b=p.querySelector(".hs-back");
  if(c)c.textContent=T("Step "+step+" of 3");
  if(h)h.textContent=T(TITLES[step-1]);
  if(s)s.textContent=SUBS[step-1]?T(SUBS[step-1]):"";
  if(b)b.hidden=step===1;
  [].forEach.call(p.querySelectorAll(".hs-prog i"),function(i,k){i.classList.toggle("on",k<step)});
  if(step===2)times();
  sync();
  if(!quiet){window.scrollTo(0,0);if(h)try{h.focus({preventScroll:true})}catch(e){}}
}
function apply(){
  var p=pg(),phone=mq.matches&&build();
  H.classList.toggle("tcsteps",!!phone);
  if(!p)return;var cr=p.querySelector("#create"),foot=p.querySelector(".hs-foot"),acts=p.querySelector(".cform>.acts");
  if(phone){if(cr&&foot&&cr.parentNode!==foot)foot.appendChild(cr);go(step,true)}
  else{H.removeAttribute("data-hs");if(cr&&acts&&cr.parentNode!==acts)acts.appendChild(cr)}
}
function start(){
  apply();
  if(mq.addEventListener)mq.addEventListener("change",apply);else if(mq.addListener)mq.addListener(apply);
  var p=pg();if(p&&window.MutationObserver)new MutationObserver(function(){if(!p.querySelector(".hs-top")){step=1;apply()}}).observe(p,{childList:true,subtree:true});
  window.addEventListener("pageshow",function(e){if(e.persisted)apply()});
}
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",start);else start();
})();
