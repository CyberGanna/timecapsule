/* menu-outside: while a menu or small pop-up is open, a tap anywhere outside it ONLY closes it.
   Nothing underneath reacts to that tap (no row opens, no link is followed). See patch.py. */
(function(){
if(window.__tcMenuOut)return;window.__tcMenuOut=1;
var SEL='MENUSEL',dead=new WeakSet(),armed=null,synth=false;
function shown(el){
  if(dead.has(el)||el.hidden)return false;
  if(el.checkVisibility){if(!el.checkVisibility({checkOpacity:true,checkVisibilityCSS:true}))return false}
  else{var cs=getComputedStyle(el);if(cs.display==='none'||cs.visibility==='hidden'||+cs.opacity===0)return false}
  if(getComputedStyle(el).pointerEvents==='none')return false;
  var r=el.getBoundingClientRect();
  return r.width>8&&r.height>8&&r.bottom>0&&r.right>0&&r.top<innerHeight&&r.left<innerWidth;
}
function openOnes(){var out=[],all=document.querySelectorAll(SEL);for(var i=0;i<all.length;i++)if(shown(all[i]))out.push(all[i]);return out}
function inside(t,list){
  if(!t||!t.closest)return false;
  for(var i=0;i<list.length;i++)if(list[i].contains(t))return true;
  return !!t.closest('[aria-expanded="true"],[data-more],.tc-menu-keep');
}
function esc(){['keydown','keyup'].forEach(function(k){document.dispatchEvent(new KeyboardEvent(k,{key:'Escape',code:'Escape',keyCode:27,which:27,bubbles:true}))})}
function close(list){
  var still=function(){return list.filter(shown)};
  /* 1. the page's own "tapped outside" handling, fed with a tap on the empty page */
  synth=true;try{['pointerdown','mousedown','touchstart','mouseup','click'].forEach(function(k){
    var e;try{e=k==='touchstart'?new Event(k,{bubbles:true}):new MouseEvent(k,{bubbles:true,cancelable:true,view:window})}catch(x){return}
    document.body.dispatchEvent(e)})}finally{synth=false}
  if(!still().length)return;
  /* 2. Esc, 3. the button that opened it */
  esc();if(!still().length)return;
  synth=true;try{[].forEach.call(document.querySelectorAll('[aria-expanded="true"]'),function(b){if(still().length)b.click()})}finally{synth=false}
  /* a thing that will not close is not a menu: never let it swallow a tap again */
  still().forEach(function(el){dead.add(el)});
}
function down(e){
  if(synth||!e.isTrusted)return;
  var list=openOnes();armed=(list.length&&!inside(e.target,list))?list:null;
}
window.addEventListener('pointerdown',down,true);
window.addEventListener('touchstart',down,true);
window.addEventListener('click',function(e){
  if(synth||!e.isTrusted)return;
  var list=armed;armed=null;
  if(!list){list=openOnes();if(!list.length||inside(e.target,list))return}
  e.preventDefault();e.stopPropagation();e.stopImmediatePropagation();
  close(list);
},true);
})();
