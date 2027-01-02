/* notes-calm: a note or an open question with a time jumps the video to that moment */
(function(){
var $=function(i){return document.getElementById(i)};
if(!$("vp-nt"))return;
function mins(s){var p=String(s).trim().split(":");return +p[0]+(+p[1])/60}
var m=(location.hash.match(/lang=([a-z]{2})/)||[])[1],I=m=="it"?0:m=="es"?1:null;
function t(en,o){return I==null?en:(o[I]||en)}
var T={ai:t("Found by AI after the table",["Trovate dall'IA dopo il tavolo","Encontradas por la IA tras la mesa"]),aiE:t("Found by AI, edited by the host",["Trovate dall'IA, riviste dall'host","Encontradas por la IA, editadas por el anfitri\u00f3n"]),
 ed:t("Edit",["Modifica","Editar"]),del:t("Delete",["Elimina","Eliminar"]),save:t("Save",["Salva","Guardar"]),cancel:t("Cancel",["Annulla","Cancelar"]),undo:t("Undo",["Annulla","Deshacer"]),
 nDel:t("Note deleted",["Nota eliminata","Nota eliminada"]),qDel:t("Question removed",["Domanda rimossa","Pregunta eliminada"])};
var PEN='<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/></svg>',
 BIN='<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M5 7h14M10 7V5h4v2M7 7l1 12h8l1-12M10.5 11v5M13.5 11v5"/></svg>',
 SPK='<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2l1.8 5.4L19 9l-5.2 1.6L12 16l-1.8-5.4L5 9l5.2-1.6zM19 14l.9 2.6 2.6.9-2.6.9L19 21l-.9-2.6-2.6-.9 2.6-.9z"/></svg>';
var ED={},GONE={},edited=false;
function isHost(){var b=document.querySelector('#roleSeg [data-role="host"]');return !b||b.getAttribute("aria-pressed")=="true"}
function acts(li,canEdit){if(li.querySelector(".ncact"))return;var a=document.createElement("span");a.className="ncact";
 a.innerHTML=(canEdit?'<button type="button" data-nc="edit" aria-label="'+T.ed+'" title="'+T.ed+'">'+PEN+'</button>':'')+'<button type="button" data-nc="del" aria-label="'+T.del+'" title="'+T.del+'">'+BIN+'</button>';li.appendChild(a)}
function wrap(li,b){if(!li.querySelector(".nctx")){var sp=document.createElement("span");sp.className="nctx";[].slice.call(li.childNodes).forEach(function(n){if(n!==b)sp.appendChild(n)});li.insertBefore(sp,li.firstChild)}
 var x=li.querySelector(".nctx");if(!li.dataset.nck)li.dataset.nck=x.textContent.trim();return x}
function fix(){["rNotes","rOpen"].forEach(function(id){var u=$(id);if(!u)return;
 [].forEach.call(u.children,function(li){var b=li.querySelector(".nmo");
  if(b&&/^\s*\u25b8/.test(b.textContent))b.textContent=b.textContent.replace(/^\s*\u25b8\s*/,"");
  if(b){li.classList.add("ncgo");b.setAttribute("aria-label","Play from "+b.textContent.trim())}
  var x=wrap(li,b);
  if(id=="rOpen"){var k=li.dataset.nck;if(ED[k]&&!li.classList.contains("ncedit")&&x.textContent!=ED[k])x.textContent=ED[k];li.hidden=!!GONE["q:"+k];
   var a=li.querySelector(".ncact");if(isHost())acts(li,true);else if(a)a.remove()}})});
 var h=document.querySelector("#vp-nt .notes h2");if(h&&$("rOpen")){var tg=h.parentNode.querySelector(".ncai");if(!tg){tg=document.createElement("p");tg.className="ncai";h.parentNode.insertBefore(tg,h.nextSibling)}
  var tx=SPK+"<span>"+(edited?T.aiE:T.ai)+"</span>";if(tg._h!=tx){tg.innerHTML=tx;tg._h=tx}}
 var my=$("rMy");if(my)[].forEach.call(my.children,function(li){var x=wrap(li,null);li.hidden=!!GONE["n:"+li.dataset.nck];acts(li,false)})}
var toast,tt;
function note(msg,undo){if(toast)toast.remove();clearTimeout(tt);toast=document.createElement("div");toast.className="nctoast";toast.setAttribute("role","status");
 toast.innerHTML="<span>"+msg+"</span><button type=\"button\">"+T.undo+"</button>";document.body.appendChild(toast);
 toast.querySelector("button").onclick=function(){undo();toast.remove();toast=null;clearTimeout(tt)};
 tt=setTimeout(function(){if(toast){toast.remove();toast=null}},10000)}
function stopEdit(li,save){var x=li.querySelector(".nctx"),inp=li.querySelector(".ncin");if(!inp)return;var v=inp.value.trim(),k=li.dataset.nck;
 if(save&&v&&v!=(ED[k]||k)){ED[k]=v;edited=true}li.classList.remove("ncedit");x.textContent=ED[k]||k;fix()}
document.addEventListener("click",function(e){var bt=e.target.closest&&e.target.closest("[data-nc]");
 if(bt){e.stopPropagation();e.preventDefault();var li=bt.closest("li"),a=bt.dataset.nc,q=!!li.closest("#rOpen"),k=(q?"q:":"n:")+li.dataset.nck;
  if(a=="del"){GONE[k]=1;li.hidden=true;note(q?T.qDel:T.nDel,function(){delete GONE[k];li.hidden=false})}
  else if(a=="edit"){var x=li.querySelector(".nctx");li.classList.add("ncedit");
   x.innerHTML='<textarea class="ncin" rows="2"></textarea><span class="ncbt"><button type="button" data-nc="save">'+T.save+'</button><button type="button" data-nc="cancel">'+T.cancel+'</button></span>';
   var inp=x.querySelector(".ncin");inp.value=ED[li.dataset.nck]||li.dataset.nck;inp.focus();
   inp.onkeydown=function(ev){if(ev.key=="Enter"&&!ev.shiftKey){ev.preventDefault();stopEdit(li,true)}else if(ev.key=="Escape")stopEdit(li,false)}}
  else if(a=="save")stopEdit(li,true);else if(a=="cancel")stopEdit(li,false);
  return}
 if(e.target.closest&&e.target.closest("li.ncedit")){e.stopPropagation();return}
 var li=e.target.closest&&e.target.closest("#vp-nt li.ncgo");if(!li||!window.__vs||!__vs.go)return;
 var b=li.querySelector(".nmo"),m=(b.textContent.match(/\d+:\d\d/)||[])[0];if(!m)return;e.stopPropagation();e.preventDefault();__vs.go(mins(m))},true);
var tm;["rNotes","rOpen","rMy"].forEach(function(id){var u=$(id);if(u)new MutationObserver(function(){clearTimeout(tm);tm=setTimeout(fix,30)}).observe(u,{childList:true})});
var rs=$("roleSeg");if(rs)rs.addEventListener("click",function(){setTimeout(fix,200)});
fix();
})();
