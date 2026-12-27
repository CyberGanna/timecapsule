"""Calmer list rows on phones (Gabriele 2026-12-26, after "How would Apple design this section?").
Phones only (max-width 640px); desktop and tablet unchanged. Replaces the solid white lines of
row-lines/ on these lists (his words: "I have a problem with the white lines").
- The rows of a list sit on one slightly lighter background that runs from the left screen edge to the
  right one, with a faint line between rows that is only as wide as the event (page margin to page
  margin) (his words 2026-12-26 10:09 PM: "background lighter from left to right and lines only event
  size"). Date squares a bit brighter. (AM/PM times: see ampm/.)
- Colour only where it means something: teal on the word you can tap (Save), amber on a table that
  starts in under 15 minutes, grey for "N chairs free" and the other countdowns.
- Save is a small box with soft corners, never a round pill ("The buttons need to be not as topic
  tabs": round pills are for topics only).
- "Chair saved" box 90px wide with its own column, so the words are not cramped and never sit on the
  question (Gabriele 2026-12-27: "increase slightly so the text is not so cramped").
- "starting now" is wider than the time column, so "now" goes on a second line (Gabriele 2026-12-27:
  "Go to another line with now").
- Section headings are bold with their note in grey underneath.
Pages: agenda.html (every list section without live cards), mytables.html, Profile v2 row lists.
Idempotent. ORDER after a rebuild: after row-lines/, tables-calm/ and controls-rule/; before
lang-dormant/ and fouc/.
  python3 calm-rows/patch.py
"""
import os, re
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
LINE = 'rgba(255,255,255,.16)'
GREY = '#8F96C2'
BTN = 'color:#17C3C8;background:#2B315C;border:1px solid #3D4474;border-radius:9px'

S = 'body.tp2 main#main .sec .agenda:has(> .ev):not(:has(.lc))'
AGENDA_CSS = f"""
{S}{{border-top:0;background:#20264A;margin-left:-20px;margin-right:-20px}}
{S} .ev{{padding:13px 20px!important;border-bottom-color:transparent;position:relative;grid-template-columns:64px minmax(0,1fr) 70px!important;column-gap:6px!important}}
{S} .ev + .ev:before{{content:"";position:absolute;left:20px;right:20px;top:0;height:1px;background:{LINE};pointer-events:none}}
{S} .cdn{{white-space:nowrap!important;display:block}}
{S} .tm b{{white-space:nowrap;font-size:14.5px}}
.tc-ap{{font-style:normal;font-size:.66em;font-weight:500;margin-left:2px;opacity:.75}}
{S} .cdn:not(.tc-soon){{color:{GREY}}}
{S} .cdn.tc-now{{white-space:normal!important;line-height:1.25}}
{S} .cfn{{color:{GREY};font-weight:400}}
{S} .jbtn.on{{height:32px;min-height:32px;width:90px!important;min-width:0;padding:0!important;margin-left:0!important;font-size:12px!important;border-radius:9px;white-space:nowrap;justify-self:end}}
{S} .ev:has(.jbtn.on){{grid-template-columns:64px minmax(0,1fr) 90px!important}}
{S} .jbtn.ghost{{{BTN};height:32px;min-height:32px;width:70px;min-width:0;padding:0;justify-self:end}}
body.tp2 main#main .sec > .sh h2{{font-weight:600;font-size:23px;letter-spacing:-.3px;line-height:1.15}}
body.tp2 main#main .sec:has(> .agenda > .ev):not(:has(.lc)) > .sh{{flex-direction:column;align-items:flex-start;gap:2px}}
body.tp2 main#main .sec:has(> .agenda > .ev):not(:has(.lc)) > .sh > span{{color:{GREY};font-size:14px}}
"""
AGENDA_JS = """(function(){function t(){var n=Date.now(),l=document.querySelectorAll('.agenda .cdn[data-at]');
for(var i=0;i<l.length;i++){var d=+l[i].getAttribute('data-at')-n;l[i].classList.toggle('tc-soon',d<9e5);var w=/\\snow$/.test(l[i].textContent);if(w!==l[i].classList.contains('tc-now'))l[i].classList.toggle('tc-now',w)}}
t();setInterval(t,2000)})();"""

M = 'body main#main .sec > .row'
MYTABLES_CSS = f"""
{M}{{background:#20264A;margin-left:-20px;margin-right:-20px;padding-left:20px!important;padding-right:20px!important;border-top-color:transparent!important;border-bottom-color:transparent!important}}
{M} ~ .row:before,body main#main.mt-dates .sec + .sec > .sh + .row:before{{content:"";position:absolute;left:20px;right:20px;top:0;height:1px;background:{LINE};pointer-events:none}}
{M} .tm.mtd{{background:#363E7A}}
@keyframes tcrowhit{{0%,55%{{background:#1F3A5A}}100%{{background:#20264A}}}}
{M}.pm-hit{{animation:tcrowhit 2.4s ease-out}}
{M} .mt-free,{M} .mt-free span{{color:{GREY};font-weight:400}}
"""

R = 'body main#vprofile .panel .list > .trow'
PROFILE_CSS = f"""
{R}{{background:#20264A;margin-left:-16px;margin-right:-16px;padding-left:16px;padding-right:16px;border-bottom-color:transparent;position:relative}}
{R} + .trow:before{{content:"";position:absolute;left:16px;right:16px;top:0;height:1px;background:{LINE};pointer-events:none}}
body main#vprofile .panel .list > li.fb,body main#vprofile .panel li.lbr,body main#vprofile .panel .fwlist > .fwrow{{background:#20264A;margin-left:-16px;margin-right:-16px;padding-left:16px;padding-right:16px;border-bottom-color:transparent;border-top-color:transparent;position:relative}}
body main#vprofile .panel li.lbr + li.lbr:before{{content:"";position:absolute;left:16px;right:16px;top:0;height:1px;background:{LINE};pointer-events:none}}
body main#vprofile .panel .list > li.fb + li.fb:before,body main#vprofile .panel .fwlist > .fwrow + .fwrow:before{{content:"";position:absolute;left:16px;right:16px;top:0;height:1px;background:{LINE};pointer-events:none}}
{R} .dtile:not(.lv){{background:#363E7A}}
{R} .lbo,{R} .lbv,{R} .tmg,{R} .tvb{{{BTN}}}
"""

PAGES = {
 'help/live-pages/agenda.html': (AGENDA_CSS, AGENDA_JS),
 'help/live-pages/mytables.html': (MYTABLES_CSS, ''),
 'profile/timecapsule-profile-v2.html': (PROFILE_CSS, ''),
}
if __name__ == '__main__':
    for name, (css, js) in PAGES.items():
        P = os.path.join(ROOT, name)
        s = open(P, encoding='utf-8').read()
        s = re.sub(r'<style id="tc-calmrows">.*?</style>(<script id="tc-calmrows-js">.*?</script>)?', '', s, flags=re.S)
        i = s.find('<style id="tc-fouc"')
        if i < 0: i = s.rfind('</body>')
        assert i > 0
        block = '<style id="tc-calmrows">@media (max-width:640px){' + css + '}</style>'
        if js: block += '<script id="tc-calmrows-js">' + js + '</script>'
        open(P, 'w', encoding='utf-8').write(s[:i] + block + s[i:]); print('patched', name)
