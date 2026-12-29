(function(){
  var page=document.getElementById("page");if(!page)return;
  var open=false,L=["it","es"];
  function tr(en,it,es){var m=((location.hash||"").match(/lang=(it|es)/)||[])[1];return m==="it"?it:m==="es"?es:en}
  var CH='<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2.5 4.5 6 8l3.5-3.5"/></svg>';
  function fix(){
    /* free chairs: one line instead of a dashed circle each */
    var ul=page.querySelector(".tdside .who2");
    if(ul){var n=ul.querySelectorAll("li.free").length,p=ul.parentNode.querySelector(".tcalm-free");
      var txt=n===1?tr("1 free chair","1 sedia libera","1 silla libre"):n+" "+tr("free chairs","sedie libere","sillas libres");
      if(n>0){if(!p){p=document.createElement("span");p.className="tcalm-free";ul.insertAdjacentElement("afterend",p)}
        if(p.textContent!==txt)p.textContent=txt}
      else if(p)p.remove()}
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
    /* every table is in English for now: the Language row shows only the length */
    var tin=page.querySelector(".tds-facts dl.facts2 .tcin");
    if(tin&&!tin.classList.contains("tcalm-len")){var dd=tin.parentNode,dt=dd.parentNode.querySelector("dt");
      for(var k=dd.childNodes.length-1;k>=0;k--){var nd=dd.childNodes[k];if(nd.nodeType===3||(nd.nodeType===1&&nd!==tin&&!nd.classList.contains("tcx")&&!nd.classList.contains("tcxc")&&!nd.classList.contains("tcxd")&&nd.tagName!=="BUTTON"))dd.removeChild(nd)}
      if(dt)dt.textContent=tr("Length","Durata","Duración");tin.classList.add("tcalm-len")}
    /* countdown: hours only when there are some, seconds only in the last minute */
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
  fix();window.addEventListener("hashchange",function(){setTimeout(fix,0)});
})();
