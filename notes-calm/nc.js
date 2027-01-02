/* notes-calm: a note or an open question with a time jumps the video to that moment */
(function(){
var $=function(i){return document.getElementById(i)};
if(!$("vp-nt"))return;
function mins(s){var p=String(s).trim().split(":");return +p[0]+(+p[1])/60}
function fix(){["rNotes","rOpen"].forEach(function(id){var u=$(id);if(!u)return;
 [].forEach.call(u.children,function(li){var b=li.querySelector(".nmo");
  if(b&&/^\s*\u25b8/.test(b.textContent))b.textContent=b.textContent.replace(/^\s*\u25b8\s*/,"");
  if(b){li.classList.add("ncgo");b.setAttribute("aria-label","Play from "+b.textContent.trim())}
  if(!li.querySelector(".nctx")){var sp=document.createElement("span");sp.className="nctx";[].slice.call(li.childNodes).forEach(function(n){if(n!==b)sp.appendChild(n)});li.insertBefore(sp,li.firstChild)}})})}
document.addEventListener("click",function(e){var li=e.target.closest&&e.target.closest("#vp-nt li.ncgo");if(!li||!window.__vs||!__vs.go)return;
 var b=li.querySelector(".nmo"),m=(b.textContent.match(/\d+:\d\d/)||[])[0];if(!m)return;e.stopPropagation();e.preventDefault();__vs.go(mins(m))},true);
var tm;["rNotes","rOpen"].forEach(function(id){var u=$(id);if(u)new MutationObserver(function(){clearTimeout(tm);tm=setTimeout(fix,30)}).observe(u,{childList:true})});
fix();
})();
