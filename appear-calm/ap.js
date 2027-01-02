/* appear-calm (2027-01-02): the "how you appear" section of a saved conversation, redesigned as three
   clear choices (As myself, Anonymous, Not in it) in one calm card, the same on desktop and phone.
   It drives the page's own controls (#mePanel, hidden), so what is saved does not change. */
(function(){
var $=function(i){return document.getElementById(i)};
var line=$("mineLine"),panel=$("mePanel"),chg=$("mlChg"),done=$("meDone"),rec=$("rmRec");
if(!line||!panel||!chg||!done||!rec)return;
var L=(window.TCI18N&&TCI18N.lang)||"en",I={it:0,es:1}[L];
function t(en,o){return I==null?en:(o[I]||en)}
var T={
 in1:t("You appear as yourself",["Appari con il tuo nome","Apareces con tu nombre"]),
 an1:t("You appear as Anonymous",["Appari come Anonimo","Apareces como An\u00f3nimo"]),
 out1:t("You are not in this conversation",["Non sei in questa conversazione","No est\u00e1s en esta conversaci\u00f3n"]),
 priv:t("Privacy",["Privacy","Privacidad"]),
 ask1:t("Choose how you appear",["Scegli come appari","Elige c\u00f3mo apareces"]),
 m1:t("moment left out",["momento escluso","momento fuera"]),mN:t("moments left out",["momenti esclusi","momentos fuera"]),
 chg:t("Change",["Cambia","Cambiar"]),
 h:t("How you appear in this conversation",["Come appari in questa conversazione","C\u00f3mo apareces en esta conversaci\u00f3n"]),
 sub:t("Only this conversation changes. You can change it anytime.",["Cambia solo questa conversazione. Puoi cambiarlo quando vuoi.","Solo cambia esta conversaci\u00f3n. Puedes cambiarlo cuando quieras."]),
 inL:t("As myself",["Con il mio nome","Con mi nombre"]),inD:t("Your name and your face, in the video.",["Il tuo nome e il tuo volto, nel video.","Tu nombre y tu rostro, en el v\u00eddeo."]),
 anL:t("Anonymous",["Anonimo","An\u00f3nimo"]),anD:t("Your voice stays, without your name or your face.",["La tua voce resta, senza il tuo nome n\u00e9 il tuo volto.","Tu voz sigue, sin tu nombre ni tu rostro."]),
 outL:t("Not in it",["Non ci sono","No estoy"]),outD:t("Your face and your voice leave the video.",["Il tuo volto e la tua voce escono dal video.","Tu rostro y tu voz salen del v\u00eddeo."]),
 one:t("Edit my words",["Modifica le mie parole","Editar mis palabras"]),
 oneS:t("The video skips what you leave out.",["Il video salta ci\u00f2 che escludi.","El v\u00eddeo salta lo que dejas fuera."]),
 rm:t("Leave out",["Escludi","Dejar fuera"]),undo:t("Undo",["Annulla","Deshacer"]),
 done:t("Done",["Fatto","Listo"]),saved:t("Saved",["Salvato","Guardado"]),
 ph:t("Before you take your words away",["Prima di togliere le tue parole","Antes de quitar tus palabras"]),
 p1:t("Someone answered you. Someone may have changed their mind because of you.",["Qualcuno ti ha risposto. Qualcuno forse ha cambiato idea grazie a te.","Alguien te respondi\u00f3. Alguien quiz\u00e1 cambi\u00f3 de idea gracias a ti."]),
 p2:t("Without your words, the thread breaks where you stood.",["Senza le tue parole, il filo si spezza dove eri tu.","Sin tus palabras, el hilo se rompe donde estabas t\u00fa."]),
 p3:t("To you it sounds worse than it is, like your own recorded voice. Sorry to insist :)",["A te suona sempre peggio che agli altri, come la tua voce registrata. Scusa se insistiamo :)","A ti siempre te suena peor que a los dem\u00e1s, como tu propia voz grabada. Perdona que insistamos :)"]),
 ps:t("Sorry to insist :) We only do it out of love for a good conversation. The choice is always yours.",["Scusa se insistiamo :) Lo facciamo solo per amore di una bella conversazione. La scelta resta sempre tua.","Perdona que insistamos :) Lo hacemos solo por amor a una buena conversaci\u00f3n. La decisi\u00f3n siempre es tuya."]),
 pn:t("Never sold. Never used to train AI.",["Mai venduto. Mai usato per addestrare l'IA.","Nunca se vende. Nunca se usa para entrenar IA."]),
 pa:t("If you would rather not be seen, choose Anonymous above. Your voice stays, without your name or your face.",["Se preferisci non essere visto, scegli Anonimo qui sopra. La tua voce resta, senza il tuo nome n\u00e9 il tuo volto.","Si prefieres que no te vean, elige An\u00f3nimo arriba. Tu voz sigue, sin tu nombre ni tu rostro."]),
 dk:t("Rather leave out just a part?",["Preferisci escludere solo una parte?","\u00bfPrefieres dejar fuera solo una parte?"]),
 see:t("Edit my words",["Modifica le mie parole","Editar mis palabras"]),
 pa2:t("Or choose Anonymous above: your voice stays, without your name or your face.",["Oppure scegli Anonimo qui sopra: la tua voce resta, senza il tuo nome n\u00e9 il tuo volto.","O elige An\u00f3nimo arriba: tu voz sigue, sin tu nombre ni tu rostro."]),
 keep:t("Stay in the conversation",["Resta nella conversazione","Quedarme en la conversaci\u00f3n"]),
 stay:t("Stay as Anonymous",["Resta come Anonimo","Seguir como An\u00f3nimo"]),
 go:t("Remove all my words",["Togli tutte le mie parole","Quitar todas mis palabras"]),
 pw:t("If you remove them, the video skips those moments.",["Se le togli, il video salta quei momenti.","Si las quitas, el v\u00eddeo salta esos momentos."])
};
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
var S='fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"';
var IC={
 "in":'<svg viewBox="0 0 24 24" aria-hidden="true" '+S+'><circle cx="12" cy="8.5" r="3.6"/><path d="M4.8 20c.9-3.6 3.8-5.6 7.2-5.6s6.3 2 7.2 5.6"/></svg>',
 anon:'<svg viewBox="0 0 24 24" aria-hidden="true" '+S+'><rect x="9" y="3.5" width="6" height="10.5" rx="3"/><path d="M5.8 11.5a6.2 6.2 0 0 0 12.4 0M12 17.7V21"/></svg>',
 out:'<svg viewBox="0 0 24 24" aria-hidden="true" '+S+' stroke-dasharray="2.6 3.2"><circle cx="12" cy="12" r="8.2"/></svg>'};
var box=document.createElement("section");box.id="apx";box.className="apx";box.setAttribute("data-noi18n","");line.parentNode.insertBefore(box,line);
var listOpen=false,plea=false,flash=false,TM={};
function state(){var tx=($("mlTx")||{}).textContent||"";if(/words are left out/i.test(tx)||/All your words/.test(($("mineHint")||{}).textContent||"")&&!panel.querySelector('[data-mine][aria-pressed="true"]'))return "out";
 var p=panel.querySelector('[data-mine][aria-pressed="true"]');return p?p.dataset.mine:""}
function times(){[].forEach.call(document.querySelectorAll("#rTx>li"),function(li){var p=li.querySelector("p"),sm=li.querySelector(".who small");if(p&&sm)TM[p.textContent.trim()]=sm.textContent.trim()})}
function passages(){var one=rec.querySelector('[data-rm="one"]'),ls=rec.querySelector(".rmlist");if(!one||!ls||!one.onclick)return[];
 if(!ls.hidden)one.onclick();one.onclick();
 return [].map.call(ls.querySelectorAll("li"),function(li){var b=li.querySelector("[data-rml]");return{tx:b.getAttribute("data-rml"),on:b.getAttribute("aria-pressed")=="true"}})}
function toggle(tx){var ls=rec.querySelector(".rmlist");[].some.call(ls.querySelectorAll("[data-rml]"),function(b){if(b.getAttribute("data-rml")==tx){b.onclick();return true}})}
function draw(){
 var hid=line.hidden&&panel.hidden;box.hidden=hid;if(hid)return;
 var st=state(),open=!panel.hidden;times();
 if(st=="out"){listOpen=false;plea=false}
 if(!open){listOpen=false;plea=false;
  var ps=st=="out"?[]:passages(),n=ps.filter(function(x){return x.on}).length;
  box.className="apx";LS=st;LN=n;LF=flash;
  box.innerHTML='<p class="apl"><span class="api">'+IC[st||"in"]+'</span><span class="apt">'+(st=="in"?T.in1:st=="anon"?T.an1:st=="out"?T.out1:T.ask1)+(n?'<small> \u00b7 '+n+' '+(n==1?T.m1:T.mN)+'</small>':'')+'</span><button type="button" class="apc" data-ap="open">'+T.chg+'</button>'+(flash?'<span class="aps">'+T.saved+'</span>':'')+'</p>';
  flash=false;side();return}
 var ps=st=="out"?[]:passages(),n=ps.filter(function(x){return x.on}).length;
 function opt(k,l,d){var on=(plea&&k=="out")||(!plea&&st==k);return '<button type="button" class="apo'+(on?" on":"")+'" role="radio" aria-checked="'+on+'" data-ap="pick" data-k="'+k+'"><span class="api">'+IC[k]+'</span><span class="apw"><b>'+l+'</b><small>'+d+'</small></span><i class="apr"></i></button>'}
 var h='<div class="aph"><b>'+T.h+'</b><small>'+T.sub+'</small></div><div class="apos" role="radiogroup" aria-label="'+esc(T.h)+'">'+opt("in",T.inL,T.inD)+opt("anon",T.anL,T.anD)+opt("out",T.outL,T.outD)+'</div>';
 if(plea)h+='<div class="app"><b>'+T.ph+'</b><p>'+T.p1+'</p><p class="apk">'+T.p2+'</p><p>'+T.p3+'</p>'+'<p class="apa apd">'+T.dk+' <button type="button" class="apsee" data-ap="words">'+T.see+'</button></p>'+
  '<p class="apa apn"><svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="10.5" width="14" height="9.5" rx="2.2"/><path d="M8.5 10.5V8a3.5 3.5 0 0 1 7 0v2.5"/></svg><span>'+T.pn+'</span></p>'+
  '<div class="apacts"><button type="button" class="apkeep" data-ap="keep">'+T.keep+'</button>'+'<button type="button" class="apstay" data-ap="go">'+T.go+'</button></div></div>';
 else{
  if(st!="out"&&ps.length)h+='<button type="button" class="apone" data-ap="list" aria-expanded="'+listOpen+'"><span>'+T.one+(n?' \u00b7 '+n:'')+'</span><svg viewBox="0 0 24 24" aria-hidden="true" '+S+'><path d="M6 9l6 6 6-6"/></svg></button>';
  if(listOpen)h+='<p class="apa apls">'+T.oneS+'</p><ul class="aplist">'+ps.map(function(x,i){return '<li class="'+(x.on?"off":"")+'">'+(TM[x.tx]?'<time>'+TM[x.tx]+'</time>':'<time></time>')+'<q>'+esc(x.tx)+'</q><button type="button" data-ap="rm" data-i="'+i+'">'+(x.on?T.undo:T.rm)+'</button></li>'}).join("")+'</ul>';
  h+='<div class="apf"><button type="button" class="apdone" data-ap="done">'+T.done+'</button></div>'}
 LS=plea?"out":st;LN=n;LF=false;box.className="apx open";var sc=box.querySelector(".aplist"),y=sc?sc.scrollTop:0;box.innerHTML=h;if(y&&box.querySelector(".aplist"))box.querySelector(".aplist").scrollTop=y;box._ps=ps;side()}
var LS="",LN=0,LF=false,sd=null;
function side(){var nx=$("nxSide"),wide=nx&&nx.offsetParent&&nx.parentNode.classList.contains("nxwide")&&getComputedStyle(nx).position=="absolute"&&!box.hidden;
 if(!wide){if(sd){sd.remove();sd=null}box.classList.remove("apside");return}
 if(!sd||sd.parentNode!=nx.parentNode){if(sd)sd.remove();sd=document.createElement("aside");sd.id="apxSide";sd.setAttribute("data-noi18n","");nx.parentNode.appendChild(sd);
  sd.addEventListener("click",function(e){if(!e.target.closest("[data-aps]"))return;if(panel.hidden)chg.click();setTimeout(function(){draw();box.scrollIntoView({behavior:"smooth",block:"center"})},0)})}
 box.classList.add("apside");
 sd.style.top=(nx.offsetTop+nx.offsetHeight+12)+"px";sd.style.left=nx.offsetLeft+"px";sd.style.width=nx.offsetWidth+"px";
 var h='<p class="apsl">'+T.priv+'</p><p class="apsr"><span class="api">'+IC[LS||"in"]+'</span><span class="apt">'+(LS=="in"?T.in1:LS=="anon"?T.an1:LS=="out"?T.out1:T.ask1)+(LN?'<small> \u00b7 '+LN+' '+(LN==1?T.m1:T.mN)+'</small>':'')+'</span></p><button type="button" class="apc" data-aps="open">'+T.chg+'</button>'+(LF?'<span class="aps">'+T.saved+'</span>':'');
 if(sd._h!=h){sd.innerHTML=h;sd._h=h}}
addEventListener("resize",function(){side()});
document.addEventListener("click",function(){setTimeout(side,80);setTimeout(side,400)});
function pick(k){var st=state();
 if(k=="out"){if(st!="out"){plea=true;listOpen=false}draw();return}
 plea=false;if(st=="out"){var u=rec.querySelector("[data-rmundo]");if(u&&u.onclick)u.onclick()}
 var b=panel.querySelector('[data-mine="'+k+'"]');if(b)b.click();draw()}
box.addEventListener("click",function(e){var x=e.target.closest("[data-ap]");if(!x)return;var a=x.dataset.ap;
 if(a=="open"){chg.click();setTimeout(function(){draw();var r=box.getBoundingClientRect();if(r.bottom>innerHeight-80)scrollBy({top:Math.min(r.top-90,r.bottom-innerHeight+100),behavior:"smooth"})},0)}
 else if(a=="done"){flash=true;done.click();setTimeout(draw,0)}
 else if(a=="pick")pick(x.dataset.k);
 else if(a=="keep"){plea=false;draw()}
 else if(a=="words"){plea=false;listOpen=true;draw();var l=box.querySelector(".aplist");if(l){var r=l.getBoundingClientRect();if(r.bottom>innerHeight-70)scrollBy({top:Math.min(r.top-120,r.bottom-innerHeight+110),behavior:"smooth"})}}
 else if(a=="stay"){pick("anon")}
 else if(a=="go"){plea=false;var all=rec.querySelector('[data-rm="all"]');if(all&&all.onclick)all.onclick();draw()}
 else if(a=="list"){listOpen=!listOpen;draw()}
 else if(a=="rm"){var p=box._ps[+x.dataset.i];if(p){toggle(p.tx);draw()}}});
var tm,busy=false;function later(){if(busy)return;clearTimeout(tm);tm=setTimeout(function(){busy=true;try{draw()}finally{setTimeout(function(){busy=false},0)}},40)}
new MutationObserver(later).observe(line,{attributes:true,childList:true,subtree:true,characterData:true});
new MutationObserver(later).observe(panel,{attributes:true,attributeFilter:["hidden","aria-pressed"],subtree:true});
var rs=$("roleSeg");if(rs)rs.addEventListener("click",function(){setTimeout(draw,150)});
setTimeout(draw,120);
})();
