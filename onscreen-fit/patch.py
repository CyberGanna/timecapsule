"""The host's "On screen" message has a place of its own (Gabriele 2026-12-27).
First: "let's adapt the size of the messages accordingly" (a one-word message sat in a box as wide as the table).
Then, on the small box floating over the videos: "can we find a better place or system to display these
on screen messages? It looks random".
Now it is one slim line between the top bar and the videos, always in the same place, covering no face:
host's name in gold, then the words, centred; long messages wrap. Same on phones.
8:03 PM ET, asked whether the same goes for the rules tip and the double-tap tip: "Same for tooltips of rules
and double click for emoji?" So the welcome rules (.tc-fr, teal edge, close button) and the tips (.tc-htip swipe, .rp-tip double tap)
sit in that same line too.
8:36 PM ET: "should every tip box have an x to close instead of the countdown?" Every line now has an x
(tips close on a click anywhere; a guest closes the host's message for themself; the host takes it down from Chat).
The timers stay as a fallback so a line nobody closes does not stay for the whole table.
On phones the line sits in the same place but OVER the top edge of the pictures: pushing them down made the
grid change from two to three a row for a few seconds (found 8:44 PM ET when he asked "on mobile?").
Idempotent, marker "tc-osfit" (the block is replaced in place). Both live-table/*.html, after host-on-screen/,
first-rules/ and chat-font/, before lang-dormant/ and fouc/.
  python3 onscreen-fit/patch.py
"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = 'html body .qban'
CSS = ('<style id="tc-osfit">/* onscreen-fit: host message, welcome rules and tips share one line above the videos */\n'
       '@keyframes tcosf{from{opacity:0}to{opacity:1}}\n'
       + S + '{position:relative;left:auto;top:auto;transform:none;width:auto;max-width:none;min-width:0;margin:0 0 12px;flex:none;order:-1;'
       'display:flex;flex-wrap:wrap;align-items:baseline;justify-content:center;gap:2px 10px;text-align:left;'
       'padding:10px 18px;border-radius:12px;box-shadow:none;animation:tcosf .3s ease-out}\n'
       + S + '[hidden]{display:none}\n'
       + S + ' small{margin:0;flex:none;font-size:13px}\n'
       + S + ' p{font-size:15px;min-width:0;overflow-wrap:anywhere}\n'
       + S + '.tc-fr{padding-left:46px;padding-right:46px}\n'
       + S + ' .tc-frx{top:50%;right:6px;margin-top:-18px}\n'
       '/* tips (double tap, swipe to hide): same place, same shape, quiet edge */\n'
       'html body .stagewrap>.tc-htip,html body .stagewrap>.rp-tip{position:static;inset:auto;width:auto;background:#0E1430;color:#fff;text-align:center;font-weight:500;line-height:1.35;transform:none;left:auto;top:auto;max-width:none;order:-1;flex:none;margin:0 0 12px;'
       'padding:10px 18px;border-radius:12px;border:1px solid rgba(255,255,255,.16);box-shadow:none;font-size:15px;animation:tcosf .3s ease-out}\n'
       '@media (max-width:640px){' + S + ',html body .stagewrap>.tc-htip,html body .stagewrap>.rp-tip{margin:0 0 8px;padding:9px 14px}' + S + '.tc-fr{padding-left:40px;padding-right:40px}}\n'
       '/* every line can be closed with an x (it still leaves by itself) */\n'
       'html body .stagewrap>.tc-htip,html body .stagewrap>.rp-tip{position:relative;padding-left:46px;padding-right:46px;cursor:pointer}\n'
       'html body .stagewrap>.tc-htip::after,html body .stagewrap>.rp-tip::after{content:"";position:absolute;top:50%;right:16px;width:16px;height:16px;margin-top:-8px;'
       'background:url("data:image/svg+xml,%3Csvg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 24 24\' fill=\'none\' stroke=\'%23C9CFF0\' stroke-width=\'2\' stroke-linecap=\'round\'%3E%3Cpath d=\'M6 6l12 12M18 6L6 18\'/%3E%3C/svg%3E") center/16px no-repeat}\n'
       + S + '.tc-osc{padding-left:46px;padding-right:46px}\n'
       '@media (max-width:640px){html body .stagewrap>.tc-htip,html body .stagewrap>.rp-tip,' + S + '.tc-osc{padding-left:40px;padding-right:40px}}\n'
       '/* phones: same place, but laid over the top edge of the pictures, so the pictures keep their size and order */\n'
       '@media (max-width:640px){' + S + ',html body .stagewrap>.tc-htip,html body .stagewrap>.rp-tip{position:absolute;top:0;left:0;right:0;margin:0;z-index:9;box-shadow:0 10px 24px rgba(0,0,0,.45)}}\n'
       '</style>\n'
       '<script id="tc-osfit-js">(function(){try{var b=document.getElementById("qban");if(!b)return;'
       'var X=\'<button type="button" class="tc-frx tc-osx" aria-label="Close"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button>\';'
       '/* the host takes a message down for everyone from Chat; everyone else can close it for themselves */'
       'function host(){try{return typeof S!=="undefined"&&S.role==="mod"}catch(e){return false}}'
       'function deco(){var fr=b.classList.contains("tc-fr"),on=!fr&&!b.hidden&&!host()&&!!b.firstChild;b.classList.toggle("tc-osc",on);'
       'if(on&&!b.querySelector(".tc-frx"))b.insertAdjacentHTML("beforeend",X)}'
       'new MutationObserver(deco).observe(b,{childList:true,attributes:true,attributeFilter:["hidden","class"]});'
       'b.addEventListener("click",function(e){if(e.target.closest(".tc-osx")&&!b.classList.contains("tc-fr"))b.hidden=true});deco();'
       '/* a line that comes or goes changes the room left for the pictures: have them fitted again */'
       'var w=b.parentNode,last=-1,tm=0;function refit(){clearTimeout(tm);tm=setTimeout(function(){var st=document.getElementById("stage");var y=st?st.offsetTop:0;if(y!==last){last=y;window.dispatchEvent(new Event("resize"))}},60)}'
       'new MutationObserver(refit).observe(w,{childList:true});new MutationObserver(refit).observe(b,{childList:true,attributes:true,attributeFilter:["hidden"]});'
       '}catch(e){}})();</script>')
RX = re.compile(r'<style id="tc-osfit">.*?</style>(\s*<script id="tc-osfit-js">.*?</script>)?', re.S)
for name in ("timecapsule-live-table.html", "timecapsule-live-table-real.html"):
    p = os.path.join(ROOT, "live-table", name); t = open(p, encoding="utf8").read(); o = t
    if RX.search(t): t = RX.sub(lambda m: CSS, t, 1)
    else: i = t.rfind("</body>"); assert i > 0; t = t[:i] + CSS + "\n" + t[i:]
    if t != o: open(p, "w", encoding="utf8").write(t); print(name, "patched")
    else: print(name, "already patched")
