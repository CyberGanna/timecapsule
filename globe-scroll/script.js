/* touch screens: the page always scrolls; the globe turns sideways, spirals south, and a flick spins it.
   computers: a flick with the mouse rolls the globe on, no spiral (globe-scroll/) */
(function(){
  var v="d";
  if(typeof cv==="undefined")return;
  var touch=window.matchMedia&&matchMedia("(pointer:coarse)").matches;
  if(!touch){
    /* computers (Gabriele 2026-12-31: "do the same swipe and roll on desktop. Not so fast but smooth slowing
       down. No spiral"): a flick with the mouse lets the globe roll on and slow down by itself; a click stops
       it. Gentler than on touch, and the tilt stays wherever the hand left it. The wheel scrolls as before. */
    var mOn=false,mVx=0,mLx=0,mLt=0,mLon=0,mFar=false,mSpin=0,mBrake=false,mRaf=0,mLast=0;
    function mTick(now){
      mRaf=0;var dt=Math.min(50,now-mLast);mLast=now;
      var busy=false;try{busy=!!FLY}catch(e){}
      if(busy||window.__lpPause){mSpin=0;return}
      mSpin*=Math.pow(mBrake?.992:.9996,dt);
      if(Math.abs(mSpin)<.0008){mSpin=0;return}
      if(!dragging)rot.lon+=mSpin*dt;
      mRaf=requestAnimationFrame(mTick);
    }
    function mGo(){if(!mRaf){mLast=performance.now();mRaf=requestAnimationFrame(mTick)}}
    cv.addEventListener("pointerdown",function(e){
      if(e.pointerType!=="mouse"||e.button!==0)return;
      mOn=true;mVx=0;mLx=e.clientX;mLt=e.timeStamp;mLon=rot.lon;mFar=false;
      if(Math.abs(mSpin)>.004){mBrake=true;mGo();try{moved=true}catch(x){}}   /* a click while it rolls only stops it */
    });
    cv.addEventListener("pointermove",function(e){
      if(!mOn||!dragging)return;
      var dt=e.timeStamp-mLt;if(dt>0){mVx=mVx*.7+((e.clientX-mLx)*90/R/dt)*.3;mLx=e.clientX;mLt=e.timeStamp}
      if(Math.abs(rot.lon-mLon)>4)mFar=true;
    });
    cv.addEventListener("pointerup",function(e){
      if(!mOn)return;mOn=false;
      if(mFar&&Math.abs(mVx)>.015&&e.timeStamp-mLt<120){mBrake=false;mSpin=Math.max(-.09,Math.min(.09,mVx*.5));mGo()}
    });
    cv.addEventListener("pointercancel",function(){mOn=false});
    return;
  }
  var PEEK=14, css="";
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
  css+="canvas#c{touch-action:pan-y!important}";
  var st=document.createElement("style");st.textContent=css;document.head.appendChild(st);

  /* scroll cue: sits on the top edge of the next section, goes after the first scroll */
  var lp=document.querySelector(".lp-hero-spacer");lp=lp&&lp.nextElementSibling;
  if(lp){var cue=document.createElement("div");cue.className="gs-cue";cue.setAttribute("aria-hidden","true");
    cue.innerHTML='<span>Learn more <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M6 9l6 6 6-6"/></svg></span>';
    lp.insertBefore(cue,lp.firstChild)}
  addEventListener("scroll",function(){if(scrollY>40)document.documentElement.classList.add("gs-scrolled")},{passive:true});

  window.__gsOff=true;                       /* a and b: the page scrolls by itself, always */

  if(v==="d"){
    /* Gabriele's spiral: turning the globe sideways also carries it south, little by little;
       three full turns reach the far south, and turning on brings the north back.
       A swipe sets the globe spinning that way; it slows down by itself until it stops, or stops at the next tap (his asks, "smooth"). */
    var N=12,S=-42,TURNS=3,span=360*TURNS,acc=0,lon0=0,acc0=0,on=false;
    var vx=0,lx=0,lt=0,spin=0,aim=0,raf=0,last=0,far=false;
    function lat(a){var t=Math.abs(a)%(2*span);if(t>span)t=2*span-t;return N+(S-N)*t/span}
    var off=0;function put(){rot.lat=Math.max(-60,Math.min(60,lat(acc)+off))}
    function turn(d){rot.lon+=d;acc+=d;put()}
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
      on=e.pointerType!=="mouse";lon0=rot.lon;acc0=acc;off=rot.lat-lat(acc);   /* a tapped dot may have tilted the globe: carry on from where it is, no jump */
      vx=0;lx=e.clientX;lt=e.timeStamp;far=false;
      if(on&&Math.abs(spin)>.004){aim=0;go();try{moved=true}catch(x){}}   /* a tap while it spins only stops it */
      else if(on){aim=0}
    });
    cv.addEventListener("pointermove",function(e){
      if(!on||e.pointerType==="mouse"||!dragging)return;
      acc=acc0+(rot.lon-lon0);put();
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
})();
