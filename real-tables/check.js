/* Host a table: keep test tables off the Tables page (2026-12-23).
   - tcQCheck(text) → "" (fine), "test", "short" or "rude". Simple rules, on purpose: when unsure it says fine.
     The insults part is a stand-in: the real product reads the whole question with a small AI model on the server.
   - Host a table and the Edit table pop-up ask for another question when it is not fine.
   - "Open a practice table": a live table only the host can see.
   - One live table at a time: Host it now with one already open offers to go back in. */
(function(){
  var D=window.TCI18N_DICT||{},N={
    "Just trying it out?":["Vuoi solo provare?","¿Solo quieres probar?"],
    "Open a practice table":["Apri un tavolo di prova","Abre una mesa de prueba"],
    "This looks like a test. Write a question people can talk about, or open a practice table only you can see.":["Sembra una prova. Scrivi una domanda di cui si possa parlare, oppure apri un tavolo di prova che vedi solo tu.","Parece una prueba. Escribe una pregunta de la que se pueda hablar, o abre una mesa de prueba que solo ves tú."],
    "Say a little more, so people know what you'd like to talk about.":["Aggiungi qualcosa, così le persone sanno di cosa vuoi parlare.","Cuenta un poco más, para que la gente sepa de qué quieres hablar."],
    "Please say it in a kinder way.":["Dillo in modo più gentile.","Dilo de una forma más amable."],
    "You already have a table open:":["Hai già un tavolo aperto:","Ya tienes una mesa abierta:"],
    "Go back in":["Rientra","Volver a entrar"],
    "End it and host this one":["Chiudilo e ospita questo","Ciérrala y organiza esta"]};
  for(var k in N)if(!(k in D))D[k]=N[k].concat([k]);
  function T(s){try{return window.TCI18N&&TCI18N.t?TCI18N.t(s):s}catch(e){return s}}

  var TEST=/^(test\w{0,3}|testing|prova|prove|prueba|probando|asd\w*|qwe\w*|foo|bar|abc\w*|blah?|bla|hello|hi|hey|ciao|hola|xxx+|aaa+|lorem|ipsum|\d+)$/,
      FILL=/^(a|an|the|this|is|it|my|just|only|first|table|room|again|and|for|me|ok|please|un|una|il|di|la|el|de|es|questo|questa|esta|esto|tavolo|mesa|solo)$/,
      BAD="(?:idiots?|morons?|stupid|losers?|assholes?|bitch(?:es)?|bastards?|idiota|idioti|stronz[oi]|cretin[oi]|imbecille?s?|gilipollas)",
      RUDE=[new RegExp("\\b(?:you|u|you're|youre|you are|they are|sei|siete|eres|sois)(?: (?:are|all|a|an|so|such|just|un|una|unos|really|fucking))* "+BAD+"\\b"),
            new RegExp("^(?:fucking |stupid )?"+BAD+"$"),/\bfuck (?:you|off|u)\b/,/\b(?:vaffanculo|fanculo|vete a la mierda)\b/];
  function mash(w){
    if(w.length<4||/[0-9]/.test(w))return false;
    if(/^([a-z]{1,4})\1+[a-z]{0,2}$/.test(w)&&w.length>=6)return true;           /* asdasd, hahaha */
    if(/(?:asdf|sdfg|dfgh|fghj|ghjk|hjkl|qwer|wert|zxcv|xcvb|cvbn|vbnm)/.test(w)&&w.length<=10)return true;
    return !/[aeiouy]/.test(w)||/[bcdfghjklmnpqrstvwxz]{6,}/.test(w)}
  window.tcQCheck=function(q){
    var s=String(q||"").toLowerCase().replace(/[’]/g,"'"),p=s.normalize?s.normalize("NFD").replace(/[\u0300-\u036f]/g,""):s;
    if(/[^\u0000-\u024f\u2000-\u206f\u20a0-\u20cf]/.test(p.replace(/[\u{1F000}-\u{1FFFF}\u2600-\u27BF\uFE0F]/gu,"")))return "";   /* other alphabets: these rules can't judge */
    p=p.replace(/[^a-z0-9' ]+/g," ").replace(/\s+/g," ").trim();
    var w=p?p.split(" "):[];if(!w.length)return "test";
    for(var i=0;i<RUDE.length;i++)if(RUDE[i].test(p))return "rude";
    var t=w.filter(function(x){return TEST.test(x)}).length,f=w.filter(function(x){return FILL.test(x)}).length,m=w.filter(mash).length;
    if(t&&t+f===w.length)return "test";
    if(m&&m*2>=w.length)return "test";
    if(w.filter(function(x,i){return w.indexOf(x)===i}).length<2)return "short";
    return ""};
  var SAY={test:"This looks like a test. Write a question people can talk about, or open a practice table only you can see.",short:"Say a little more, so people know what you'd like to talk about.",rude:"Please say it in a kinder way."};

  function mk(tag,cls,txt){var e=document.createElement(tag);if(cls)e.className=cls;if(txt!=null)e.textContent=txt;e.setAttribute("data-noi18n","");return e}
  function practice(){location.href="../../live-table/timecapsule-live-table.html#as=host&practice=1&tbd="+
    btoa(unescape(encodeURIComponent(JSON.stringify({id:0,title:T("Practice table"),theme:"Philosophy",host:"Gabriele",country:"",seats:6,people:[],talk:null,live:1,at:0,pic:null,"in":1})))).replace(/\+/g,"-").replace(/\//g,"_").replace(/=+$/,"")}
  function clear(root){[].forEach.call(root.querySelectorAll(".tc-qc"),function(n){n.remove()})}
  function tell(block,text,btns){clear(document);var b=mk("div","tc-qc");b.setAttribute("role","alert");b.appendChild(mk("p","",text));
    if(btns&&btns.length){var r=mk("div","tc-qcb");btns.forEach(function(x){var n=mk("button","",x[0]);n.type="button";n.onclick=x[1];r.appendChild(n)});b.appendChild(r)}
    if(block.matches("textarea,input"))block.insertAdjacentElement("afterend",b);else block.appendChild(b);b.scrollIntoView({block:"nearest"})}
  function open(){try{var s=JSON.parse(sessionStorage.getItem("tc-mylive")||"null");return s&&!s.end&&s.q&&!(s.left&&Date.now()-s.left>6e5)?s:null}catch(e){return null}}

  document.addEventListener("click",function(e){
    var c=e.target.closest&&e.target.closest("#create"),sv=e.target.closest&&e.target.closest("#te-save"),q=document.getElementById(sv?"te-q":"ntq");
    if(!(c||sv)||!q)return;
    var block=q.closest(".hb-q,.eb-b")||q,kind=tcQCheck(q.value);
    if(kind&&!q.readOnly&&!q.disabled){e.preventDefault();e.stopImmediatePropagation();
      tell(block,T(SAY[kind]),kind==="test"&&c?[[T("Open a practice table"),practice]]:null);q.focus({preventScroll:true});return}
    var s=open(),now=document.querySelector('#cpage [data-nw="now"]');
    if(c&&s&&now&&now.getAttribute("aria-pressed")==="true"&&window.tcLiveDest){e.preventDefault();e.stopImmediatePropagation();
      tell(block,T("You already have a table open:")+" “"+(new URLSearchParams(s.q).get("q")||"")+"”",[
        [T("Go back in"),function(){location.href="../../"+tcLiveDest(s.q)}],
        [T("End it and host this one"),function(){sessionStorage.removeItem("tc-mylive");clear(document);document.getElementById("create").click()}]])}
  },true);
  document.addEventListener("input",function(e){if(e.target.id==="ntq"||e.target.id==="te-q")clear(document)});

  /* no swipe to listen on a table where the host is still alone */
  ["touchstart","pointerdown"].forEach(function(n){window.addEventListener(n,function(e){if(e.target.closest&&e.target.closest(".tc-waitg .ev"))e.stopPropagation()},{capture:true,passive:true})});

  /* the quiet way in, at the end of the form; steps.js calls this each time the form is drawn */
  window.tcFormExtra=function(p){
    if(p.querySelector(".tc-practice")||/[#&](asked|again|rd)=/.test(location.hash||""))return;
    var f=p.querySelector(".cform");if(!f)return;
    var l=mk("p","tc-practice");l.appendChild(mk("span","",T("Just trying it out?")+" "));var b=mk("button","",T("Open a practice table"));b.type="button";b.onclick=practice;l.appendChild(b);
    f.appendChild(l)};
  var pg=document.getElementById("cpage");if(pg&&pg.querySelector(".hb-top"))tcFormExtra(pg);
})();
