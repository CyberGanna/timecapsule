/* tc-joinsignup: signed out, "Join table", "Save chair", "Listen in" and the globe's "Join on video"
   lead to sign-up (or sign-in), and the table is remembered so the visitor arrives at it afterwards.
   Any other link to sign-up or sign-in forgets it. */
document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest("a[href]");if(!a||!window.tcPick)return;
 var card=a.closest(".lf-cc[data-pick]"),globe=a.closest("#lbar .lb-chair,#lgate .btns a"),T=globe&&(typeof LIS!=="undefined"&&LIS.T||window.tcGateT);
 if(card&&a.closest(".cc-btns")){try{tcPick.put(JSON.parse(card.getAttribute("data-pick")),a.className==="cc-gh"?"listen":a.className==="cc-sv"?"save":"join")}catch(x){}}
 else if(T){var p=T.p.map(function(x){return x[0]});
  tcPick.put({id:900,title:T.t,theme:T.th,host:p[0],country:"",seats:Math.max(8,p.length),people:p,talk:null,live:20,at:0,pic:null,in:0},a.closest("#lbar")?"join":"listen")}
 else if(/onboarding|signin/.test(a.getAttribute("href")))tcPick.clear()},true);
