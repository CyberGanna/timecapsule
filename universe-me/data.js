/*tc-unime*/(function(){
/* The member's own profile (#new&me, after sign-up) shows their universe: what My universe has saved in this
   browser, or the sample while nothing is saved. The book and film picked at sign-up are added. */
if(!/[#&]me(&|$)/.test(location.hash))return;
var o,R;try{o=JSON.parse(localStorage.getItem("tc-ob"));R=JSON.parse(localStorage.getItem("tc-myuni-readings-v4"))}catch(e){}
if(!o||!o.name)return;
window.__tcUniMe=1;
if(Array.isArray(R)&&R.some(function(t){return t&&t.b&&t.b.length})){
 var bk=[],fl=[];
 R.forEach(function(t){if(!t||!t.b)return;
  var b=t.b.filter(function(x){return (x.k||"book")==="book"}).map(function(x){return [x.t,x.a||""]}),
      f=t.b.filter(function(x){return x.k==="film"}).map(function(x){return [x.t,x.a||"","","film"]});
  if(b.length)bk.push({n:t.n,c:t.c||"#A9B0D6",b:b});if(f.length)fl.push({n:t.n,c:t.c||"#A9B0D6",b:f})});
 T.length=0;T.push.apply(T,bk.concat(fl));
}
function has(t,film){return T.some(function(th){return th.b.some(function(b){return String(b[0]).toLowerCase()===String(t).toLowerCase()&&(b[3]==="film")===film})})}
function put(w,n,c,film){if(!w||!w.t||has(w.t,film))return;var a=w.a&&w.a!=="Added by you"?w.a:"";
 var th=T.filter(function(x){return x.n===n&&x.b.length&&(x.b[0][3]==="film")===film})[0];
 if(!th){th={n:n,c:c,b:[]};if(film)T.push(th);else{var i=0;while(i<T.length&&T[i].b[0]&&T[i].b[0][3]!=="film")i++;T.splice(i,0,th)}}
 th.b.unshift(film?[w.t,a,"","film"]:[w.t,a])}
put(o.book,"Fiction","#FFA8A8",false);put(o.film,"Drama","#FF8FA3",true);
})();/*end tc-unime*/
