/* mytables-week: week strip on the Upcoming list and the role filter as one menu (phones; see week.css) */
(function(){
if(window.__tcMtWeek)return;window.__tcMtWeek=1;
var DN=["SUN","MON","TUE","WED","THU","FRI","SAT"];
var bar=document.querySelector(".wrap>.bar");
if(bar&&!bar.querySelector(".mw-role")){
  var sel=document.createElement("select");sel.className="mw-role";sel.setAttribute("aria-label","Show");
  bar.querySelectorAll(".roles [data-role]").forEach(function(b){var o=document.createElement("option");o.value=b.dataset.role;o.textContent=b.textContent;sel.appendChild(o)});
  sel.onchange=function(){S.role=sel.value;save();render()};
  bar.appendChild(sel);
}
function strip(){
  var m=document.getElementById("main");if(!m)return;
  var s=bar&&bar.querySelector(".mw-role");if(s){s.value=S.role;s.classList.toggle("on",S.role!=="all")}
  if(S.tab!=="up"||S.role==="backed")return;
  var secs=m.querySelectorAll("section.sec");if(!secs.length)return;
  /* the sections are the days, in order: read each day's offset from its tables */
  var n={},at={};
  secs.forEach(function(sec){
    var r=sec.querySelector("[data-row]"),t=r&&T.find(function(x){return String(x.id)===r.dataset.row});if(!t)return;
    var k=t.live?0:dayKey(t.at);n[k]=sec.querySelectorAll("[data-row]").length;at[k]=sec;
  });
  var h="";
  for(var i=0;i<7;i++){var d=new Date(NOW);d.setDate(d.getDate()+i);var c=n[i]||0;
    h+='<button type="button" data-mwd="'+i+'"'+(i===0?' class="today"':"")+(c?"":" disabled")+' aria-label="'+dayName(i)+", "+c+(c===1?" table":" tables")+'"><small>'+DN[d.getDay()]+"</small><b>"+d.getDate()+"</b><i>"+"<u></u>".repeat(Math.min(c,3))+"</i></button>"}
  var w=document.createElement("div");w.className="mw";w.setAttribute("role","group");w.setAttribute("aria-label","This week");w.innerHTML=h;
  w.onclick=function(e){var b=e.target.closest("[data-mwd]");if(!b||b.disabled)return;var sec=at[b.dataset.mwd];if(sec)sec.scrollIntoView({behavior:"smooth",block:"start"})};
  m.insertBefore(w,m.firstChild);
}
var o=render;
render=function(){o.apply(this,arguments);strip()};
render();
})();
