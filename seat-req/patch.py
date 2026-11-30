"""Seat requests reach the host as a notification (Gabriele 2026-11-30): "2 people
would like a seat next round" + the question and names, with "See requests" that
opens the Conversation at the "Want a seat next round" card. One grouped line per
Conversation. Not in Chats. Header bell on every page + the Notifications page.
Usage: python3 seat-req/patch.py"""
import json, os, pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
D = {"2 people would like a seat next round": ["2 persone vorrebbero un posto al prossimo giro", "2 personas quieren una silla en la próxima ronda", "2 άτομα θα ήθελαν μια θέση στον επόμενο γύρο"],
     "See requests": ["Vedi le richieste", "Ver solicitudes", "Δες τα αιτήματα"]}
LIB = "library/timecapsule-library.html"
TARGET = "#r=free-will&as=host&req"
CHAIR = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 3v9h10V3"/><path d="M5 12h14v3H5z"/><path d="M7 15v6M17 15v6"/></svg>'
def add_dict(s):
    H = 'window.TCI18N_DICT={'
    if H not in s: return s
    h = s.index(H) + len(H)
    for k, v in D.items():
        if json.dumps(k, ensure_ascii=False) + ':' not in s:
            s = s[:h] + json.dumps(k, ensure_ascii=False) + ':' + json.dumps(v, ensure_ascii=False) + ',' + s[h:]
    return s
n = 0
for f in root.rglob("*.html"):
    if "node_modules" in f.parts: continue
    s = f.read_text(encoding="utf-8", errors="ignore")
    m = re.search(r'<div class="tch-pop" data-tchp="ntf" hidden>\s*<div class="tch-ph">.*?</div>\s*<ul>', s, re.S)
    if not m or "tc-seat-req" in s: continue
    rel = os.path.relpath(root / LIB, f.parent).replace(os.sep, "/") + TARGET
    li = ('<li class="un" data-href="' + rel + '" tabindex="0"><!--tc-seat-req--><i class="tch-av">' + CHAIR + '</i>'
          '<div class="tch-tx"><b>2 people would like a seat next round</b><span>“Is free will an illusion?” · <span data-noi18n>Amara, Yuki</span></span>'
          '<a class="tch-cta" href="' + rel + '" target="_top" style="pointer-events:auto;background:var(--tch-teal,#17C3C8);color:#0E1430;text-decoration:none;display:inline-block;margin-top:6px">See requests</a></div><time>1h</time></li>')
    # after the first notification
    e = s.index("</li>", m.end()) + 5
    s = add_dict(s[:e] + li + s[e:])
    f.write_text(s, encoding="utf-8"); n += 1
print("header bells patched", n)
# Notifications page
f = root / "notifications/notifications.html"; s = f.read_text()
if "seatreq" not in s:
    s = s.replace('const URL_={', 'const URL_={seatreq:"../' + LIB + TARGET + '",', 1)
    s = s.replace(" {id:1,g:'today'", " {id:43,g:'today',f:'tables',un:1,ic:['t','chair'],t:'2 people would like a seat next round',d:[{q:'Is free will an illusion?'},' ','Amara, Yuki'],time:'17:40',go:'seatreq',acts:[{l:'See requests',c:'',go:'seatreq'}]},\n {id:1,g:'today'", 1)
    s = add_dict(s); f.write_text(s); print("patched notifications page")
# Library: &req scrolls to the requests card
f = root / LIB; s = f.read_text()
if "tc-req-scroll" not in s:
    i = s.rindex("</body>")
    s = s[:i] + '<script>/*tc-req-scroll*/(function(){function go(){if(!/(^|&|#)req(&|$)/.test(location.hash))return;var c=document.getElementById("reqCard");if(c&&!c.hidden){c.scrollIntoView({block:"center"});c.style.transition="box-shadow .6s";c.style.boxShadow="0 0 0 2px #17C3C8";setTimeout(function(){c.style.boxShadow=""},1800)}}window.addEventListener("load",function(){setTimeout(go,400)})})();</script>\n' + s[i:]
    f.write_text(s); print("patched library")
