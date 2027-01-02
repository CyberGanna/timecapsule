/* video-summary mock-up: the transcript stays in the page (hidden) and feeds chapters, search and captions */
(function(){
var $=function(i){return document.getElementById(i)};
if(!$("vidBox")||!$("vp-tx"))return;
document.body.classList.add("vs","vs-an-a");
var DUR=58.2,mode="a",CH=[],LN=[];
var SUM={
"What luck hands us":"One participant says the things that shaped them most, like parents who read to them every night, were never chosen, and are handed out unevenly.",
"Freedom as a language":"Gabriele suggests freedom is not where we start but something we grow into, like a first language we end up saying new things in.",
"The biscuit":"Ana\u2019s seven-year-old gives her last biscuit to her brother. The table tries to call that choice fake, and can\u2019t.",
"Moral luck":"Two drivers, the same choices, very different lives. A teacher\u2019s story leads Lena to the idea that freedom can be lent.",
"Children and fate":"Would we raise children differently if we were sure free will is an illusion? Nobody would, and the table asks what that means.",
"The library":"Lena\u2019s story runs the other way: nobody read to her, and a librarian who bent the rules changed her life.",
"Can freedom shrink?":"A listener asks whether freedom can be lost. Ana speaks about her father, and the table finds that being asked keeps it alive.",
"Owning it":"Ana wants a smaller freedom: standing behind what you did. Gabriele adds that it needs witnesses, and Lena that they must also forgive.",
"Other people\u2019s luck":"Gregory gathers the threads, and Lena sees that her luck was the librarian\u2019s choice. Other people\u2019s freedom is our luck.",
"What we take home":"One sentence each before the table ends."};
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
function mins(s){var p=String(s).trim().split(":");return +p[0]+(+p[1])/60}
function fmt(m){var s=Math.round(m*60);return Math.floor(s/60)+":"+String(s%60).padStart(2,"0")}
function now(){return mins(($("vTime").textContent||"0:00").split("/")[0])}
function isAnon(n){return n=="Anonymous"}
function read(){LN=[];CH=[];
 [].forEach.call(document.querySelectorAll("#rTx>li"),function(li,i){
  var out=li.classList.contains("out"),sm=li.querySelector(".who small"),p=li.querySelector("p");
  var tm=sm?sm.textContent:((li.textContent.match(/(\d+:\d\d)\s*$/)||li.textContent.match(/(\d+:\d\d)/)||[0,"0:00"])[1]);
  var nb=li.querySelector(".who b");LN.push({t:mins(tm),who:out?"":(li.dataset.cwho||""),name:nb?nb.textContent.trim():"",out:out,tx:out||!p?"":p.textContent});
  var h=li.querySelector(".cchd");if(h)CH.push({t:mins(h.querySelector("time").textContent),title:h.querySelector("b").textContent.replace(/'/g,"\u2019"),i:i})});
 if(CH.length>1&&/^arriving$/i.test(CH[0].title))CH.shift();
 if(!CH.length&&LN.length)CH.push({t:LN[0].t,title:"From the start",i:0});
 CH.forEach(function(c,k){c.end=k<CH.length-1?CH[k+1].t:DUR;c.iend=k<CH.length-1?CH[k+1].i:LN.length;
  var an=0;for(var j=c.i;j<c.iend;j++){var e=j<LN.length-1?LN[j+1].t:DUR;if(isAnon(LN[j].who)||LN[j].out)an+=e-LN[j].t}c.an=an})}
function note(c){var share=c.an/(c.end-c.t);
 if(mode=="a")return share>=.5?"Mostly captions: the main voice here is anonymous":"";
 if(mode=="c")return c.an>=.75?"About "+Math.max(1,Math.round(c.an))+" min of this chapter is left out":"";
 return ""}
function rows(){return CH.map(function(c,k){return '<li><button type="button" class="vsrow" data-t="'+c.t+'" data-k="'+k+'"><time>'+fmt(c.t)+'</time><span class="vsb"><b>'+esc(c.title)+'</b>'+(SUM[c.title]?'<span class="vss">'+esc(SUM[c.title])+'</span>':'')+'<small class="vsn">'+esc(note(c))+'</small></span><span class="vsd">'+Math.max(1,Math.round(c.end-c.t))+' min</span><span class="vsp"><i></i></span></button></li>'}).join("")}
function words(){var st=$("sumTxt");if(st&&/Tom said/.test(st.textContent))st.textContent=st.textContent.replace("Tom said the most important things that shaped him, like his parents reading to him,","One participant said the most important things that shaped them, like parents reading to them,");
 var rp=$("rPeople");if(rp&&/Left out of the transcript/.test(rp.textContent))[].forEach.call(rp.querySelectorAll("*"),function(x){if(!x.children.length&&/Left out of the transcript/.test(x.textContent))x.textContent=x.textContent.replace("Left out of the transcript","Left out")})}
function build(){read();words();var old=$("vsChap");if(old)old.remove();if(!CH.length)return;
 var d=document.createElement("div");d.id="vsChap";d.className="vsc";d.setAttribute("data-noi18n","");
 d.innerHTML='<label class="vsf"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="6.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M16 16l4.5 4.5" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg><input type="search" id="vsQ" placeholder="Find a moment" autocomplete="off" aria-label="Find a moment in this conversation"></label><ol class="vsl" id="vsList">'+rows()+'</ol><div id="vsRes" class="vsres" hidden></div>';
 $("vp-tx").insertBefore(d,$("cBar")||$("rTx"));
 $("vsQ").oninput=search;ticks();frame();window.__vs={CH:CH,LN:LN}}
function ticks(){[].forEach.call(document.querySelectorAll("#vProg .vstk"),function(x){x.remove()});
 CH.forEach(function(c){var s=document.createElement("span");s.className="vstk";s.style.left=(c.t/DUR*100)+"%";$("vProg").appendChild(s)})}
function search(){var q=$("vsQ").value.trim().toLowerCase(),res=$("vsRes"),list=$("vsList");
 if(q.length<2){res.hidden=true;list.hidden=false;return}
 var hits=LN.filter(function(l){return !l.out&&!(mode=="c"&&isAnon(l.who))&&l.tx.toLowerCase().indexOf(q)>=0}).slice(0,8);
 list.hidden=true;res.hidden=false;
 res.innerHTML=hits.length?'<ol class="vsl">'+hits.map(function(l){var i=l.tx.toLowerCase().indexOf(q),a=Math.max(0,i-60);a=a?l.tx.indexOf(" ",a)+1:0;var b=Math.min(l.tx.length,i+q.length+80);
   var sn=(a?"\u2026":"")+esc(l.tx.slice(a,i))+"<mark>"+esc(l.tx.slice(i,i+q.length))+"</mark>"+esc(l.tx.slice(i+q.length,b))+(b<l.tx.length?"\u2026":"");
   return '<li><button type="button" class="vsrow" data-t="'+l.t+'"><time>'+fmt(l.t)+'</time><span class="vsb"><span class="vsw">'+esc(l.name)+'</span><span class="vss">'+sn+'</span></span></button></li>'}).join("")+'</ol>':'<p class="vsempty">Nobody said that in this conversation.</p>'}
function seek(m){var pr=$("vProg"),b=pr.getBoundingClientRect();if(!b.width)return false;
 pr.onclick.call(pr,{clientX:b.left+b.width*Math.min(1,(m+.004)/DUR)});return true}
var PLAY='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l11-6.5z" fill="currentColor"/></svg>',PAUSE='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 5h3.5v14H7zM13.5 5H17v14h-3.5z" fill="currentColor"/></svg>';
var playing=false,ptm=null,pt=0,STEP=.02; /* the mock-up plays about five times faster than life */
function setPlay(on){playing=on;var b=$("vPlay");b.innerHTML=on?PAUSE:PLAY;b.setAttribute("aria-label",on?"Pause":"Play");clearInterval(ptm);
 if(on){pt=now();if(CH.length&&CH[0].t>0&&pt<.02)pt=CH[0].t; /* start where the conversation does */
  seek(pt);ptm=setInterval(function(){var n=now();if(Math.abs(n-pt)>.05)pt=n;pt=Math.min(DUR,pt+STEP);if(!seek(pt)||pt>=DUR)setPlay(false)},200)}}
function go(m){if(!seek(m))return;pt=m;if(!playing)setPlay(true);pt=m;seek(m);
 var r=$("vidBox").getBoundingClientRect(),top=(parseFloat(getComputedStyle(document.documentElement).getPropertyValue("--vs-top"))||0);
 if(r.top<top-4||r.bottom>innerHeight)scrollTo({top:scrollY+r.top-top-12,behavior:"smooth"})}
function mark(){var t=now(),on=$("vidBox").classList.contains("on");
 [].forEach.call(document.querySelectorAll("#vsList .vsrow"),function(b){var c=CH[+b.dataset.k];if(!c)return;var cur=on&&t>=c.t-.005&&t<c.end-.005;
  b.classList.toggle("cur",cur);b.querySelector(".vsp i").style.width=cur?((t-c.t)/(c.end-c.t)*100)+"%":"0"})}
var skipping=false,mine="";
/* captions and the speaking frame come from the hidden transcript, at the player's time */
function frame(){var on=$("vidBox").classList.contains("on"),t=now(),L=null,idx=-1;
 if(on)for(var j=0;j<LN.length;j++){if(LN[j].t<=t+.002){L=LN[j];idx=j}else break}
 var an=!!L&&(isAnon(L.who)||L.out);
 if(mode=="c"&&an&&!skipping){var nx=null;for(var k=idx+1;k<LN.length;k++)if(!LN[k].out&&!isAnon(LN[k].who)){nx=LN[k];break}
  if(nx){skipping=true;seek(nx.t);skipping=false;return}}
 var h=!L?"":L.out?"<span>A participant\u2019s words are left out</span>":"<b>"+esc(L.name)+"</b><span>"+esc(piece(L,idx,t))+"</span>";
 if($("vCap").innerHTML!=h){mine=h;$("vCap").innerHTML=h}
 document.body.classList.toggle("vs-anspk",!!L&&isAnon(L.who));
 [].forEach.call(document.querySelectorAll("#vGrid .vtile"),function(x){var n=x.querySelector(".vn");x.classList.toggle("spk",!!L&&!!n&&!x.classList.contains("out")&&n.textContent.trim().indexOf(L.name)==0)});
 mark()}
function cap(){frame()}
function piece(L,idx,t){if(!L.ps){var ss=L.tx.match(/[^.!?]+[.!?]+["\u2019']?\s*|[^.!?]+$/g)||[L.tx],ps=[],c="";
  ss.forEach(function(x){if(c&&(c+x).length>120){ps.push(c.trim());c=""}c+=x});if(c.trim())ps.push(c.trim());L.ps=ps}
 var end=idx<LN.length-1?LN[idx+1].t:DUR,tot=L.tx.length||1,f=Math.max(0,Math.min(.999,(t-L.t)/Math.max(.001,end-L.t))),acc=0;
 for(var i=0;i<L.ps.length;i++){acc+=L.ps[i].length/tot;if(f<acc)return L.ps[i]}return L.ps[L.ps.length-1]}
document.addEventListener("click",function(e){var r=e.target.closest&&e.target.closest("#vsChap .vsrow");if(r){go(+r.dataset.t);return}
 var a=e.target.closest&&e.target.closest("#vsAnon button");if(a){mode=a.dataset.an;[].forEach.call(a.parentNode.children,function(x){x.setAttribute("aria-pressed",x==a)});
  document.body.classList.remove("vs-an-a","vs-an-b","vs-an-c");document.body.classList.add("vs-an-"+mode);
  [].forEach.call(document.querySelectorAll("#vsList .vsrow"),function(b){b.querySelector(".vsn").textContent=note(CH[+b.dataset.k])});if($("vsQ"))search();cap()}});
/* the mock-up drives the player itself, so captions follow the words */
document.addEventListener("click",function(e){if(e.target.closest&&e.target.closest("#vBig,#vPlay")){e.stopPropagation();e.preventDefault();setPlay(!playing)}},true);
/* layout: video first, then the summary */
var vrec=$("vrec"),sum=vrec&&vrec.querySelector(".sum");if(sum){vrec.insertBefore($("vidBox"),sum);if($("vNone"))vrec.insertBefore($("vNone"),sum)}
var tab=$("vt-tx");if(tab)tab.innerHTML='<span data-noi18n>Chapters</span>';
var hd=document.querySelector(".vhd .vidm span");if(hd)hd.parentNode.parentNode.hidden=true;
function top(){var h=$("tch"),p=h&&getComputedStyle(h).position;document.documentElement.style.setProperty("--vs-top",((p=="sticky"||p=="fixed")?h.offsetHeight:0)+"px")}
top();addEventListener("resize",top);
/* on phones the captions sit under the faces, not over them */
var mq=matchMedia("(max-width:760px)");function capPlace(){if(mq.matches)$("vidBox").insertBefore($("vCap"),$("vidBox").querySelector(".vbar"));else $("vStage").insertBefore($("vCap"),$("vBig"))}
capPlace();(mq.addEventListener?mq.addEventListener("change",capPlace):mq.addListener(capPlace));
/* prototype switch */
var rs=$("roleSeg");if(rs){var l=document.createElement("label");l.innerHTML='Anonymous person <span class="pseg" id="vsAnon"><button type="button" data-an="a" aria-pressed="true">Words as captions</button><button type="button" data-an="b" aria-pressed="false">Voice, no face</button><button type="button" data-an="c" aria-pressed="false">Left out</button></span>';rs.closest("label").parentNode.appendChild(l)}
var tmr;new MutationObserver(function(){clearTimeout(tmr);tmr=setTimeout(build,30)}).observe($("rTx"),{childList:true});
[["vTime",1],["vCap",1],["vGrid",0]].forEach(function(o){new MutationObserver(frame).observe($(o[0]),{childList:true,characterData:!!o[1],subtree:!!o[1]})});
build();
})();
