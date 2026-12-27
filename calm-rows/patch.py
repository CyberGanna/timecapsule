"""Calmer list rows on phones (Gabriele 2026-12-26, after "How would Apple design this section?").
Phones only (max-width 640px); desktop and tablet unchanged. Replaces the solid white lines of
row-lines/ on these lists (his words: "I have a problem with the white lines").
- The rows of a list sit on one slightly lighter box with square corners that is just the size of the
  events (8px from the screen edges, NOT edge to edge), with a faint line between rows that is as wide
  as the event text (his words 2026-12-26 10:05 PM: "Back to lighter color. Box and line just the size
  of the event. Not margin to margin."). Date squares a bit brighter. Times with AM/PM.
- Colour only where it means something: teal on the word you can tap (Save), amber on a table that
  starts in under 15 minutes, grey for "N chairs free" and the other countdowns.
- Save is a small box with soft corners, never a round pill ("The buttons need to be not as topic
  tabs": round pills are for topics only).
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
{S}{{border-top:0;background:#232950;margin-left:-12px;margin-right:-12px}}
{S} .ev{{padding:13px 12px!important;border-bottom-color:transparent;position:relative;grid-template-columns:64px minmax(0,1fr) 70px!important;column-gap:6px!important}}
{S} .ev + .ev:before{{content:"";position:absolute;left:12px;right:12px;top:0;height:1px;background:{LINE};pointer-events:none}}
{S} .cdn{{white-space:nowrap!important;display:block}}
{S} .tm b{{white-space:nowrap;font-size:14.5px}}
.tc-ap{{font-style:normal;font-size:.66em;font-weight:500;margin-left:2px;opacity:.75}}
{S} .cdn:not(.tc-soon){{color:{GREY}}}
{S} .cfn{{color:{GREY};font-weight:400}}
{S} .jbtn.on{{height:32px;min-height:32px;width:80px!important;min-width:0;padding:0!important;margin-left:-10px!important;font-size:12px!important;border-radius:9px;white-space:nowrap;justify-self:end}}
{S} .jbtn.ghost{{{BTN};height:32px;min-height:32px;width:70px;min-width:0;padding:0;justify-self:end}}
body.tp2 main#main .sec > .sh h2{{font-weight:600;font-size:23px;letter-spacing:-.3px;line-height:1.15}}
body.tp2 main#main .sec:has(> .agenda > .ev):not(:has(.lc)) > .sh{{flex-direction:column;align-items:flex-start;gap:2px}}
body.tp2 main#main .sec:has(> .agenda > .ev):not(:has(.lc)) > .sh > span{{color:{GREY};font-size:14px}}
"""
AGENDA_JS = """(function(){function t(){var n=Date.now(),l=document.querySelectorAll('.agenda .cdn[data-at]');
for(var i=0;i<l.length;i++){var d=+l[i].getAttribute('data-at')-n;l[i].classList.toggle('tc-soon',d<9e5)}}
t();setInterval(t,2000)})();"""

M = 'body main#main .sec > .row'
MYTABLES_CSS = f"""
{M}{{background:#232950;margin-left:-12px;margin-right:-12px;padding-left:12px!important;padding-right:12px!important;border-top-color:transparent!important;border-bottom-color:transparent!important}}
{M} ~ .row:before,body main#main.mt-dates .sec + .sec > .sh + .row:before{{content:"";position:absolute;left:12px;right:12px;top:0;height:1px;background:{LINE};pointer-events:none}}
{M} .tm.mtd{{background:#363E7A}}
{M} .mt-free,{M} .mt-free span{{color:{GREY};font-weight:400}}
"""

R = 'body main#vprofile .panel .list > .trow'
PROFILE_CSS = f"""
{R}{{background:#232950;margin-left:-8px;margin-right:-8px;padding-left:8px;padding-right:8px;border-bottom-color:transparent;position:relative}}
{R} + .trow:before{{content:"";position:absolute;left:8px;right:8px;top:0;height:1px;background:{LINE};pointer-events:none}}
body main#vprofile .panel li.lbr,body main#vprofile .panel .fwlist > .fwrow{{background:#232950;margin-left:-8px;margin-right:-8px;padding-left:8px;padding-right:8px;border-bottom-color:transparent;border-top-color:transparent;position:relative}}
body main#vprofile .panel li.lbr + li.lbr:before{{content:"";position:absolute;left:8px;right:8px;top:0;height:1px;background:{LINE};pointer-events:none}}
body main#vprofile .panel .fwlist > .fwrow + .fwrow:before{{content:"";position:absolute;left:8px;right:8px;top:0;height:1px;background:{LINE};pointer-events:none}}
{R} .dtile:not(.lv){{background:#363E7A}}
{R} .lbo,{R} .lbv,{R} .tmg,{R} .tvb{{{BTN}}}
"""

# 12-hour times with AM/PM (his words: "Need the time am pm"), all widths, on the listed elements only
AMPM_JS = """(function(){var SEL=%s,RE=/\\b([01]?\\d|2[0-3]):([0-5]\\d)\\b(?!\\s?[AP]M)/g,busy=0;
function f(m,h,mi){h=+h;return (h%%12||12)+':'+mi+' '+(h<12?'AM':'PM')}
function one(el){if(el.querySelector('.tc-ap'))return;var w=document.createTreeWalker(el,NodeFilter.SHOW_TEXT),n,l=[];while(n=w.nextNode())l.push(n);
l.forEach(function(n){var t=n.nodeValue;RE.lastIndex=0;if(!RE.test(t))return;RE.lastIndex=0;
if(el.matches('.tm b')||el.matches('.tm > b')){var m=/^\\s*(\\d\\d?):(\\d\\d)\\s*$/.exec(t);if(m){var h=+m[1];n.nodeValue=(h%%12||12)+':'+m[2];var i=document.createElement('i');i.className='tc-ap';i.textContent=h<12?'AM':'PM';el.appendChild(i);return}}
n.nodeValue=t.replace(RE,f)})}
function run(){if(busy)return;busy=1;try{var l=document.querySelectorAll(SEL);for(var i=0;i<l.length;i++)one(l[i])}catch(e){}busy=0}
function go(){run();new MutationObserver(function(){run()}).observe(document.body,{childList:true,subtree:true,characterData:true})}
if(document.body&&document.readyState!='loading')go();else document.addEventListener('DOMContentLoaded',go)})();"""
AGENDA_JS = AGENDA_JS + AMPM_JS % "'.agenda .ev .tm > b,.tc-ampm'"

PAGES = {
 'help/live-pages/agenda.html': (AGENDA_CSS, AGENDA_JS),
 'help/live-pages/mytables.html': (MYTABLES_CSS, AMPM_JS % "'.mtd-when'"),
 'profile/timecapsule-profile-v2.html': (PROFILE_CSS, AMPM_JS % "'.trow .tinfo small,.fwrow'"),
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
