(function(){var s=document.querySelector(".lp-123");if(!s||!("IntersectionObserver" in window))return;
var io=new IntersectionObserver(function(es){es.forEach(function(e){e.target.classList.toggle("l3-run",e.isIntersecting)})},{threshold:.25});
s.classList.add("l3-js");[].forEach.call(s.querySelectorAll(".l3-st"),function(x){io.observe(x)})})();
