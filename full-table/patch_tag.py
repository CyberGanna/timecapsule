"""Tables page, desktop and tablet: make it plain that a live table is full.
Gabriele 2026-12-19: "Shall we make it more visible that the table is full?"
- Card view: a "Table full" tag on the top right corner of the card picture, same look as the
  "Listening" tag that sits on the top left; the small grey "Table full" under the faces is gone,
  so it is said once. The tag hides while the picture shows the video faces.
- List row: the small grey "Table full" under the faces becomes the same calm tag.
No red, no warning colour. Phones (640px and below) unchanged.
Idempotent, marker "tc-fulltag". Run after full-table/patch_enter.py, cards-listen/ and
tc-bugwording; before lang-dormant/ and fouc/.
  python3 full-table/patch_tag.py
"""
import os
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'help', 'live-pages', 'agenda.html')
s = open(A, encoding='utf-8').read()
if 'tc-fulltag' in s:
    print('agenda: already patched')
else:
    def rep(old, new):
        global s
        assert s.count(old) == 1, 'not found once: ' + old[:60]
        s = s.replace(old, new)
    # card: tag on the picture, nothing under the faces
    rep('data-cp="1" style="--c:${c}">${hd}<div class="cc-in">',
        'data-cp="1" style="--c:${c}">${hd}${/*tc-fulltag*/left<=0&&!soon?`<span class="tcft">Table full</span>`:""}<div class="cc-in">')
    rep('`${left} ${left===1?"chair":"chairs"} free`:soon?"Full · waitlist open":"Table full"}</span></div>${btn}',
        '`${left} ${left===1?"chair":"chairs"} free`:soon?"Full · waitlist open":`<span class="tcfs">Table full</span>`}</span></div>${btn}')
    # list row: the label is a tag
    rep('`<span class="full">${/*tc-bugwording*/t.live?"Table full":"Full · waitlist open"}</span>`',
        '`<span class="full${t.live?" tcfp":""}">${/*tc-bugwording*/t.live?"Table full":"Full · waitlist open"}</span>`')
    CSS = ('<style id="tc-fulltag">.tcft{display:none}'
           '@media(min-width:641px){'
           'main article.tbl.cc{position:relative}'
           'main article.tbl.cc .tcft{display:inline-flex;align-items:center;position:absolute;right:12px;top:12px;z-index:3;height:28px;'
           'padding:0 11px;border-radius:14px;background:rgba(18,23,50,.82);color:#EEF1FF;font-size:12.5px;font-weight:600;pointer-events:none}'
           'main article.tbl.cc.cli-v .tcft{display:none}'
           'main article.tbl.cc .tcfs{display:none}'
           '.ev .cfr .full.tcfp{display:inline-flex;align-items:center;height:24px;padding:0 10px;border-radius:12px;'
           'background:rgba(255,255,255,.1);color:#EEF1FF;font-size:12.5px;font-weight:600}'
           '}</style>')
    b = s.rindex('</body>')
    s = s[:b] + CSS + s[b:]
    open(A, 'w', encoding='utf-8').write(s); print('agenda: Table full tag on full live cards and rows')
