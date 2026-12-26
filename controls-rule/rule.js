/* controls-rule: turns boxed bars and boxed dropdowns into quiet menus (see rule.css) */
(function(){
if(window.__tcRule)return;window.__tcRule=1;
var PAGE="__PAGE__",all=[];
document.body.classList.add("tc-rule-"+PAGE);
function fit(s){
  var m=fit.m||(fit.m=document.body.appendChild(Object.assign(document.createElement("span"),{className:"tc-qm-m"})));
  var cs=getComputedStyle(s),o=s.options[s.selectedIndex];
  m.style.font=cs.font;m.style.letterSpacing=cs.letterSpacing;m.textContent=o?o.textContent:"";
  s.style.width=Math.ceil(m.getBoundingClientRect().width)+24+"px";
}
function quiet(s,keepOn){
  if(!s||s.__q)return s;s.__q=1;s.classList.add("tc-qm");all.push(s);
  var up=function(){if(!keepOn)s.classList.toggle("on",s.selectedIndex>0);fit(s)};
  s.addEventListener("change",up);up();return s;
}
/* a bar of [aria-pressed] buttons becomes one menu; the bar stays in the page, hidden, and still does the work */
function fromBar(g){
  if(!g||g.__q)return null;g.__q=1;
  var s=document.createElement("select");s.setAttribute("aria-label",g.getAttribute("aria-label")||"Show");
  var bs=function(){return [].slice.call(g.querySelectorAll("button"))};
  var build=function(){s.innerHTML="";bs().forEach(function(b,i){var o=document.createElement("option");o.value=i;o.textContent=b.textContent.trim();s.appendChild(o)})};
  var sync=function(){var b=bs();if(b.length!==s.options.length)build();for(var i=0;i<b.length;i++)if(b[i].getAttribute("aria-pressed")==="true"){s.selectedIndex=i;break}s.classList.toggle("on",s.selectedIndex>0);fit(s)};
  s.addEventListener("change",function(){var b=bs()[s.selectedIndex];if(b)b.click();sync()});
  g.classList.add("tc-qm-src");build();quiet(s,true);
  new MutationObserver(sync).observe(g,{attributes:true,subtree:true,childList:true,attributeFilter:["aria-pressed"]});
  s.__sync=sync;return s;
}
function row(el,cls){var r=document.createElement("div");r.className="tc-qrow "+cls;el.parentNode.insertBefore(r,el);r.appendChild(el);return r}
var q=function(x){return document.querySelector(x)},s;
if(PAGE==="myconversations"){s=fromBar(q(".dtools .roles"));var c=q("#dcnt");if(s&&c)row(c,"tc-q-dcnt").appendChild(s)}
if(PAGE==="discussions"){s=fromBar(q(".cntrow .sort"));if(s)q(".cntrow").appendChild(s)}
if(PAGE==="coins"){var g=q(".sec>.seg"),h=g&&g.previousElementSibling;s=fromBar(g);if(s&&h)row(h,"tc-q-h").appendChild(s)}
if(PAGE==="people"||PAGE==="search")[].forEach.call(document.querySelectorAll(".sels select"),function(x){quiet(x)});
if(PAGE==="agenda")quiet(q(".navrow .sels select"));
if(PAGE==="mytables")quiet(q(".mw-role"),true);
all.forEach(function(x){if(x.__sync)x.__sync()});
var again=function(){all.forEach(fit)};
if(document.fonts&&document.fonts.ready)document.fonts.ready.then(again);
addEventListener("resize",again);addEventListener("load",again);
})();
