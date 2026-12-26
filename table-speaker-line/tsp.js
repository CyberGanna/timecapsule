/*tc-tsp: Table page, live table: who is speaking, just above the buttons*/(function(){
var G=function(n){try{return(0,eval)(n)}catch(e){return undefined}};
var L=(window.TCI18N&&TCI18N.lang)||"en",LI={it:0,es:1}[L];
var D={"is speaking":["sta parlando","está hablando"],"Stop listening":["Smetti di ascoltare","Dejar de escuchar"]};
function t(s){return LI==null?s:((D[s]||[])[LI]||s)}
function E(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
var BARS='<span class="tsp-bars" aria-hidden="true">'+[8,15,6,18,11].map(function(h,i){return '<i style="height:'+h+'px;animation-delay:'+(i*.12).toFixed(2)+'s"></i>'}).join("")+'</span>';
var busy=false,who=null,io=null,seen=null;
function live(){try{return !!G("isLive")()}catch(e){return false}}
function ppl(){try{var T=G("T")(),p=T.people.filter(function(x){return x!=="You"});return{p:p,talk:p.indexOf(T.talk)>=0?T.talk:p[0]}}catch(e){return{p:[],talk:null}}}
function label(a,on){var s=a.querySelector("span");if(!s)return;
 if(on){if(a.dataset.tspT==null)a.dataset.tspT=s.textContent;s.setAttribute("data-noi18n","");s.textContent=t("Stop listening")}
 else if(a.dataset.tspT!=null){s.removeAttribute("data-noi18n");s.textContent=a.dataset.tspT;delete a.dataset.tspT}}
function see(){var l=document.querySelector(".tsp"),a=document.querySelector(".acts2 a.lsn.tclb-cur");document.body.classList.toggle("tsp-see",!!(l&&a&&seen!==false))}
function sync(){if(busy)return;busy=true;try{
 var acts=document.querySelector(".acts2"),l=document.querySelector(".tsp"),P=ppl();
 if(!acts||!live()||!P.p.length){if(l)l.remove();l=null}
 else{if(!who||P.p.indexOf(who)<0)who=P.talk;
  if(!l||l.nextElementSibling!==acts){if(l)l.remove();acts.insertAdjacentHTML("beforebegin",'<p class="tsp" role="status" data-noi18n>'+BARS+'<span><b></b> '+E(t("is speaking"))+'</span></p>');l=acts.previousElementSibling;
   if(io)io.disconnect();seen=null;if(window.IntersectionObserver){io=new IntersectionObserver(function(en){seen=en[en.length-1].isIntersecting;see()},{rootMargin:"-64px 0px 0px 0px"});io.observe(l)}}
  var b=l.querySelector("b");if(b.textContent!==who)b.textContent=who;
  var a=acts.querySelector("a.lsn[data-lid]"),on=!!(a&&a.classList.contains("tclb-cur"));l.classList.toggle("on",on);if(a)label(a,on)}
 see()}finally{busy=false}}
/* the speaker changes now and then, as on the Tables cards */
setInterval(function(){var P=ppl();if(P.p.length<2||!document.querySelector(".tsp"))return;var n;do{n=P.p[Math.floor(Math.random()*Math.min(P.p.length,5))]}while(n===who);who=n;sync()},3200);
var raf=0;new MutationObserver(function(){if(busy||raf)return;raf=requestAnimationFrame(function(){raf=0;sync()})}).observe(document.body,{childList:true,subtree:true,attributes:true,attributeFilter:["class"]});
sync();
})();
