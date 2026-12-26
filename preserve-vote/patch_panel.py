#!/usr/bin/env python3
"""Live Table: the side panel (Chat, Notes, People) starts closed (Karim 2026-12-08: no live transcript any more).
A "Chat & notes" button in the control bar opens and closes it, with a teal dot when a question waits; a close
button sits in the tab row. Opening a tab from elsewhere (for example a tile's chat action) opens the panel.
Usage: python3 preserve-vote/patch_panel.py live-table/timecapsule-live-table.html (after patch_live.py, before fouc/). Idempotent."""
import re, sys, json
P = sys.argv[1] if len(sys.argv) > 1 else "live-table/timecapsule-live-table.html"
s = open(P, encoding="utf-8").read()
s = re.sub(r'<style id="tc-pnl">.*?</style>', "", s, flags=re.S)
s = re.sub(r'<script id="tc-pnl-js">.*?</script>', "", s, flags=re.S)
CSS = """<style id="tc-pnl">
body.pnl-off .room{grid-template-columns:minmax(0,1fr)}
body.pnl-off .panel{display:none!important}
@media (max-width:980px){body.pnl-off .room{min-height:0}body.pnl-off .stagewrap{justify-content:flex-start}}
/* phones: 2 videos per row, 4:3, as on the real LiveKit copy (PR 396; Karim 2026-12-08: 4 a row is too many) */
/* prototype phones: the open panel is a full-screen sheet (one scroll area), inputs 16px so iOS doesn't zoom,
   the same rules the real LiveKit copy got in PRs 387-393 (Karim 2026-12-08: zoom that doesn't go back, double scrolling) */
@media (max-width:640px){
 html:not(.real) body:not(.pnl-off){overflow:hidden}
 html:not(.real) body:not(.pnl-off) .panel{position:fixed;left:0;right:0;top:0;bottom:0;height:auto!important;z-index:90;border-radius:0;border:0;margin:0;padding-top:env(safe-area-inset-top);padding-bottom:env(safe-area-inset-bottom)}
 html:not(.real) body:not(.pnl-off) .ctrl{display:none}
 html:not(.real) .panel input,html:not(.real) .panel textarea,html:not(.real) .panel select{font-size:16px!important}
}
@media (max-width:640px){html:not(.real) .stage{grid-template-columns:repeat(2,minmax(0,1fr))!important}html:not(.real) .stage .tile{aspect-ratio:4/3!important}html.real .tabs .pnlx{display:none}}
#pnlbtn{position:relative}
#pnlbtn[aria-pressed=true]{background:var(--raise);border-color:var(--mute)}
#pnlbtn .dot{position:absolute;top:7px;right:9px;width:8px;height:8px;border-radius:50%;background:#17C3C8;box-shadow:0 0 0 2px var(--bg)}
.tabs .pnlx{flex:none;width:36px;height:36px;border:0;border-radius:10px;background:none;color:var(--mute);display:inline-flex;align-items:center;justify-content:center;cursor:pointer}
.tabs .pnlx:hover{color:var(--fg);background:var(--raise)}
.tabs .pnlx svg{width:16px;height:16px}
</style>"""
JS = """<script id="tc-pnl-js">(function(){
var tt=function(x){return window.TCI18N&&TCI18N.t?TCI18N.t(x):x};
function init(){
  var ctrl=document.querySelector('.ctrl'),tabs=document.querySelector('.panel .tabs');
  if(!ctrl||!tabs||document.getElementById('pnlbtn'))return;
  document.body.classList.add('pnl-off');
  var b=document.createElement('button');b.className='cb';b.id='pnlbtn';b.type='button';b.setAttribute('aria-pressed','false');
  b.innerHTML='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.4A8 8 0 1 1 21 12z"/></svg><span>'+tt('Chat & notes')+'</span><i class="dot" hidden></i>';
  b.title=tt('Chat & notes');ctrl.appendChild(b);
  var x=document.createElement('button');x.className='pnlx';x.type='button';x.setAttribute('aria-label',tt('Close'));
  x.innerHTML='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>';
  tabs.appendChild(x);
  function set(on){document.body.classList.toggle('pnl-off',!on);b.setAttribute('aria-pressed',on?'true':'false');
    if(on&&!matchMedia('(max-width:640px)').matches){var p=document.querySelector('.panel');if(matchMedia('(max-width:980px)').matches&&p)p.scrollIntoView({behavior:'smooth',block:'start'})}}
  var real=function(){return document.documentElement.classList.contains('real')&&matchMedia('(max-width:640px)').matches};
  b.addEventListener('click',function(){
    if(real()){set(true);var c=document.querySelector('.tabs [data-tab=msg]');if(c)c.click();return}
    set(document.body.classList.contains('pnl-off'))});
  new MutationObserver(function(){if(real()&&!document.documentElement.classList.contains('rsheet'))set(false)})
    .observe(document.documentElement,{attributes:true,attributeFilter:['class']});
  x.addEventListener('click',function(){var a=document.activeElement;if(a&&a.blur)a.blur();set(false)});
  var qn=document.getElementById('qn'),dot=b.querySelector('.dot');
  function sync(){dot.hidden=!(qn&&!qn.hidden)}
  if(qn)new MutationObserver(sync).observe(qn,{attributes:true,childList:true});sync();
  setTimeout(function(){new MutationObserver(function(m){for(var i=0;i<m.length;i++){if(m[i].target.getAttribute('aria-selected')==='true'&&document.body.classList.contains('pnl-off')){set(true);break}}})
    .observe(tabs,{attributes:true,subtree:true,attributeFilter:['aria-selected']})},1200);
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();</script>"""
i = s.rfind("</body>")
s = s[:i] + CSS + JS + s[i:]
D = {"Chat & notes": ["Chat e note", "Chat y notas"]}
k = "window.TCI18N_DICT={"
for en, v in D.items():
    key = json.dumps(en, ensure_ascii=False) + ":"
    if key not in s:
        s = s.replace(k, k + key + json.dumps(v, ensure_ascii=False) + ",", 1)
open(P, "w", encoding="utf-8").write(s)
print("panel: patched", P)
