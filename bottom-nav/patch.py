"""Phone bottom bar (Gabriele 2026-11-30): on phones (<=640px) the main pages move to a bar at the
bottom: Tables, Conversations, violet + (Host a table), Chats (unread count), People.
The top bar keeps logo (opens World), search, bell, avatar; the dropdown arrow, the + and the chat
icon leave it. The floating player (listen bar) sits just above the bottom bar. The bar hides while
the keyboard is open. Desktop unchanged.
v5 (Gabriele 2026-12-05, option A of bottom-nav/mockups/): one icon family (24 grid, stroke 1.6,
26px, same live area), five EQUAL columns, the icon of the current page fills in and its label turns
white; the + is an icon-sized violet square with its own label "Host" (IT Ospita, ES Organiza,
EL Φιλοξένησε, set by script on tc-lang). v5.1: the current page is found with or without ".html"
(Cloudflare serves pages without it). The whole block is regenerated, so re-running is safe.
Usage: python3 bottom-nav/patch.py [files]  (default: every page that already has the bar)"""
import os, sys, posixpath, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = sys.argv[1:] or subprocess.run(['git', 'grep', '-lF', 'id="tc-bnav"', '--', '*.html'], cwd=ROOT, capture_output=True, text=True).stdout.split() or ['help/live-pages/agenda.html']
LP = 'help/live-pages/'
def ic(o, f): return f'<svg viewBox="0 0 24 24" aria-hidden="true">{o}<g class="f">{f}</g></svg>'
I = {
 'tables': ic('<circle cx="12" cy="12" r="4.4"/><path d="M8.34 5.11A7.8 7.8 0 0 1 15.66 5.11M18.89 8.34A7.8 7.8 0 0 1 18.89 15.66M15.66 18.89A7.8 7.8 0 0 1 8.34 18.89M5.11 15.66A7.8 7.8 0 0 1 5.11 8.34"/>',
              '<circle cx="12" cy="12" r="4.4"/>'),
 'conv': ic('<path d="M12 6.6C10 5.1 7.2 4.6 4 5.1v13.2c3.2-.5 6 0 8 1.5 2-1.5 4.8-2 8-1.5V5.1c-3.2-.5-6 0-8 1.5z"/><path d="M12 6.6v13.2"/>',
            '<path d="M12 6.6C10 5.1 7.2 4.6 4 5.1v13.2c3.2-.5 6 0 8 1.5zM12 6.6c2-1.5 4.8-2 8-1.5v13.2c-3.2-.5-6 0-8 1.5z"/>'),
 'chats': ic('<path d="M4 7a2.6 2.6 0 0 1 2.6-2.6h10.8A2.6 2.6 0 0 1 20 7v8a2.6 2.6 0 0 1-2.6 2.6H10.4L6 20.6v-3A2.6 2.6 0 0 1 4 15z"/>',
             '<path d="M4 7a2.6 2.6 0 0 1 2.6-2.6h10.8A2.6 2.6 0 0 1 20 7v8a2.6 2.6 0 0 1-2.6 2.6H10.4L6 20.6v-3A2.6 2.6 0 0 1 4 15z"/>'),
 'people': ic('<circle cx="9.2" cy="8.4" r="3.3"/><path d="M3.6 19.6c.4-3.4 2.7-5.4 5.6-5.4s5.2 2 5.6 5.4z"/><path d="M15.4 5.4a3 3 0 1 1 .6 5.9M17.2 14.4c1.8.4 3 2 3.3 4.8"/>',
              '<circle cx="9.2" cy="8.4" r="3.3"/><path d="M3.6 19.6c.4-3.4 2.7-5.4 5.6-5.4s5.2 2 5.6 5.4z"/>')}
CSS = '''<style id="tc-bnav-css">
.tcbn{display:none}
@media (max-width:640px){
 #tch .tch-pg,#tch .tch-create,#tch .tch-ic[data-tch="msg"]{display:none!important}
 #tch .tch-menu a.ph:not([href*="world"]){display:none!important}
 .tcbn{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));align-items:start;position:fixed;z-index:30;left:0;right:0;bottom:0;
  padding:8px max(4px,env(safe-area-inset-left,0px)) calc(6px + env(safe-area-inset-bottom,0px)) max(4px,env(safe-area-inset-right,0px));
  background:rgba(27,33,68,.97);border-top:1px solid rgba(127,160,255,.16);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);
  font-family:Sora,system-ui,sans-serif;transition:transform .2s ease}
 .tcbn a,.tcbn button{position:relative;display:flex;flex-direction:column;align-items:center;gap:5px;padding:2px 0;margin:0;border:0;background:none;color:#8F96C2;text-decoration:none;font:inherit;font-size:10px;font-weight:400;letter-spacing:-.005em;min-width:0;cursor:pointer;-webkit-tap-highlight-color:transparent}
 .tcbn span{display:block;white-space:nowrap;height:13px;line-height:13px}
 .tcbn svg{display:block;width:26px;height:26px;fill:none;stroke:currentColor;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round}
 .tcbn .f{display:none;fill:currentColor}
 .tcbn a[aria-current="page"]{color:#F1F3FC}
 .tcbn a[aria-current="page"] span{font-weight:600}
 .tcbn a[aria-current="page"] .f{display:inline}
 .tcbn a:active,.tcbn button:active{opacity:.7}
 .tcbn .n{position:absolute;top:-4px;left:calc(50% + 5px);min-width:17px;height:17px;padding:0 4px;box-sizing:border-box;border-radius:9px;background:#17C3C8;color:#0E1430;font-size:10.5px;font-weight:700;font-style:normal;display:grid;place-items:center;line-height:1;box-shadow:0 0 0 2px #1B2144}
 .tcbn .n:empty{display:none}
 .tcbn b{width:26px;height:26px;border-radius:9px;background:#7C5CFF;color:#fff;display:grid;place-items:center}
 .tcbn b svg{width:18px;height:18px;stroke-width:2.2}
 .tcbn button span{color:#B9A9FF}
 body.tcbn-kb .tcbn{transform:translateY(110%)}
 body{padding-bottom:calc(72px + env(safe-area-inset-bottom,0px))!important}
 #tclb{bottom:calc(76px + env(safe-area-inset-bottom,0px))!important}
 body.tcbn-kb #tclb{bottom:8px!important}
 #toast,#undo,#e-toast,#bktoast,.toast,.e-toast,.bktoast,.undo,.e-chip{margin-bottom:calc(64px + env(safe-area-inset-bottom,0px))}
 body.tclb-on{padding-bottom:calc(220px + env(safe-area-inset-bottom,0px))!important}
 body.tclb-on.tclb-v{padding-bottom:calc(420px + env(safe-area-inset-bottom,0px))!important}
}
</style>'''
def nav(rel):
    d = posixpath.dirname(rel)
    u = lambda p: posixpath.relpath(LP + p, d)
    return ('<nav class="tcbn" aria-label="Main" id="tcbn">'
      f'<a href="{u("agenda.html")}" target="_top">{I["tables"]}<span>Tables</span></a>'
      f'<a href="{u("discussions.html")}" target="_top">{I["conv"]}<span>Conversations</span></a>'
      f'<button type="button" data-tcbn-new data-href="{u("create.html")}" aria-label="Host a table"><b><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 6v12M6 12h12"/></svg></b><span data-noi18n data-tcbn-host>Host</span></button>'
      f'<a href="{u("chats.html")}" target="_top">{I["chats"]}<i class="n" data-noi18n></i><span>Chats</span></a>'
      f'<a href="{u("people.html")}" target="_top">{I["people"]}<span>People</span></a></nav>')
JS = r'''<script id="tc-bnav">(function(){
var n=document.getElementById("tcbn");if(!n)return;
var nm=function(u){return (u.split("#")[0].split("?")[0].split("/").pop()||"").replace(/\.html$/,"")};var here=nm(location.pathname);
n.querySelectorAll("a").forEach(function(a){if(nm(a.getAttribute("href"))===here)a.setAttribute("aria-current","page")});
var c=document.querySelector('#tch .tch-ic[data-tch="msg"] .tch-n'),b=n.querySelector(".n");
var sync=function(){b.textContent=c&&c.offsetParent!==undefined?(c.textContent||"").trim():"";if(c&&getComputedStyle(c).display==="none")b.textContent=""};
sync();if(c)new MutationObserver(sync).observe(c,{childList:true,characterData:true,subtree:true,attributes:true});
var H={en:"Host",it:"Ospita",es:"Organiza",el:"Φιλοξένησε"},hs=n.querySelector("[data-tcbn-host]");
var hl=function(){var l=(document.documentElement.lang||"en").slice(0,2);hs.textContent=H[l]||H.en};hl();window.addEventListener("tc-lang",function(){setTimeout(hl,0)});
var go=n.querySelector("[data-tcbn-new]");go.addEventListener("click",function(){var t=(here==="agenda"||here==="create")&&document.getElementById("newt");if(t){t.click();return}var h=go.dataset.href||"create.html";try{if(window.TCI18N&&TCI18N.u)h=TCI18N.u(h)}catch(e){}try{top.location.href=h}catch(e){location.href=h}});
var kb=function(e){var t=e.target;return t&&(t.tagName==="TEXTAREA"||t.isContentEditable||(t.tagName==="INPUT"&&!/^(checkbox|radio|button|submit|range|file|color)$/.test(t.type)))};
document.addEventListener("focusin",function(e){if(kb(e))document.body.classList.add("tcbn-kb")});
document.addEventListener("focusout",function(e){if(kb(e))setTimeout(function(){if(!kb({target:document.activeElement}))document.body.classList.remove("tcbn-kb")},60)});
})();</script>'''
for rel in FILES:
    p = os.path.join(ROOT, rel); s = open(p, encoding='utf8').read(); o = s
    add = CSS + nav(rel) + JS
    a = s.find('<style id="tc-bnav-css">')
    if a >= 0:  # replace the existing bar where it stands (it was placed correctly by earlier versions)
        e = s.index('</script>', s.index('<script id="tc-bnav">')) + 9
        s = s[:a] + add + s[e:]
    else:
        k = s.rfind('</body>')  # the LAST </body>: My tables holds a whole page inside a template
        if k >= 0 and '</template>' in s[k:]: k = -1   # that </body> belongs to the template: append at the end
        s = s[:k] + add + s[k:] if k >= 0 else s + add
    if s != o: open(p, 'w', encoding='utf8').write(s); print('bar v5', rel)
    else: print('unchanged', rel)

# Greek: "Chats" read "Συζητήσεις", the same word as Conversations. Chats are now "Συνομιλίες" everywhere.
for OLD, NEW in [('"Chats":["Chat","Chats","Συζητήσεις"]', '"Chats":["Chat","Chats","Συνομιλίες"]'),
                 ('"Συζητήσεις, 2 μη αναγνωσμένες"', '"Συνομιλίες, 2 μη αναγνωσμένες"'),
                 ('"Ver todos los chats","Όλες οι συζητήσεις"]', '"Ver todos los chats","Όλες οι συνομιλίες"]'),
                 ('"Chat":["Chat","Chat","Συζήτηση"]', '"Chat":["Chat","Chat","Συνομιλία"]')]:
  for rel in subprocess.run(['git', 'grep', '-lF', OLD, '--', '*.html'], cwd=ROOT, capture_output=True, text=True).stdout.split():
    p = os.path.join(ROOT, rel); s = open(p, encoding='utf8').read(); open(p, 'w', encoding='utf8').write(s.replace(OLD, NEW)); print('el chats', rel)
d = os.path.join(ROOT, 'i18n/dict-el.txt'); t = open(d, encoding='utf8').read()
if '\nChats|Συζητήσεις\n' in '\n' + t: open(d, 'w', encoding='utf8').write(('\n' + t).replace('\nChats|Συζητήσεις\n', '\nChats|Συνομιλίες\n')[1:]); print('dict-el chats')
t = open(d, encoding='utf8').read()
t2 = ('\n' + t).replace('\nSee all chats|Όλες οι συζητήσεις\n', '\nSee all chats|Όλες οι συνομιλίες\n').replace('\nChat|Συζήτηση\n', '\nChat|Συνομιλία\n')[1:]
if t2 != t: open(d, 'w', encoding='utf8').write(t2)
