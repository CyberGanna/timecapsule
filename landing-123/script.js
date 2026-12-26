/* How it works: one picture moves at a time. Side by side, each starts when the one before it has
   finished, and after Return it is Talk again; once all three have played, with the mouse over a step,
   that one plays from its start and goes on until the mouse leaves; before that the mouse does nothing. In one column (phones) it is the one nearest to the
   middle of the screen. */
(function(){var s=document.querySelector(".lp-123");if(!s||!("IntersectionObserver" in window))return;
var B=[].slice.call(s.querySelectorAll(".l3-st")),L=["l3ch","l3q","l3zoom"],n=0,seen=false,t=0,over=-1,at=-1,free=false,w=0;
function col(){return B[1].getBoundingClientRect().top>B[0].getBoundingClientRect().bottom}
function show(){B.forEach(function(x,i){x.classList.toggle("l3-run",seen&&i===n)})}
function near(){t=0;if(!seen||!col())return;var m=innerHeight/2,d=1e9,k=n;
 B.forEach(function(x,i){var r=x.getBoundingClientRect(),e=Math.abs((r.top+r.bottom)/2-m);if(e<d){d=e;k=i}});
 if(k!==n){n=k;show()}}
function q(){if(!t)t=requestAnimationFrame(near)}
B.forEach(function(x,i){x.addEventListener("animationiteration",function(e){
 if(i===n&&i!==over&&e.animationName===L[i]&&!col()){n=(n+1)%B.length;
  if(!n&&!free){free=true;s.classList.add("l3-free");if(at>-1)n=over=at}
  show()}});
 /* the picture that is cut short goes back to its first frame with a short fade */
 function zero(y){if(!y.getAnimations)return;y.getAnimations({subtree:true}).forEach(function(a){if(a.animationName)a.currentTime=0});y.animate([{opacity:.25},{opacity:1}],{duration:350,easing:"ease-out"})}
 x.parentNode.addEventListener("pointerenter",function(e){if(e.pointerType!=="mouse")return;at=i;if(!free)return;clearTimeout(w);
  w=setTimeout(function(){if(col())return;over=i;if(i===n)return;var old=B[n];n=i;show();if(!still.matches)zero(old)},120)});
 x.parentNode.addEventListener("pointerleave",function(){clearTimeout(w);over=at=-1})});
var still=matchMedia("(prefers-reduced-motion:reduce)");
var on=B.map(function(){return false});
var io=new IntersectionObserver(function(es){es.forEach(function(e){on[B.indexOf(e.target)]=e.isIntersecting});
 seen=on.indexOf(true)>-1;near();show()},{threshold:.25});
s.classList.add("l3-js");B.forEach(function(x){io.observe(x)});
document.addEventListener("scroll",q,{passive:true,capture:true});addEventListener("resize",q)})();
/* header: Join next to Sign in, once the Join under the globe has gone under the page or off the top */
(function(){var H=document.getElementById("tch"),C=document.querySelector(".hud .lp-acts .cta"),W=document.getElementById("what"),t=0;
if(!H||!C||!W)return;
function f(){t=0;var c=C.getBoundingClientRect(),w=W.getBoundingClientRect();H.classList.toggle("hj",c.bottom<64||w.top<c.bottom);
 var j=H.querySelector(".tch-auth a.j");if(j&&!j.querySelector("span"))j.innerHTML='Join <span aria-hidden="true">→</span>'}
function q(){if(!t)t=requestAnimationFrame(f)}
document.addEventListener("scroll",q,{passive:true,capture:true});addEventListener("resize",q);addEventListener("load",q);q()})();
/* What it is: the four examples fade in one after the other, once, when the reader gets to them; then they stay */
(function(){var u=document.querySelector("#what .lw-ex");
if(!u||!("IntersectionObserver" in window)||matchMedia("(prefers-reduced-motion:reduce)").matches)return;
u.classList.add("lx-w");
var io=new IntersectionObserver(function(es){var e=es[es.length-1];
 if(e.isIntersecting||e.boundingClientRect.bottom<0){io.disconnect();u.classList.add("lx-on")}},{threshold:.6,rootMargin:"0px 0px -10% 0px"});
io.observe(u)})();
