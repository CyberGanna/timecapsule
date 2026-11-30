"""Create a table, Host again (Gabriele 2026-11-30):
- page title "Host again" (not "Open a table") while it is a round;
- no "Keep it separate";
- earlier participants are listed unticked; under the Invite label a link
  "Invite previous participants" ticks them all and then turns into "Uncheck all";
- the round line ("Round N of ... It goes in the same Conversation.") sits under it.
Usage: python3 invite-all/patch.py (after again-round + asked-state)"""
import json, re, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
D = {"Invite previous participants": ["Invita i partecipanti precedenti", "Invitar a los participantes anteriores", "Κάλεσε τους προηγούμενους συμμετέχοντες"],
     "Uncheck all": ["Deseleziona tutti", "Desmarcar todos", "Αποεπιλογή όλων"]}
f = root / "help/live-pages/create.html"; s = f.read_text()
s = s.replace(' <button type="button" data-rnd="0">Keep it separate</button>', '')
s = s.replace("(c.ppl||INV().indexOf(n)>=0)?' checked':''", "(!c.ppl&&INV().indexOf(n)>=0)?' checked':''")
s = s.replace("""'<label class="tca"><input type="checkbox"'+""", """'<label class="tca"><input type="checkbox"'+(c.ppl?' data-prev="1"':'')+""", 1)
JS = ('<script id="tc-inv-round">/*tc-inv-round*/(function(){'
 'function T(t){var L=window.TCI18N&&TCI18N.lang,ix={it:0,es:1,el:2}[L],D=window.TCI18N_DICT||{};return ix!=null&&D[t]?D[t][ix]:t}'
 'function place(){var pg=document.getElementById("cpage");if(!pg)return;var box=pg.querySelector("#tcround"),inv=pg.querySelector("#tcasked");if(!box||!inv)return;'
 'var rd=!!pg.querySelector("#tcround .tcr i"),h=pg.querySelector("h1");if(h){var ht=T(rd?"Host again":"Open a table");if(h.textContent!==ht)h.textContent=ht}'
 'var l=inv.querySelector(".l"),pv=[].slice.call(inv.querySelectorAll("input[data-prev]")),a=inv.querySelector(".tcprev");'
 'if(!inv.hidden&&l){if(pv.length){if(!a){l.insertAdjacentHTML("afterend",\'<button type="button" class="tcprev"></button>\');a=inv.querySelector(".tcprev")}'
 'var all=pv.every(function(i){return i.checked}),tx=T(all?"Uncheck all":"Invite previous participants");if(a.textContent!==tx)a.textContent=tx;a.dataset.all=all?"1":"0";'
 'if(a.nextElementSibling!==box)a.insertAdjacentElement("afterend",box)}else{if(a)a.remove();if(l.nextElementSibling!==box)l.insertAdjacentElement("afterend",box)}}'
 'else{var ta=pg.querySelector("#ntq"),o=ta&&ta.closest(".opt");if(o&&box.parentNode!==o)o.appendChild(box)}}'
 'document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest("#tcasked .tcprev");if(!a)return;e.preventDefault();var on=a.dataset.all!=="1";'
 '[].forEach.call(document.querySelectorAll("#tcasked input[data-prev]"),function(i){i.checked=on});place();if(typeof ntPreview==="function")ntPreview()},true);'
 'document.addEventListener("change",function(e){if(e.target.closest&&e.target.closest("#tcasked"))place()});'
 'var pend=0;new MutationObserver(function(){if(pend)return;pend=1;requestAnimationFrame(function(){pend=0;place()})}).observe(document.body,{childList:true,subtree:true,attributes:true,attributeFilter:["hidden"]});'
 '[300,1200,2500].forEach(function(ms){setTimeout(place,ms)})})();</script>'
 '<style id="tc-inv-round-css">#cpage #tcasked #tcround .tcr{margin:2px 0 8px;font-size:13.5px}'
 '#cpage .tcprev{display:block;background:none;border:0;padding:0;margin:2px 0 6px;color:#5FE0DE;font:inherit;font-size:13.5px;cursor:pointer;text-decoration:underline;text-underline-offset:3px}</style>')
s = re.sub(r'<script id="tc-inv-round">.*?</script><style id="tc-inv-round-css">.*?</style>', '', s, flags=re.S)
i = s.rindex("</body>"); s = s[:i] + JS + s[i:]
H = 'window.TCI18N_DICT={'; h = s.index(H) + len(H)
for k, v in D.items():
    if json.dumps(k) + ':[' not in s: s = s[:h] + json.dumps(k) + ':' + json.dumps(v, ensure_ascii=False) + ',' + s[h:]
f.write_text(s); print("patched", f.relative_to(root))
