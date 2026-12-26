/* tc-mail: confirm the account with the link in an email (Gabriele 2026-12-24).
   Only for people who signed up with email: Apple and Google addresses are already confirmed.
   localStorage "tc-mail" = {a: address, ok: 0|1}. Nothing there = nothing to confirm.
   Sign-up never waits for it. The first time they join a table, save a chair or host one, a line under the
   button asks for it; looking around and listening in stay open. Opening the link (another tab) clears it. */
window.tcMail=(function(){
 var K="tc-mail";
 function get(){try{return JSON.parse(localStorage.getItem(K))}catch(e){return null}}
 function put(o){try{o?localStorage.setItem(K,JSON.stringify(o)):localStorage.removeItem(K)}catch(e){}}
 var M={get:get,
  send:function(a){put({a:a,ok:0})},
  clear:function(){put(null)},
  confirm:function(){var m=get();if(m){m.ok=1;put(m)}},
  pending:function(){var m=get();return m&&m.a&&!m.ok?m.a:""},
  valid:function(a){return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(a)}};
 /* a likely typing mistake in the part after the @: the corrected address, or "" */
 var BIG={gmail:1,hotmail:1,outlook:1,yahoo:1,icloud:1},REAL={ymail:1,email:1,mail:1,fmail:1,gmx:1},ENDS=/^(con|cmo|ocm|comm|coom|comn|comin|vom|xom|cpm|som)$/;
 function near(a,b){ /* one letter wrong, missing, extra, or two swapped */
  if(Math.abs(a.length-b.length)>1)return false;var i=0;while(i<a.length&&a[i]===b[i])i++;
  return a.slice(i+1)===b.slice(i+1)||a.slice(i)===b.slice(i+1)||a.slice(i+1)===b.slice(i)||(a[i]===b[i+1]&&a[i+1]===b[i]&&a.slice(i+2)===b.slice(i+2))}
 M.fix=function(v){var k=v.lastIndexOf("@"),who=v.slice(0,k+1),d=v.slice(k+1).toLowerCase(),c=d.indexOf("."),n=d.slice(0,c),end=d.slice(c+1),m=n,e=end,b;
  if(!BIG[n]&&!REAL[n])for(b in BIG)if(near(n,b)){m=b;break}
  if(ENDS.test(e))e="com";
  if((m==="gmail"||m==="icloud")&&e!=="com")e="com";
  else if(BIG[m]&&(!/^(com|[a-z]{2}|com?\.[a-z]{2})$/.test(e)||/^(co|cm|om)$/.test(e)))e="com";
  return m+"."+e===d?"":who+m+"."+e};
 var D={"Did you mean":["Volevi dire","¿Querías decir"],"Yes, use it":["Sì, usa questo","Sí, usar esta"],"No, keep mine":["No, tieni il mio","No, dejar la mía"],
  "Open the link we sent to":["Apri il link che abbiamo mandato a","Abre el enlace que enviamos a"],"Send it again":["Mandalo di nuovo","Enviarlo otra vez"],
  "Sent. Look in your spam folder too.":["Inviato. Guarda anche nello spam.","Enviado. Mira también en el correo no deseado."],"Wrong address?":["Indirizzo sbagliato?","¿Dirección equivocada?"],
  "Your email":["La tua email","Tu correo"],"Send the link":["Manda il link","Enviar el enlace"],"This doesn't look like an email address.":["Non sembra un indirizzo email.","No parece una dirección de correo."],
  "Your email is confirmed. Go ahead.":["La tua email è confermata. Puoi continuare.","Tu correo está confirmado. Puedes continuar."]};
 function t(s){var i={it:0,es:1}[(window.TCI18N&&TCI18N.lang)||"en"];return i==null||!D[s]?s:D[s][i]}
 function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}

 /* what needs a confirmed address: join, save a chair, accept an invite, host */
 var ASK='.jbtn[data-id]:not(.on),[data-save]:not(.done):not(.e-ok),.nsave,#create,[data-act="join"],.acts2 [data-act="save"],[data-act="accept"],[data-chair="1"],a[href*="ask=join"],button.join,.card .btns .join,#ljoin,#tclb [data-lb="join"],a[href*="timecapsule-live-table.html"]:not([href*="listen"]):not([href*="as=host"])';
 var WAIT="[data-wait]";
 /* where the line goes: inside the card or block of the button; anything else gets a strip at the bottom */
 function place(b){
  var x=b.closest(".tb .do")||b.closest(".acts2");if(x)return [x,"afterend"];
  if(b.id==="ljoin")return [b.closest(".lrow")||b.closest(".lbtns"),"afterend"];
  if(b.id==="create")return b.closest(".hb-foot")?[b,"beforebegin"]:[b.closest(".acts")||b,"afterend"];
  return null}
 function draw(el){var a=M.pending();
  el.innerHTML=a?'<p>'+t("Open the link we sent to")+' <b data-noi18n>'+esc(a)+'</b>.</p><span class="lk"><button type="button" data-tcm="again">'+t("Send it again")+'</button><button type="button" data-tcm="edit">'+t("Wrong address?")+'</button></span><span class="pr">Prototype: <button type="button" data-tcm="skip">Skip this</button><a href="'+AUTH+'#mail" target="_blank" rel="opener">See the email</a></span>'
   :'<p class="ok">'+t("Your email is confirmed. Go ahead.")+'</p>'}
 var AUTH="../auth/timecapsule-signin.html";if(/\/(help\/live-pages|invite\/pages)\//.test(location.pathname))AUTH="../"+AUTH;
 function show(b){
  document.querySelectorAll(".tcmail").forEach(function(e){e.remove()});
  var el=document.createElement("div"),p=place(b);el.className="tcmail"+(p?"":" strip");el._for=b;el.setAttribute("role","status");
  if(p){p[0].insertAdjacentElement(p[1],el);var o=getComputedStyle(p[0]).order;if(o!=="0")el.style.order=o}else document.body.appendChild(el);
  draw(el);
  if(p){var r=el.getBoundingClientRect(),low=innerHeight-(innerWidth<901?110:20);if(r.bottom>low)window.scrollBy({top:r.bottom-low,behavior:"smooth"})}}
 /* "Did you mean ...?" in place of the error line; done(address) runs with the choice */
 M.ask=function(box,v,done){var f=M.fix(v);if(!f)return false;box.hidden=false;
  box.innerHTML='<span class="dym">'+t("Did you mean")+' <b data-noi18n>'+esc(f)+'</b>?<span><button type="button">'+t("Yes, use it")+'</button><button type="button">'+t("No, keep mine")+'</button></span></span>';
  var b=box.querySelectorAll("button");b[0].onclick=function(e){e.stopPropagation();done(f)};b[1].onclick=function(e){e.stopPropagation();done(v)};b[0].focus();return true};
 M.show=show;
 addEventListener("click",function(e){if(!e.target.closest)return;
  var k=e.target.closest("[data-tcm]");
  if(k){e.preventDefault();e.stopPropagation();var el=k.closest(".tcmail"),w=k.dataset.tcm;
   /* only while this is a prototype: confirmed without the email, and the button they tapped goes on */
   if(w==="skip"){var go=el._for;M.confirm();if(go&&go.isConnected){el.remove();go.click()}else draw(el);return}
   if(w==="again"){k.outerHTML='<span class="sent">'+t("Sent. Look in your spam folder too.")+'</span>'}
   if(w==="edit"){el.innerHTML='<form novalidate><input type="email" inputmode="email" autocomplete="email" aria-label="'+t("Your email")+'" value="'+esc(M.pending())+'"><button type="submit">'+t("Send the link")+'</button><small class="er" hidden>'+t("This doesn't look like an email address.")+'</small></form>';
    var f=el.querySelector("form"),i=f.querySelector("input");i.focus();
    f.addEventListener("submit",function(ev){ev.preventDefault();ev.stopPropagation();var v=i.value.trim();var er=f.querySelector(".er");if(!M.valid(v)){er.textContent=t("This doesn't look like an email address.");er.hidden=false;i.focus();return}
     var ok=function(a){M.send(a);draw(el)};if(!M.ask(er,v,ok))ok(v)})}
   return}
  /* the strip at the bottom goes away with the next tap anywhere else */
  if(!e.target.closest(".tcmail"))document.querySelectorAll(".tcmail.strip").forEach(function(x){x.remove()});
  if(!M.pending())return;
  var b=e.target.closest(ASK);if(!b||b.disabled||b.matches(WAIT))return;
  if(/wait/i.test(b.textContent))return; /* the waitlist takes no chair */
  e.preventDefault();e.stopImmediatePropagation();show(b)},true);
 function again(){document.querySelectorAll(".tcmail").forEach(function(el){if(!M.pending())draw(el)})}
 addEventListener("storage",function(e){if(e.key===K)again()});addEventListener("pageshow",again);
 document.addEventListener("visibilitychange",again);
 /* arriving from sign-up at the table picked on the home page: the line is already there */
 addEventListener("load",function(){if(!/[#&]ask=mail\b/.test(location.hash))return;
  try{history.replaceState(null,"",location.hash.replace(/&?ask=mail\b/,""))}catch(e){}
  var b=document.querySelector('.acts2 [data-act="join"],.acts2 [data-act="save"]');if(b&&M.pending())show(b)});
 return M})();
