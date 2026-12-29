(function(){
  var page=document.getElementById("page");if(!page)return;
  var open=false,L=["it","es"];
  function tr(en,it,es){var m=((location.hash||"").match(/lang=(it|es)/)||[])[1];return m==="it"?it:m==="es"?es:en}
  var CH='<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2.5 4.5 6 8l3.5-3.5"/></svg>';
  function fix(){
    /* details: When and Language stay; what is the same at every table folds into one line */
    var dl=page.querySelector(".tds-facts dl.facts2");
    if(dl&&!dl.classList.contains("tcalm-fold")){var rows=dl.querySelectorAll(":scope>div");
      if(rows.length>=5&&dl.querySelector(".tcin")){
        for(var i=3;i<rows.length;i++)rows[i].classList.add("tcalm-x");
        var b=document.createElement("button");b.type="button";b.className="tcalm-more";
        b.innerHTML="<span>"+tr("Video, transcript and TimeCoins","Video, trascrizione e TimeCoins","Vídeo, transcripción y TimeCoins")+"</span>"+CH;
        if(dl.querySelector(".tcalm-x:last-child dt")&&!/TimeCoins/.test(rows[rows.length-1].textContent))
          b.firstChild.textContent=tr("More about this table","Altro su questo tavolo","Más sobre esta mesa");
        b.setAttribute("aria-expanded",open?"true":"false");
        b.addEventListener("click",function(){open=!open;dl.classList.toggle("tcalm-open",open);b.setAttribute("aria-expanded",open?"true":"false")});
        dl.insertBefore(b,rows[3]);dl.classList.add("tcalm-fold");if(open)dl.classList.add("tcalm-open")}}
    /* Full and Cancelled tables (Gabriele 2026-12-29: "update full and cancelled tables with new calm link in full table view"):
       the same calm details: When with the length, no Language row, the rest folded into one line */
    var edl=document.querySelector(".e-v3 .tds-facts dl");
    if(edl&&!edl.classList.contains("tcalm-fold")){var er=edl.querySelectorAll(":scope>div");
      if(er.length>=6){var wsub=er[0].querySelector("dd>span"),len=er[2].querySelector("dd>span"),off=!!document.querySelector(".e-v3 .v3-off");
        if(wsub&&len&&!off){var bl=document.createElement("b");bl.className="tcin tcalm-len";bl.textContent=len.textContent;wsub.appendChild(document.createTextNode(" · "));wsub.appendChild(bl)}
        er[2].classList.add("tcalm-gone");
        for(var j=3;j<er.length;j++)er[j].classList.add("tcalm-x");
        var eb=document.createElement("button");eb.type="button";eb.className="tcalm-more";
        eb.innerHTML="<span>"+tr("Video, transcript and TimeCoins","Video, trascrizione e TimeCoins","Vídeo, transcripción y TimeCoins")+"</span>"+CH;
        eb.setAttribute("aria-expanded",open?"true":"false");
        eb.addEventListener("click",function(){open=!open;edl.classList.toggle("tcalm-open",open);eb.setAttribute("aria-expanded",open?"true":"false")});
        edl.insertBefore(eb,er[3]);edl.classList.add("tcalm-fold");if(open)edl.classList.add("tcalm-open")}}
    /* every table is in English for now, and the length sits in the When lines: no Language row */
    var tin=page.querySelector(".tds-facts dl.facts2 .tcin");
    if(tin&&!tin.classList.contains("tcalm-len")){var dd=tin.parentNode,row=dd.parentNode.parentNode,wdd=page.querySelector(".tds-facts dl.facts2>div:first-child dd"),sub=wdd&&wdd.querySelector(":scope>span");
      if(wdd&&sub&&wdd!==dd){tin.classList.add("tcalm-len");sub.appendChild(document.createTextNode(" · "));sub.appendChild(tin);var lr=document.createElement("div");lr.className="tcalm-lenrow";wdd.appendChild(lr);
        Array.prototype.slice.call(dd.children).forEach(function(c){lr.appendChild(c)});if(!lr.firstChild)lr.remove();row.classList.add("tcalm-gone")}}
    /* the countdown sits in the date line: "Today · 4:10 AM · starts in 29 min" */
    var cd0=document.getElementById("cd"),top=page.querySelector(".tdm .cc-top .cc-when");
    if(cd0&&top&&cd0.parentNode!==top){var tda=cd0.parentNode,sp=document.createElement("span");sp.className="tcalm-date";
      while(top.firstChild)sp.appendChild(top.firstChild);top.appendChild(sp);top.appendChild(cd0);if(tda&&tda.classList)tda.classList.add("tcalm-nocd")}
    /* under a day away the countdown replaces the date (When is on the right); further away the date stays alone */
    if(cd0&&top&&cd0.parentNode===top){var soon=+(document.getElementById("cdh")||{}).textContent<24;
      if(top.classList.contains("tcalm-soon")!==soon)top.classList.toggle("tcalm-soon",soon);
      if(top.classList.contains("tcalm-far")===soon)top.classList.toggle("tcalm-far",!soon)}
    var cd=document.getElementById("cd"),h=document.getElementById("cdh"),m=document.getElementById("cdmn");
    if(cd&&h&&m){var hz=+h.textContent===0,last=hz&&+m.textContent===0;
      if(cd.classList.contains("tcalm-noh")!==hz)cd.classList.toggle("tcalm-noh",hz);
      if(cd.classList.contains("tcalm-nos")===last)cd.classList.toggle("tcalm-nos",!last);
      if(hz&&/^0\d$/.test(m.textContent))m.textContent=String(+m.textContent)}
  }
  var busy=false;
  new MutationObserver(function(){if(busy)return;busy=true;try{fix()}finally{setTimeout(function(){busy=false},0)}}).observe(page,{childList:true,subtree:true,characterData:true});
  var tce=document.getElementById("tce");if(tce)new MutationObserver(function(){if(busy)return;busy=true;try{fix()}finally{setTimeout(function(){busy=false},0)}}).observe(tce,{childList:true,subtree:true});
  fix();window.addEventListener("hashchange",function(){setTimeout(fix,0)});
})();
