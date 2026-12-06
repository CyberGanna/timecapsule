/*universe-tip: shows on the first 3 visits, gone for good once a planet or the photo is tapped (or the tip itself)*/(function(){
function go(){
var rows=document.querySelector('.opt-rows'),view=document.getElementById('uniview');if(!rows||!view||document.querySelector('.uni-tip'))return;
var LS={get:function(k){try{return localStorage.getItem(k)}catch(e){return null}},set:function(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
// prototype only: ?tip in the address shows it again
if(/[?&]tip\b/.test(location.search)){LS.set('tc-unitip-n','0');LS.set('tc-unitip-done','')}
var n=+(LS.get('tc-unitip-n')||0);if(LS.get('tc-unitip-done')||n>=3)return;LS.set('tc-unitip-n',String(n+1));
var S='Tap a planet to open its topic, or the photo to see them all.';
var D=window.TCI18N_DICT;if(D&&!(S in D))D[S]=['Tocca un pianeta per aprire il suo argomento, o la foto per vederli tutti.','Toca un planeta para abrir su tema, o la foto para verlos todos.','Πάτησε έναν πλανήτη για να ανοίξεις το θέμα του ή τη φωτογραφία για να τα δεις όλα.'];
var tip=document.createElement('p');tip.className='uni-tip';tip.setAttribute('role','note');tip.textContent=S;
var hint=document.querySelector('.opt-hint');(hint||rows).before(tip);
try{if(window.TCI18N&&TCI18N.refresh)TCI18N.refresh()}catch(e){}
function done(){LS.set('tc-unitip-done','1');document.removeEventListener('click',onTap,true);if(!tip.parentNode)return;tip.classList.add('out');setTimeout(function(){tip.remove()},320)}
function onTap(e){var t=e.target;if(t&&t.closest&&(t.closest('#uni g.bk')||t.closest('#uni .sunav')||(t.closest('#uni')&&onSun(e))))done()}
function onSun(e){var s=document.querySelector('#uni .sunav');if(!s||!e.clientX)return false;var r=s.getBoundingClientRect();return e.clientX>=r.left&&e.clientX<=r.right&&e.clientY>=r.top&&e.clientY<=r.bottom}
document.addEventListener('click',onTap,true);
view.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' ')onTap(e)},true);
tip.addEventListener('click',done);
}
// the map and its rows are built after the page loads
var k=0;(function wait(){if(document.querySelector('.opt-rows')&&document.getElementById('uniview'))go();else if(k++<40)setTimeout(wait,100)})();
})();
