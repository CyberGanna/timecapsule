"""Live Table: the "are you sure?" questions are safe for a thumb (Gabriele 2026-12-26: on a phone "your thumb
is right on top of remove, and maybe I inadvertently press it").
Covers the four questions in the room: Remove a person (#scrim), Leave the table / End the table (#tc-ls,
leave-sure/), Turn a camera off (#tc-cs, cam-sure/).
- PHONES (max-width 640px): the two buttons are stacked. The risky one is on top, quiet, with red words.
  The safe one (Cancel / Stay / Keep going / Keep it on) is at the bottom, full width, 50px high, with a
  clear gap, where the thumb rests.
- COMPUTER: side by side as before, safe button on the left.
- The risky button ignores taps for the first half second after the question opens (class tc-arm), so a
  double tap on Remove / Leave / End cannot answer the question too.
- The Remove button names the person: "Remove Mia".
Idempotent (replaces its own block), marker "tc-safeconfirm". Run after leave-sure/ and cam-sure/, before
lang-dormant/ and fouc/.
  python3 safe-confirm/patch.py
"""
import os, re
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'live-table')
TAIL = '''<style id="tc-safeconfirm">.tc-arm{pointer-events:none!important;opacity:.55}
#scrim #confirm,#tc-ls .go,#tc-cs .go{transition:opacity .2s}
@media (max-width:640px){
html #scrim .dlg .row,html #tc-ls .b,html #tc-cs .b{flex-direction:column-reverse;gap:16px}
html #scrim .dlg .row button,html #tc-ls .b button,html #tc-cs .b button{flex:none;width:100%;height:50px;font-size:16px;font-weight:600}
html #scrim #confirm,html #tc-ls .go,html #tc-cs .go{background:none;border:1px solid rgba(255,107,107,.45);color:#FF8A8A}
html #scrim #cancel,html #tc-ls .no,html #tc-cs .no{background:var(--raise,#2A3160);border:1px solid var(--line,#2E3566);color:var(--fg,#EEF1FF)}
}</style>
<script>(function(){try{
 function T(s){try{return typeof window.tr==="function"?window.tr(s):s}catch(e){return s}}
 var sets=[["scrim","#confirm"],["tc-ls",".go"],["tc-cs",".go"]];
 function name(){var h=document.getElementById("dlgt"),t=h?(h.textContent||"").trim():"",a=T("Remove")+" ",z=" "+T("from the table?");
  return t.indexOf(a)===0&&t.slice(-z.length)===z?t.slice(a.length,t.length-z.length):""}
 sets.forEach(function(s){var ov=document.getElementById(s[0]);if(!ov)return;var go=ov.querySelector(s[1]);if(!go)return;var timer=0;
  function opened(){if(ov.hidden)return;
   if(s[0]==="scrim"){var n=name();go.textContent=n?T("Remove")+" "+n:T("Remove")}
   go.classList.add("tc-arm");clearTimeout(timer);timer=setTimeout(function(){go.classList.remove("tc-arm")},500)}
  new MutationObserver(opened).observe(ov,{attributes:true,attributeFilter:["hidden"]});
  var h=document.getElementById("dlgt");if(s[0]==="scrim"&&h)new MutationObserver(opened).observe(h,{childList:true,characterData:true,subtree:true});
 });
}catch(e){}})();</script>'''
for name in ('timecapsule-live-table.html', 'timecapsule-live-table-real.html'):
    P = os.path.join(R, name); t = open(P, encoding='utf-8').read()
    t = re.sub(r'<style id="tc-safeconfirm">.*?</style>\s*<script>.*?</script>', '', t, flags=re.S)
    b = t.rindex('</body>'); open(P, 'w', encoding='utf-8').write(t[:b] + TAIL + t[b:]); print(name, 'patched')
