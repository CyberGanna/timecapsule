#!/usr/bin/env python3
"""Invite page: your link never changes; a drop-down lists tables, each with its own link.

Gabriele 2026-12-29: "The link that changes and changes the link above is confusing. Can we
make it drop down menu that opens tables and its own link to copy?"
The link, the sentence above it and the friend's page under it now always speak of the
invitation to SitDownSociety. "Invite them to a table" opens a menu; every table has Send,
which opens WhatsApp / Email / In a chat / Copy link for that table (a lone "Copy link" made
him ask "What do I do with the copied link?").
"Your invites" shows both kinds in one list, since there is no switch any more.
On the prototype's "Your friend's link" tab: the page of whichever link was copied last.

Patches invite/timecapsule-invite.html, after invite-short/patch.py. Idempotent: tc-invtables.
"""
import json, re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "invite" / "timecapsule-invite.html"
s = path.read_text(encoding="utf-8")
if "tc-invtables" in s:
    print("already patched:", path); sys.exit(0)
assert "tc-invshort" in s, "run invite-short/patch.py first"

def once(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90])
    s = s.replace(a, b)

once('''   <div class="fo-to" role="group" aria-label="Invite to">
    <button type="button" data-to="table" aria-pressed="false">Or invite them to a table</button>
    <button type="button" data-to="any" aria-pressed="true">Invite them without a table</button>
    <div id="pick" hidden><ul class="tbls" id="tbls"></ul></div>
   </div>
''', '''   <div class="ft" id="ft">
    <button type="button" class="ft-b" id="ft-b" aria-expanded="false" aria-controls="ft-m"><span>Invite them to a table</span><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 6l4 4 4-4"/></svg></button>
    <div class="ft-m" id="ft-m" hidden>
     <ul id="tbls"></ul>
     <p><span>Once you sit at the table together, you each receive</span> <b>5 free TimeCoins</b></p>
    </div>
   </div>
''')

# the old radio list becomes rows with their own link
a = s.index("function renderTables(){"); b = s.index("function preview(){", a)
s = s[:a] + """function renderTables(){
 $('#tbls').innerHTML=T.map(x=>`<li><div class="tt"><b id="ft-${x.id}" data-noi18n>${esc(x.t)}</b><small><span class="dot" style="background:${x.c}"></span><span>${x.when}</span></small></div><button type="button" class="ft-s" data-tsend="${x.id}" aria-expanded="false" aria-describedby="ft-${x.id}">Send</button><div class="fx-sh" hidden>${['wa','mail','chat'].map(k=>document.querySelector('.fo-send>.fx-sh [data-sh='+k+']').outerHTML.replace('data-sh="'+k+'"','data-tsh="'+k+'"')).join('')}<button type="button" data-tsh="copy"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="8.5" y="8.5" width="11" height="11" rx="2"/><path d="M15.5 8.5v-2a2 2 0 0 0-2-2h-7a2 2 0 0 0-2 2v7a2 2 0 0 0 2 2h2"/></svg><span>Copy link</span></button></div></li>`).join('');
}
""" + s[b:]

once("toast('Link copied. Paste it wherever you talk.')", "toast('Link copied. Paste it in a message to your friend.')")

# one list of invites, both kinds
a = s.index("let INV=["); b = s.index("const ST=", a)
s = s[:a] + """let INV=[
 {n:'Priya',s:'j',d:'Signed in today'},
 {n:'Mia',s:'f',tb:1,d:'Is free will an illusion? · 2 Nov'},
 {n:'Lena',s:'j',d:'Since 12 Oct'},
 {n:'Noah',s:'s',d:'Sent 3 days ago',rem:0},
 {n:'Ruth',s:'s',tb:1,d:'Small homes, big lives · Tomorrow',rem:0}];
""" + s[b:]
a = s.index("function rows(){"); b = s.index("function sent(how){", a)
R = s[a:b]
for x, y in ((" const tb=st.to==='table',L=tb?TST:ST;\n", ""),
             ("  const n=v.s==='s'?1:", "  const tb=!!v.tb,L=tb?TST:ST,n=v.s==='s'?1:"),
             ("const e=earnOf(v.s);", "const e=tb?(v.s==='f'?5:0):(v.s==='j'?2:0);")):
    assert R.count(x) == 1, x
    R = R.replace(x, y)
s = s[:a] + R + s[b:]

a = s.index("function sent(how){"); b = s.index("document.addEventListener('click'", a)
s = s[:a] + """function sent(how){
 const x=T.find(t=>t.id===window.__ftSend);
 INV.unshift(x?{n:'Someone with your link',s:'s',tb:1,d:x.t+' \u00b7 '+x.when.split(' \u00b7 ')[0],rem:0}:{n:'Someone with your link',s:'s',d:'Sent just now',rem:0});
 if(INV.length>10)INV.length=10;
 window.__ftSend=null;ring(true);rows();toast(how);
}
""" + s[b:]
once("function closeChats(){$('#scrim').hidden=true}", "function closeChats(){$('#scrim').hidden=true;setTimeout(()=>{window.__ftSend=null})}")

# the friend's page: the table version only on the prototype tab, after a table link was copied
once("const fw=$('#fw'),tb=st.to==='table',x=T.find(t=>t.id===st.tb);", "const fw=$('#fw'),x=T.find(t=>t.id===window.__ftLast),tb=!!x&&st.view==='friend';")

CSS = """<style id="tc-invtables">
.ft{position:relative;margin-top:20px;text-align:center}
.ft-b{display:inline-flex;align-items:center;gap:6px;min-height:40px;padding:0 10px;border:0;background:none;color:var(--lamp);font-family:inherit;font-size:15px;font-weight:500;cursor:pointer}
.ft-b svg{width:16px;height:16px;transition:transform .15s}
.ft-b[aria-expanded=true] svg{transform:rotate(180deg)}
.ft-m{position:absolute;z-index:20;left:0;right:0;top:calc(100% + 6px);text-align:left;background:#262C55;border:1px solid var(--line);border-radius:16px;box-shadow:0 18px 44px rgba(5,8,26,.5);padding:6px 18px}
.ft-m ul{list-style:none;margin:0;padding:0}
.ft-m li{display:flex;flex-wrap:wrap;align-items:center;gap:0 16px;padding:13px 0;border-bottom:1px solid var(--line)}
.ft-m .tt{flex:1;min-width:0}
.ft-m .tt b{display:block;font-size:15.5px;font-weight:500;line-height:1.35;color:var(--fg)}
.ft-m .tt small{display:block;margin-top:3px;font-size:13px;color:var(--mute)}
.ft-m .ft-s{flex:none;min-width:76px;height:40px;padding:0 16px;border:0;border-radius:10px;background:rgba(23,195,200,.14);color:var(--lamp);font-family:inherit;font-size:14px;font-weight:600;cursor:pointer}
.ft-m .ft-s:hover{background:rgba(23,195,200,.24)}
.ft-m .ft-s[aria-expanded=true]{background:none;color:var(--mute)}
.ft-m .fx-sh{flex:0 0 100%;margin-top:12px}
.ft-m .fx-sh button.ok{border-color:var(--lamp);color:var(--lamp)}
.ft-m p{margin:0;padding:13px 0;font-size:13.5px;color:var(--soft)}
.ft-m p b{color:var(--gold);font-weight:600;white-space:nowrap}
</style>"""
once("</head>", CSS + "\n</head>")

JS = """<script id="tc-invtables-js">
(function(){
 var box=document.getElementById('ft'),btn=document.getElementById('ft-b'),menu=document.getElementById('ft-m');
 function open(v){if(!v)pick(null);menu.hidden=!v;btn.setAttribute('aria-expanded',v)}
 btn.addEventListener('click',function(){open(menu.hidden)});
 document.addEventListener('click',function(e){
  if(!menu.hidden&&!box.contains(e.target)&&!e.target.closest('#scrim'))open(false);
  if(e.target.closest('[data-sh=copy]'))window.__ftLast=null;
 });
 document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!menu.hidden){open(false);btn.focus()}});
 function pick(li){
  menu.querySelectorAll('li').forEach(function(l){var on=l===li,b=l.querySelector('.ft-s');
   l.querySelector('.fx-sh').hidden=!on;b.setAttribute('aria-expanded',on);b.textContent=on?'Close':'Send'});
 }
 menu.addEventListener('click',function(e){
  var s=e.target.closest('[data-tsend]');
  if(s){pick(s.getAttribute('aria-expanded')==='true'?null:s.closest('li'));return}
  var b=e.target.closest('[data-tsh]');if(!b)return;
  var id=b.closest('li').querySelector('.ft-s').dataset.tsend,k=b.dataset.tsh;
  window.__ftLast=id;
  if(k==='copy'){
   try{navigator.clipboard.writeText('https://'+document.getElementById('url').textContent+'/'+id).catch(function(){})}catch(_){}
   var t=b.querySelector('span');b.classList.add('ok');t.textContent='Copied';clearTimeout(b._h);
   b._h=setTimeout(function(){b.classList.remove('ok');t.textContent='Copy link'},2400);
   toast('Link copied. Paste it in a message to your friend.');return}
  window.__ftSend=id;
  if(k==='chat'){openChats();return}
  sent(k==='wa'?'Opening WhatsApp with your invite':'Opening your email with your invite');
 });
})();
</script>"""
i = s.index('<script id="tc-invone-js">'); j = s.index("</script>", i) + len("</script>")
s = s[:j] + "\n" + JS + s[j:]

m = re.search(r'window\.TCI18N_DICT=(\{.*?\});', s, re.S)
d = json.loads(m.group(1))
for k, v in {
 "Invite them to a table": ["Invitalo a un tavolo", "Invítale a una mesa", None],
 "Copy link": ["Copia link", "Copiar enlace", None],
 "Copied": ["Copiato", "Copiado", None],
 "Close": ["Chiudi", "Cerrar", None],
 "Link copied. Paste it in a message to your friend.": ["Link copiato. Incollalo in un messaggio al tuo amico.", "Enlace copiado. Pégalo en un mensaje a tu amigo.", None],
}.items():
    d.setdefault(k, v)
s = s[:m.start(1)] + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + s[m.end(1):]
path.write_text(s, encoding="utf-8")
print("patched:", path)
