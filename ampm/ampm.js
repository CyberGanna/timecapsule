(function(){
/* Clock times as 3:20 PM instead of 15:20 (Gabriele 2026-12-26: "Need the time am pm", "Switch to am pm").
   Rewrites clock times in the text of the page, also when the page redraws. Left alone: form fields,
   scripts, anything inside .tc-noampm, and lengths such as 12:40 in a player or a transcript. */
var RE=/(^|[^\d:.\/-])([01]?\d|2[0-3]):([0-5]\d)(?![\d:]|\s?[AaPp]\.?[Mm]\b)/g;
var SKIP='script,style,textarea,input,select,option,code,pre,[contenteditable],.tc-noampm,.tc-ap,SKIPSEL';
var ONLY='ONLYSEL',busy=0;
function fmt(h,m){h=+h;return (h%12||12)+':'+m+' '+(h<12?'AM':'PM')}
function node(n){var p=n.parentNode;if(!p||p.nodeType!==1||p.closest(SKIP)||(ONLY&&!p.closest(ONLY)))return;var t=n.nodeValue;if(t.indexOf(':')<0)return;
 RE.lastIndex=0;if(!RE.test(t))return;
 if(p.matches('.agenda .ev .tm > b,.rw-t > b')){var m=/^\s*(\d\d?):(\d\d)\s*$/.exec(t);if(m&&!p.querySelector('.tc-ap')){var h=+m[1];n.nodeValue=(h%12||12)+':'+m[2];var i=document.createElement('i');i.className='tc-ap';i.textContent=h<12?'AM':'PM';p.appendChild(i);return}
  if(p.querySelector('.tc-ap'))return}
 if(n.nextSibling&&n.nextSibling.nodeType===1&&n.nextSibling.classList.contains('tc-ap'))return;
 var o=t.replace(RE,function(a,pre,h,mi){return pre+fmt(h,mi)});
 if(window.__ampmLog)window.__ampmLog.push([t.trim().slice(0,70),o.trim().slice(0,70),(p.className||p.tagName)+' < '+((p.parentNode&&p.parentNode.className)||'')]);
 n.nodeValue=o}
function scan(root){if(busy)return;busy=1;try{var w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT),n,l=[];while(n=w.nextNode())l.push(n);for(var i=0;i<l.length;i++)node(l[i])}catch(e){}busy=0}
function go(){var st=document.createElement('style');st.textContent='.tc-ap{font-style:normal;font-size:.66em;font-weight:500;margin-left:2px;opacity:.75}.rw-t>b{white-space:nowrap}';document.head.appendChild(st);scan(document.body);new MutationObserver(function(ms){for(var i=0;i<ms.length;i++){var m=ms[i];if(m.type==='characterData'){busy||node(m.target)}else for(var j=0;j<m.addedNodes.length;j++){var a=m.addedNodes[j];if(a.nodeType===3){busy||node(a)}else if(a.nodeType===1)scan(a)}}}).observe(document.body,{childList:true,subtree:true,characterData:true})}
if(document.body&&document.readyState!=='loading')go();else document.addEventListener('DOMContentLoaded',go);
})();
