#!/usr/bin/env python3
"""Profile v2 (Gabriele 2026-12-12): square pictures and Conversations as a list.

- "here we have a round picture. We should be consistent and have it square":
  the table pictures in the Tables tab are rounded squares (12px corners, no ring),
  and each table shows its new picture (same as on Tables / Conversations).
- "On profile we should have list view of conversations": the Conversations tab
  shows rows like the Tables tab (square picture, title, date and people, topic
  and round), grouped by topic as before, instead of cover cards. Same on phones.

Idempotent, marker "tc-proflist". Run after cover-cards/, card-feedback/ and the
other Profile patches, before fouc/.
"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.dirname(os.path.abspath(__file__))
FILES = ["profile/timecapsule-profile-v2.html"]
U = "https://images.unsplash.com/photo-%s?w=160&h=160&fit=crop&q=70&auto=format"
# pictures.json = [conversation id -> Unsplash photo (free-will keeps its starry picture),
#                  table title -> Unsplash photo (Tables tab rows)]
CONV, TABLES = json.load(open(os.path.join(HERE, "pictures.json")))
CSS = """<style id="tc-proflist">
.tpic{border-radius:12px!important;border:0!important}
html #p-lb .lbcs{display:block!important}
html #p-lb .lbc{border-bottom:1px solid var(--line)}
html #p-lb .lbc a{display:grid!important;grid-template-columns:52px minmax(0,1fr) auto;gap:3px 12px!important;align-items:center;aspect-ratio:auto!important;height:auto!important;padding:14px 4px!important;border:0!important;border-radius:10px!important;background:none!important;box-shadow:none!important;overflow:visible!important;transform:none!important}
html #p-lb .lbc a:hover{background:rgba(255,255,255,.03)!important}
html #p-lb .lbc .cvr{display:block!important;grid-column:1;grid-row:1/span 3;width:52px!important;height:52px!important;min-height:52px!important;margin:0!important;transform:none!important;position:static!important;border-radius:12px!important;align-self:center;background-color:#181D3E;background-size:cover;background-position:center}
html #p-lb .lbc .ttl{grid-column:2;grid-row:1;padding:0!important;font-family:inherit!important;font-weight:500!important;font-size:15px!important;line-height:1.3!important;letter-spacing:0!important;display:block!important;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
html #p-lb .lbc .cf{grid-column:2;grid-row:2;margin:0!important;padding:0!important;border:0!important;gap:0!important;font-size:13px!important;color:var(--mute)}
html #p-lb .lbc .cf .pp{margin-left:0!important}
html #p-lb .lbc .cf .pp::before{content:"\\00a0· "}
html #p-lb .lbc .ct{grid-column:2;grid-row:3;padding:0!important;font-size:12px!important;margin-top:1px}
html #p-lb .lbc .ct .rn{margin-left:10px!important}
html #p-lb .lbc .qt,html #p-lb .lbc .said,html #p-lb .lbc .cf .fc{display:none!important}
@media(max-width:640px){html #p-lb .lbc .ttl{white-space:normal}}
%s
</style>"""
JS = """<script id="tc-proflist-js">(function(){var M=%s,U="%s";function go(){document.querySelectorAll("#p-tb .trow").forEach(function(li){var b=li.querySelector(".tinfo b"),im=li.querySelector("img.tpic");if(!b||!im)return;var t=b.textContent.trim(),s="";try{s=(window.TCI18N&&TCI18N.src?TCI18N.src(b):"").trim()}catch(e){}var p=M[s]||M[t];if(p&&im.dataset.p!==p){im.dataset.p=p;im.referrerPolicy="no-referrer";im.src=U.replace("%%s",p)}})}
go();var ul=document.querySelector("#p-tb .list");if(ul)new MutationObserver(go).observe(ul,{childList:true,subtree:true,characterData:true})})();</script>"""
for rel in FILES:
    p = os.path.join(ROOT, rel)
    s = open(p, encoding="utf8").read()
    if "tc-proflist" in s:
        continue
    pics = "\n".join('html #p-lb .lbc a[data-r="%s"] .cvr{background-image:url(%s)}' % (k, U % v) for k, v in CONV.items())
    out = CSS % pics + JS % (json.dumps(TABLES), U)
    k = s.rfind("</body>")
    assert k > 0, rel
    s = s[:k] + out + s[k:]
    open(p, "w", encoding="utf8").write(s)
    print("patched", rel)
