"""One "Table full" tag everywhere (Gabriele 2026-12-19: "Shall we make it more visible that the
table is full?", then, about the yellow FULL on the Table page: "Here full is different. Let's
make it all the same.").
The tag: dark pill, white text, no red or warning colour.
- Tables page, card view (desktop): tag on the top right corner of the card picture; the small
  grey "Table full" under the faces is gone, so it is said once.
- Tables page, list rows and phone cards: the grey label under the faces is the same tag, small.
  An upcoming full table says "Table full" too, with a quiet "Waitlist open" next to it on desktop.
- Table page: tag on the top right corner of the picture whenever no chair is free (live or
  upcoming); the yellow FULL next to the time in the "Full" state is gone.
Idempotent, marker "tc-fulltag" in each page. Run after full-table/patch_enter.py, patch_page.py,
cards-listen/, live-cards/ and tc-bugwording; before lang-dormant/ and fouc/.
  python3 full-table/patch_tag.py
"""
import os
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
PILL = ('display:inline-flex;align-items:center;height:28px;padding:0 11px;border-radius:14px;'
        'background:rgba(18,23,50,.82);color:#EEF1FF;font-size:12.5px;font-weight:600;letter-spacing:0;text-transform:none')
SMALL = ('display:inline-flex!important;align-items:center;height:24px;padding:0 10px;border-radius:12px;max-width:none!important;'
         'background:rgba(255,255,255,.1);color:#EEF1FF!important;font-size:12.5px!important;font-weight:600;white-space:nowrap!important;line-height:1')

def patch(path, steps, css, label):
    s = open(path, encoding='utf-8').read()
    if 'tc-fulltag' in s:
        print(label + ': already patched'); return
    for old, new in steps:
        assert s.count(old) == 1, label + ': not found once: ' + old[:70]
        s = s.replace(old, new)
    b = s.rindex('</body>')
    open(path, 'w', encoding='utf-8').write(s[:b] + '<style id="tc-fulltag">' + css + '</style>' + s[b:])
    print(label + ': Table full tag')

patch(os.path.join(ROOT, 'help', 'live-pages', 'agenda.html'), [
    # card: tag on the picture, nothing under the faces
    ('data-cp="1" style="--c:${c}">${hd}<div class="cc-in">',
     'data-cp="1" style="--c:${c}">${hd}${/*tc-fulltag*/left<=0?`<span class="tcfulltag">Table full</span>`:""}<div class="cc-in">'),
    ('`${left} ${left===1?"chair":"chairs"} free`:soon?"Full · waitlist open":"Table full"}</span></div>${btn}',
     '`${left} ${left===1?"chair":"chairs"} free`:soon?`<span class="tcfs">Table full · </span>Waitlist open`:`<span class="tcfs">Table full</span>`}</span></div>${btn}'),
    # rows and phone cards: the label is the small tag
    ('`<span class="full">${/*tc-bugwording*/t.live?"Table full":"Full · waitlist open"}</span>`',
     '`<span class="full tcfp">Table full</span>${t.live?"":`<span class="tcfw">Waitlist open</span>`}`'),
], ('.tcfulltag,.tcfw{display:none}'
    'main#main .agenda .ev .cfr .full.tcfp,body.tp2 main#main .agenda .ev>.chairs .cfr .full.tcfp,'
    'body.tp2 main#main .agenda .ev.lc>.chairs .cfr .full.tcfp{' + SMALL + '}'
    '@media(min-width:641px){'
    'main article.tbl.cc{position:relative}'
    'main article.tbl.cc .tcfulltag{' + PILL + ';position:absolute;right:12px;top:12px;z-index:3;pointer-events:none}'
    'main article.tbl.cc.cli-v .tcfulltag{display:none}'
    'main article.tbl.cc .tcfs{display:none}'
    '.ev .cfr .tcfw{display:inline;margin-left:8px;color:var(--mute,#8F96C2);font-size:12.5px}'
    '}'), 'agenda')

patch(os.path.join(ROOT, 'table-detail', 'timecapsule-table.html'), [
    ('<div class="tdhd">${tdHdImg()}${isLive()?',
     '<div class="tdhd">${tdHdImg()}${/*tc-fulltag*/st.kind!=="host"&&t.seats-people().length<=0?`<span class="tcfulltag">Table full</span>`:""}${isLive()?'),
    ('<article class="tdc"><div class="tdhd"><img src="${v3img()}" alt=""></div><div class="tdm">',
     '<article class="tdc"><div class="tdhd"><img src="${v3img()}" alt="">${o.full?`<span class="tcfulltag">Table full</span>`:""}</div><div class="tdm">'),
    ('full(){return v3({when:`<span class="cc-when">Tomorrow · 19:00</span><span class="v3-tag">Full</span>`,',
     'full(){return v3({full:1,when:`<span class="cc-when">Tomorrow · 19:00</span>`,'),
], '.tdhd .tcfulltag{' + PILL + ';position:absolute;right:14px;top:14px;z-index:3;pointer-events:none}', 'table page')
