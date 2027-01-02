/* shorts mock-up: each person can make a short of something they said themselves (Karim 2027-01-02).
   Reads the hidden transcript; a short shows only the maker, the table's question and the logo. */
(function(){
var $=function(i){return document.getElementById(i)};
if(!$("vidBox")||!$("vp-tx")||!$("rTx"))return;
var L=(window.TCI18N&&TCI18N.lang)||"en",I={it:0,es:1}[L];
function t(en,o){return I==null?en:(o[I]||en)}
var T={
 make:t("Make a short",["Crea uno short","Crea un short"]),
 back:t("Chapters",["Capitoli","Capítulos"]),
 sub:t("Choose something you said. A short shows only you.",["Scegli qualcosa che hai detto. Uno short mostra solo te.","Elige algo que dijiste. Un short te muestra solo a ti."]),
 words:t("Your words",["Le tue parole","Tus palabras"]),
 pick:t("Tap the first sentence you want, then the last.",["Tocca la prima frase che vuoi, poi l\u2019ultima.","Toca la primera frase que quieres y luego la \u00faltima."]),
 sec:t("sec",["sec","s"]),
 upto:t("A short is up to 60 seconds.",["Uno short dura al massimo 60 secondi.","Un short dura como m\u00e1ximo 60 segundos."]),
 share:t("Share",["Condividi","Compartir"]),
 link:t("Copy link",["Copia link","Copiar enlace"]),
 linked:t("Link copied",["Link copiato","Enlace copiado"]),
 save:t("Save video",["Salva video","Guardar v\u00eddeo"]),
 saved:t("Video saved",["Video salvato","V\u00eddeo guardado"]),
 ctx:t("The link opens this moment in the full conversation.",["Il link apre questo momento nella conversazione completa.","El enlace abre este momento en la conversaci\u00f3n completa."]),
 other:t("Choose other words",["Scegli altre parole","Elegir otras palabras"]),
 anon:t("You appear as Anonymous in this conversation, so there is no short to make. A short shows your face and your name.",["In questa conversazione appari come Anonimo, quindi non c\u2019\u00e8 uno short da creare. Uno short mostra il tuo volto e il tuo nome.","En esta conversaci\u00f3n apareces como An\u00f3nimo, as\u00ed que no hay short que crear. Un short muestra tu rostro y tu nombre."]),
 gone:t("Your words are left out of this conversation, so there is no short to make.",["Le tue parole sono escluse da questa conversazione, quindi non c\u2019\u00e8 uno short da creare.","Tus palabras est\u00e1n fuera de esta conversaci\u00f3n, as\u00ed que no hay short que crear."]),
 chg:t("Change how you appear",["Cambia come appari","Cambiar c\u00f3mo apareces"]),
 host:t("Host",["Host","Anfitri\u00f3n"]),
 play:t("Play",["Riproduci","Reproducir"]),
 from:t("From the table",["Dal tavolo","De la mesa"])
};
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
function mins(s){var p=String(s).trim().split(":");return +p[0]+(+p[1])/60}
function fmt(m){var s=Math.round(m*60);return Math.floor(s/60)+":"+String(s%60).padStart(2,"0")}
var DUR=58.2,MAX=60,MINE=[],cur=null,a=0,b=0,anchor=-1,ptm=null;
function role(){var x=document.querySelector("#roleSeg [aria-pressed=true]");return x?x.dataset.role:"host"}
function hostName(){var x=document.querySelector('#roleSeg [data-role="host"]');return x?x.textContent.replace(/\s*\(.*$/,"").trim():"Gregory"}
function me(){return role()=="host"?[hostName()]:role()=="guest"?["Gabriele","Quiet Heron"]:[]}
function read(){var names=me(),lis=[].slice.call(document.querySelectorAll("#rTx>li")),chap="";MINE=[];
 lis.forEach(function(li,i){var h=li.querySelector(".cchd b");if(h)chap=h.textContent;
  var w=li.dataset.cwho||"",p=li.querySelector("p"),sm=li.querySelector(".who small");
  if(li.classList.contains("out")||!p||!sm||names.indexOf(w)<0)return;
  var st=mins(sm.textContent),nx=lis[i+1]&&lis[i+1].querySelector(".who small"),en=nx?mins(nx.textContent):Math.min(DUR,st+.5);
  if(!nx||en<=st){var k=i+2;while(k<lis.length&&!(nx=lis[k].querySelector(".who small")))k++;en=nx?Math.min(mins(nx.textContent),st+.75):st+.5}
  var tx=p.textContent.trim(),secs=(en-st)*60;if(secs<8||tx.length<90||/^arriving$/i.test(chap))return;
  var ss=(tx.match(/[^.!?]+[.!?]+["\u201d\u2019']?\s*|[^.!?]+$/g)||[tx]).map(function(x){return x.trim()}).filter(Boolean);
  MINE.push({t:st,secs:secs,tx:tx,ss:ss,name:w,chap:/^arriving$/i.test(chap)?"":chap})})}
function tile(){var n=me(),out=null;[].forEach.call(document.querySelectorAll("#vGrid .vtile.face"),function(x){var v=x.querySelector(".vn");if(v&&n.indexOf(v.textContent.trim())>=0)out=x});return out}
var SCI='<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><circle cx="6.5" cy="6.5" r="2.7"/><circle cx="6.5" cy="17.5" r="2.7"/><path d="M8.8 8.2 20 18M8.8 15.8 20 6"/></svg>';
var BACK='<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M15 5l-7 7 7 7"/></svg>';
var PLAY='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l11-6.5z" fill="currentColor"/></svg>';
function ensure(){var c=$("vsChap");if(!c)return;var f=c.querySelector(".vsf");if(!f)return;
 var row=c.querySelector(".shtop");
 if(!row){row=document.createElement("div");row.className="shtop";c.insertBefore(row,f);row.appendChild(f);
  var bt=document.createElement("button");bt.type="button";bt.id="shOpen";bt.className="shopen";bt.innerHTML=SCI+"<span>"+T.make+"</span>";row.appendChild(bt)}
 $("shOpen").hidden=role()=="visitor";
 if(!$("shBox")){var d=document.createElement("div");d.id="shBox";d.className="shbox";d.hidden=true;c.appendChild(d)}
 if(c.classList.contains("sh-on")){read();if(cur==null)list();else close()}}
function open(){var c=$("vsChap");if(!c)return;stopMain();read();c.classList.add("sh-on");$("shBox").hidden=false;cur=null;list();
 var r=c.getBoundingClientRect();if(r.top<0||r.top>innerHeight*.6)scrollTo({top:scrollY+r.top-70,behavior:"smooth"})}
function close(){var c=$("vsChap");stop();cur=null;if(c){c.classList.remove("sh-on");$("shBox").hidden=true;$("shBox").innerHTML=""}}
function stopMain(){var p=$("vPlay");if(p&&p.getAttribute("aria-label")=="Pause")p.click()}
function head(inner){return '<div class="shhd"><button type="button" class="shback" data-sh="'+(inner?"list":"close")+'">'+BACK+'<span>'+(inner?T.words:T.back)+'</span></button><b>'+T.make+'</b></div>'}
function list(){stop();cur=null;var bx=$("shBox");
 if(!MINE.length){bx.innerHTML=head(0)+'<p class="shnote">'+(document.querySelector('#mineBox [data-mine="anon"][aria-pressed="true"]')?T.anon:T.gone)+'</p><button type="button" class="shlink" data-sh="appear">'+T.chg+'</button>';return}
 bx.innerHTML=head(0)+'<p class="shsub">'+T.sub+'</p><ol class="vsl shl">'+MINE.map(function(m,i){var q=m.tx.length>150?m.tx.slice(0,m.tx.lastIndexOf(" ",150))+"\u2026":m.tx;
  return '<li><button type="button" class="shrow" data-shi="'+i+'"><time>'+fmt(m.t)+'</time><span class="vsb">'+(m.chap?'<span class="vsw">'+esc(m.chap)+'</span>':'')+'<span class="vss">\u201c'+esc(q)+'\u201d</span></span><span class="vsd">'+Math.round(Math.min(MAX,m.secs))+' '+T.sec+'</span></button></li>'}).join("")+'</ol>'}
function sdur(m,i){return m.secs*m.ss[i].length/m.ss.join("").length}
function len(){var m=MINE[cur],s=0;for(var i=a;i<=b;i++)s+=sdur(m,i);return s}
function fit(){var over=false;while(b>a&&len()>MAX){b--;over=true}return over}
function edit(i){cur=i;var m=MINE[i];a=0;b=m.ss.length-1;anchor=-1;var over=fit(),tl=tile(),col=tl?tl.style.getPropertyValue("--a"):"#7C5CFF";
 var lg=document.querySelector(".tch-logo"),q=$("rTitle")?$("rTitle").textContent:"",isHost=role()=="host";
 $("shBox").innerHTML=head(1)+'<div class="shed"><div class="shcardw"><div class="shcard" id="shCard" style="--a:'+col+'">'+
  '<p class="shq"><small>'+T.from+'</small>'+esc(q)+'</p>'+
  '<div class="shface"><svg viewBox="0 0 100 90" aria-hidden="true"><circle cx="50" cy="34" r="19" fill="currentColor"/><path d="M12 90c3-22 19-34 38-34s35 12 38 34z" fill="currentColor"/></svg><span class="shnm">'+esc(m.name)+(isHost?' <i>\u00b7 '+T.host+'</i>':'')+'</span>'+
  '<button type="button" class="shplay" id="shPlay" aria-label="'+T.play+'">'+PLAY+'</button></div>'+
  '<p class="shcap" id="shCap"></p><div class="shfoot">'+(lg?'<span class="shlogo">'+lg.innerHTML+'</span>':'')+'<span class="shlen" id="shLen2"></span></div><span class="shbar"><i id="shFill"></i></span></div></div>'+
  '<div class="shside"><p class="shsub">'+T.pick+'</p><ol class="shss" id="shSS">'+m.ss.map(function(s,k){return '<li><button type="button" data-shs="'+k+'">'+esc(s)+'</button></li>'}).join("")+'</ol>'+
  '<p class="shmeta"><b id="shLen"></b><span id="shOver"'+(over?'':' hidden')+'>'+T.upto+'</span></p>'+
  '<div class="shact"><button type="button" class="shgo" data-sh="share">'+T.share+'</button><div class="shopts" id="shOpts" hidden><button type="button" data-sh="link">'+T.link+'</button><button type="button" data-sh="save">'+T.save+'</button></div></div>'+
  '<p class="shctx" id="shCtx" hidden>'+T.ctx+'</p></div></div>';
 paint();var r=$("shBox").getBoundingClientRect();if(r.top<60||r.top>innerHeight*.5)scrollTo({top:scrollY+r.top-76,behavior:"smooth"})}
function paint(){var m=MINE[cur];stop();
 [].forEach.call(document.querySelectorAll("#shSS button"),function(x){var k=+x.dataset.shs;x.classList.toggle("on",k>=a&&k<=b)});
 var s=Math.max(1,Math.round(len()));$("shLen").textContent=s+" "+T.sec;$("shLen2").textContent="0:"+String(s).padStart(2,"0");
 $("shCap").textContent=m.ss[a];$("shFill").style.width="0";reset()}
function reset(){var o=$("shOpts");if(o){o.hidden=true;$("shCtx").hidden=true;document.querySelector("#shBox .shgo").hidden=false;
  o.children[0].textContent=T.link;o.children[1].textContent=T.save;o.children[0].classList.remove("ok");o.children[1].classList.remove("ok")}}
function stop(){clearInterval(ptm);ptm=null;var c=$("shCard");if(c)c.classList.remove("on")}
function play(){if(ptm){stop();return}var m=MINE[cur],tot=len(),el=0,step=.12,speed=3;$("shCard").classList.add("on");
 ptm=setInterval(function(){el+=step*speed;var acc=0,k=a;for(var i=a;i<=b;i++){acc+=sdur(m,i);k=i;if(el<acc)break}
  $("shCap").textContent=m.ss[k];$("shFill").style.width=Math.min(100,el/tot*100)+"%";
  if(el>=tot){stop();$("shCap").textContent=m.ss[a];setTimeout(function(){if(!ptm&&$("shFill"))$("shFill").style.width="0"},500)}},step*1000)}
function tapS(k){var m=MINE[cur];if(anchor<0){anchor=k;a=b=k}else{a=Math.min(anchor,k);b=Math.max(anchor,k);anchor=-1}
 var over=fit();$("shOver").hidden=!over;paint()}
document.addEventListener("click",function(e){var x=e.target.closest&&e.target.closest("#shOpen,#shBox [data-sh],#shBox [data-shi],#shBox [data-shs],#shPlay");if(!x)return;
 if(x.id=="shOpen"){open();return}
 if(x.id=="shPlay"){play();return}
 if(x.dataset.shi!=null){edit(+x.dataset.shi);return}
 if(x.dataset.shs!=null){tapS(+x.dataset.shs);return}
 var k=x.dataset.sh;
 if(k=="close")close();else if(k=="list")list();
 else if(k=="appear"){close();var c=$("mlChg");if(c){c.scrollIntoView({block:"center"});c.click()}}
 else if(k=="share"){x.hidden=true;$("shOpts").hidden=false;$("shCtx").hidden=false}
 else if(k=="link"){var m=MINE[cur],u=location.href.replace(/[&#]at=[\d:]+/,"")+(location.hash?"&":"#")+"at="+fmt(m.t);try{navigator.clipboard&&navigator.clipboard.writeText(u).catch(function(){})}catch(_){}x.textContent=T.linked;x.classList.add("ok")}
 else if(k=="save"){x.textContent=T.saved;x.classList.add("ok")}});
var tm;new MutationObserver(function(){clearTimeout(tm);tm=setTimeout(ensure,60)}).observe($("vp-tx"),{childList:true});
var rs=$("roleSeg");if(rs)rs.addEventListener("click",function(){setTimeout(function(){close();ensure()},120)});
setTimeout(ensure,80);
window.__sh={open:open,edit:edit,close:close,mine:function(){return MINE}};
})();
