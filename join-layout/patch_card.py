"""Gabriele 2026-12-09: "Maybe we should use card view as template" (with a screenshot of a Tables page card).

The right side of the join pop-up (camera check) is now laid out like the Tables page card:
  heading ("Welcome back" / "Ready to join?")
  topic dot + name on the left, green LIVE line on the right
  the table title in the serif (Literata), "with <host> · <country>"
  every chair in one row (faces, then dashed free chairs), "N chairs free" under it
  Not now / Join the table
The small picture tile and the "N people talking with X" line are gone (the camera preview is the picture).
No new words: all strings are the card's.
Run after join-layout/patch.py and patch_unify.py, before fouc/. Idempotent, marker "tc-joincard".
"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AGENDA = ['help/live-pages/agenda.html', 'help/live-pages/create.html', 'invite/pages/agenda.html', 'invite/pages/create.html']
TABLE = ['help/live-pages/table.html', 'invite/pages/table.html', 'table-detail/timecapsule-table.html']
BLOCK = re.compile(r'<div class="shd">(<span class="cc-live shlive">.*?</span></span>)\s*(<h2 id="sh-t">.*?</h2>)\s*</div>\s*'
                   r'<div class="sum">\$\{sumHTML\(t?\)\}</div>\s*'
                   r'<div class="who" style="margin-top:16px">.*?</div>(?=\s*\$\{)', re.S)
def card(live, h2, topic, place):
    return ('<div class="shd">' + h2 + '</div>\n'
            '    <div class="jc"><!--tc-joincard--><div class="jc-top"><span class="jc-topic"><i></i>${' + topic + '}</span>' + live + '</div>\n'
            '    <h3 class="jc-t">${t.title}</h3>\n'
            '    <div class="jc-host">with <b>${t.host}</b>' + place + '</div>\n'
            '    <div class="jc-faces">${t.people.map(p=>`<span>${av(p)}</span>`).join("")}${Array.from({length:Math.max(0,t.seats-t.people.length)},()=>`<em aria-hidden="true"></em>`).join("")}</div>\n'
            '    <div class="jc-free">${(n=>n>0?`${n} ${n===1?"chair":"chairs"} free`:"Table full")(t.seats-t.people.length)}</div></div>')
CSS = '''<style id="tc-joincard">
#sheet .tc-jv .jr .shd h2{margin:0}
#sheet .tc-jv .jc{margin-top:18px;min-width:0}
#sheet .tc-jv .jc-top{display:flex;align-items:center;justify-content:space-between;gap:10px;font-size:13px;color:#C9CFF0}
#sheet .tc-jv .jc-topic{display:flex;align-items:center;gap:8px;min-width:0}
#sheet .tc-jv .jc-topic i{width:8px;height:8px;border-radius:50%;background:var(--c);flex:none}
#sheet .tc-jv .jc-top .shlive{display:inline;margin:0;order:0}
#sheet .tc-jv .jc-t{font-family:Literata,Georgia,serif;font-weight:500;font-size:23px;line-height:1.28;letter-spacing:-.005em;color:#EEF1FF;margin:14px 0 4px;padding-bottom:.12em}
#sheet .tc-jv .jc-host{font-size:13.5px;color:#A9B0D6}
#sheet .tc-jv .jc-host b{color:#C9CFF0;font-weight:500}
#sheet .tc-jv .jc-faces{display:flex;justify-content:space-between;gap:5px;margin-top:22px}
#sheet .tc-jv .jc-faces>span,#sheet .tc-jv .jc-faces>em{flex:0 1 40px;min-width:0;aspect-ratio:1;border-radius:50%;overflow:hidden;display:block}
#sheet .tc-jv .jc-faces svg,#sheet .tc-jv .jc-faces img{width:100%;height:100%;display:block}
#sheet .tc-jv .jc-faces>em{box-sizing:border-box;border:1.5px dashed rgba(238,241,255,.28)}
#sheet .tc-jv .jc-free{margin-top:10px;font-size:13px;color:#A9B0D6;text-align:center}
@media (min-width:761px){#sheet .tc-jv .jr .acts{padding-top:18px}}
@media (max-width:760px){#sheet .tc-jv .jc-t{font-size:21px}#sheet .tc-jv .jc-faces{margin-top:18px}}
</style>'''
for rel in AGENDA + TABLE:
    p = os.path.join(ROOT, rel); s = open(p, encoding='utf8').read()
    assert 'tc-jv' in s, rel + ': run join-layout/patch.py first'
    if 'tc-joincard' in s: print('already', rel); continue
    ag = rel in AGENDA
    topic = 't.theme' if ag else 't.topic'
    place = '${t.country?" · "+t.country:""}' if ag else '${(typeof PROF!=="undefined"&&PROF[t.host])?" · "+PROF[t.host][0]:""}'
    s, n = BLOCK.subn(lambda m: card(m.group(1), m.group(2), topic, place), s)
    assert n == 1, (rel, n)
    k = s.rfind('</body>'); s = s[:k] + CSS + s[k:]
    open(p, 'w', encoding='utf8').write(s); print(rel)
