/* backed-guard/mine (Gabriele 2026-12-24: "How can I see the tables I backed in general?"): My tables gets a fourth
   filter, Backed, next to All, Hosting and Joined. Upcoming = tables that have a host and questions still waiting for
   one; Past = tables that happened. From a row with a host the backer can open the table or report it.
   Backed tables are not counted in All (no chair saved there), so the Upcoming and Past numbers do not change. */
(function(){
if(typeof T==="undefined"||typeof render!=="function"||typeof S==="undefined")return;
var D=window.TCI18N_DICT,N=__DICT__;if(D)for(var k in N)if(!(k in D))D[k]=N[k];
var U=function(x){return window.TCI18N?TCI18N.u(x):x};
function tableURL(t,extra){
  var d={id:41,title:t.title,theme:t.theme,host:t.host,country:t.country||"",seats:t.seats,people:t.people,talk:null,live:0,at:+t.at,pic:null,"in":0};
  return U("../../table-detail/timecapsule-table.html#tbd="+btoa(unescape(encodeURIComponent(JSON.stringify(d)))).replace(/\+/g,"-").replace(/\//g,"_").replace(/=+$/,"")+(extra||""));
}
var BK=[
 {id:901,bk:10,title:"Wind and the future of energy",theme:"Science & Tech",host:"Lena",country:"Germany",at:at(3,19,0),seats:8,people:["Lena","Kofi","Ana"],n:12},
 {id:902,bk:5,wait:21,title:"Can a city be built for walking?",theme:"Travel",people:[],n:7},
 {id:903,bk:10,past:true,title:"Is boredom good for us?",theme:"Wellbeing",host:"Gregory",at:at(-1,19,0),seats:8,people:["Gregory","Mia","Tom","Priya"],n:9}
];
function bk(id){id=+id;for(var i=0;i<BK.length;i++)if(BK[i].id===id)return BK[i];return null}
function coins(t){return '<span class="bk-coins">'+t.bk+' <span>TimeCoins on hold</span></span>'}

/* the page's own row helpers learn about a backed table */
var o={roleTag:roleTag,faces:faces,pplLine:pplLine,primary:primary,timeCell:timeCell,menuItems:menuItems,render:render};
roleTag=function(t){return t&&t.bk?'<span class="role bk">You backed it</span>':o.roleTag(t)};
faces=function(t){return t&&t.bk&&!t.people.length?'<span class="fc bk-nofc"></span>':o.faces(t)};
pplLine=function(t){
  if(!(t&&t.bk))return o.pplLine(t);
  if(t.wait)return '<small><b><span>Backed by</span> '+t.n+' <span>people</span></b> · '+coins(t)+'</small>';
  if(t.past)return '<small><b>'+t.host+'</b> <span>hosted</span> · <span>Your</span> '+t.bk+' <span>TimeCoins went to the host</span></small>';
  return '<small><b>'+t.host+'</b> <span>hosts</span> · '+coins(t)+'</small>';
};
timeCell=function(t){
  if(!(t&&t.bk))return o.timeCell(t);
  if(t.wait)return '<div class="tm bkw"><b>No host yet</b><span>'+t.wait+' days left</span></div>';
  if(!t.past)return '<div class="tm bkw"><b>'+dayName(dayKey(t.at))+'</b><span>'+hhmm(t.at)+'</span></div>';
  return o.timeCell(t);
};
primary=function(t){
  if(!(t&&t.bk))return o.primary(t);
  if(t.wait)return '<a class="btn" href="'+U("agenda.html#ideas")+'" target="_top">See it on Tables</a>';
  if(t.past)return "";
  return '<a class="btn" href="'+tableURL(t)+'" target="_top">Open table</a>';
};
menuItems=function(t){
  if(!t&&typeof menuFor!=="undefined")t=bk(menuFor);
  if(!(t&&t.bk))return o.menuItems(t);
  var i=function(k,ic,l,cls){return '<button role="menuitem" data-bk-do="'+k+'" data-id="'+t.id+'"'+(cls?' class="'+cls+'"':"")+'>'+svg(ic)+l+'</button>'};
  if(t.wait)return i("see","link","See it on Tables")+i("back","again","Take my TimeCoins back");
  return i("open","link","Open table")+i("report","msg","Report this table","dz");
};
function list(){
  var q=S.q.trim().toLowerCase();
  return BK.filter(function(t){return !t.gone&&(!q||(t.title+" "+t.theme+" "+(t.host||"")).toLowerCase().indexOf(q)>=0)});
}
function sec(h,a){return a.length?'<section class="sec"><div class="sh"><h2>'+h+'</h2><span>'+a.length+' '+(a.length===1?"table":"tables")+'</span></div>'+a.map(row).join("")+'</section>':""}
render=function(){
  o.render();
  if(S.role!=="backed")return;
  var v=list(),h="";
  if(S.tab==="up"){
    h=sec("With a host",v.filter(function(t){return !t.past&&!t.wait}))+sec("Waiting for a host",v.filter(function(t){return t.wait}));
    if(!h)h=S.q?"":'<div class="empty"><b>Nothing backed right now</b>Back a table people are asking for, and it will wait for you here.<br><a class="btn go" href="'+U("agenda.html#ideas")+'" target="_top">See what people are asking for</a></div>';
  }else{
    h=sec("Tables that happened",v.filter(function(t){return t.past}));
    if(!h)h=S.q?"":'<div class="empty"><b>No backed tables yet</b>Tables you backed show here once they have happened.</div>';
  }
  if(!h)h='<div class="empty"><b>Nothing matches "'+esc(S.q)+'"</b>Try another word, or clear the search.</div>';
  var m=document.getElementById("main");m.innerHTML=h;
  /* a table that happened has nothing left to do: no button, no three dots */
  m.querySelectorAll("[data-row]").forEach(function(r){var t=bk(r.dataset.row);if(t&&t.past)r.classList.add("bk-done")});
};
/* the fourth filter */
var roles=document.querySelector(".roles");
if(roles&&!roles.querySelector('[data-role="backed"]'))roles.insertAdjacentHTML("beforeend",'<button data-role="backed" aria-pressed="false">Backed</button>');

function go(t){if(t.wait)top.location.href=U("agenda.html#ideas");else if(!t.past)top.location.href=tableURL(t)}
document.addEventListener("click",function(e){
  var x=e.target;if(!x.closest)return;
  var op=x.closest("[data-open]"),t=op&&bk(op.dataset.open);
  if(t){e.preventDefault();e.stopImmediatePropagation();closeMenu();go(t);return}
  var d=x.closest("[data-bk-do]");if(!d)return;
  e.preventDefault();e.stopImmediatePropagation();t=bk(d.dataset.id);closeMenu();if(!t)return;
  var k=d.dataset.bkDo;
  if(k==="open"||k==="see"){go(t);return}
  if(k==="report"){top.location.href=tableURL(t,"&bgreport=1");return}
  if(k==="back"){t.gone=true;if(window.tcCoinsSet&&window.tcCoinsGet)tcCoinsSet(tcCoinsGet()+t.bk);render();
    toast("Your "+t.bk+" TimeCoins are back.",function(){t.gone=false;if(window.tcCoinsSet&&window.tcCoinsGet)tcCoinsSet(tcCoinsGet()-t.bk);render()})}
},true);
document.addEventListener("keydown",function(e){
  var op=e.target.closest&&e.target.closest("[data-open]"),t=op&&bk(op.dataset.open);
  if(t&&(e.key==="Enter"||e.key===" ")){e.preventDefault();e.stopImmediatePropagation();go(t)}
},true);
if(/[#&]backed\b/.test(location.hash||"")){S.role="backed"}
render();
})();
