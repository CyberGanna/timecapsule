"""Gabriele 2026-11-30: no "Your table is open!" screen after Open the table.
Host a table goes straight to the new table's page (host view), which shows a quiet teal line
"Your table is open." at the top (no Back to tables link). Browser Back returns to where you were before Create.
Idempotent, marker "tc-made". Run after table-detail/patch_newtable.py and create-success/*.
Usage: python3 made-direct/patch.py"""
import os, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CREATE = ['help/live-pages/create.html', 'invite/pages/create.html', 'help/live-pages/agenda.html', 'invite/pages/agenda.html']
A = 'try{history.replaceState({c:1},"",location.pathname+location.search+"#created")}catch(e){}'
B = ('/* tc-made: straight to the new table (Gabriele 2026-11-30) */'
     '/* tc-keeppic: the saved record carries the picture to the table page */'
     'top.location.replace((window.TCI18N?TCI18N.u:(x=>x))((/\\/(help\\/live-pages|invite\\/pages)\\//.test(location.pathname)?"../../":"../")'
     '+"table-detail/timecapsule-table.html#"+window.tcNewTable+"&made=1"));return;')
# v2 (Gabriele 2026-11-30): hide the form while the table page loads, so the old page doesn't flash
B2 = 'try{document.getElementById("cpage").style.visibility="hidden"}catch(e){}' + B
for rel in CREATE:
    p = os.path.join(ROOT, rel); s = open(p, encoding='utf8').read()
    if 'tc-made' not in s:
        assert s.count(A) == 1, rel
        s = s.replace(A, B)
    if 'cpage").style.visibility' not in s:
        s = s.replace(B, B2, 1)
    else:
        print('unchanged', rel); continue
    open(p, 'w', encoding='utf8').write(s); print('patched', rel)

TP = os.path.join(ROOT, 'table-detail/timecapsule-table.html')
JS = r'''<style id="tc-made-css">.tcmade{display:flex;align-items:center;gap:8px;margin:-4px 0 14px;color:var(--teal,#17C3C8);font-size:14.5px;font-weight:500}
.tcmade svg{width:18px;height:18px;flex:none;fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}</style>
<script id="tc-made">(function(){
var h=new URLSearchParams((location.hash||"").slice(1));if(h.get("made")!=="1")return;
var tr=function(k){var D=window.TCI18N_DICT||{},l=(location.hash.match(/lang=(it|es|el)/)||[])[1],i={it:0,es:1,el:2}[l];return D[k]&&i!=null?D[k][i]:k};
var put=function(){var b=document.querySelector("a.back");if(!b||document.querySelector(".tcmade"))return;
  var p=document.createElement("p");p.className="tcmade";p.setAttribute("role","status");
  p.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg><span></span>';
  p.querySelector("span").textContent=tr("Your table is open.");b.insertAdjacentElement("afterend",p)};
put();new MutationObserver(put).observe(document.body,{childList:true,subtree:true});
})();</script>'''
# v2 (Gabriele 2026-11-30): no "Back to tables" link on the table page ("← My tables" stays)
CSS2 = '<style id="tc-noback">a.back[href*="agenda"],a.e-back[href*="agenda"]{display:none!important}.tcmade{margin:22px 0 14px!important}</style>'
DICT = {"Your table is open.": ["Il tuo tavolo è aperto.", "Tu mesa está abierta.", "Το τραπέζι σου άνοιξε."]}
s = open(TP, encoding='utf8').read()
if 'id="tc-made"' not in s:
    add = ''.join(json.dumps(k, ensure_ascii=False) + ':' + json.dumps(v, ensure_ascii=False) + ','
                  for k, v in DICT.items() if json.dumps(k, ensure_ascii=False) + ':[' not in s)
    if add: s = s.replace('window.TCI18N_DICT={', 'window.TCI18N_DICT={' + add, 1)
    s = s.replace('</body>', JS + '</body>', 1) if '</body>' in s else s + JS
    open(TP, 'w', encoding='utf8').write(s); print('patched table page')
s = open(TP, encoding='utf8').read()
if 'id="tc-noback"' not in s:
    s = s.replace('</body>', CSS2 + '</body>', 1) if '</body>' in s else s + CSS2
    open(TP, 'w', encoding='utf8').write(s); print('table page: no back link')
d = os.path.join(ROOT, 'i18n/dict-el.txt'); t = open(d, encoding='utf8').read()
for k, v in DICT.items():
    if '\n' + k + '|' not in '\n' + t: open(d, 'a', encoding='utf8').write(k + '|' + v[2] + '\n'); print('dict-el +1')
