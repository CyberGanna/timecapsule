/*tc-tll: slim listening line under the header instead of the floating player*/(function(){
var TP=window.TLL_PAGE==="tables",MQ=window.matchMedia?matchMedia("(max-width:640px)"):{matches:true};
var L=(window.TCI18N&&TCI18N.lang)||"en",LI={it:0,es:1}[L];
var D={"is speaking":["sta parlando","está hablando"],"Stop":["Stop","Parar"],"Listening":["In ascolto","Escuchando"]};
function t(s){return LI==null?s:((D[s]||[])[LI]||s)}
var BARS='<span class="tl-bars" aria-hidden="true">'+[8,15,6,18,11].map(function(h,i){return '<i style="height:'+h+'px;animation-delay:'+(i*.12).toFixed(2)+'s"></i>'}).join("")+'</span>';
var busy=false;
function hdr(){var h=document.querySelector("header.tch,body>header,header");if(!h)return 0;var p=getComputedStyle(h).position;return(p==="sticky"||p==="fixed")?Math.round(h.getBoundingClientRect().height):0}
function el(){var b=document.getElementById("tll");if(!b){document.body.insertAdjacentHTML("beforeend",'<div id="tll" role="region" data-noi18n><span class="tl-live">LIVE</span>'+BARS+'<button type="button" class="tl-t"><b></b> <span></span></button><button type="button" class="tl-go"></button><button type="button" class="tl-stop"></button></div>');
  b=document.getElementById("tll");b.setAttribute("aria-label",t("Listening"));b.querySelector(".tl-t span").textContent=t("is speaking");b.querySelector(".tl-stop").textContent=t("Stop")}return b}
function set(n,v){if(n.textContent!==v)n.textContent=v}
function sync(){if(busy)return;busy=true;try{
 var B=document.body,C=B.classList,on=C.contains("tclb-on")&&(TP?MQ.matches&&(!C.contains("tp2-swplay")||C.contains("tp2-away")):!C.contains("tsp-see"));
 if(on){var b=el(),f=document.getElementById("tclb"),w=document.querySelector(".tsp b")||(f&&f.querySelector(".lbs b")),g=f&&f.querySelector(".lbgo span"),go=b.querySelector(".tl-go");
  if(TP){w=f&&f.querySelector(".lbtt");b.classList.add("tl-title");var nv=document.querySelector("#main .nav,.nav"),nh=nv&&getComputedStyle(nv).position==="sticky"?Math.round(nv.getBoundingClientRect().height):0;b.style.setProperty("--tll-h",Math.max(50,nh)+"px")}
  set(b.querySelector(".tl-t b"),w?w.textContent:"");
  if(g){set(go,g.textContent);go.hidden=false;b.classList.toggle("tl-long",g.textContent.length>12)}else go.hidden=true;
  b.style.setProperty("--tll-top",hdr()+"px")}
 if(on!==B.classList.contains("tll-on"))B.classList.toggle("tll-on",on)}finally{busy=false}}
document.addEventListener("click",function(e){var b=e.target.closest&&e.target.closest("#tll button");if(!b)return;
 var f=document.getElementById("tclb"),x;
 if(b.classList.contains("tl-stop")){x=f&&f.querySelector('[data-lb="x"]');if(x)x.click()}
 else if(b.classList.contains("tl-go")){x=f&&f.querySelector(".lbgo");if(x)x.click()}
 else{x=TP?(x=document.querySelector("a.lsn.tclb-cur"))&&(x.closest(".ev,article")||x):document.querySelector(".tsp")||document.querySelector(".acts2");if(x)x.scrollIntoView({block:"center",behavior:"smooth"})}});
var raf=0;new MutationObserver(function(){if(busy||raf)return;raf=requestAnimationFrame(function(){raf=0;sync()})}).observe(document.body,{childList:true,subtree:true,characterData:true,attributes:true,attributeFilter:["class"]});
if(MQ.addEventListener)MQ.addEventListener("change",sync);
sync();
})();
