"""Live Table: a short note about Chat or Notes shows inside the side panel, not over the videos
(Gabriele 2026-12-28 2:01 PM ET: "the tip tools that appear on conference call that are related to the chat
or notes they should appear in the chat box not on the top of the frames").
- The page's short notes ("Shown on screen", "Note deleted", "Sent to ...") all come from toast(). When the
  note follows something the person just did inside the panel (a tap or a key there in the last two seconds)
  and the panel is in view, the note sits just above the writing box of the open tab, centred on the panel.
- "Note deleted · Undo" is written into the same box without toast(), so the box itself is watched too.
- Everything else (the host muted you, someone was removed, ...) stays at the top, as before. So does a note
  when the panel is closed, or on a phone when the tab is not open full screen.
Idempotent, marker "tc-paneltoast". Both live-table/*.html, after chat-box/, before lang-dormant/ and fouc/.
  python3 panel-toast/patch.py
"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BLOCK = ('<style id="tc-paneltoast">/* panel-toast: notes about Chat or Notes sit in the panel */\n'
         '.toast.tc-inp{text-align:center;box-sizing:border-box;z-index:70}\n'
         '</style>\n'
         '<script id="tc-paneltoast-js">(function(){try{var el=document.getElementById("toast"),pn=document.querySelector(".panel");'
         'if(!el||!pn||typeof window.toast!=="function")return;var last=0,orig=window.toast;'
         'function mark(e){if(e.target&&e.target.closest&&e.target.closest(".panel"))last=Date.now()}'
         '["pointerdown","click","keydown","submit"].forEach(function(ev){document.addEventListener(ev,mark,true)});'
         'function clear(){el.classList.remove("tc-inp");["left","top","bottom","max-width"].forEach(function(p){el.style.removeProperty(p)})}'
         'function place(){var r=pn.getBoundingClientRect();'
         'if(Date.now()-last>2000||r.width<200||r.height<200||r.bottom<=0||r.top>=innerHeight||r.left>=innerWidth||getComputedStyle(pn).visibility==="hidden")return clear();'
         '/* just above the writing box of the open tab; without one, near the bottom of the panel */'
         'var y=Math.min(r.bottom,innerHeight)-16,fs=pn.querySelectorAll("form.compose");'
         'for(var i=0;i<fs.length;i++){var f=fs[i].getBoundingClientRect();if(f.height>0&&f.width>0){y=f.top-8;break}}'
         'el.classList.add("tc-inp");el.style.setProperty("left",(r.left+r.width/2)+"px","important");'
         'el.style.setProperty("bottom","auto","important");el.style.setProperty("max-width",(r.width-24)+"px");'
         'el.style.setProperty("top",Math.max(r.top+8,y-el.offsetHeight)+"px","important")}'
         '/* the panel can change height right after (a line appears under the box): place again */'
         'function again(){try{if(!el.hidden&&el.classList.contains("tc-inp"))place()}catch(e){}}'
         'window.toast=function(t){orig.apply(this,arguments);try{place()}catch(e){clear()}setTimeout(again,60);setTimeout(again,350)};'
         '/* notes written straight into the box ("Note deleted · Undo") do not pass through toast(): watch the box itself */'
         'var busy=false;new MutationObserver(function(){if(busy||el.hidden)return;busy=true;try{place()}catch(e){clear()}setTimeout(again,60);setTimeout(function(){busy=false},0)}).observe(el,{childList:true,attributes:true,attributeFilter:["hidden"]});'
         '}catch(e){}})();</script>\n')
RX = re.compile(r'<style id="tc-paneltoast">.*?</script>\n', re.S)
for name in ("timecapsule-live-table.html", "timecapsule-live-table-real.html"):
    p = os.path.join(ROOT, "live-table", name)
    s = open(p, encoding="utf-8").read()
    if RX.search(s):
        n = RX.sub(lambda m: BLOCK, s, 1)
    else:
        m = re.search(r'<script id="tc-chatbox-js">.*?</script>\n?', s, re.S)
        assert m, name
        n = s[:m.end()] + BLOCK + s[m.end():]
    if n != s:
        open(p, "w", encoding="utf-8").write(n); print("patched", name)
    else:
        print("unchanged", name)
