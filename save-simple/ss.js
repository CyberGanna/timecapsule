(function(){
var m=(location.hash.match(/lang=([a-z]{2})/)||[])[1],I=m=="it"?0:m=="es"?1:null;
function t(en,o){return I==null?en:(o[I]||en)}
var T={qai:t("Question left open \u00b7 found by AI, you can reword it in the conversation",["Domanda rimasta aperta \u00b7 trovata dall'IA, puoi riformularla nella conversazione","Pregunta abierta \u00b7 encontrada por la IA, puedes reformularla en la conversaci\u00f3n"]),video:t("Video",["Video","V\u00eddeo"]),people:t("People",["Persone","Personas"]),
 ch:t("chapters",["capitoli","cap\u00edtulos"]),see:t("See chapters",["Vedi i capitoli","Ver cap\u00edtulos"]),hide:t("Hide chapters",["Nascondi i capitoli","Ocultar cap\u00edtulos"]),
 seven:t("Anyone who hasn't chosen within 7 days is saved as Anonymous.",["Chi non sceglie entro 7 giorni viene salvato come Anonimo.","Quien no elija en 7 d\u00edas se guarda como An\u00f3nimo."]),
 notes:t("Table notes are shared with the conversation. Your own notes stay private.",["Le note del tavolo sono condivise con la conversazione. Le tue note restano private.","Las notas de la mesa se comparten con la conversaci\u00f3n. Tus notas siguen siendo privadas."])};
function build(){var f=document.getElementById("hForm");if(!f||f.dataset.ss)return;var secs=f.querySelectorAll(":scope>.sec");if(secs.length<4)return;
 f.dataset.ss="1";f.classList.add("ss");var s1=secs[0],st=s1.querySelector(".status"),hint=s1.querySelector(":scope>.hint");
 s1.querySelector("h2").textContent=T.video;
 var b=document.createElement("button");b.type="button";b.className="ssch";b.setAttribute("aria-expanded","false");
 b.innerHTML='<span class="sssum"></span><em></em><svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M6 9l6 6 6-6"/></svg>';
 s1.insertBefore(b,s1.querySelector("h2").nextSibling);
 b.onclick=function(){var o=f.classList.toggle("ssopen");b.setAttribute("aria-expanded",o);sum()};
 var ps=document.createElement("div");ps.className="sec";ps.innerHTML="<h2>"+T.people+"</h2>";
 if(st)ps.appendChild(st);if(hint){hint.textContent=T.seven;ps.appendChild(hint)}
 f.insertBefore(ps,secs[1]);secs[1].classList.add("ssgone");
 var nh=secs[2].querySelector(":scope>.hint");if(nh)nh.textContent=T.notes;
 [].forEach.call(f.querySelectorAll("label.chk small"),function(sm){if(/^Question left open$/.test(sm.textContent.trim()))sm.textContent=T.qai});
 sum()}
function sum(){var f=document.getElementById("hForm");if(!f||!f.dataset.ss)return;var b=f.querySelector(".ssch");if(!b)return;
 var n=f.querySelectorAll(".tcch li").length,lead=document.querySelector("#hHead .lead"),d=lead&&(lead.textContent.match(/\d+\s*min/)||[])[0];
 b.hidden=!n;b.querySelector(".sssum").textContent=(d?d+" \u00b7 ":"")+n+" "+T.ch;
 b.querySelector("em").textContent=f.classList.contains("ssopen")?T.hide:T.see}
function run(){build();sum()}
if(document.readyState=="loading")document.addEventListener("DOMContentLoaded",run);else run();
setTimeout(run,700);setTimeout(run,2000);
document.addEventListener("click",function(){setTimeout(run,60)},true);
window.addEventListener("hashchange",function(){setTimeout(run,60)});
})();
