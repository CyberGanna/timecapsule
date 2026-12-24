/*tc-lbar*/(function(){
function tr(s){return window.TCI18N&&TCI18N.t?TCI18N.t(s):s}
function E(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
var IC={pause:'<svg class="i" viewBox="0 0 24 24"><path d="M9 6v12M15 6v12"/></svg>',play:'<svg class="i" viewBox="0 0 24 24"><path d="M8 5.5v13l11-6.5z" fill="currentColor" stroke="none"/></svg>',
 cam:'<svg class="i" viewBox="0 0 24 24"><rect x="3" y="6.5" width="12.5" height="11" rx="2.5"/><path d="m15.5 10.5 5-3v9l-5-3"/></svg>',x:'<svg class="i" viewBox="0 0 24 24"><path d="M6 6l12 12M18 6 6 18"/></svg>',
 go:'<svg class="i" viewBox="0 0 24 24"><path d="M5 12h13M13 6l6 6-6 6"/></svg>'};
var GEN=["Can I come back to what you said a minute ago?","I'm not sure I agree, and here's why.","That's a better question than the one we started with.","Let me give you an example from my own life.","So what would change if that were true?","I hadn't thought of it that way."];
var cur=null,k=0,tm=null,paused=false,vid=false;
function tbl(id){try{return T_().filter(function(t){return t.id==id})[0]}catch(e){return null}}
function T_(){return window.TCLB_SRC?window.TCLB_SRC():(0,eval)("T")}
function lines(t){var q=(typeof CCQ!=="undefined"&&CCQ[t.title])||null,out=[];if(q)out.push(q);return out.concat(GEN)}
function speakers(t){var p=t.people.slice();var s=t.talk&&p.indexOf(t.talk)>=0?t.talk:p[0];return [s].concat(p.filter(function(x){return x!==s}))}
function cover(t){var src=t.src||null;try{if(!src)if(t.img!=null&&typeof IMGS!=="undefined")src=IMGS[t.img];else if(typeof CCIMG!=="undefined"&&CCIMG[t.id]!=null)src=CCPOOL[CCIMG[t.id]]}catch(e){}
  var c=(typeof THEMES!=="undefined"&&THEMES[t.theme])||"#5FE0DE";return 'style="--c:'+c+(src?';background-image:url(\''+src+'\')':'')+'"'}
/* the player is already listening, so its button is the next step: Join table while a chair is free, Enter as listener only when the table is full (Gabriele 2026-12-13) */
function free(t){if(t.free!=null)return t.free;return t.seats!=null?t.seats-t.people.length:0}
function el(){var b=document.getElementById("tclb");if(!b){document.body.insertAdjacentHTML("beforeend",'<div id="tclb" role="region" hidden></div>');b=document.getElementById("tclb")}return b}
function avs(n){try{return av(n)}catch(e){return '<span>'+E(n[0])+'</span>'}}
function tick(){if(!cur||paused)return;var t=cur,sp=speakers(t),L=lines(t);k++;
  var who=sp[k%Math.min(sp.length,4)],line=L[k%L.length];
  var b=el(),w=b.querySelector(".lbs");if(w)w.innerHTML='<span class="eq" aria-hidden="true"><i></i><i></i><i></i></span><b data-noi18n>'+E(who)+'</b> <q data-noi18n>'+E(line)+'</q>';
  b.querySelectorAll(".lbt").forEach(function(x){x.classList.toggle("sp",x.dataset.n===who)})}
function draw(){var t=cur,b=el();if(!t){b.hidden=true;document.body.classList.remove("tclb-on","tclb-v");mark();return}
  var sp=speakers(t),href=window.TCLB_HREF||"../../live-table/timecapsule-live-table.html#listen";
  b.setAttribute("aria-label",tr("Listening to a live table"));b.classList.toggle("paused",paused);
  b.innerHTML='<div class="lbv"'+(vid?'':' hidden')+'>'+sp.slice(0,5).map(function(n,i){return '<div class="lbt'+(i==0?' big sp':'')+'" data-n="'+E(n)+'">'+avs(n)+'<b data-noi18n>'+E(n)+'</b></div>'}).join("")+'</div>'+
   '<div class="lbr"><span class="lbc" '+cover(t)+' aria-hidden="true"></span><div class="lbm"><div class="lbh"><span class="lv">LIVE</span><span><span>Listening</span> · <span>'+E(t.theme)+'</span></span></div>'+
   '<div class="lbtt" data-noi18n title="'+E(t.title)+'">'+E(t.title)+'</div><div class="lbs"><span class="eq" aria-hidden="true"><i></i><i></i><i></i></span><b data-noi18n>'+E(sp[0])+'</b> <q data-noi18n>'+E(lines(t)[0])+'</q></div></div>'+
   '<div class="lbb"><button type="button" class="ic" data-lb="pp" aria-label="'+E(tr(paused?"Play":"Pause"))+'" title="'+E(tr(paused?"Play":"Pause"))+'">'+(paused?IC.play:IC.pause)+'</button>'+
   '<button type="button" class="lbvid" data-lb="vid" aria-pressed="'+vid+'">'+IC.cam+'<span>'+(vid?"Hide video":"Video")+'</span></button>'+
   (free(t)>0?'<button type="button" class="lbgo" data-lb="join" data-id="'+E(t.id)+'"><span>Join table</span>'+IC.go+'</button>':'<a class="lbgo" href="'+href+'" target="_top">'+'<span>Enter as listener</span>'+IC.go+'</a>')+
   '<button type="button" class="ic" data-lb="x" aria-label="'+E(tr("Stop listening"))+'" title="'+E(tr("Stop listening"))+'">'+IC.x+'</button></div></div>';
  b.hidden=false;document.body.classList.add("tclb-on");document.body.classList.toggle("tclb-v",vid);mark()}
function mark(){document.querySelectorAll(".lsn[data-lid]").forEach(function(a){a.classList.toggle("tclb-cur",!!cur&&a.dataset.lid==cur.id)})}
function start(id){var t=tbl(id);if(!t)return false;if(cur&&cur.id==t.id){stop();return true}cur=t;k=0;paused=false;draw();clearInterval(tm);tm=setInterval(tick,4200);return true}
function stop(){cur=null;vid=false;clearInterval(tm);draw()}
document.addEventListener("click",function(e){
  var a=e.target.closest&&e.target.closest("a.lsn[data-lid]");
  if(a){if(start(a.dataset.lid)){e.preventDefault();e.stopPropagation()}return}
  var b=e.target.closest&&e.target.closest("#tclb [data-lb]");if(!b)return;
  var w=b.dataset.lb;if(w=="join"){if(window.TCLB_JOIN){e.preventDefault();window.TCLB_JOIN(cur)}return}if(w=="x")stop();else if(w=="pp"){paused=!paused;draw()}else if(w=="vid"){vid=!vid;draw()}
},true);
document.addEventListener("keydown",function(e){if(e.key==="Escape"&&cur&&!document.querySelector("dialog[open],.sheet.on"))stop()});
new MutationObserver(function(){if(cur)mark()}).observe(document.body,{childList:true,subtree:true});
})();
