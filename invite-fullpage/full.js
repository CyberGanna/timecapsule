/*tc-invfull: Table page. On phones "Invite people" opens as a full page (no bottom sheet), closed with the x.
  Only the Invite panel; every other sheet stays as it was. Desktop is untouched (the CSS is phone only). */
(function(){
if(typeof openShare!=="function"||typeof openScrim!=="function"||typeof closeSheet!=="function")return;
var d=document.documentElement,mq=window.matchMedia("(max-width:640px)");
function off(){var sc=document.getElementById("scrim");if(sc)sc.classList.remove("tc-invfull");d.classList.remove("tc-invfull-on")}
var oScrim=openScrim,oShare=openShare,oClose=closeSheet;
openScrim=function(){off();return oScrim.apply(this,arguments)};
closeSheet=function(){var r=oClose.apply(this,arguments);if(d.classList.contains("tc-invfull-on")){d.classList.remove("tc-invfull-on");setTimeout(function(){var sc=document.getElementById("scrim");if(sc&&sc.hidden)sc.classList.remove("tc-invfull")},240)}return r};
openShare=function(){
  var r=oShare.apply(this,arguments),sc=document.getElementById("scrim"),sh=document.getElementById("sheet");
  sc.classList.add("tc-invfull");d.classList.add("tc-invfull-on");
  if(mq.matches){sh.scrollTop=0;var q=document.getElementById("ipkq");if(q)q.blur()}  /* no keyboard until the name field is tapped */
  return r};
})();
