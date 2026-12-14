/* tc-nut: finishing sign-up marks this browser as a new member, so the Tables page can welcome them */
document.addEventListener("click",function(e){
  var a=e.target&&e.target.closest&&e.target.closest("a.primary");if(!a||!/agenda\.html/.test(a.getAttribute("href")||""))return;
  try{var n="";try{n=String(S.name||"").trim().split(/\s+/)[0]||""}catch(x){}
    localStorage.setItem("tc-new","1");localStorage.setItem("tc-new-name",n);
    ["tc-nut1","tc-nut1-n","tc-nut2","tc-first-table","tc-nut3","tc-nut3-n"].forEach(function(k){localStorage.removeItem(k)})}catch(x){}
},true);
