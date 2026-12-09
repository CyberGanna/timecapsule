"""Gabriele 2026-12-09 (screenshot of the "Reserve your seat" pop-up): "Unify this accordingly too".

The pop-up for saving a chair at an upcoming table (Tables page, Host a table) follows the Tables card,
like the join pop-up (join-layout/): one column, one piece, no boxes inside it.
  heading "Reserve your seat"
  topic dot + name on the left, day and time on the right
  serif title, "with <host> · <country>", "60 minutes · <language>"
  every chair in one row (faces, dashed free chairs), "N chairs free"
  the two switches (remind me, calendar), the TimeCoins line without its box, Cancel / Confirm seat
Gone: the boxed table summary with its picture tile, the icon list (date, minutes, seats taken, language),
"N seats left at this table" and the "At the table" name list (the chairs row says the same).
No new words. Needs the tc-joincard styles (join-layout/patch_card.py), so run after it; before fouc/.
Idempotent, marker "tc-seatcard".
"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ['help/live-pages/agenda.html', 'help/live-pages/create.html', 'invite/pages/agenda.html', 'invite/pages/create.html']
BLOCK = re.compile(r'<div class="jg"><div class="jl">\s*<div class="sum" style="margin-top:0">\$\{sumHTML\(t\)\}</div>.*?'
                   r'<div class="shd"><h2 id="sh-t">Reserve your seat</h2>.*?(\$\{aliasHTML\(\)\})\s*'
                   r'(<label class="tog">.*?</label>)\s*(<label class="tog">.*?</label>)\s*(<div class="coinnote">.*?</div>)\s*'
                   r'(<div class="acts">.*?</div>)</div></div>', re.S)
NEW = (r'<div class="rs tc-jv"><!--tc-seatcard--><div class="shd"><h2 id="sh-t">Reserve your seat</h2></div>' '\n'
       r'    <div class="jc"><div class="jc-top"><span class="jc-topic"><i></i>${t.theme}</span><span class="rs-when">${longWhen(t.when)}</span></div>' '\n'
       r'    <h3 class="jc-t">${t.title}</h3>' '\n'
       r'    <div class="jc-host">with <b>${t.host}</b>${t.country?" · "+t.country:""}</div>' '\n'
       r'    <div class="jc-host rs-meta"><span>60 minutes</span> · <span>${t.lang}</span></div>' '\n'
       r'    <div class="jc-faces">${t.people.map(p=>`<span>${av(p)}</span>`).join("")}${Array.from({length:Math.max(0,left)},()=>`<em aria-hidden="true"></em>`).join("")}</div>' '\n'
       r'    <div class="jc-free">${left>0?`${left} ${left===1?"chair":"chairs"} free`:"Table full"}</div></div>' '\n'
       r'    \1' '\n'
       r'    <div class="rs-opts">\2' '\n' r'    \3</div>' '\n'
       r'    \4' '\n'
       r'    \5</div>')
ADD_OLD = 'document.getElementById("sheet").style.setProperty("--c",c); document.getElementById("sheet").classList.add("join");'
ADD_NEW = 'document.getElementById("sheet").style.setProperty("--c",c); document.getElementById("sheet").classList.remove("join");'
CSS = '''<style id="tc-seatcard">
#sheet .rs{min-width:0}
#sheet .rs .shd{padding-right:40px}
#sheet .rs .rs-when{color:#A9B0D6;white-space:nowrap}
#sheet .rs .rs-meta{margin-top:3px}
#sheet .rs .jc-faces{justify-content:flex-start;gap:10px}
#sheet .rs .jc-free{text-align:left}
#sheet .rs .rs-opts{margin-top:22px;padding-top:8px;border-top:1px solid var(--line)}
#sheet .rs .coinnote{background:none;padding:0;border-radius:0;margin-top:18px;align-items:flex-start}
#sheet .rs .coinnote i{margin-top:2px}
#sheet .rs .acts{margin-top:22px}
@media (min-width:761px){#sheet:has(.rs){max-width:500px;padding:28px}}
</style>'''
for rel in FILES:
    p = os.path.join(ROOT, rel); s = open(p, encoding='utf8').read()
    assert 'tc-joincard' in s, rel + ': run join-layout/patch_card.py first'
    if 'tc-seatcard' in s: print('already', rel); continue
    s, n = BLOCK.subn(NEW, s)
    assert n == 1 and s.count(ADD_OLD) == 1, (rel, n, s.count(ADD_OLD))
    s = s.replace(ADD_OLD, ADD_NEW)
    k = s.rfind('</body>'); s = s[:k] + CSS + s[k:]
    open(p, 'w', encoding='utf8').write(s); print(rel)
