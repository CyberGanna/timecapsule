"""Phone bottom bar (Gabriele 2026-11-30): on phones (<=640px) the main pages move to a bar at the
bottom: Tables, Conversations, violet + (Create a table), Chats (unread count), People.
The top bar keeps logo (opens World), search, bell, avatar; the dropdown arrow, the + and the chat
icon leave it. The floating player (listen bar) sits just above the bottom bar. The bar hides while
the keyboard is open. Desktop unchanged. Idempotent, marker "tc-bnav".
Usage: python3 bottom-nav/patch.py [files]  (default: the Tables page)"""
import os, sys, posixpath
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = sys.argv[1:] or ['help/live-pages/agenda.html']
LP = 'help/live-pages/'
I = {
 'tables': '<svg viewBox="0 0 24 24" aria-hidden="true"><ellipse cx="12" cy="12" rx="5.5" ry="5.5"/><path d="M12 2.8v1.6M12 19.6v1.6M2.8 12h1.6M19.6 12h1.6"/></svg>',
 'conv': '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="4" y="4.5" width="3.6" height="15" rx="1"/><rect x="9.3" y="4.5" width="3.6" height="15" rx="1"/><path d="M14.6 6.3l3.4-.9 3 13.6-3.4.9z"/><path d="M4 16.5h3.6M9.3 16.5h3.6"/></svg>',
 'chats': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 6.5A2.5 2.5 0 0 1 6.5 4h11A2.5 2.5 0 0 1 20 6.5v8a2.5 2.5 0 0 1-2.5 2.5H10l-4.5 3.5V17A2.5 2.5 0 0 1 4 14.5z"/></svg>',
 'people': '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="9" cy="8.5" r="3.2"/><path d="M3.5 19.5c.4-3.3 2.6-5.2 5.5-5.2s5.1 1.9 5.5 5.2"/><circle cx="16.8" cy="9.5" r="2.6"/><path d="M15.6 14.6c2.6.1 4.4 1.8 4.9 4.9"/></svg>'}
CSS = '''<style id="tc-bnav-css">
.tcbn{display:none}
@media (max-width:640px){
 #tch .tch-pg,#tch .tch-create,#tch .tch-ic[data-tch="msg"]{display:none!important}
 #tch .tch-menu a.ph:not([href*="world"]){display:none!important}
 .tcbn{display:grid;grid-template-columns:1fr 1.25fr 64px 1fr 1fr;align-items:end;position:fixed;z-index:30;left:0;right:0;bottom:0;
  padding:6px max(6px,env(safe-area-inset-left,0px)) calc(6px + env(safe-area-inset-bottom,0px)) max(6px,env(safe-area-inset-right,0px));
  background:rgba(27,33,68,.97);border-top:1px solid rgba(127,160,255,.16);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);
  font-family:Sora,system-ui,sans-serif;transition:transform .2s ease}
 .tcbn a{position:relative;display:flex;flex-direction:column;align-items:center;gap:3px;padding:4px 0 2px;color:#8F96C2;text-decoration:none;font-size:10.5px;font-weight:500;letter-spacing:.01em;min-width:0;-webkit-tap-highlight-color:transparent}
 .tcbn a span{max-width:100%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
 .tcbn svg{width:24px;height:24px;fill:none;stroke:currentColor;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}
 .tcbn a[aria-current="page"]{color:#F1F3FC}
 .tcbn a[aria-current="page"] svg{color:#17C3C8}
 .tcbn a:active{opacity:.7}
 .tcbn .n{position:absolute;top:0;left:calc(50% + 6px);min-width:17px;height:17px;padding:0 4px;box-sizing:border-box;border-radius:9px;background:#17C3C8;color:#0E1430;font-size:10.5px;font-weight:700;font-style:normal;display:grid;place-items:center;line-height:1}
 .tcbn .n:empty{display:none}
 .tcbn button{justify-self:center;align-self:center;width:52px;height:40px;border:0;border-radius:14px;background:#7C5CFF;color:#fff;display:grid;place-items:center;cursor:pointer;box-shadow:0 6px 18px rgba(124,92,255,.35);-webkit-tap-highlight-color:transparent}
 .tcbn button svg{width:22px;height:22px;stroke-width:2.2}
 .tcbn button:active{transform:scale(.96)}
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
      '<button type="button" data-tcbn-new aria-label="Create a table"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg></button>'
      f'<a href="{u("chats.html")}" target="_top">{I["chats"]}<i class="n" data-noi18n></i><span>Chats</span></a>'
      f'<a href="{u("people.html")}" target="_top">{I["people"]}<span>People</span></a></nav>')
JS = r'''<script id="tc-bnav">(function(){
var n=document.getElementById("tcbn");if(!n)return;
var here=location.pathname.split("/").pop()||"";
n.querySelectorAll("a").forEach(function(a){if(a.getAttribute("href").split("/").pop().split("#")[0]===here)a.setAttribute("aria-current","page")});
var c=document.querySelector('#tch .tch-ic[data-tch="msg"] .tch-n'),b=n.querySelector(".n");
var sync=function(){b.textContent=c&&c.offsetParent!==undefined?(c.textContent||"").trim():"";if(c&&getComputedStyle(c).display==="none")b.textContent=""};
sync();if(c)new MutationObserver(sync).observe(c,{childList:true,characterData:true,subtree:true,attributes:true});
var go=n.querySelector("[data-tcbn-new]");go.addEventListener("click",function(){var t=document.getElementById("newt")||document.querySelector("#tch .tch-create");if(t)t.click();else location.href=go.dataset.href||"create.html"});
var kb=function(e){var t=e.target;return t&&(t.tagName==="TEXTAREA"||t.isContentEditable||(t.tagName==="INPUT"&&!/^(checkbox|radio|button|submit|range|file|color)$/.test(t.type)))};
document.addEventListener("focusin",function(e){if(kb(e))document.body.classList.add("tcbn-kb")});
document.addEventListener("focusout",function(e){if(kb(e))setTimeout(function(){if(!kb({target:document.activeElement}))document.body.classList.remove("tcbn-kb")},60)});
})();</script>'''
V3 = [('align-items:end;position:fixed;z-index:70;', 'align-items:end;position:fixed;z-index:30;'),
      (' body.tcbn-kb #tclb{bottom:8px!important}\n', ' body.tcbn-kb #tclb{bottom:8px!important}\n #toast,#undo,#e-toast,#bktoast,.toast,.e-toast,.bktoast,.undo,.e-chip{margin-bottom:calc(64px + env(safe-area-inset-bottom,0px))}\n')]
for rel in FILES:
    p = os.path.join(ROOT, rel); s = open(p, encoding='utf8').read(); o = s
    # fix: a bar inserted before an inner </body> (inside a template) moves to the end of the page
    a = s.find('<style id="tc-bnav-css">'); k = s.rfind('</body>')
    if a >= 0 and k > a and '</template>' in s[a:]:
        e = s.index('</script>', s.index('<script id="tc-bnav">')) + 9; blk = s[a:e]; s = s[:a] + s[e:] + blk
    elif a >= 0 and k > a and s.count('</body>', a) > 1:
        e = s.index('</script>', s.index('<script id="tc-bnav">')) + 9; blk = s[a:e]; s = s[:a] + s[e:]
        k = s.rfind('</body>'); s = s[:k] + blk + s[k:]
    # v3 (2026-11-30): bar sits under sheets, menus and dialogs (z 30); toasts float above it
    if '#toast,#undo,#e-toast,#bktoast{' in s:  # v4: also class-named toasts and the prototype chip
        s = s.replace('#toast,#undo,#e-toast,#bktoast{', '#toast,#undo,#e-toast,#bktoast,.toast,.e-toast,.bktoast,.undo,.e-chip{')
    if '#toast,#undo,#e-toast' not in s:
        for a, b in V3: s = s.replace(a, b)
    if s != o: open(p, 'w', encoding='utf8').write(s); print('v3', rel)
    p = os.path.join(ROOT, rel); s = open(p, encoding='utf8').read()
    OLDC = '<path d="M5 4.5h10.5a3 3 0 0 1 3 3V20l-3.2-2.2H5z"/><path d="M8.5 9h6.5M8.5 12.5h4.5"/>'
    if 'id="tc-bnav"' in s:  # v2 (Gabriele 2026-11-30): Conversations = books on a shelf, not a bubble
        if OLDC in s:
            s = s.replace('<svg viewBox="0 0 24 24" aria-hidden="true">' + OLDC + '</svg>', I['conv']); open(p, 'w', encoding='utf8').write(s); print('v2 icon', rel)
        else: print('unchanged', rel)
        continue
    add = CSS + nav(rel) + JS
    k = s.rfind('</body>')  # the LAST </body>: My tables holds a whole page inside a template
    if k >= 0 and '</template>' in s[k:]: k = -1   # that </body> belongs to the template: append at the end
    s = s[:k] + add + s[k:] if k >= 0 else s + add
    open(p, 'w', encoding='utf8').write(s); print('patched', rel)

# Greek: "Chats" read "Συζητήσεις", the same word as Conversations. Chats are now "Συνομιλίες" everywhere.
import subprocess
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
