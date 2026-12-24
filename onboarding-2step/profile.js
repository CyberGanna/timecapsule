/* "See my profile" on #fill opens the new-member profile (#new&me) with what this person added (tc-ob),
   and the universe as it was drawn on that screen (tc-uni) */
(function(){
 if(!/[#&]me(&|$)/.test(location.hash))return;
 var o,uni;try{o=JSON.parse(localStorage.getItem("tc-ob"));uni=localStorage.getItem("tc-uni")}catch(e){}
 if(!o||!o.name)return;
 var C={Philosophy:"#F29BD0",Religion:"#B99BFF",Home:"#5FE0DE",Craft:"#FF9478",Energy:"#6CB8FF",Travel:"#D9E35F",Science:"#8BE38B",History:"#E8B577",Society:"#FFD166",Wellbeing:"#9BE7C4","Books & Films":"#FFA8A8","Work & Tech":"#A9B8D9",Languages:"#E8E4D8",Art:"#FF6F91",Music:"#9FA8FF"};
 var T=function(s){return window.TCI18N&&TCI18N.t?TCI18N.t(s):s};
 function el(tag,text,cls){var e=document.createElement(tag);if(text)e.textContent=text;if(cls)e.className=cls;return e}
 function fill(){
  var pf=document.querySelector("#tce .e-pf");if(!pf||pf.dataset.me)return;pf.dataset.me=1;
  var first;try{first=localStorage.getItem("tc-first-table")}catch(e){}
  pf.querySelector(".e-h1").textContent=o.name;
  var pav=pf.querySelector(".e-pav");pav.textContent="";
  if(o.photo){var im=el("img");im.src=o.photo;im.alt="";pav.append(im)}else pav.append(el("b",o.name.trim().charAt(0).toUpperCase(),"me-ini"));
  var sm=pf.querySelector(".e-nm small"),pill=sm.querySelector(".e-pill");sm.textContent="";sm.append(pill," ");
  if(o.city)sm.append(el("span",o.city+(o.country?", "+o.country:"")));
  var st=pf.querySelectorAll(".e-stats>div");if(first)st[0].querySelector("b").textContent="1";st[1].querySelector("span").textContent=T("Tips");
  if(first)pf.querySelector(".e-welcome").remove();
  var ps=pf.querySelectorAll(".e-ps"),chips=ps[0].querySelector(".e-chips");chips.textContent="";
  (o.topics||[]).forEach(function(t){var s=el("span"),i=el("i");i.style.background=C[t]||"#A9B0D6";s.append(i,T(t));chips.append(s)});
  if(!(o.topics||[]).length)ps[0].remove();
  ps[1].querySelector("h3").textContent=T("My universe");ps[1].querySelector(".e-em").remove();
  if(uni){var u=el("div","","me-uni");u.innerHTML=uni;ps[1].append(u)}
  [o.book,o.film].forEach(function(b){if(b)ps[1].append(el("p",[b.t,b.a!=="Added by you"&&b.a].filter(Boolean).join(", "),"e-em"))});
  ps[1].parentNode.prepend(ps[1]);
  if(first){var p=ps[3].querySelector(".e-em"),a=el("a",T("My tables"));a.href="../help/live-pages/mytables.html";a.target="_top";p.textContent="";p.append(a)}
 }
 var s=document.createElement("style");
 s.textContent=".e-pav img{width:100%;height:100%;object-fit:cover;display:block}.me-ini{display:grid;place-items:center;height:100%;font-size:40px;font-weight:500;background:#7C5CFF;color:#fff}.me-uni{height:300px;margin:4px 0 12px;overflow:hidden}.me-uni svg{display:block;width:100%;height:100%}";
 document.head.append(s);
 document.addEventListener("click",function(e){if(e.target.closest("[data-e]"))setTimeout(fill,0)});
 if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",function(){setTimeout(fill,0)});else fill();
})();
