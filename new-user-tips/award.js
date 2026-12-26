/* tc-nut: tip 2, the first time someone reaches the award step; opening this page (only possible after
   10 minutes at a table) marks the first table as done.
   Prototype: ?tips shows it again. */
(function(){
var LS={get:function(k){try{return localStorage.getItem(k)}catch(e){return null}},set:function(k,v){try{localStorage.setItem(k,v)}catch(e){}},del:function(k){try{localStorage.removeItem(k)}catch(e){}}};
try{if(new URLSearchParams(location.search).has("tips"))LS.del("tc-nut2")}catch(e){}
var s2=document.getElementById("s2"),s3=document.getElementById("s3");if(!s2||!s3)return;
var L=(window.TCI18N&&TCI18N.lang)||(document.documentElement.lang||"en").slice(0,2),I={it:0,es:1}[L];
var T=["Tocca + per ringraziare chi ti ha fatto pensare.","Toca + para dar las gracias a quien te hizo pensar."][I]||"Tap + to thank someone who made you think.";
var tip=null;
function end(){if(!tip)return;LS.set("tc-nut2","1");var o=tip;tip=null;o.classList.add("out");setTimeout(function(){o.remove()},300)}
function check(){
  if(!s2.hidden&&!tip&&!LS.get("tc-nut2")){var sub=s2.querySelector(".sub2");if(!sub)return;
    tip=document.createElement("div");tip.className="nut dnr";tip.setAttribute("role","note");tip.setAttribute("data-noi18n","");tip.textContent=T;tip.style.maxWidth="none";
    sub.insertAdjacentElement("afterend",tip);tip.addEventListener("click",end)}
}
new MutationObserver(check).observe(s2,{attributes:true,attributeFilter:["hidden"]});
new MutationObserver(check).observe(s3,{attributes:true,attributeFilter:["hidden"]});
var ppl=document.getElementById("people");if(ppl)ppl.addEventListener("click",function(e){if(e.target.closest&&e.target.closest("button"))end()},true);
LS.set("tc-first-table","1");check();
})();
