/*tc-cli: desktop cards, calm faces + listen on the card*/(function(){
var MQ=window.matchMedia("(min-width:641px)");if(!MQ.matches)return;
var main=document.getElementById("main");if(!main)return;
var G=function(n){try{return(0,eval)(n)}catch(e){return undefined}};
var L=(window.TCI18N&&TCI18N.lang)||"en",LI={it:0,es:1}[L];
var D={"Listening":["In ascolto","Escuchando"],"Video":["Video","Vídeo"],"Hide":["Nascondi","Ocultar"],"Stop listening":["Smetti di ascoltare","Dejar de escuchar"],"Live":["Live","Live"]};
function t(s){return LI==null?s:((D[s]||[])[LI]||s)}
function E(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
var CAM='<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="6.5" width="12.5" height="11" rx="2.5"/><path d="m15.5 10.5 5-3v9l-5-3"/></svg>';
var BARS='<span class="cli-bars" aria-hidden="true">'+[8,15,6,13].map(function(h,i){return '<i style="height:'+h+'px;animation-delay:'+(i*.13).toFixed(2)+'s"></i>'}).join("")+'</span>';
var busy=false,vidId=null,spT=null,io=null,watched=null;
function link(c){return c.querySelector(".lsw a.lsn[data-lid]")}
function cards(){return [].filter.call(main.querySelectorAll(".live article.tbl.cc"),function(c){return !!link(c)})}
function tbl(id){try{return G("T").filter(function(x){return x.id==id})[0]}catch(e){return null}}
function label(a,on){var s=a.querySelector("span");if(!s)return;
 if(on){if(a.dataset.cliT==null){a.dataset.cliT=s.textContent;a.dataset.cliA=a.getAttribute("aria-label")||""}s.setAttribute("data-noi18n","");s.textContent=t("Stop listening");a.setAttribute("aria-label",t("Stop listening"));a.setAttribute("title",t("Stop listening"))}
 else if(a.dataset.cliT!=null){s.removeAttribute("data-noi18n");s.textContent=a.dataset.cliT;if(a.dataset.cliA){a.setAttribute("aria-label",a.dataset.cliA);a.setAttribute("title",a.dataset.cliA)}delete a.dataset.cliT;delete a.dataset.cliA}}
function speaker(c){var f=c.querySelector(".cc-faces>span.bc-on");return f?f.getAttribute("data-u"):null}
function mark(c){var sp=speaker(c);[].forEach.call(c.querySelectorAll(".cli-face"),function(x){x.classList.toggle("sp",x.dataset.n===sp)})}
function video(c,on){var hd=c.querySelector(".cc-hd"),v=c.querySelector(".cli-vid"),b=c.querySelector(".cli-vbtn");
 if(b){b.classList.toggle("on",on);b.setAttribute("aria-pressed",on?"true":"false");b.querySelector("span").textContent=on?t("Hide"):t("Video");b.setAttribute("title",on?t("Hide"):t("Video"))}
 c.classList.toggle("cli-v",on);if(!on){if(v)v.remove();return}if(v||!hd)return;
 var tb=tbl(link(c).dataset.lid);if(!tb)return;var av=G("av"),ppl=tb.people.slice();
 var two=ppl.length>4,cols=two?Math.ceil(ppl.length/2):ppl.length;hd.insertAdjacentHTML("beforeend",'<div class="cli-vid'+(two?" two":"")+'" style="grid-template-columns:repeat('+cols+',1fr)" data-noi18n>'+ppl.map(function(n){var a;try{a=av(n)}catch(e){a="<span>"+E(n[0])+"</span>"}return '<div class="cli-face" data-n="'+E(n)+'"><span>'+a+'</span><b>'+E(n)+'</b></div>'}).join("")+'</div>');mark(c)}
function speak(){var c=main.querySelector(".live article.tbl.cc.cli-on");if(!c)return;var ppl=c.querySelectorAll(".cc-faces>span[data-u]");if(ppl.length<2)return;
 var cur=c.querySelector(".cc-faces>span.bc-on"),nx;do{nx=ppl[Math.floor(Math.random()*ppl.length)]}while(nx===cur);
 if(cur)cur.classList.remove("bc-on");nx.classList.add("bc-on");var b=c.querySelector(".bc-sp b");if(b)b.textContent=nx.getAttribute("data-u");mark(c)}
function setOn(c,on){var a=link(c);label(a,on);a.setAttribute("aria-pressed",on?"true":"false");c.classList.toggle("cli-on",on);
 if(!on){video(c,false);if(vidId===a.dataset.lid)vidId=null}else if(vidId===a.dataset.lid)video(c,true)}
function hdr(){var h=document.querySelector("header.tch,body>header,header");if(!h)return 0;var p=getComputedStyle(h).position;return(p==="sticky"||p==="fixed")?Math.round(h.getBoundingClientRect().height):0}
function bg(){var e=main,c;while(e&&e.nodeType===1){c=getComputedStyle(e).backgroundColor;if(c&&c!=="transparent"&&!/rgba\(.*,\s*0\)$/.test(c))return c;e=e.parentElement}return "#1B2144"}
function bar(c){var b=document.getElementById("cli-bar");if(!c){if(b)b.remove();return}
 var tb=tbl(link(c).dataset.lid),img=c.querySelector(".cc-hd img"),ti=c.querySelector("h3");
 if(!b){document.body.insertAdjacentHTML("beforeend",'<div id="cli-bar" role="region" data-noi18n></div>');b=document.getElementById("cli-bar")}
 var id=link(c).dataset.lid;if(b.dataset.id===id)return;b.dataset.id=id;
 var r=main.getBoundingClientRect(),w=main.querySelector(".live")||main,wr=w.getBoundingClientRect();
 b.style.setProperty("--cli-top",hdr()+"px");b.style.setProperty("--cli-bg",bg());b.style.setProperty("--cli-pad",Math.max(16,Math.round(wr.left))+"px");
 b.setAttribute("aria-label",t("Listening"));
 b.innerHTML='<span class="cb-live"><i></i>'+E(t("Live"))+'</span><span class="cb-th"'+(img?' style="background-image:url(\''+E(img.currentSrc||img.src)+'\')"':'')+'></span><button type="button" class="cb-t">'+E(tb?tb.title:(ti?ti.textContent:""))+'</button><button type="button" class="cb-stop">'+E(t("Stop listening"))+'</button><span class="cb-on">'+BARS+E(t("Listening"))+'</span>'}
function watch(c){if(c===watched)return;if(io){io.disconnect();io=null}watched=c;document.body.classList.remove("cli-away");bar(c);if(!c||!window.IntersectionObserver)return;
 io=new IntersectionObserver(function(es){document.body.classList.toggle("cli-away",!es[es.length-1].isIntersecting)},{rootMargin:"-"+(hdr()+40)+"px 0px -40px 0px"});io.observe(c)}
function sync(){if(busy)return;busy=true;try{var any=null;
 cards().forEach(function(c){
  if(!c.classList.contains("cli")){var hd=c.querySelector(".cc-hd");c.classList.add("cli");if(hd)hd.insertAdjacentHTML("beforeend",'<span class="cli-tag" role="status" data-noi18n>'+E(t("Listening"))+'</span>')}
  var sp=c.querySelector(".bc-sp");if(sp&&!sp.querySelector(".cli-vbtn"))sp.insertAdjacentHTML("beforeend",'<button type="button" class="cli-vbtn" aria-pressed="false" data-noi18n>'+CAM+'<span>'+E(t("Video"))+'</span></button>');
  var a=link(c),on=a.classList.contains("tclb-cur");if(on!==c.classList.contains("cli-on"))setOn(c,on);else if(on&&vidId===a.dataset.lid&&!c.querySelector(".cli-vid"))video(c,true);if(on){any=c;mark(c)}});
 document.body.classList.toggle("cli-card",!!any);
 if(any&&!spT)spT=setInterval(speak,3200);if(!any&&spT){clearInterval(spT);spT=null}
 watch(any)}finally{busy=false}}
document.addEventListener("click",function(e){var v=e.target.closest&&e.target.closest(".cli-vbtn");
 if(v){e.preventDefault();e.stopPropagation();var c=v.closest("article"),on=!v.classList.contains("on");vidId=on?link(c).dataset.lid:null;video(c,on);return}
 var b=e.target.closest&&e.target.closest("#cli-bar button");if(!b)return;var c2=main.querySelector(".live article.tbl.cc.cli-on");if(!c2)return;
 if(b.classList.contains("cb-stop")){var a=link(c2);if(a.classList.contains("tclb-cur"))a.click()}
 else c2.scrollIntoView({behavior:"smooth",block:"center"})},true);
var raf=0;function later(){if(raf)return;raf=requestAnimationFrame(function(){raf=0;sync()})}
new MutationObserver(function(){if(!busy)later()}).observe(main,{childList:true,subtree:true,attributes:true,attributeFilter:["class"]});
sync();
})();
