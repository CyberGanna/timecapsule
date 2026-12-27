/* profile-manage: My tables holds the tables the Profile lists, and opens on one of them.
   - the past tables of the Profile are here too (ids 21 to 32), under "Earlier"
   - #m-<id> (the Profile's "Manage" button and past rows) shows that table in its list, lit for a moment;
     nothing opens over the page. #t-<id> keeps its old meaning. */
(function(){
if(window.__tcProfManage||typeof T==="undefined"||typeof render!=="function"||typeof row!=="function")return;window.__tcProfManage=1;
var D=window.TCI18N_DICT,N=__DICT__;if(D)for(var k in N)if(!(k in D))D[k]=N[k];
var X=__PAST__,PIC={};
X.forEach(function(x){
  if(byId(x[0]))return;
  T.push({id:x[0],title:x[1],theme:x[2],host:"You",at:new Date(x[3][0],x[3][1]-1,x[3][2],19,0),seats:8,people:["You"].concat(x[4]),you:"host",past:true,notes:[],transcript:false,rated:true,coins:x[5]});
  if(x[6])CONV[x[0]]=x[6];
  PIC[x[0]]=x[7];
});
/* "Stoics at the kitchen table" is on the day the Profile gives it: the next Thursday, two days ahead or more */
(function(t){if(!t||t.past||t.live)return;var d=new Date(NOW);d.setDate(d.getDate()+2);while(d.getDay()!==4)d.setDate(d.getDate()+1);d.setHours(19,0,0,0);t.at=d})(byId(4));
var o={row:row,render:render};
row=function(t){
  var h=o.row(t),p=t&&PIC[t.id];
  if(p)h=h.replace(/(<div class="th"[^>]*>)<svg[\s\S]*?<\/svg>/,'$1<img src="https://images.unsplash.com/photo-'+p+'?w=160&h=160&fit=crop&q=70&auto=format" alt="" loading="lazy" referrerpolicy="no-referrer">');
  return h;
};
var n=function(k){return k+" "+(k===1?"table":"tables")};
render=function(){
  o.render.apply(this,arguments);
  if(S.tab!=="past")return;
  var sec=document.querySelector("#main .sec");if(!sec)return;
  var old=[].filter.call(sec.querySelectorAll(".row[data-row]"),function(r){var t=byId(+r.dataset.row);return t&&t.at&&Date.now()-(+t.at)>14*864e5});
  if(!old.length)return;
  var c=sec.querySelector(".sh span"),left=sec.querySelectorAll(".row").length-old.length;
  var s2=document.createElement("section");s2.className="sec";s2.innerHTML='<div class="sh"><h2>Earlier</h2><span>'+n(old.length)+"</span></div>";
  old.forEach(function(r){s2.appendChild(r)});
  if(left){if(c)c.textContent=n(left);sec.after(s2)}else sec.replaceWith(s2);
};
function show(){
  var m=/^#m-(\d+)/.exec(location.hash||""),t=m&&byId(+m[1]);
  if(m){try{history.replaceState(null,"",location.pathname+location.search)}catch(e){}}
  if(!t||t.cancelled){render();return}
  S.tab=t.past?"past":"up";S.role="all";S.q="";render();
  setTimeout(function(){
    var r=document.querySelector('#main .row[data-row="'+t.id+'"]');if(!r)return;
    r.scrollIntoView({block:"center"});r.classList.add("pm-hit");
    setTimeout(function(){r.classList.remove("pm-hit")},4200);
  },120);
}
addEventListener("hashchange",function(){if(/^#m-\d+/.test(location.hash||""))show()});
show();
})();
