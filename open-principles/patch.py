"""Join pop-up (Ready to join? / Welcome back): the principles sentence is REMOVED.
It was "Listen with curiosity. Make room for others. Disagreement is welcome." under "chairs free" (PR #567).
Gabriele 2026-12-20: "I don't think the new addition is readable. It just makes this more confusing and
need to scroll to get to the buttons." So the pop-up ends with the chairs row and the two buttons again.
Do not bring the sentence back into this pop-up. This script takes the block out of every page that has it.
Idempotent. Run after join-layout/ and the join card patches, before lang-dormant/ and fouc/.
  python3 open-principles/patch.py
"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = ['help/live-pages/agenda.html', 'help/live-pages/create.html', 'help/live-pages/table.html',
         'invite/pages/agenda.html', 'invite/pages/create.html', 'invite/pages/table.html',
         'table-detail/timecapsule-table.html']
BLOCK = re.compile(r'<style id="tc-principles">.*?</style>\s*<script>.*?</script>\s*<script>.*?</script>|<style id="tc-principles">.*?</style>\s*<script>.*?</script>', re.S)
OLD = '''<style id="tc-principles">.jc-pr{margin:16px 0 0;padding-top:14px;border-top:1px solid rgba(255,255,255,.1);font-size:13px;line-height:1.6;color:#A9B0D6;text-align:center}</style>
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
    if 'tc-principles' not in t: print(rel, 'already clean'); continue
    if OLD not in t: print(rel, 'block differs, not touched'); continue
    open(P, 'w', encoding='utf-8').write(t.replace(OLD, '')); print(rel, 'sentence removed')
