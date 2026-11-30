"""Create a table, round N (Gabriele 2026-11-30): the round line ("Round 2 of ... everyone
from round 1 is invited. Keep it separate") sits under the Invite label, right above the
people it talks about. Who is ticked is the host's choice; a round keeps the question, not the people.
Replaces the short-lived "Tick all" link. Usage: python3 invite-all/patch.py"""
import re, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
JS = ('<script id="tc-inv-round">/*tc-inv-round*/(function(){function place(){var pg=document.getElementById("cpage");if(!pg)return;var box=pg.querySelector("#tcround"),inv=pg.querySelector("#tcasked");if(!box||!inv)return;'
      'if(!inv.hidden){var l=inv.querySelector(".l");if(l&&l.nextElementSibling!==box)l.insertAdjacentElement("afterend",box)}'
      'else{var ta=pg.querySelector("#ntq"),o=ta&&ta.closest(".opt");if(o&&box.parentNode!==o)o.appendChild(box)}}'
      'var pend=0;new MutationObserver(function(){if(pend)return;pend=1;requestAnimationFrame(function(){pend=0;place()})}).observe(document.body,{childList:true,subtree:true,attributes:true,attributeFilter:["hidden"]});'
      'setTimeout(place,300)})();</script>'
      '<style id="tc-inv-round-css">#cpage #tcasked #tcround .tcr{margin:2px 0 8px;font-size:13.5px}</style>')
f = root / "help/live-pages/create.html"; s = f.read_text()
s = re.sub(r'<script>/\*tc-inv-all\*/.*?</script><style>#cpage \.tcinvh.*?</style>', '', s, flags=re.S)
s = re.sub(r'<script id="tc-inv-round">.*?</script><style id="tc-inv-round-css">.*?</style>', '', s, flags=re.S)
i = s.rindex("</body>"); s = s[:i] + JS + s[i:]
f.write_text(s); print("patched", f.relative_to(root), "tick-all removed" if "tc-inv-all" not in s else "TICK-ALL STILL THERE")
