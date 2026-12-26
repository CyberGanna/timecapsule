/*tc-dli: desktop list rows listen in place*/(function(){
var MQ=window.matchMedia("(min-width:641px)");if(!MQ.matches)return;
var main=document.getElementById("main");if(!main)return;
var G=function(n){try{return(0,eval)(n)}catch(e){return undefined}};
var L=(window.TCI18N&&TCI18N.lang)||"en",LI={it:0,es:1}[L];
var D={"Listening":["In ascolto","Escuchando"],"Video":["Video","Vídeo"],"Hide":["Nascondi","Ocultar"],"Stop listening":["Smetti di ascoltare","Dejar de escuchar"],"Stop":["Stop","Parar"]};
function t(s){return LI==null?s:((D[s]||[])[LI]||s)}
function E(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
var CAM='<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="6.5" width="12.5" height="11" rx="2.5"/><path d="m15.5 10.5 5-3v9l-5-3"/></svg>';
var BARS='<span class="dli-bars" aria-hidden="true">'+[9,17,7,20,12].map(function(h,i){return '<i style="height:'+h+'px;animation-delay:'+(i*.12).toFixed(2)+'s"></i>'}).join("")+'</span>';
var busy=false,vidId=null,spT=null;
function link(r){return r.querySelector(":scope>.lsw a.lsn[data-lid]")}
function rows(){return [].filter.call(main.querySelectorAll(".agenda>.ev"),function(r){return !!link(r)})}
function bg(){var e=main,c;while(e&&e.nodeType===1){c=getComputedStyle(e).backgroundColor;if(c&&c!=="transparent"&&!/rgba\(.*,\s*0\)$/.test(c))return c;e=e.parentElement}return "#1B2144"}
function top(){var h=document.querySelector("header.tch,body>header,header");if(!h)return 0;var p=getComputedStyle(h).position;return(p==="sticky"||p==="fixed")?Math.round(h.getBoundingClientRect().height):0}
function place(r){var w=r.querySelector(":scope>.lsw"),c=r.querySelector(":scope>.chairs");if(!w)return;
 var fc=r.querySelector(":scope>.dli-faces");r.style.setProperty("--dli-h",(fc?fc.offsetTop:r.clientHeight)+"px");r.style.setProperty("--dli-top",top()+"px");r.style.setProperty("--dli-bg",bg());
 /* the buttons move left by the panel width; if they would touch the faces, the faces move too */
 r.classList.remove("dli-shift");r.style.removeProperty("--dli-s");
 if(c&&w.offsetTop<c.offsetTop+c.offsetHeight&&c.offsetTop<w.offsetTop+w.offsetHeight){var inner=0;[].forEach.call(c.querySelectorAll(".fc,.cfn"),function(x){inner=Math.max(inner,x.getBoundingClientRect().right)});if(!inner)inner=c.getBoundingClientRect().right;
  var gap=(w.getBoundingClientRect().left-126)-inner-16,on=r.classList.contains("dli-on");if(on)gap+=126;
  if(gap<0){r.classList.add("dli-shift");r.style.setProperty("--dli-s",Math.min(-gap,90)+"px")}}}
function hfix(r){var fc=r.querySelector(":scope>.dli-faces");r.style.setProperty("--dli-h",(fc?fc.offsetTop:r.clientHeight)+"px")}
function tbl(id){try{return G("T").filter(function(x){return x.id==id})[0]}catch(e){return null}}
function faces(r,on){var f=r.querySelector(":scope>.dli-faces"),b=r.querySelector(".dli-vid");
 if(b){b.classList.toggle("on",on);b.setAttribute("aria-pressed",on?"true":"false");b.querySelector("span").textContent=on?t("Hide"):t("Video")}
 if(!on){if(f){f.remove();place(r)}return}if(f)return;
 var tb=tbl(link(r).dataset.lid);if(!tb)return;var av=G("av"),ppl=tb.people.slice(),sp=tb.talk&&ppl.indexOf(tb.talk)>=0?tb.talk:ppl[0];
 r.insertAdjacentHTML("beforeend",'<div class="dli-faces" data-noi18n>'+ppl.map(function(n){var a;try{a=av(n)}catch(e){a="<span>"+E(n[0])+"</span>"}return '<div class="dli-face'+(n===sp?" sp":"")+'"><span class="dli-fa">'+a+'</span><b>'+E(n)+'</b></div>'}).join("")+'</div>');place(r)}
function speak(){var fs=main.querySelectorAll(".ev.dli-on .dli-face");if(fs.length<2)return;var cur=main.querySelector(".ev.dli-on .dli-face.sp"),n;do{n=fs[Math.floor(Math.random()*Math.min(fs.length,5))]}while(n===cur);if(cur)cur.classList.remove("sp");n.classList.add("sp")}
function label(a,on){var s=a.querySelector("span");if(!s)return;
 if(on){if(a.dataset.dliT==null){a.dataset.dliT=s.textContent;a.dataset.dliA=a.getAttribute("aria-label")||""}s.setAttribute("data-noi18n","");s.textContent=t("Stop listening");a.setAttribute("aria-label",t("Stop listening"));a.setAttribute("title",t("Stop listening"))}
 else if(a.dataset.dliT!=null){s.removeAttribute("data-noi18n");s.textContent=a.dataset.dliT;if(a.dataset.dliA){a.setAttribute("aria-label",a.dataset.dliA);a.setAttribute("title",a.dataset.dliA)}delete a.dataset.dliT;delete a.dataset.dliA}}
function setOn(r,on){var a=link(r);if(a){label(a,on);a.setAttribute("aria-pressed",on?"true":"false")}if(on)place(r);r.classList.toggle("dli-on",on);
 var p=r.querySelector(".dli-pan");if(p)p.setAttribute("aria-hidden",on?"false":"true");
 if(!on){unfix(r);faces(r,false);if(vidId===a.dataset.lid)vidId=null}else if(vidId===a.dataset.lid)faces(r,true)}
function sync(){if(busy)return;busy=true;try{var any=false;
 rows().forEach(function(r){
  if(!r.querySelector(":scope>.dli-pan")){r.classList.add("dli");r.insertAdjacentHTML("beforeend",'<div class="dli-pan" aria-hidden="true" data-noi18n><span class="dli-h" role="status">'+BARS+'<span>'+E(t("Listening"))+'</span></span><span class="dli-b"><button type="button" class="dli-vid" aria-pressed="false">'+CAM+'<span>'+E(t("Video"))+'</span></button><button type="button" class="dli-stop" aria-label="'+E(t("Stop listening"))+'"><i aria-hidden="true"></i><span>'+E(t("Stop"))+'</span></button></span></div>')}
  var on=link(r).classList.contains("tclb-cur");if(on!==r.classList.contains("dli-on"))setOn(r,on);else if(on&&vidId===link(r).dataset.lid&&!r.querySelector(":scope>.dli-faces"))faces(r,true);if(on)any=true});
 document.body.classList.toggle("dli-row",any);
 if(any&&!spT)spT=setInterval(speak,3200);if(!any&&spT){clearInterval(spT);spT=null}
 }finally{busy=false}stuck()}
function unfix(r){r.classList.remove("dli-stuck");r.style.removeProperty("--dli-l");r.style.removeProperty("--dli-r");r.style.removeProperty("--dli-wd")}
function stuck(){busy=true;try{var r=main.querySelector(".agenda>.ev.dli-on"),ph=main.querySelector(".dli-ph");
 if(ph&&(!r||ph.nextElementSibling!==r)){ph.remove();ph=null}
 [].forEach.call(main.querySelectorAll(".ev.dli-stuck"),function(x){if(x!==r||!x.classList.contains("dli-on"))unfix(x)});
 if(!r)return;var tp=top();r.style.setProperty("--dli-top",tp+"px");
 var a=(ph||r).getBoundingClientRect();
 if(a.top<tp){if(!ph){ph=document.createElement("div");ph.className="dli-ph";ph.setAttribute("aria-hidden","true");ph.style.height=r.offsetHeight+"px";r.parentNode.insertBefore(ph,r);a=ph.getBoundingClientRect()}
  r.style.setProperty("--dli-l",a.left+"px");r.style.setProperty("--dli-r",Math.max(0,document.documentElement.clientWidth-a.right)+"px");r.style.setProperty("--dli-wd",a.width+"px");if(!r.classList.contains("dli-stuck")){r.classList.add("dli-stuck");hfix(r)}}
 else{if(ph)ph.remove();if(r.classList.contains("dli-stuck")){unfix(r);hfix(r)}}}finally{busy=false}}
document.addEventListener("click",function(e){var c=e.target.closest&&e.target.closest(".dli-vid");if(!c)return;e.preventDefault();e.stopPropagation();var r=c.closest(".ev"),a=link(r);
 var on=!c.classList.contains("on");vidId=on?a.dataset.lid:null;faces(r,on)},true);
/* Stop in the green panel (shown when listening is sound only, see listen-no-video/) */
document.addEventListener("click",function(e){var c=e.target.closest&&e.target.closest(".dli-stop");if(!c)return;e.preventDefault();e.stopPropagation();var a=link(c.closest(".ev"));if(a&&a.classList.contains("tclb-cur"))a.click()},true);
var raf=0;function later(){if(raf)return;raf=requestAnimationFrame(function(){raf=0;sync()})}
new MutationObserver(function(){if(!busy)later()}).observe(main,{childList:true,subtree:true,attributes:true,attributeFilter:["class"]});
window.addEventListener("scroll",stuck,{passive:true});
window.addEventListener("resize",function(){[].forEach.call(main.querySelectorAll(".ev.dli-on"),place);stuck()});
sync();
})();
