"""Create a table, Invite list: a quiet "Untick all" / "Tick all" link next to the
Invite label (Gabriele 2026-11-30, "add the link here instead"). "Keep it separate"
no longer changes who is ticked. Usage: python3 invite-all/patch.py"""
import json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
D = {"Untick all": ["Deseleziona tutti", "Desmarcar todos", "Αποεπιλογή όλων"], "Tick all": ["Seleziona tutti", "Marcar todos", "Επιλογή όλων"]}
SEP = '/*tc-sep-untick*/var cv=conv();if(cv&&cv.ppl)[].forEach.call(document.querySelectorAll("#tcasked input"),function(i){i.checked=!!round});'
JS = ('<script>/*tc-inv-all*/(function(){function sync(){var b=document.getElementById("tcasked");if(!b||b.hidden)return;var l=b.querySelector(".l");if(!l)return;'
      'var ins=[].slice.call(b.querySelectorAll("input"));if(ins.length<2){var o=b.querySelector(".tcall");if(o)o.remove();return}'
      'var a=b.querySelector(".tcall");if(!a){l.insertAdjacentHTML("afterend",\'<button type="button" class="tcall"></button>\');a=b.querySelector(".tcall");'
      'var w=document.createElement("div");w.className="tcinvh";l.parentNode.insertBefore(w,l);w.appendChild(l);w.appendChild(a)}'
      'var all=ins.every(function(i){return i.checked});var t=all?"Untick all":"Tick all";var d=all?"1":"0";var L=window.TCI18N&&TCI18N.lang,ix={it:0,es:1,el:2}[L],DD=window.TCI18N_DICT||{},tx=(ix!=null&&DD[t])?DD[t][ix]:t;if(a.dataset.all!==d||a.textContent!==tx){a.dataset.all=d;a.textContent=tx}}'
      'document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest("#tcasked .tcall");if(!a)return;e.preventDefault();var on=a.dataset.all!=="1";'
      '[].forEach.call(document.querySelectorAll("#tcasked input"),function(i){i.checked=on});sync();if(typeof ntPreview==="function")ntPreview()},true);'
      'document.addEventListener("change",function(e){if(e.target.closest&&e.target.closest("#tcasked"))sync()});'
      'var pend=0;new MutationObserver(function(){if(pend)return;pend=1;requestAnimationFrame(function(){pend=0;sync()})}).observe(document.body,{childList:true,subtree:true,attributes:true,attributeFilter:["hidden"]});setTimeout(sync,300);[600,1200,2000,3500].forEach(function(ms){setTimeout(sync,ms)});document.addEventListener("click",function(e){if(e.target.closest&&e.target.closest("[data-lang],.tch-lang,[data-tci-lang]"))setTimeout(sync,100)})})();</script>'
      '<style>#cpage .tcinvh{display:flex;flex-direction:column;align-items:flex-start;gap:2px;margin-bottom:4px}#cpage .tcinvh .l{margin:0}'
      '#cpage .tcall{background:none;border:0;padding:0;color:#5FE0DE;font:inherit;font-size:13px;cursor:pointer}#cpage .tcall:hover{text-decoration:underline}</style>')
for rel in ["help/live-pages/create.html"]:
    f = root / rel; s = f.read_text(); s0 = s
    s = s.replace(SEP, "")
    if "tc-inv-all" not in s:
        i = s.rindex("</body>"); s = s[:i] + JS + s[i:]
        H = 'window.TCI18N_DICT={'; h = s.index(H) + len(H)
        for k, v in D.items():
            if json.dumps(k) + ':[' not in s: s = s[:h] + json.dumps(k) + ':' + json.dumps(v, ensure_ascii=False) + ',' + s[h:]
    if s != s0: f.write_text(s); print("patched", rel)
