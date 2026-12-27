/* profile-manage: from your own Profile, every table opens in My tables.
   Current tables get a "Manage" button, a past table opens there on a tap of its row ("Read" stays),
   and "My tables" sits at the top of the list. Visitors see and get none of it.
   The numbers are the tables' ids on My tables (help/live-pages/mytables.html, #m-<id>): keep them in step. */
(function(){
var ul=document.querySelector("#p-tb .list");if(!ul)return;
var ID=__IDS__,MT="../help/live-pages/mytables.html";
var D=window.TCI18N_DICT,N=__DICT__;if(D)for(var k in N)if(!(k in D))D[k]=N[k];
var owner=function(){return !document.body.classList.contains("visitor")};
var u=function(x){return window.TCI18N&&TCI18N.u?TCI18N.u(x):x};
function idOf(li){var b=li.querySelector(".tinfo b"),t=b?b.textContent.trim():"",s="";try{s=(window.TCI18N&&TCI18N.src?TCI18N.src(b):"").trim()}catch(e){}return ID[s]||ID[t]||0}
function url(li){var id=idOf(li);return u(MT+(id?"#m-"+id:li.classList.contains("cur")?"":"#past"))}
function go(li){var a=document.createElement("a");a.href=url(li);a.target="_top";a.rel="noopener";document.body.appendChild(a);a.click();a.remove()}
function dress(){
  [].forEach.call(ul.querySelectorAll(".trow"),function(li){
    var b=li.querySelector(".tinfo b");if(!b)return;
    if(li.classList.contains("cur")){
      li.removeAttribute("title");
      var a=li.querySelector(".tmg");
      if(!a){a=document.createElement("a");a.className="tmg";a.target="_top";a.textContent="Manage";var st=li.querySelector(".tstat");if(st)st.after(a);else li.appendChild(a)}
      var h=url(li);if(a.getAttribute("href")!==h)a.setAttribute("href",h);
      var l="Manage "+b.textContent.trim();if(a.getAttribute("aria-label")!==l)a.setAttribute("aria-label",l);
    }else if(!li.hasAttribute("tabindex")){li.tabIndex=0;li.setAttribute("role","link")}
  });
  var g=ul.querySelector(".tgrp");
  if(g&&!ul.querySelector(".tmy")){var m=document.createElement("a");m.className="tmy";m.href=u(MT);m.target="_top";m.innerHTML="<span>My tables</span> ›";g.classList.add("tmyh");(g.querySelector("h3")||g).appendChild(m)}
}
dress();new MutationObserver(dress).observe(ul,{childList:true});
/* one listener for the whole list, ahead of the older row listeners */
ul.addEventListener("click",function(e){
  if(!owner())return;
  var li=e.target.closest(".trow");if(!li)return;
  if(e.target.closest(".tmg")){e.stopPropagation();return}
  if(e.target.closest("a,button"))return;
  e.preventDefault();e.stopPropagation();go(li);
},true);
ul.addEventListener("keydown",function(e){
  if(!owner()||(e.key!=="Enter"&&e.key!==" "))return;
  if(!e.target.classList||!e.target.classList.contains("trow"))return;
  e.preventDefault();e.stopPropagation();go(e.target);
},true);
})();
