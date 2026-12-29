/* tc-unime: on the member's own profile the Universe section is the real map, not an empty box */
(function(){
 if(!window.__tcUniMe)return;
 var o;try{o=JSON.parse(localStorage.getItem("tc-ob"))}catch(e){}
 if(!o||!o.name)return;
 /* the photo at the centre of the map is the member's own, or their initial */
 var big=document.querySelector("#vprofile .lbh img.big");
 if(big){var ok=/^data:image\/[a-z+.-]+;base64,[A-Za-z0-9+/=]+$/.test(o.photo||"");
  big.src=ok?o.photo:"data:image/svg+xml,"+encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 60"><rect width="60" height="60" fill="#7C5CFF"/><text x="30" y="40" text-anchor="middle" font-family="Sora,Arial,sans-serif" font-size="28" font-weight="600" fill="#fff">'+o.name.trim().charAt(0).toUpperCase().replace(/[<&]/g,"")+'</text></svg>')}
 function draw(){if(window.KU&&KU.render)KU.render();if(window.__optRender)window.__optRender()}
 function move(){
  var box=document.querySelector("#tce .np .np-unibox"),sec=document.querySelector(".lbreads");
  if(!box||!sec||box.contains(sec))return;
  var np=box.closest(".np");if(!np.dataset.me)return; /* after the sign-up details are filled in */
  var h=sec.querySelector("#uni-h");if(h){[].forEach.call(h.childNodes,function(n){if(n.nodeType===3)n.remove()})}
  var old=np.querySelector(".np-h2"),q=sec.querySelector("#kq");if(old&&q){old.append(q)}
  box.textContent="";box.append(sec);box.classList.add("np-unime");
  draw();setTimeout(draw,60);
 }
 new MutationObserver(move).observe(document.body,{childList:true,subtree:true,attributes:true,attributeFilter:["data-me"]});
 if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",function(){setTimeout(move,0)});else setTimeout(move,0);
 addEventListener("resize",function(){if(document.querySelector(".np-unime"))draw()});
})();
