(function(){var s=document.querySelector(".lp-123");if(!s||!("IntersectionObserver" in window))return;
var io=new IntersectionObserver(function(es){es.forEach(function(e){e.target.classList.toggle("l3-run",e.isIntersecting)})},{threshold:.25});
s.classList.add("l3-js");[].forEach.call(s.querySelectorAll(".l3-st"),function(x){io.observe(x)})})();
/* header: Join next to Sign in, once the Join under the globe has gone under the page or off the top */
(function(){var H=document.getElementById("tch"),C=document.querySelector(".hud .lp-acts .cta"),W=document.getElementById("what"),t=0;
if(!H||!C||!W)return;
function f(){t=0;var c=C.getBoundingClientRect(),w=W.getBoundingClientRect();H.classList.toggle("hj",c.bottom<64||w.top<c.bottom);
 var j=H.querySelector(".tch-auth a.j");if(j&&!j.querySelector("span"))j.innerHTML='Join <span aria-hidden="true">→</span>'}
function q(){if(!t)t=requestAnimationFrame(f)}
document.addEventListener("scroll",q,{passive:true,capture:true});addEventListener("resize",q);addEventListener("load",q);q()})();
