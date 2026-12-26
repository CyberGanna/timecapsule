/* tc-appear-sheet: on phones, "Change" on a saved conversation opens the appear choice as a bottom sheet.
   The same panel as on desktop, restyled: nothing about what is saved changes. */
(function(){
var panel=document.getElementById("mePanel"),chg=document.getElementById("mlChg"),done=document.getElementById("meDone");
if(!panel||!chg||!done)return;
var mq=window.matchMedia("(max-width:640px)"),via=false;
var L=(window.TCI18N&&TCI18N.lang)||"en",I={it:0,es:1}[L];
function t(en,o){return I==null?en:(o[I]||en)}
var scrim=document.createElement("div");scrim.className="mescrim";scrim.hidden=true;document.body.appendChild(scrim);
var hd=document.createElement("div");hd.className="mesh-hd";hd.setAttribute("data-noi18n","");
hd.innerHTML='<button type="button" aria-label="'+t("Back",["Indietro","Atrás"])+'"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg></button><b>'+t("Leave something out",["Lascia fuori qualcosa","Dejar algo fuera"])+'</b>';
panel.insertBefore(hd,panel.firstChild);
var p=panel.querySelector("#mineBox>p");if(p)p.setAttribute("data-sub",t("Only this Conversation changes. You can change it again anytime.",["Cambia solo questa Conversazione. Puoi cambiarlo di nuovo quando vuoi.","Solo cambia esta Conversación. Puedes volver a cambiarlo cuando quieras."]));
var DESC={"in":t("Your name is on your words, and you are in the video.",["Il tuo nome è sulle tue parole e sei nel video.","Tu nombre aparece en tus palabras y sales en el vídeo."]),
 anon:t("Your words stay, without your name. Your face and voice are left out of the video.",["Le tue parole restano, senza il tuo nome. Il tuo volto e la tua voce restano fuori dal video.","Tus palabras se quedan, sin tu nombre. Tu cara y tu voz quedan fuera del vídeo."])};
panel.querySelectorAll("[data-mine]").forEach(function(b){var d=DESC[b.getAttribute("data-mine")];if(d)b.setAttribute("data-desc",d)});
function rb(){return panel.querySelector(".rmbox")}
function sync(){
  if(panel.hidden)via=false;
  var on=mq.matches&&via&&!panel.hidden,was=panel.classList.contains("mesheet"),r=rb();
  panel.classList.toggle("mesheet",on);scrim.hidden=!on;document.documentElement.classList.toggle("mesheet-on",on);
  var s2=!!(on&&r&&!r.hidden);if(s2!==panel.classList.contains("step2")){panel.classList.toggle("step2",s2);panel.scrollTop=0}
  if(on&&!was)panel.scrollTop=0;
}
chg.addEventListener("click",function(){via=true},true);
chg.addEventListener("click",function(){setTimeout(sync,0)});
new MutationObserver(sync).observe(panel,{attributes:true,attributeFilter:["hidden"],subtree:true});
if(mq.addEventListener)mq.addEventListener("change",sync);
scrim.addEventListener("click",function(){done.click()});
hd.querySelector("button").addEventListener("click",function(){var r=rb();if(r)r.hidden=true;sync()});
document.addEventListener("keydown",function(e){if(e.key==="Escape"&&panel.classList.contains("mesheet"))done.click()});
})();
