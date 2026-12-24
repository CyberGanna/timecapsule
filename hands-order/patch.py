"""Live Table: raised hands are answered in order (Gabriele 2026-12-20, "Go with the rest").
When two or more hands are up, each shows its place (1, 2, 3) on the tile and in the People tab,
in the order they went up. A hand lowers by itself once that person has spoken, so no hand goes stale.
With a single hand up nothing changes (no number). No new button.
Idempotent, marker "tc-hands". Run after the other Live Table patches, before lang-dormant/ and fouc/.
  python3 hands-order/patch.py
"""
import os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'live-table')
TAIL = '''<style id="tc-hands">.hand .hn{display:inline-block;min-width:16px;margin-left:5px;padding:0 4px;border-radius:8px;background:var(--gold,#F2C14E);color:#1B2144;font-style:normal;font-weight:700;font-size:11px;line-height:16px;text-align:center}
.pp .i small .hn{font-style:normal;font-weight:700;margin-right:5px}</style>
<script>(function(){try{
 var order=[],at={},lastSp=null,spAt=0;
 function sync(){
  var now=Date.now(),changed=false;
  if(S.speaking!==lastSp){lastSp=S.speaking;spAt=now}
  S.people.forEach(function(p){
   var i=order.indexOf(p.n);
   if(p.hand&&!p.out){
    if(i<0){order.push(p.n);at[p.n]=now}
    else if(S.speaking===p.n&&spAt>at[p.n]+800&&!(p.n===ME?!S.myMic:p.muted)){p.hand=false;order.splice(i,1);changed=true}
   }else if(i>=0){order.splice(i,1)}
  });
  if(changed){try{renderStage();renderPeople()}catch(e){}}
  mark();
 }
 function mark(){
  var show=order.length>=2;
  document.querySelectorAll("#stage .tile").forEach(function(t){
   var h=t.querySelector(".hand");if(!h)return;var k=order.indexOf(t.dataset.n),n=h.querySelector(".hn");
   if(!show||k<0){if(n)n.remove();return}
   if(!n){n=document.createElement("i");n.className="hn";h.insertBefore(n,h.querySelector("b"))}
   if(n.textContent!==String(k+1))n.textContent=k+1;
  });
  document.querySelectorAll("#pp .pp").forEach(function(r){
   var s=r.querySelector(".i small"),nm=r.querySelector(".i div");if(!s||!nm)return;
   var name=(nm.firstChild&&nm.firstChild.textContent||"").trim();if(name==="You")name=ME;
   var k=order.indexOf(name),n=s.querySelector(".hn");
   if(!show||k<0||!who(name)||!who(name).hand){if(n)n.remove();return}
   if(!n){n=document.createElement("i");n.className="hn";s.insertBefore(n,s.firstChild)}
   if(n.textContent!==(k+1)+" \\u00b7")n.textContent=(k+1)+" \\u00b7";
  });
 }
 setInterval(sync,400);
 var mo=new MutationObserver(function(){mo.disconnect();try{mark()}catch(e){}obs()});
 function obs(){["stage","pp"].forEach(function(id){var e=document.getElementById(id);if(e)mo.observe(e,{childList:true})})}
 obs();sync();
}catch(e){}})();</script>'''
for name in ('timecapsule-live-table.html', 'timecapsule-live-table-real.html'):
    P = os.path.join(R, name); t = open(P, encoding='utf-8').read()
    if 'tc-hands' in t: print(name, 'already patched'); continue
    b = t.rindex('</body>'); open(P, 'w', encoding='utf-8').write(t[:b] + TAIL + t[b:]); print(name, 'patched')
