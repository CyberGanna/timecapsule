/* A host who is alone at a table opened with Host it now (2026-12-23, proposal).
   Leaving keeps the table open for 10 minutes: the Tables page shows it with Edit table and Go back in.
   Ending it with nobody there just closes it: no award, no vote, nothing saved.
   Prototype state lives in sessionStorage "tc-mylive": {q: table link parameters, left: when the host left, end: "you"|"time"}. */
(function(){
  var K="tc-mylive",AWAY=10*60000,here=location.pathname;
  function get(){try{return JSON.parse(sessionStorage.getItem(K)||"null")}catch(e){return null}}
  function put(v){try{v?sessionStorage.setItem(K,JSON.stringify(v)):sessionStorage.removeItem(K)}catch(e){}}
  var D=window.TCI18N_DICT||{},N={
    "Your table is still open":["Il tuo tavolo è ancora aperto","Tu mesa sigue abierta"],
    "People can join while you're away. It closes in {n} min if nobody does.":["Le persone possono entrare mentre non ci sei. Se non entra nessuno, chiude tra {n} min.","La gente puede unirse mientras no estás. Si nadie lo hace, se cierra en {n} min."],
    "Go back in":["Rientra","Volver a entrar"],"Edit table":["Modifica tavolo","Editar mesa"],
    "Your table is closed. Nobody joined, so nothing was saved.":["Il tuo tavolo è chiuso. Non è entrato nessuno, quindi non è stato salvato nulla.","Tu mesa está cerrada. Nadie se unió, así que no se guardó nada."],
    "Your table closed after 10 minutes. Nobody joined, so nothing was saved.":["Il tuo tavolo si è chiuso dopo 10 minuti. Non è entrato nessuno, quindi non è stato salvato nulla.","Tu mesa se cerró después de 10 minutos. Nadie se unió, así que no se guardó nada."],
    "Close":["Chiudi","Cerrar"]};
  for(var k in N)if(!(k in D))D[k]=N[k].concat([k]);
  function T(s){try{return window.TCI18N&&TCI18N.t?TCI18N.t(s):s}catch(e){return s}}
  function liveUrl(q){var u=new URLSearchParams(q),
    d={id:0,title:u.get("q")||"",theme:u.get("th")||"Philosophy",host:"Gabriele",country:"",seats:+u.get("seats")||6,people:[],talk:null,live:1,at:0,pic:null,"in":1};
    return "live-table/timecapsule-live-table.html#as=host&fresh=1&tbd="+btoa(unescape(encodeURIComponent(JSON.stringify(d)))).replace(/\+/g,"-").replace(/\//g,"_").replace(/=+$/,"")}

  /* ---- live table ---- */
  if(/timecapsule-live-table/.test(here)){
    if(!/[#&]fresh=1\b/.test(location.hash||""))return;
    var closed=false;
    function back(){var s=get();if(s){delete s.left;put(s)}}
    back();addEventListener("pageshow",back);
    addEventListener("pagehide",function(){var s=get();if(s&&!closed){s.left=Date.now();put(s)}});
    document.addEventListener("click",function(e){
      var b=e.target.closest&&e.target.closest("#endbtn");if(!b||typeof S==="undefined"||S.role!=="mod")return;
      if(S.people.filter(function(p){return !p.out}).length>1){closed=true;put(null);return}
      e.preventDefault();e.stopImmediatePropagation();closed=true;put({end:"you"});
      location.href="../help/live-pages/agenda.html"},true);
    return;
  }

  /* ---- table page of a table that is open now ---- */
  if(/timecapsule-table/.test(here)){
    var h=new URLSearchParams((location.hash||"").slice(1));
    if(!h.has("new")||h.get("now")!=="1"||!get()||typeof st==="undefined")return;
    function sync(){var s=get();if(!s||s.end)return s;var t=TABLES.host,u=new URLSearchParams(s.q);
      if(st.cancelled){put(null);return null}
      u.set("q",t.title);u.set("th",t.topic);u.set("seats",t.seats);s.q=u.toString();put(s);return s}
    function label(){document.querySelectorAll('[data-act="start"]').forEach(function(b){var w=T("Go back in");if(b.textContent!==w)b.textContent=w;
      var p=b.parentNode.nextElementSibling;if(p&&p.matches("p.hint"))p.hidden=true})
      var g=document.querySelector("#sheet .te-g2");if(g){(g.closest(".eb-b")||g).style.display="none"}}
    document.addEventListener("click",function(e){var b=e.target.closest&&e.target.closest('[data-act="start"]');if(!b)return;
      var s=sync();if(!s)return;e.preventDefault();e.stopImmediatePropagation();location.href="../"+liveUrl(s.q)},true);
    addEventListener("pagehide",sync);
    new MutationObserver(label).observe(document.body,{childList:true,subtree:true});label();
    if(h.get("edit")==="1")setTimeout(function(){var b=document.querySelector('[data-act="edit"]');if(b)b.click()},60);
    return;
  }

  /* ---- Tables page ---- */
  var main=document.getElementById("main");if(!main)return;
  var box=null,iv=0;
  function paint(){
    var s=get();if(!s){if(box){box.remove();box=null}clearInterval(iv);return}
    var left=s.left?s.left+AWAY-Date.now():AWAY;
    if(!s.end&&left<=0){s={end:"time"};put(s)}
    if(!box){box=document.createElement("section");box.className="tc-mylive wrap";box.setAttribute("data-noi18n","");box.setAttribute("role","status");box.innerHTML='<div></div>';main.parentNode.insertBefore(box,main)}
    var d=box.firstChild;
    if(s.end){if(d.dataset.k==="end")return;d.dataset.k="end";d.className="end";d.innerHTML='<p></p><button type="button" class="x">×</button>';
      d.querySelector("p").textContent=T(s.end==="you"?"Your table is closed. Nobody joined, so nothing was saved.":"Your table closed after 10 minutes. Nobody joined, so nothing was saved.");
      var x=d.querySelector("button");x.setAttribute("aria-label",T("Close"));x.onclick=function(){box.remove();box=null};
      put(null);clearInterval(iv);return}
    var u=new URLSearchParams(s.q);
    if(d.dataset.k!=="open"){d.dataset.k="open";d.innerHTML='<div class="tx"><small><i></i><span></span></small><b></b><p></p></div><div class="ac"><a class="ed" target="_top"></a><a class="go" target="_top"></a></div>';
      d.querySelector("small span").textContent=T("Your table is still open");d.querySelector("b").textContent=u.get("q")||"";
      var a=d.querySelector(".ed"),g=d.querySelector(".go");a.textContent=T("Edit table");g.textContent=T("Go back in");
      a.href="../../table-detail/timecapsule-table.html#"+s.q+"&edit=1";g.href="../../"+liveUrl(s.q)}
    d.querySelector("p").textContent=T("People can join while you're away. It closes in {n} min if nobody does.").replace("{n}",Math.max(1,Math.ceil(left/60000)));
  }
  paint();iv=setInterval(paint,5000);addEventListener("pageshow",function(e){if(e.persisted){clearInterval(iv);paint();iv=setInterval(paint,5000)}});
})();
