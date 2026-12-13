#!/usr/bin/env python3
"""Profile v2: tell the Tables and Conversations tabs apart.
Tables rows lead with a date tile (month + day, or LIVE) instead of a picture:
a table is an event. Conversations rows keep the picture and show one line of
quote in the serif: a conversation is what was said.
Run after profile-list/patch.py, before fouc/. Idempotent."""
import re
FILES=["profile/timecapsule-profile-v2.html"]
CSS='''<style id="tc-profdiff">
.trow .dtile{width:52px;height:52px;flex:none;border-radius:12px;background:#262D57;display:flex;flex-direction:column;align-items:center;justify-content:center;line-height:1.05}
.trow .dtile u{text-decoration:none;font-size:10.5px;letter-spacing:.08em;text-transform:uppercase;color:#A9B0D6}
.trow .dtile b{font-size:19px;font-weight:600;color:#fff}
.trow .dtile.lv{background:rgba(52,211,153,.14)}
.trow .dtile.lv b{font-size:12px;color:#4ADE80;letter-spacing:.06em}
html body #p-lb .lbcs .lbc a .qt{display:block!important;visibility:visible!important;height:auto!important;-webkit-line-clamp:unset!important;grid-column:2/-1;grid-row:2;margin:0;padding:0;font-family:Newsreader,Literata,Georgia,serif;font-style:italic;font-size:15.5px;line-height:1.35;color:#DCE0F7;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:760px}
#p-lb .lbc .cf{grid-row:3!important}
#p-lb .lbc .ct{grid-row:3!important;grid-column:3!important;justify-self:end}
@media (max-width:640px){#p-lb .lbc .ct{grid-row:4!important;grid-column:2/-1!important;justify-self:start}}
</style>'''
JS='''<script id="tc-profdiff-js">(function(){
function tile(r){var im=r.querySelector("img.tpic"),sm=r.querySelector("small");if(!im||!sm)return;
var s=sm.textContent.split("\\u00b7")[0].trim(),d=document.createElement("span");d.className="dtile";d.setAttribute("aria-hidden","true");
var m=s.match(/(\\d{1,2})\\s+([^\\s\\d.]{3})/);
if(r.querySelector(".tstat.live")){d.className+=" lv";d.innerHTML="<b>LIVE</b>"}
else if(m){var u=document.createElement("u"),b=document.createElement("b");u.textContent=m[2];b.textContent=m[1];d.appendChild(u);d.appendChild(b)}
else return;
im.replaceWith(d)}
function run(){document.querySelectorAll("li.trow").forEach(tile)}
run();new MutationObserver(run).observe(document.body,{childList:true,subtree:true});
})();</script>'''
for f in FILES:
    s=open(f,encoding="utf-8").read()
    s=re.sub(r'<style id="tc-profdiff">.*?</style>','',s,flags=re.S)
    s=re.sub(r'<script id="tc-profdiff-js">.*?</script>','',s,flags=re.S)
    i=s.rindex("</body>")
    new=s[:i]+CSS+JS+s[i:]
    open(f,"w",encoding="utf-8").write(new); print("patched",f)
