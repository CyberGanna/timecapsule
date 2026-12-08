#!/usr/bin/env python3
"""Live Table host tools (Karim 2026-12-08):
- "Mute everyone" shows two microphones (crossed out when everyone is muted), so it differs from your own mic.
- "Remove" on a question saved for later asks first, inline: "Remove this question?" Cancel / Remove.
Usage: python3 preserve-vote/patch_host.py <live table html>... (prototype and real copy; before fouc/). Idempotent."""
import re, sys, json
from urllib.parse import quote
def svg(off):
    front = '<rect x="10" y="4.5" width="7" height="11" rx="3.5"/><path d="M6.5 11.5a7 7 0 0 0 14 0M13.5 18.5V22"/>'
    ko = ('<mask id="k"><rect x="-6" y="-2" width="36" height="28" fill="#fff"/><g fill="#000" stroke="#000" stroke-width="3.4">'
          '<rect x="10" y="4.5" width="7" height="11" rx="3.5"/><path fill="none" d="M6.5 11.5a7 7 0 0 0 14 0M13.5 18.5V22"/></g></mask>')
    back = '<g mask="url(#k)" opacity=".7"><rect x="2.5" y="1" width="7" height="11" rx="3.5"/><path d="M-1 8a7 7 0 0 0 14 0M6 15V18.5"/></g>'
    p = '<g transform="translate(22 0) scale(-1 1)">' + ko + back + front + '</g>'
    if off: p += '<path d="M1.5 1.5l23 21"/>'
    return "url(\"data:image/svg+xml," + quote('<svg xmlns="http://www.w3.org/2000/svg" viewBox="-2.5 -0.5 27 25" fill="none" stroke="#000" stroke-width="1.7" stroke-linecap="round">' + p + '</svg>') + "\")"
CSS = ('<style id="tc-host2">#muteall svg{display:none}'
       '#muteall::before{content:"";flex:none;width:25px;height:23px;background:currentColor;-webkit-mask:' + svg(False) + ' center/contain no-repeat;mask:' + svg(False) + ' center/contain no-repeat}'
       '#muteall.off::before{-webkit-mask-image:' + svg(True) + ';mask-image:' + svg(True) + '}'
       '.ql .row.rmc{align-items:center;flex-wrap:wrap}.ql .row.rmc .rmq{flex:1 0 100%;font-size:12.5px;color:var(--soft);margin-bottom:2px}'
       '.ql .row.rmc .rmgo{background:rgba(255,107,107,.16);border:1px solid rgba(255,107,107,.45);color:#FF8A8A}</style>')
JS = """<script id="tc-host2-js">(function(){
var tt=function(x){return window.TCI18N&&TCI18N.t?TCI18N.t(x):x};
document.addEventListener('click',function(e){
  var c=e.target.closest&&e.target.closest('[data-rmc]');
  if(c){e.preventDefault();e.stopPropagation();if(window.renderQin)renderQin();return}
  var b=e.target.closest&&e.target.closest('[data-la="rm"]');
  if(!b||b.hasAttribute('data-ok'))return;
  e.preventDefault();e.stopPropagation();
  var row=b.closest('.row');if(!row)return;row.classList.add('rmc');
  row.innerHTML='<span class="rmq">'+tt('Remove this question?')+'</span><button type="button" class="ghost" data-rmc>'+tt('Cancel')+'</button><button type="button" class="ghost rmgo" data-li="'+b.dataset.li+'" data-la="rm" data-ok>'+tt('Remove')+'</button>';
},true);
})();</script>"""
for P in (sys.argv[1:] or ["live-table/timecapsule-live-table.html", "live-table/timecapsule-live-table-real.html"]):
    s = open(P, encoding="utf-8").read()
    s = re.sub(r'<style id="tc-host2">.*?</style>', "", s, flags=re.S)
    s = re.sub(r'<script id="tc-host2-js">.*?</script>', "", s, flags=re.S)
    i = s.rfind("</body>"); s = s[:i] + CSS + JS + s[i:]
    k = "window.TCI18N_DICT={"; key = json.dumps("Remove this question?") + ":"
    if key not in s: s = s.replace(k, k + key + json.dumps(["Rimuovere questa domanda?", "¿Quitar esta pregunta?"], ensure_ascii=False) + ",", 1)
    open(P, "w", encoding="utf-8").write(s); print("host2: patched", P)
