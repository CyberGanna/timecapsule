"""Tables page on phones, calmer (Gabriele 2026-12-24: "This still looks very busy. The eye goes
everywhere."; he chose version B, "question first", from tables-calm/tables-phone-calm.png).
Phones only (640px and below); desktop is untouched.
- Intro: one line, "No feeds, no algorithms. Just people, live." The second sentence and the
  "Host your table today, or suggest a table." links are hidden (Host is in the bottom bar,
  suggesting lives at "Tables people are asking for").
- Tabs: plain words with a white line under the chosen one; counts are plain grey numbers.
  The focus mark on a tab or on the topic menu is a teal line under it (the round teal outline
  was cut off by the row; Gabriele 2026-12-24 screenshot, "Fix").
- "Happening now · N open tables" heading hidden (the cards already say LIVE).
- Live cards: only the dot is green; "41 min" (no "in"), no sound bars; question takes the full
  width; bottom row = three faces of one size, side by side, 36px (+N) and the button; "N chairs free"
  in grey sits at the right of the LIVE line.
  A thin green ring marks who is talking. "Go back in" is a teal outline (no yellow). The card
  shadow stays but much softer (Gabriele 2026-12-24: "You can make it more discrete. But add it.",
  then "Soften the shadow").
- Swipe tip: keeps its bubble (Gabriele 2026-12-24: "The swipe to listen should be more visible").
Carries no new strings. Idempotent. ORDER after a rebuild of agenda.html: after tables-phone-v2/,
live-cards/, full-table/, hero-links/ and the new-user tips; before lang-dormant/ and fouc/.
  python3 tables-calm/patch.py            (help/live-pages/agenda.html; the invite/pages copy is an older page without the phone layout)
  python3 tables-calm/patch.py <file>
"""
import pathlib, re, sys
root = pathlib.Path(__file__).resolve().parent.parent
C = "html body.tp2 main#main .agenda .ev.lc"
CSS = """@media (max-width:640px){
html body.tp2 .wrap>.hero{padding-top:26px!important;padding-bottom:14px!important}
html body.tp2 .wrap>.hero h1{margin-bottom:8px!important}
html body.tp2 .wrap>.hero p{color:#AEB4D6!important;font-size:16px!important;margin-top:0!important}
html body.tp2 .wrap>.hero p br,html body.tp2 .wrap>.hero p .tcalm-x,html body.tp2 .wrap>.hero p .tp2-cta{display:none!important}
html body.tp2 .nav{padding-top:0!important;padding-bottom:0!important;margin-bottom:0!important}
html body.tp2 .navrow{padding:0 20px!important;gap:0!important;border-bottom:1px solid rgba(255,255,255,.08)}
html body.tp2 .navrow .days{gap:22px!important}
html body.tp2 .navrow .days .day{border:0!important;background:none!important;border-radius:0!important;padding:0!important;height:44px!important;min-height:44px!important;color:#9AA1C9!important;position:relative;gap:5px!important}
html body.tp2 .navrow .days .day b{font-weight:400!important;font-size:14.5px!important}
html body.tp2 .navrow .days .day[aria-pressed="true"]{color:#fff!important}
html body.tp2 .navrow .days .day[aria-pressed="true"] b{font-weight:600!important}
html body.tp2 .navrow .days .day[aria-pressed="true"]:after{content:"";position:absolute;left:0;right:0;bottom:0;height:2px;border-radius:2px;background:#fff}
html body.tp2 .navrow .days .day.now b:before{display:none!important}
html body.tp2 .navrow .days .day .cnt{background:none!important;color:#7C83AE!important;padding:0!important;min-width:0!important;font-weight:400!important;font-size:13px!important}
html body.tp2 .navrow .days .day.mine{margin-left:0!important}
html body.tp2 .navrow .days .day.mine:before{display:none!important}
html body.tp2 .navrow .sels{border-left:0!important;padding-left:22px!important}
html body.tp2 .navrow .sels select{border:0!important;padding-left:0!important;color:#9AA1C9!important;font-size:14.5px!important;height:44px!important}
html body.tp2 .navrow .sels select,html body.tp2 .navrow .sels select:focus,html body.tp2 .navrow .sels select:focus-visible{outline:0!important;border-radius:0!important;box-shadow:none!important}
html body.tp2 .navrow .sels select:focus-visible{color:#fff!important;box-shadow:inset 0 -2px 0 #17C3C8!important}
html body.tp2 .navrow .days .day:focus-visible{outline:0!important;color:#fff!important;box-shadow:inset 0 -2px 0 #17C3C8!important}
html body.tp2 main#main{padding-top:16px!important}
html body.tp2 main#main>.sec:first-child{margin-top:0!important;padding-top:0!important}
html body.tp2 main#main .sec>.sh:has(>.lv){display:none!important}
CARD,CARD.tp2-open,CARD.tp2-drag{box-shadow:0 6px 14px rgba(4,6,20,.16)!important}
CARD:has(+.tp2-faces){box-shadow:none!important}
html body.tp2 main#main .agenda .ev.lc+.tp2-faces{box-shadow:0 6px 14px rgba(4,6,20,.16)!important}
CARD{padding:16px 16px 14px!important;grid-template-columns:minmax(0,1fr) auto!important;grid-template-areas:"tm tm" "ei ei" "fc bt"!important;gap:0!important}
CARD>.tm .lc-bars{display:none!important}
CARD>.tm.lv b{color:#C9CEEA!important;font-weight:600!important}
CARD>.tm.lv b i{background:#3DDC84!important}
CARD>.tm span{color:#8F96BF!important}
CARD .meta{margin-top:5px!important}
CARD .meta,CARD .meta *{color:#9AA1C9!important;font-weight:400!important}
CARD .meta .topic{color:#C9CEEA!important}
CARD>.lc-faces{grid-area:fc!important;display:flex!important;align-items:center;align-self:center!important;height:auto!important;width:auto!important;margin:14px 8px 0 0!important}
CARD .lc-faces .f{position:relative!important;left:auto!important;top:auto!important;width:36px!important;height:36px!important;margin-left:5px!important;box-shadow:none!important;flex:0 0 auto}
CARD .lc-faces .f:nth-child(1){margin-left:0!important}
CARD .lc-faces .f:nth-child(n+4){display:none!important}
CARD .lc-faces .f.sp{box-shadow:0 0 0 1.5px #20264A,0 0 0 3px #3DDC84!important}
CARD .lc-faces .more{position:static!important;width:auto!important;height:auto!important;background:none!important;box-shadow:none!important;color:#9AA1C9!important;font-weight:400!important;font-size:14px!important;margin-left:9px}
CARD>.chairs>.cfr{grid-area:tm!important;justify-self:end!important;align-self:center!important;margin:0!important;min-width:0}
CARD>.chairs>.cfr .cfn,CARD>.chairs>.cfr .cfn *{font-size:12.5px!important}
CARD>.chairs>.cfr .cfn,CARD>.chairs>.cfr .cfn *{color:#9AA1C9!important;font-weight:400!important}
CARD>.jbtn,CARD>.lsw{grid-area:bt!important;margin-top:14px!important}
CARD>.jbtn,CARD>.lsw .jbtn{height:36px!important;min-height:36px!important;min-width:92px!important;padding:0 18px!important}
CARD>.jbtn.on{color:#5FE0DE!important;border:1px solid rgba(95,224,222,.55)!important;background:none!important;box-shadow:none!important}
html body.tp2 main#main .agenda .tp2-tip{margin:2px 0 18px!important}
}
/* small phones: room for the "Enter as listener" link of a full table */
@media (max-width:359px){CARD:has(>.lsw a.lsn.solo) .lc-faces .f:nth-child(3),CARD:has(>.lsw a.lsn.solo) .lc-faces .more{display:none!important}}""".replace("CARD", C)
JS = r"""(function(){
var hp=document.querySelector(".wrap>.hero p");
function intro(){if(!hp)return;var seen=false;
 Array.prototype.slice.call(hp.childNodes).forEach(function(n){
  if(n.nodeType!==3||!n.textContent.trim())return;
  if(!seen){seen=true;return}
  var s=document.createElement("span");s.className="tcalm-x";hp.insertBefore(s,n);s.appendChild(n)})}
intro();
if(hp&&window.MutationObserver)new MutationObserver(intro).observe(hp,{childList:true,characterData:true,subtree:true});
var mq=window.matchMedia("(max-width:640px)"),busy=false;
function tidy(){if(!mq.matches||busy)return;busy=true;
 document.querySelectorAll("#main .agenda .ev.lc").forEach(function(c){
  var s=c.querySelector(".tm.lv>span:not(.lc-bars)");
  if(s&&/^\d+ min in$/.test(s.textContent))s.textContent=s.textContent.replace(/ in$/,"");
  var fc=c.querySelector(".lc-faces");if(!fc||fc.dataset.calm)return;fc.dataset.calm="1";
  var extra=fc.querySelectorAll(".f").length-3;if(extra<=0)return;
  var m=fc.querySelector(".more");
  if(!m){m=document.createElement("span");m.className="more";m.textContent="+0";fc.appendChild(m)}
  m.textContent="+"+((parseInt(m.textContent.replace(/\D/g,""),10)||0)+extra)});
 busy=false}
tidy();
var main=document.getElementById("main");
if(main&&window.MutationObserver)new MutationObserver(tidy).observe(main,{childList:true,subtree:true,characterData:true});
if(mq.addEventListener)mq.addEventListener("change",tidy);
})();"""
files = [pathlib.Path(a) for a in sys.argv[1:]] or [root / "help/live-pages/agenda.html"]
for f in files:
    s = f.read_text()
    s = re.sub(r'<style id="tc-calm">.*?</style><script id="tc-calm-js">.*?</script>', '', s, flags=re.S)
    block = '<style id="tc-calm">' + CSS + '</style><script id="tc-calm-js">' + JS + '</script>'
    i = s.rindex('</body>')
    f.write_text(s[:i] + block + s[i:])
    print("tables-calm patched", f)
