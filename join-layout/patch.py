"""Gabriele 2026-12-09 ("can we arrange this a bit better?"): the join pop-up with the camera check
("Ready to join?" / "Welcome back") on the Tables page, Host a table and the Table page.

After Alias was switched off the right side was short and floated beside a tall preview, with the
three device buttons off-centre under the video. Now:
- Mic, Camera and Blur are round buttons INSIDE the preview, bottom centre (their names show on hover);
  the name moves to the top left of the preview, the mic level to the top right
- the two sides have the same height: the text starts level with the top of the preview and
  "Not now / Join the table" end level with its bottom
- phone: the preview is full width (5:4) with the same buttons inside, so the whole pop-up fits one screen
- Table page only: its green LIVE box becomes the same green LIVE line as on the Tables page and the
  "Listen first and speak in turns..." note goes (already gone on the Tables page, join-sheet/)

No new words. Idempotent, marker "tc-joinlayout".
ORDER after a rebuild: join-sheet/ and the satlock/, alias, no-alias/ patches first, then this, then fouc/.
"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ['help/live-pages/agenda.html', 'help/live-pages/create.html', 'help/live-pages/table.html',
         'invite/pages/agenda.html', 'invite/pages/create.html', 'invite/pages/table.html',
         'table-detail/timecapsule-table.html']
JG = re.compile(r'<div class="jg"><div class="jl">(\s*)<div class="pv" id="pv">')
BADGE = re.compile(r'<span class="badge live" style="margin-bottom:12px"><span class="blink"></span>LIVE · '
                   r'<b class="lmin" style="font-weight:inherit">(\$\{[^`]*?\}) min</b></span>')
NOTE = re.compile(r'\n\s*<p class="anote" style="margin-top:16px">Listen first and speak in turns\. '
                  r'The host can mute anyone to keep the table calm\.</p>')
CSS = '''<style id="tc-joinlayout">
.tc-jv .shlive{display:inline-block;margin:0 0 12px;font-size:13px;font-weight:600;letter-spacing:.14em;color:#3DDC84;white-space:nowrap}
.tc-jv .shlive span{color:#A9B0D6;font-weight:400;letter-spacing:0;margin-left:6px}
.tc-jv .jl{position:relative}
.tc-jv .ctl{position:absolute;left:0;right:0;bottom:14px;margin:0;gap:10px;z-index:2;pointer-events:none}
.tc-jv .cb,.tc-jv .cb[data-cam=blur]{pointer-events:auto;position:relative;width:46px;height:46px;padding:0;border-radius:50%;justify-content:center;gap:0;background:rgba(9,11,28,.62);border:1px solid rgba(255,255,255,.18);color:#fff;-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px);transition:background .15s,border-color .15s}
.tc-jv .cb svg{width:22px;height:22px}
.tc-jv .cb:not(.on):not([data-cam=blur]){background:rgba(229,84,104,.92);border-color:transparent;color:#fff}
.tc-jv .cb[data-cam=blur].on{background:rgba(23,195,200,.92);border-color:transparent;color:#0B1030}
.tc-jv .cb:focus-visible{outline:2px solid #fff;outline-offset:2px}
.tc-jv .cb span{position:absolute;left:50%;bottom:calc(100% + 8px);transform:translateX(-50%);padding:4px 9px;border-radius:8px;background:rgba(9,11,28,.85);color:#EEF1FF;font-size:12px;white-space:nowrap;opacity:0;pointer-events:none;transition:opacity .15s}
@media (hover:hover){.tc-jv .cb:hover span{opacity:1}}
.tc-jv .cb:focus-visible span{opacity:1}
.tc-jv .tagme{top:12px;bottom:auto}
.tc-jv .lvl{top:12px;bottom:auto}
@media (min-width:761px){
.sheet.join .jg.tc-jv{align-items:stretch;gap:30px}
.tc-jv .jl{display:grid;grid-template-columns:minmax(0,1fr);min-width:0}
.tc-jv .jl::before{content:"";grid-area:1/1;align-self:start;width:100%;aspect-ratio:16/9;pointer-events:none}
.tc-jv .jl .pv{grid-area:1/1;aspect-ratio:auto;width:auto;height:auto;min-width:0;margin:0}
.tc-jv .jr{display:flex;flex-direction:column;min-width:0}
.tc-jv .jr .shd{padding-top:2px}
.tc-jv .jr .acts{margin-top:auto;padding-top:22px}
}
@media (max-width:760px){
.sheet.join .jg.tc-jv .jl{display:block;order:1;margin-top:16px}
.sheet.join .jg.tc-jv .pv{display:block;width:100%;height:auto;max-height:none;aspect-ratio:5/4;margin:0;align-self:auto}
.sheet.join .jg.tc-jv .selfie{width:72%}
.sheet.join .jg.tc-jv .jr>.sum{margin-top:14px}
}
</style>'''
for rel in FILES:
    p = os.path.join(ROOT, rel); s = open(p, encoding='utf8').read()
    if 'tc-joinlayout' in s: print('already', rel); continue
    s, n = JG.subn(r'<div class="jg tc-jv"><div class="jl">\1<div class="pv" id="pv">', s)
    assert n == 1, (rel, n)
    s, nb = BADGE.subn(r'<span class="cc-live shlive">LIVE<span class="lmin" data-of="1">\1 of 60 min</span></span>', s)
    s, nn = NOTE.subn('', s)
    k = s.rfind('</body>'); s = s[:k] + CSS + s[k:] if k >= 0 else s + CSS
    open(p, 'w', encoding='utf8').write(s); print(rel, 'badge', nb, 'note', nn)
