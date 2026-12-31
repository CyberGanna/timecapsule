(function(){
  var v=(new URLSearchParams(location.search).get("v")||"").toLowerCase();
  if(!/^[abcd]$/.test(v)||typeof cv==="undefined")return;
  var touch=window.matchMedia&&matchMedia("(pointer:coarse)").matches;
  if(!touch)return;                       /* computers scroll with the wheel: unchanged */
  var PEEK=v==="b"?16:14, css="";
  document.documentElement.classList.add("gs","gs-"+v);
  /* the next section shows at the bottom of the first screen */
  css+=".lp-hero-spacer{height:"+(100-PEEK)+"svh!important;min-height:0!important}";
  /* phones: the teal "Tap a dot to listen in" line (shown after the first listen) is centred (Gabriele 2026-12-31) */
  /* phones: no statistics (Gabriele 2026-12-30: "on mobile I would lose the statistics") */
  css+="@media (max-width:760px){html.gs body .count{visibility:hidden!important;pointer-events:none!important}html.gs body #glg{top:calc("+(100-PEEK)+"svh - 96px)!important;justify-items:center!important}}";
  css+=".lp-down{display:none!important}";
  css+=".gs-cue{position:absolute;left:0;right:0;top:-54px;display:flex;justify-content:center;pointer-events:none;z-index:8;transition:opacity .4s}"
     +".gs-cue span{display:flex;align-items:center;gap:8px;padding:11px 20px 11px 22px;border-radius:999px;background:#141936;color:#DDE1F7;font:500 17px Sora,system-ui,sans-serif;box-shadow:0 6px 20px rgba(0,0,0,.45)}"
     +".gs-cue svg{width:17px;height:17px;animation:gsb 1.6s ease-in-out infinite}@keyframes gsb{50%{transform:translateY(4px)}}"
     +"@media (prefers-reduced-motion:reduce){.gs-cue svg{animation:none}}.gs-scrolled .gs-cue{opacity:0}";
  css+=".gs-ns{position:fixed;z-index:6;right:16px;top:calc("+(100-PEEK)+"svh - 150px);display:flex;align-items:center;gap:7px;height:40px;padding:0 15px;border-radius:999px;border:1px solid rgba(221,225,247,.32);background:rgba(8,11,28,.72);color:#EEF1FF;font:500 14px Sora,system-ui,sans-serif;-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px)}"
     +".gs-ns svg{width:14px;height:14px;transition:transform .3s}.gs-ns.up svg{transform:rotate(180deg)}"
     +"@media (min-width:761px){.gs-ns{right:32px;top:calc("+(100-PEEK)+"svh - 76px);height:44px;font-size:15px}}";
  if(v!=="c")css+="canvas#c{touch-action:pan-y!important}";
  else css+="canvas#c{touch-action:pan-y!important}";
  var st=document.createElement("style");st.textContent=css;document.head.appendChild(st);

  /* scroll cue: sits on the top edge of the next section, goes after the first scroll */
  var lp=document.querySelector(".lp-hero-spacer");lp=lp&&lp.nextElementSibling;
  if(lp){var cue=document.createElement("div");cue.className="gs-cue";cue.setAttribute("aria-hidden","true");
    cue.innerHTML='<span>Learn more <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M6 9l6 6 6-6"/></svg></span>';
    lp.insertBefore(cue,lp.firstChild)}
  addEventListener("scroll",function(){if(scrollY>40)document.documentElement.classList.add("gs-scrolled")},{passive:true});

  if(v==="c"){window.__gsWide=true;return}   /* today's planet drag, on iPads too */
  window.__gsOff=true;                       /* a and b: the page scrolls by itself, always */

  if(v==="a"){
    /* a finger turns the globe sideways only; South / North does the tilt */
    var lat0=null;
    cv.addEventListener("pointerdown",function(e){lat0=e.pointerType==="mouse"?null:rot.lat});
    cv.addEventListener("pointermove",function(e){if(lat0!==null&&e.pointerType!=="mouse")rot.lat=lat0});
    var b=document.createElement("button");b.type="button";b.className="gs-ns";
    var ic='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M12 5v14M6 13l6 6 6-6"/></svg>';
    function label(){var south=rot.lat<-12;b.classList.toggle("up",south);b.innerHTML=ic+(south?"North":"South");b.setAttribute("aria-label",south?"Show the north of the globe":"Show the south of the globe")}
    var raf=0;
    b.addEventListener("click",function(){
      var to=rot.lat<-12?12:-42,from=rot.lat,t0=performance.now();cancelAnimationFrame(raf);
      try{FLY=null}catch(e){}
      (function go(now){var k=Math.min(1,(now-t0)/700),e=1-Math.pow(1-k,3);rot.lat=from+(to-from)*e;if(k<1)raf=requestAnimationFrame(go);else label()})(t0);
    });
    label();setInterval(label,600);document.body.appendChild(b);
  }
  if(v==="d"){
    /* Gabriele's spiral: turning the globe sideways also carries it south, little by little;
       three full turns reach the far south, and turning on brings the north back.
       A swipe sets the globe spinning that way; it slows down by itself until it stops, or stops at the next tap (his asks, "smooth"). */
    var N=12,S=-42,TURNS=3,span=360*TURNS,acc=0,lon0=0,acc0=0,on=false;
    var vx=0,lx=0,lt=0,spin=0,aim=0,raf=0,last=0,far=false;
    function lat(a){var t=Math.abs(a)%(2*span);if(t>span)t=2*span-t;return N+(S-N)*t/span}
    function turn(d){rot.lon+=d;acc+=d;rot.lat=lat(acc)}
    function tick(now){
      raf=0;var dt=Math.min(50,now-last);last=now;
      var busy=false;try{busy=!!FLY}catch(e){}
      if(busy||window.__lpPause){spin=aim=0;return}              /* a dot was tapped, or the globe is out of sight */
      spin*=Math.pow(aim?.9996:.992,dt);                         /* slows down by itself like a globe spun by hand (about 12 s); a tap brakes it quickly */
      if(Math.abs(spin)<.0008){spin=aim=0;return}
      if(!dragging)turn(spin*dt);
      raf=requestAnimationFrame(tick);
    }
    function go(){if(!raf){last=performance.now();raf=requestAnimationFrame(tick)}}
    cv.addEventListener("pointerdown",function(e){
      on=e.pointerType!=="mouse";lon0=rot.lon;acc0=acc;vx=0;lx=e.clientX;lt=e.timeStamp;far=false;
      if(on&&Math.abs(spin)>.004){aim=0;go();try{moved=true}catch(x){}}   /* a tap while it spins only stops it */
      else if(on){aim=0}
    });
    cv.addEventListener("pointermove",function(e){
      if(!on||e.pointerType==="mouse"||!dragging)return;
      acc=acc0+(rot.lon-lon0);rot.lat=lat(acc);
      var dt=e.timeStamp-lt;if(dt>0){vx=vx*.7+((e.clientX-lx)*90/R/dt)*.3;lx=e.clientX;lt=e.timeStamp}
      if(Math.abs(rot.lon-lon0)>6)far=true;
    });
    cv.addEventListener("pointerup",function(e){
      if(!on)return;on=false;
      if(far&&Math.abs(vx)>.02&&e.timeStamp-lt<120){             /* a real flick, not a slow drag that stopped */
        spin=Math.max(-.25,Math.min(.25,vx));
        aim=1;                                                 /* coasting */
        go();
      }
    });
    cv.addEventListener("pointercancel",function(){on=false});
  }
  if(v==="b"){
    /* the whole planet on screen, under the words */
    var orig=resize;
    function fit(){
      var hud=document.querySelector(".hud"),top=hud?hud.offsetTop+hud.offsetHeight:0,room=H*(100-PEEK)/100;
      if(W<760){R=Math.max(90,Math.min(W*.46,(room-top-30-58)/2))}
      else{R=Math.min(W*.36,(room-top-40)/2+top*.25);CY=room-R-28}
    }
    resize=function(){orig();fit()};
    fit();dispatchEvent(new Event("resize"));addEventListener("load",function(){fit();dispatchEvent(new Event("resize"))});
  }
})();
