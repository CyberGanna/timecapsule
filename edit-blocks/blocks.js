/* Edit table pop-up: wraps the flat fields into one block per section (question, topic, when, picture, chairs). */
(function(){
  var sh=document.getElementById("sheet");if(!sh)return;
  function wrap(){
    var isEdit=!!sh.querySelector("#te-save,#ed-save");
    if(!isEdit){sh.classList.remove("eb");return}
    if(sh.querySelector(".eb-b"))return;
    var act=document.activeElement,cur=null;
    [].slice.call(sh.children).forEach(function(c){
      if(c.matches("button.x,h2,.te-sub,.shd,.te-acts,.acts")){cur=null;return}
      if(!cur||c.matches(".te-l,.lbl,.te-lock,.et-lock,.te-g2,.g2")){
        cur=document.createElement("div");cur.className="eb-b";sh.insertBefore(cur,c);
      }
      cur.appendChild(c);
      if(c.matches(".te-step,.step"))cur.classList.add("eb-chairs");
    });
    sh.classList.add("eb");
    if(act&&sh.contains(act)&&document.activeElement!==act){try{act.focus({preventScroll:true})}catch(e){}}
  }
  new MutationObserver(wrap).observe(sh,{childList:true});
  wrap();
})();
