/*tc-reader*/(function(){
var CH={"free-will/2":[[0,"Arriving"],[17,"What luck hands us"],[24,"Freedom as a language"],[36,"The biscuit"],[58,"Moral luck"],[80,"Children and fate"],[116,"The library"],[128,"Can freedom shrink?"],[142,"Owning it"],[176,"Other people's luck"],[208,"What we take home"]]};
/* where each table note / open question was said: [round key, list id, item index, line] */
var NM={"free-will/2":{rNotes:[214,101],rOpen:[185,186]}};
function T(s){return window.TCI18N&&TCI18N.t?TCI18N.t(s):s}
function E(s){return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;")}
function src(){
  if(S.scr=="save"){var r=D.byId["free-will"];return{r:r,ri:2,rd:r.rounds[2],role:"host"}}
  var r=rec();return{r:r,ri:S.round,rd:r.rounds[S.round],role:S.role}}
function chs(x){var c=CH[x.r.id+"/"+x.ri];if(c)return c;return x.rd.tx.length>30?[[0,T("Whole conversation")]]:null}
function ln(l,i,role){var o=S.role;S.role=role;try{return line(l,i)}finally{S.role=o}}
function mins(tx){var t=tx[tx.length-1][0].split(":");return Math.max(1,Math.round(+t[0]+(+t[1]||0)/60))}
function chList(c,tx,cls,cur){return c.map(function(h,k){return '<li><button type="button" data-tcch="'+k+'"'+(cur===k?' aria-current="true"':'')+'><time data-noi18n>'+E(tx[h[0]][0])+'</time><b data-noi18n>'+E(h[1])+'</b></button></li>'}).join("")}
/* ---------- inline: chapter list + short preview ---------- */
function inline(){
  var x=src(),c=chs(x);document.querySelectorAll(".tcch,.tcread[data-tcin]").forEach(function(n){n.remove()});
  var list=S.scr=="save"?$("sTx"):$("rTx");if(!list)return;
  if(S.scr!="save")list.classList.toggle("txclip",!!c);
  if(!c)return;
  var tx=x.rd.tx,box=S.scr=="save"?$("sTxBox"):list;
  box.insertAdjacentHTML("beforebegin",'<div class="tcch"><p class="tcl"><span>Chapters</span></p><ol>'+chList(c,tx)+'</ol></div>');
  if(S.scr!="save")list.insertAdjacentHTML("afterend",'<button type="button" class="tcread" data-tcin="1"><span>Read the whole transcript</span> <small data-noi18n>· '+mins(tx)+' min</small></button>');
  var m=$("sTxMore");if(m&&S.scr=="save"){m.classList.add("tcread");m.innerHTML='<span>Read the whole transcript</span> <small data-noi18n>· '+mins(tx)+' min</small>'}
  var nm=NM[x.r.id+"/"+x.ri];if(nm&&S.scr!="save")Object.keys(nm).forEach(function(id){var ul=$(id);if(!ul)return;
    [].forEach.call(ul.children,function(li,k){var at=nm[id][k];if(at==null||li.querySelector(".nmo"))return;
      li.insertAdjacentHTML("beforeend",' <button type="button" class="nmo" data-tcline="'+at+'" data-noi18n>▸ '+E(tx[at][0])+'</button>')})});
}
/* ---------- full-page reader ---------- */
var R={ch:0,q:"",who:"",line:null};
function reader(){var el=$("tcReader");if(!el){$("lib").insertAdjacentHTML("beforeend",'<section id="tcReader" hidden></section>');el=$("tcReader")}return el}
function open(ch,lineAt){var x=src(),c=chs(x);if(!c)return;
  if(lineAt!=null){ch=0;c.forEach(function(h,k){if(h[0]<=lineAt)ch=k})}
  R.ch=Math.max(0,Math.min(c.length-1,ch||0));R.line=lineAt;R.q="";R.who="";
  var h=location.hash.replace(/&read=\d+/,"");history.pushState(null,"",(h||"#")+"&read="+R.ch);
  document.body.classList.add("tc-read");draw(true);scrollTo(0,0)}
function close(){document.body.classList.remove("tc-read");var el=$("tcReader");if(el)el.hidden=true}
function people(x){var seen={},out=[];x.rd.tx.forEach(function(l){if(!l[1])return;var sp=isAnon(l[1])?"Anonymous":who(l[1]);if(!seen[sp]){seen[sp]=1;out.push(sp)}});return out}
function shown(l){return l[1]?(isAnon(l[1])?"Anonymous":who(l[1])):""}
function draw(full){
  var x=src(),c=chs(x),tx=x.rd.tx,el=reader();el.hidden=false;
  if(full){
    var back=S.scr=="save"?"Back":"Back to the Conversation";
    el.innerHTML='<button type="button" class="rbk" data-tcback>‹ <span>'+back+'</span></button>'+
      '<h1 data-noi18n>'+E(x.r.title)+'</h1><p class="rmeta"><span>Round</span> <span data-noi18n>'+(x.ri+1)+' · '+E(x.rd.date)+' · '+mins(tx)+' min</span></p>'+
      '<div class="rgrid"><aside class="rside"><input type="search" class="rq" aria-label="'+E(T("Search the transcript"))+'" placeholder="'+E(T("Search the transcript"))+'">'+
      '<div class="rppl" role="group"><button type="button" data-tcwho="" aria-pressed="true"><span>Everyone</span></button>'+people(x).map(function(p){return '<button type="button" data-tcwho="'+E(p)+'" aria-pressed="false"><span '+(p=="Anonymous"?"":"data-noi18n")+'>'+E(p)+'</span></button>'}).join("")+'</div>'+
      '<details class="rchd" open><summary><span>Chapters</span></summary><p class="rlbl"><span>Chapters</span></p><ol class="rch"></ol></details></aside><div class="rmain"></div></div>';
    if(matchMedia("(max-width:760px)").matches)el.querySelector("details.rchd").open=false;
  }
  el.querySelector(".rch").innerHTML=chList(c,tx,"",(R.q||R.who)?-1:R.ch);
  el.querySelectorAll("[data-tcwho]").forEach(function(b){b.setAttribute("aria-pressed",b.dataset.tcwho===R.who)});
  var main=el.querySelector(".rmain"),html="";
  if(R.q||R.who){
    var q=R.q.toLowerCase(),n=0,last=-1;
    tx.forEach(function(l,i){if(!l[1])return;if(R.who&&shown(l)!==R.who)return;if(q&&(l[2]+" "+shown(l)).toLowerCase().indexOf(q)<0)return;
      var k=0;c.forEach(function(h,j){if(h[0]<=i)k=j});
      if(k!==last){html+='</ol><p class="rgh"><button type="button" data-tcch="'+k+'"><span data-noi18n>'+E(c[k][1])+'</span></button> <span data-noi18n>· '+E(tx[c[k][0]][0])+'</span></p><ol class="tx">';last=k}
      var h=ln(l,i,x.role);if(q)h=h.replace(/(<p[^>]*>)([\s\S]*?)(<\/p>)/,function(m,a,b,z){return a+b.replace(new RegExp("("+q.replace(/[.*+?^${}()|[\]\\]/g,"\\$&")+")","ig"),"<mark>$1</mark>")+z});
      html+=h.replace("<li","<li data-tci=\""+i+"\"");n++});
    main.innerHTML=n?('<ol class="tx">'+html+'</ol>').replace('<ol class="tx"></ol>',''):'<p class="rnone"><span>No lines match</span></p>';
  }else{
    var a=c[R.ch][0],b=R.ch+1<c.length?c[R.ch+1][0]:tx.length,rows="";
    for(var i=a;i<b;i++)rows+=ln(tx[i],i,x.role).replace("<li","<li data-tci=\""+i+"\"");
    var pv=R.ch>0?'<button type="button" data-tcch="'+(R.ch-1)+'"><small>‹ <span>Previous</span></small><b data-noi18n>'+E(c[R.ch-1][1])+'</b></button>':'';
    var nx=R.ch+1<c.length?'<button type="button" class="nx" data-tcch="'+(R.ch+1)+'"><small><span>Next</span> ›</small><b data-noi18n>'+E(c[R.ch+1][1])+'</b></button>':'';
    main.innerHTML=(c.length>1?'<p class="rchn"><span>Chapter</span> <span data-noi18n>'+(R.ch+1)+' / '+c.length+' · '+E(tx[a][0])+'</span></p>':'')+'<h2 class="rh" data-noi18n>'+E(c[R.ch][1])+'</h2><ol class="tx">'+rows+'</ol><nav class="rpn">'+pv+nx+'</nav>';
    if(R.line!=null){var li=main.querySelector('[data-tci="'+R.line+'"]');if(li){li.classList.add("hit");setTimeout(function(){li.scrollIntoView({block:"center"})},30)}R.line=null}
  }
}
document.addEventListener("click",function(e){
  var t=e.target.closest&&e.target.closest("[data-tcch],[data-tcline],.tcread,[data-tcback],[data-tcwho],#tcReader [data-tci]");if(!t)return;
  var inR=!!t.closest("#tcReader");
  if(t.matches("[data-tcback]")){history.back();return}
  if(t.matches("#sTxMore")||t.matches(".tcread")){e.preventDefault();e.stopImmediatePropagation();open(0);return}
  if(t.matches("[data-tcline]")){open(0,+t.dataset.tcline);return}
  if(t.matches("[data-tcwho]")){R.who=t.dataset.tcwho;draw();return}
  if(t.matches("[data-tcch]")){if(!inR){open(+t.dataset.tcch);return}R.ch=+t.dataset.tcch;R.q="";R.who="";var q=document.querySelector("#tcReader .rq");if(q)q.value="";
    history.replaceState(null,"",location.hash.replace(/&read=\d+/,"")+"&read="+R.ch);draw();var d=document.querySelector("#tcReader details.rchd");if(d&&matchMedia("(max-width:760px)").matches)d.open=false;scrollTo(0,0);return}
  if(inR&&(R.q||R.who)&&t.matches("[data-tci]")&&!e.target.closest("a,button")){var i=+t.dataset.tci,c=chs(src()),k=0;c.forEach(function(h,j){if(h[0]<=i)k=j});
    R.q="";R.who="";R.ch=k;R.line=i;document.querySelector("#tcReader .rq").value="";draw()}
},true);
document.addEventListener("input",function(e){if(e.target.matches&&e.target.matches("#tcReader .rq")){R.q=e.target.value.trim();draw()}});
addEventListener("popstate",function(){var m=location.hash.match(/&read=(\d+)/);if(m){document.body.classList.add("tc-read");R.ch=+m[1];draw(true)}else close()});
var r0=render;render=function(){var o=r0.apply(this,arguments);try{inline()}catch(e){console.error(e)}
  var m=location.hash.match(/&read=(\d+)/);if(m&&!document.body.classList.contains("tc-read")){R.ch=+m[1];document.body.classList.add("tc-read");draw(true)}else if(!m)close();return o};
try{inline();var m0=location.hash.match(/&read=(\d+)/);if(m0){R.ch=+m0[1];document.body.classList.add("tc-read");draw(true)}}catch(e){}
})();
