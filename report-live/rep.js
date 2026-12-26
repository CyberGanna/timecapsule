/* Report and Block from a picture on the Live Table (2026-12-26). See rep.css. */
(function(){
  if(window.__tcRep)return;window.__tcRep=1;
  var stage=document.getElementById("stage");if(!stage)return;
  var T=function(s){try{return window.TCI18N&&TCI18N.t?TCI18N.t(s):s}catch(e){return s}};
  var F=function(s,n){return T(s).split("{n}").join(n)};
  var esc=function(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})};
  var DOTS='<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><circle cx="5.5" cy="12" r="1.8"/><circle cx="12" cy="12" r="1.8"/><circle cx="18.5" cy="12" r="1.8"/></svg>';
  var openId=null,last={id:null,t:0},blocked={},menu=null,sheet=null;

  function others(t){return !!t.querySelector(".mbb")||(document.body.classList.contains("lis")&&!!t.dataset.n)}
  function nameOf(t){var s=t.querySelector(".nm span");return((s&&s.textContent)||t.dataset.n||"").trim()}
  function tiles(){return stage.querySelectorAll(".tile")}
  function tileBy(id){var r=null;tiles().forEach(function(t){if(t.dataset.n===id)r=t});return r}

  /* the stage is drawn again often, so the dots and the open picture are put back each time */
  function sync(){
    tiles().forEach(function(t){
      if(others(t)&&!t.querySelector(".rpd")){
        var b=document.createElement("button");b.type="button";b.className="rpd";b.innerHTML=DOTS;
        b.setAttribute("aria-label",F("More about {n}",nameOf(t)));t.appendChild(b);
      }
      var want=openId!==null&&t.dataset.n===openId;
      if(t.classList.contains("open")!==want)t.classList.toggle("open",want);
    });
  }
  new MutationObserver(sync).observe(stage,{childList:true,subtree:true});sync();

  function note(s){var el=document.getElementById("toast");if(!el)return;el.textContent=s;el.hidden=false;clearTimeout(note.t);note.t=setTimeout(function(){el.hidden=true},3200)}
  /* the person leaves my screen, with the page's own "hide a picture": a small name tab below brings them back */
  function collapse(id){var t=tileBy(id),h=t&&t.querySelector(".tc-hb");if(h&&!t.classList.contains("tc-hid"))h.click()}
  function closeMenu(){if(menu){menu.remove();menu=null}}
  function closeSheet(){if(sheet){sheet.s.remove();sheet.b.remove();sheet=null}}

  function openMenu(t,btn){
    closeMenu();
    var id=t.dataset.n,n=nameOf(t),r=btn.getBoundingClientRect();
    menu=document.createElement("div");menu.className="rpm";menu.setAttribute("role","menu");
    menu.innerHTML='<button type="button" role="menuitem" data-rp="report">'+esc(F("Report {n}",n))+'</button><button type="button" role="menuitem" data-rp="block">'+esc(F(blocked[id]?"Unblock {n}":"Block {n}",n))+"</button>";
    document.body.appendChild(menu);
    var w=menu.offsetWidth,h=menu.offsetHeight,x=Math.min(Math.max(8,r.right-w),innerWidth-w-8),y=r.bottom+8;
    if(y+h>innerHeight-8)y=r.top-h-8;
    menu.style.left=x+"px";menu.style.top=y+"px";
    menu.onclick=function(e){
      var b=e.target.closest("[data-rp]");if(!b)return;closeMenu();
      if(b.dataset.rp==="report")report(id,n);
      else if(blocked[id]){delete blocked[id];note(F("{n} is unblocked",n))}
      else block(id,n);
    };
  }

  function mount(html){
    closeSheet();
    var b=document.createElement("div");b.className="rps-scrim";
    var s=document.createElement("div");s.className="rps";s.setAttribute("role","dialog");s.setAttribute("aria-modal","true");
    s.innerHTML='<div class="grab"></div>'+html;
    document.body.appendChild(b);document.body.appendChild(s);sheet={s:s,b:b};
    b.onclick=closeSheet;s.querySelector(".x").onclick=closeSheet;
    return s;
  }
  function report(id,n){
    var R=["Making me feel unsafe or followed","Harassment or hate","Spam or scam","Something else"];
    var s=mount("<h3><span>"+esc(F("Report {n}",n))+'</span><button type="button" class="x" aria-label="'+esc(T("Close"))+'">×</button></h3>'+
      '<p class="sub">'+esc(F("Reports are private. Our team reviews them, and {n} isn't told who sent one.",n))+"</p>"+
      R.map(function(x){return'<label class="o"><input type="radio" name="rpr"> '+esc(T(x))+"</label>"}).join("")+
      '<textarea placeholder="'+esc(T("Anything we should know? (optional)"))+'"></textarea>'+
      (blocked[id]?"":'<label class="c"><input type="checkbox" checked> '+esc(F("Also block {n}",n))+"</label>")+
      '<button type="button" class="go" disabled>'+esc(T("Send report"))+"</button>");
    var go=s.querySelector(".go");
    s.addEventListener("change",function(e){if(e.target.name==="rpr")go.disabled=false});
    go.onclick=function(){
      var c=s.querySelector("input[type=checkbox]"),bl=c&&c.checked;if(bl)blocked[id]=1;
      closeSheet();collapse(id);note(bl?F("Report sent. {n} is blocked",n):T("Report sent. Thank you"));
    };
  }
  function block(id,n){
    var L=["{n} won't see your profile or your tables, or be able to take a chair at them.","No chats and no follows from {n}.","{n} isn't told. You can unblock any time in Settings.","Nothing changes at this table. Only the host can remove someone."];
    var s=mount("<h3><span>"+esc(F("Block {n}?",n))+'</span><button type="button" class="x" aria-label="'+esc(T("Close"))+'">×</button></h3><ul>'+
      L.map(function(x){return"<li>"+esc(F(x,n))+"</li>"}).join("")+'</ul><button type="button" class="go">'+esc(F("Block {n}",n))+"</button>");
    s.querySelector(".go").onclick=function(){blocked[id]=1;closeSheet();collapse(id);note(F("You blocked {n}. {n} isn't told.",n))};
  }


  /* one-time tip for the double tap: after the swipe tip has gone, on the first 3 visits or until the first double tap */
  var tipEl=null,TK="tc-mb-tip";
  function tipDone(){try{localStorage.setItem(TK,"done")}catch(e){}if(tipEl){tipEl.remove();tipEl=null}}
  try{(function(){
    var v=localStorage.getItem(TK);if(v==="done"||(+v||0)>=3)return;
    var wrap=stage.closest(".stagewrap")||stage.parentNode,touch=window.matchMedia&&matchMedia("(hover:none)").matches,tries=0;
    function busy(){var q=document.getElementById("qban");return !!document.querySelector(".tc-htip")||!!(q&&!q.hidden)}
    function go(){
      if(busy()||sheet||menu){if(tries++<80)setTimeout(go,1500);return}
      if(localStorage.getItem(TK)==="done")return;
      localStorage.setItem(TK,String((+v||0)+1));
      tipEl=document.createElement("div");tipEl.className="rp-tip";tipEl.setAttribute("role","status");
      tipEl.textContent=T(touch?"Double tap a picture to send a mind-blown":"Double click a picture to send a mind-blown");
      wrap.appendChild(tipEl);tipEl.addEventListener("click",function(){if(tipEl){tipEl.remove();tipEl=null}});
      setTimeout(function(){if(tipEl){tipEl.remove();tipEl=null}},9000);
    }
    setTimeout(go,3200);
  })()}catch(e){}

  document.addEventListener("click",function(e){
    if(e.target.closest(".rps,.rps-scrim"))return;
    if(menu&&!e.target.closest(".rpm"))closeMenu();
    if(e.target.closest(".rpm"))return;
    var d=e.target.closest(".rpd");
    if(d){e.stopPropagation();e.preventDefault();var dt=d.closest(".tile");openId=dt.dataset.n;sync();openMenu(dt,d);return}
    var t=e.target.closest(".tile");
    if(!t||!stage.contains(t)){if(openId!==null){openId=null;sync()}return}
    if(e.target.closest(".acts,.mbb,.tc-hb,button,a"))return;
    if(!others(t)){openId=null;sync();return}
    var id=t.dataset.n,now=Date.now();
    if(last.id===id&&now-last.t<380){
      /* double tap: send the mind-blown reaction */
      last={id:null,t:0};openId=null;sync();tipDone();
      var mb=t.querySelector(".mbb");if(mb)mb.click();
      return;
    }
    last={id:id,t:now};
    openId=openId===id?null:id;sync();
  },true);
  document.addEventListener("keydown",function(e){if(e.key==="Escape"){closeMenu();closeSheet()}});
  addEventListener("resize",closeMenu);addEventListener("scroll",closeMenu,true);
})();
