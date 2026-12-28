/* "See my profile" on #fill opens the new-member profile (#new&me) with what this person added (tc-ob),
   and the universe as it was drawn on that screen (tc-uni). Also runs the tabs of the new-member view.
   Layout: new-member-profile/ (same one column as the established Profile). */
(function(){
 document.addEventListener("click",function(e){
  var b=e.target.closest("#tce [data-np]");if(!b)return;
  b.parentNode.querySelectorAll("[data-np]").forEach(function(x){x.setAttribute("aria-pressed",x===b)});
  document.querySelectorAll("#tce [data-npp]").forEach(function(p){p.hidden=p.dataset.npp!==b.dataset.np});
 });
 if(!/[#&]me(&|$)/.test(location.hash))return;
 var o,uni;try{o=JSON.parse(localStorage.getItem("tc-ob"));uni=localStorage.getItem("tc-uni")}catch(e){}
 if(!o||!o.name)return;
 var C={Philosophy:"#F29BD0",Religion:"#B99BFF",Home:"#5FE0DE",Craft:"#FF9478",Energy:"#6CB8FF",Travel:"#D9E35F","Science & Tech":"#8BE38B",History:"#E8B577",Society:"#FFD166",Wellbeing:"#9BE7C4","Books & Films":"#FFA8A8","Work & Money":"#A9B8D9",Languages:"#E8E4D8",Sport:"#FFA24C","Art & Design":"#FF6F91",Music:"#9FA8FF"};
 var T=function(s){return window.TCI18N&&TCI18N.t?TCI18N.t(s):s};
 function el(tag,text,cls){var e=document.createElement(tag);if(text)e.textContent=text;if(cls)e.className=cls;return e}
 function fill(){
  var pf=document.querySelector("#tce .np");if(!pf||pf.dataset.me)return;pf.dataset.me=1;
  var first;try{first=localStorage.getItem("tc-first-table")}catch(e){}
  pf.querySelector("h1").textContent=o.name;
  var pav=pf.querySelector(".np-av");pav.textContent="";
  if(o.photo){var im=el("img");im.src=o.photo;im.alt="";pav.append(im)}else pav.append(el("b",o.name.trim().charAt(0).toUpperCase(),"me-ini"));
  var city=pf.querySelector(".np-city");
  if(o.city)city.lastChild.textContent=o.city+(o.country?", "+o.country:"");else city.remove();
  var chips=pf.querySelector(".topics");chips.textContent="";
  (o.topics||[]).forEach(function(t){var s=el("span",T(t));s.style.setProperty("--c",C[t]||"#A9B0D6");chips.append(s)});
  if(!(o.topics||[]).length)chips.remove();
  if(first){pf.querySelector(".lbstats dd").textContent="1";pf.querySelector(".np-fill").remove()}
  var box=pf.querySelector(".np-unibox");box.textContent="";
  if(uni){var u=el("div","","np-uni");u.innerHTML=uni;box.append(u)}
  [o.book,o.film].forEach(function(b){if(b)box.append(el("p",[b.t,b.a!=="Added by you"&&b.a].filter(Boolean).join(", "),"np-em np-work"))});
  if(first){var p=pf.querySelector('[data-npp="tb"]'),a=el("a",T("My tables"));a.href="../help/live-pages/mytables.html";a.target="_top";p.textContent="";p.append(a)}
 }
 document.addEventListener("click",function(e){if(e.target.closest("[data-e]"))setTimeout(fill,0)});
 if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",function(){setTimeout(fill,0)});else fill();
})();
