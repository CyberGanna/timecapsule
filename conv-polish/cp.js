(function(){
var box=document.getElementById("vidBox"),cc=document.getElementById("vCC");if(!box||!cc||document.getElementById("vFS"))return;
var m=(location.hash.match(/lang=([a-z]{2})/)||[])[1],I=m=="it"?0:m=="es"?1:null;
function t(en,o){return I==null?en:(o[I]||en)}
var ON=t("Full screen",["Schermo intero","Pantalla completa"]),OFF=t("Exit full screen",["Esci da schermo intero","Salir de pantalla completa"]),
 S='<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">',
 IN=S+'<path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/></svg>',OUT=S+'<path d="M9 4v5H4M15 4v5h5M9 20v-5H4M15 20v-5h5"/></svg>';
var b=document.createElement("button");b.type="button";b.id="vFS";b.className="vfsb";cc.parentNode.insertBefore(b,cc.nextSibling);
function real(){return document.fullscreenElement||document.webkitFullscreenElement}
function isOn(){return real()==box||box.classList.contains("vfs")}
function paint(){var on=isOn();b.innerHTML=on?OUT:IN;b.setAttribute("aria-label",on?OFF:ON);b.title=on?OFF:ON;document.documentElement.classList.toggle("vfs-on",box.classList.contains("vfs"))}
var ph=null;
function fake(on){if(on&&!ph){ph=document.createComment("video");box.parentNode.insertBefore(ph,box);document.body.appendChild(box)}
 else if(!on&&ph){ph.parentNode.insertBefore(box,ph);ph.remove();ph=null}
 box.classList.toggle("vfs",on);paint()}
b.onclick=function(){
 if(isOn()){if(real()){(document.exitFullscreen||document.webkitExitFullscreen).call(document)}else fake(false);return}
 var rq=box.requestFullscreen||box.webkitRequestFullscreen;
 if(rq){try{var p=rq.call(box);if(p&&p.catch)p.catch(function(){fake(true)})}catch(e){fake(true)}}else fake(true)};
document.addEventListener("fullscreenchange",paint);document.addEventListener("webkitfullscreenchange",paint);
document.addEventListener("keydown",function(e){if(e.key=="Escape"&&box.classList.contains("vfs"))fake(false)});
paint();
/* More from: the link says what it opens */
var sa=document.getElementById("seeAll");
function more(){if(!sa)return;var n=(sa.textContent.match(/\d+/)||[])[0],tx=(n?t("See all "+n+" conversations",["Vedi tutte le "+n+" conversazioni","Ver las "+n+" conversaciones"]):t("See all conversations",["Vedi tutte le conversazioni","Ver todas las conversaciones"]))+" \u203a";if(sa.textContent!=tx)sa.textContent=tx}
if(sa){more();new MutationObserver(more).observe(sa,{childList:true,characterData:true,subtree:true})}
})();
