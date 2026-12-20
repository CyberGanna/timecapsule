"""Join pop-up (Ready to join? / Welcome back): one quiet sentence under "chairs free", before the buttons:
"Listen with curiosity. Make room for others. Disagreement is welcome."
(Gabriele 2026-12-20, "merge both", version A of the mock-up: one sentence, not a list.)
Why: showing what a table expects before people sit down helps newcomers take part.
On every page that has the join pop-up: Tables, Host a table, Table page (and their copies).
Idempotent, marker "tc-principles". Run after join-layout/ and the join card patches, before lang-dormant/ and fouc/.
  python3 open-principles/patch.py
"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = ['help/live-pages/agenda.html', 'help/live-pages/create.html', 'help/live-pages/table.html',
         'invite/pages/agenda.html', 'invite/pages/create.html', 'invite/pages/table.html',
         'table-detail/timecapsule-table.html']
TAIL = '''<style id="tc-principles">.jc-pr{margin:16px 0 0;padding-top:14px;border-top:1px solid rgba(255,255,255,.1);font-size:13px;line-height:1.6;color:#A9B0D6;text-align:center}</style>
<script>(function(D,N){if(!D)return;for(var k in N)if(!(k in D))D[k]=N[k]})(window.TCI18N_DICT,{"Listen with curiosity. Make room for others. Disagreement is welcome.":["Ascolta con curiosità. Lascia spazio agli altri. Il disaccordo è benvenuto.","Escucha con curiosidad. Deja espacio a los demás. El desacuerdo es bienvenido."]});
(function(){try{
 var S0="Listen with curiosity. Make room for others. Disagreement is welcome.";
 function T(s){try{return typeof window.tr==="function"?window.tr(s):s}catch(e){return s}}
 function add(){var jc=document.querySelector("#sheet.join .jc");if(!jc||jc.querySelector(".jc-pr"))return;
  var p=document.createElement("p");p.className="jc-pr";p.textContent=T(S0);jc.appendChild(p)}
 new MutationObserver(add).observe(document.documentElement,{childList:true,subtree:true});add();
}catch(e){}})();</script>'''
for rel in PAGES:
    P = os.path.join(ROOT, rel)
    if not os.path.exists(P): print(rel, 'missing'); continue
    t = open(P, encoding='utf-8').read()
    if 'tc-principles' in t: print(rel, 'already patched'); continue
    if 'jc-free' not in t: print(rel, 'no join pop-up'); continue
    b = t.rfind('</body>')
    if b < 0: b = len(t)  # some copies end without a closing body tag
    open(P, 'w', encoding='utf-8').write(t[:b] + TAIL + t[b:]); print(rel, 'patched')
