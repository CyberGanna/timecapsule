"""Gabriele 2026-12-09: "is this other popup redundant?" (the "You're in!" pop-up after Confirm seat). Yes:
it repeated the time, the chairs and the title one second after the pop-up where you just read them.
He chose "Remove it, show a short note".

After Confirm seat the pop-up now simply closes. The table's button says "Chair saved" (as before) and a
small note at the bottom says "Seat reserved. We'll remind you 10 minutes before." (+ "It's in your calendar."
if chosen) with an Undo link that gives the seat back ("Seat released."). The note stays 7 seconds.
New strings in EN/IT/ES (Greek paused): "Seat reserved.", "We'll remind you 10 minutes before.",
"It's in your calendar.". The old screen is kept in the page as confirmSeatOld (not called) so it can come back.
Tables page and Host a table. Run after seat-sheet/patch.py, before fouc/. Idempotent, marker "tc-seatnote".
"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ['help/live-pages/agenda.html', 'help/live-pages/create.html', 'invite/pages/agenda.html', 'invite/pages/create.html']
FN = re.compile(r'\nfunction confirmSeat\(\)\{(.*?\n)\}\n', re.S)
NEW = r'''
function confirmSeat(){/*tc-seatnote*/
  const t=cur, rem=document.getElementById("rem").checked, cal=document.getElementById("cal").checked;
  state.joined.add(t.id); t._new=1;
  closeSheet(); render();
  const el=document.getElementById("toast");
  el.innerHTML=`<span>Seat reserved.</span>${rem?` <span>We'll remind you 10 minutes before.</span>`:""}${cal?` <span>It's in your calendar.</span>`:""} <button type="button" class="tsn-undo">Undo</button>`;
  el.classList.add("on","tsn"); clearTimeout(tt);
  const off=()=>{el.classList.remove("on","tsn")};
  el.querySelector(".tsn-undo").onclick=e=>{e.stopPropagation();state.joined.delete(t.id);delete t._new;render();off();toast("Seat released.")};
  tt=setTimeout(off,7000);
}
'''
CSS = '''<style id="tc-seatnote">
.toast.tsn{pointer-events:auto;display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:4px 6px;text-align:center}
@media (max-width:760px){.toast.tsn{left:16px;right:16px;max-width:none;transform:translate(0,20px);justify-content:flex-start;text-align:left;line-height:1.4}.toast.tsn.on{transform:translate(0,0)}.toast.tsn .tsn-undo{margin-left:auto}}
.toast .tsn-undo{appearance:none;background:none;border:0;padding:4px 2px 4px 8px;margin:0;font:inherit;font-weight:600;cursor:pointer;text-decoration:underline;text-underline-offset:3px}
</style>'''
DICT = {"Seat reserved.": ["Posto riservato.", "Asiento reservado."],
        "We'll remind you 10 minutes before.": ["Ti avvisiamo 10 minuti prima.", "Te avisamos 10 minutos antes."],
        "It's in your calendar.": ["È nel tuo calendario.", "Está en tu calendario."]}
for rel in FILES:
    p = os.path.join(ROOT, rel); s = open(p, encoding='utf8').read()
    if 'tc-seatnote' in s: print('already', rel); continue
    m = FN.search(s); assert m and "You're in!" in m.group(1), rel
    old = '\nfunction confirmSeatOld(){' + m.group(1) + '}\n'
    s = s[:m.start()] + old + NEW + s[m.end():]
    assert 'let tt; function toast(' in s, rel
    d = re.search(r'window\.TCI18N_DICT\s*=\s*\{', s)
    add = ''.join('"%s":["%s","%s"],' % (k, v[0], v[1]) for k, v in DICT.items() if '"%s":[' % k not in s)
    s = s[:d.end()] + add + s[d.end():]
    k = s.rfind('</body>'); s = s[:k] + CSS + s[k:]
    open(p, 'w', encoding='utf8').write(s); print(rel)
