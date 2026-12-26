"""Gabriele 2026-12-26: the "Chair saved." note "is a bit confusing. It stays for too long and it looks like
I need to click on undo to collapse it. Also what does it do to the calendar?" and "Is it correct the white color?"

- It leaves after 4 seconds (was 7) and a tap anywhere, on the note or on the page, closes it at once.
- "It's in your calendar." is gone from the note: the prototype adds nothing to a calendar, and the
  "Add to my calendar" switch in the sheet already says it.
- "Make it consistent with the others tooltips or popups": the note, and the short notes that follow it on
  these pages ("Chair given back." and the like), take the look of the site's tip bubbles (#2A3270, light text)
  instead of white, so the teal Undo is easy to read.
Tables page and Host a table. Run after seat-note/patch.py, before lang-dormant/ and fouc/.
Idempotent, marker "tc-seatcalm". No new strings.
"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ['help/live-pages/agenda.html', 'help/live-pages/create.html', 'invite/pages/agenda.html', 'invite/pages/create.html']
CAL = '''${cal?` <span>It's in your calendar.</span>`:""}'''
OFF_OLD = '''  const off=()=>{el.classList.remove("on","tsn")};'''
OFF_NEW = '''  const away=e=>{if(!el.contains(e.target))off()};/*tc-seatcalm*/
  const off=()=>{el.classList.remove("on","tsn");el.onclick=null;clearTimeout(tt);document.removeEventListener("pointerdown",away,true)};
  el.onclick=off;
  setTimeout(()=>{if(el.classList.contains("tsn"))document.addEventListener("pointerdown",away,true)},300);'''
T_OLD = '''  tt=setTimeout(off,7000);'''
T_NEW = '''  tt=setTimeout(off,4000);'''
CSS = '''<style id="tc-seatcalm">
.toast{background:#2A3270;color:#EEF1FF;box-shadow:0 12px 32px rgba(6,9,28,.5)}
.toast.tsn{cursor:pointer}
</style>'''
for rel in FILES:
    p = os.path.join(ROOT, rel); s = open(p, encoding='utf8').read()
    if 'tc-seatcalm' in s: print('already', rel); continue
    a = s.index('function confirmSeat(){/*tc-seatnote*/'); b = s.index('\n}\n', a)
    fn = s[a:b]
    for old, new in ((CAL, ''), (OFF_OLD, OFF_NEW), (T_OLD, T_NEW)):
        assert fn.count(old) == 1, (rel, old)
        fn = fn.replace(old, new)
    s = s[:a] + fn + s[b:]
    k = s.rfind('</body>'); s = s[:k] + CSS + s[k:]
    open(p, 'w', encoding='utf8').write(s); print(rel)
