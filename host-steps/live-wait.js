/* A table hosted with Now lands here straight away (see host-steps/steps.js, tcHostDest).
   The host is alone at first, so one quiet line says the table is open and offers the link to share. */
(function(){
  if(!/[#&]fresh=1\b/.test(location.hash||""))return;
  var D=window.TCI18N_DICT||{},N={"Your table is open.":["Il tuo tavolo è aperto.","Tu mesa está abierta."],"Share the link while you wait for your guests.":["Condividi il link mentre aspetti i tuoi ospiti.","Comparte el enlace mientras esperas a tus invitados."],"Copy link":["Copia link","Copiar enlace"],"Link copied":["Link copiato","Enlace copiado"]};
  for(var k in N)if(!(k in D))D[k]=N[k].concat([k]);
  function T(s){try{return window.TCI18N&&TCI18N.t?TCI18N.t(s):s}catch(e){return s}}
  function go(){
    var h=document.querySelector("header.top");if(!h||document.querySelector(".tc-wait"))return;
    var w=document.createElement("div");w.className="tc-wait";w.setAttribute("role","status");w.setAttribute("data-noi18n","");
    var link="timecapsule.app/t/"+Math.random().toString(36).slice(2,8);
    w.innerHTML='<p><b></b> <span></span></p><button type="button"></button>';
    w.querySelector("b").textContent=T("Your table is open.");w.querySelector("span").textContent=T("Share the link while you wait for your guests.");
    var b=w.querySelector("button");b.textContent=T("Copy link");
    b.addEventListener("click",function(){try{navigator.clipboard.writeText("https://"+link)}catch(e){}b.textContent=T("Link copied");setTimeout(function(){b.textContent=T("Copy link")},2200)});
    h.insertAdjacentElement("afterend",w);
    /* the prototype's "viewing as" note names a sample host; it does not belong on a table you just opened */
    var n=0,iv=setInterval(function(){var t=document.getElementById("toast");if(t&&!t.hidden&&/Gregory/.test(t.textContent))t.hidden=true;if(++n>20)clearInterval(iv)},150);
  }
  if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",go);else go();
})();
