/* tc-myphoto: the photo picked at sign-up is the member's picture in the header and in its menu, on every page,
   and "My profile" then opens the profile with that photo. Without a photo nothing changes. */
(function(){
 var o,on;try{on=localStorage.getItem("tc-new");o=JSON.parse(localStorage.getItem("tc-ob"))}catch(e){}
 if(!on||!o||!/^data:image\/[a-z+.-]+;base64,[A-Za-z0-9+/=]+$/.test(o.photo||""))return;
 var s=document.createElement("style");
 s.textContent="#tch .tch-me>span,#tch .tch-mav{background:url("+o.photo+") center/cover no-repeat!important;border-radius:50%}#tch .tch-me>span>*,#tch .tch-mav>*{visibility:hidden!important}";
 (document.head||document.documentElement).appendChild(s);
 document.addEventListener("click",function(e){
  var a=e.target.closest&&e.target.closest('.tch-menu a[href*="timecapsule-profile-v2.html"]');if(!a||e.metaKey||e.ctrlKey)return;
  e.preventDefault();e.stopPropagation();
  var u=new URL(a.href);u.hash="new&me";var same=u.pathname.replace(/\.html$/,"")===location.pathname.replace(/\.html$/,"");
  location.href=u.href;if(same)location.reload()},true);
})();
