/* tc-joinsignup: the table a signed-out visitor picked on the home page, and what they wanted there
   (join | save | listen). Kept for this browser tab only, for two hours, and used once. */
window.tcPick=(function(){var K="tc-pick",S=function(){try{return sessionStorage}catch(e){return null}}();
 function b64(d){return btoa(unescape(encodeURIComponent(JSON.stringify(d)))).replace(/\+/g,"-").replace(/\//g,"_").replace(/=+$/,"")}
 return {
  put:function(d,act){try{S.setItem(K,JSON.stringify({d:d,act:act,ts:Date.now()}))}catch(e){}},
  get:function(){try{var p=JSON.parse(S.getItem(K));return p&&p.d&&p.d.title&&Date.now()-p.ts<72e5?p:null}catch(e){return null}},
  clear:function(){try{S.removeItem(K)}catch(e){}},
  /* the table's own page: live tables open live, a saved chair is already saved */
  link:function(p,base){var d=Object.assign({},p.d,{in:p.act==="save"?1:0});return (base||"../")+"table-detail/timecapsule-table.html#"+(d.live?"live&":"")+"tbd="+b64(d)}}})();
