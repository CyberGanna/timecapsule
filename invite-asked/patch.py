"""People who ask to join a Conversation's next round (Gabriele, 2026-11-29).

Library (saved Conversation, host): buttons "Invite" / "Not this time". Invited names are remembered
(sessionStorage tc-asked; prototype default Amara + Yuki).
Create a table: when the question matches one of your Conversations, a quiet line
"This looks like round 4 of ..." with "Make it round 4" (auto-set from Host round 4 / #again).
The people you invited show ticked under "Invite", whether it becomes round 4 or a new table.
On the success screen: "Invited Amara, Yuki."
Rule (not built, notification copy only): if the host hosts nothing on that question within 60 days,
the person gets a gentle note that no new round is planned yet.
Idempotent (markers tc-asked). Run after the other library/create patches.
"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIB = os.path.join(ROOT, 'library/timecapsule-library.html')
CRE = os.path.join(ROOT, 'help/live-pages/create.html')

NEW = [
 ("Invite", "Invita", "Invitar", "Πρόσκληση"),
 ("Not this time", "Non questa volta", "Esta vez no", "Όχι αυτή τη φορά"),
 ("Invited.", "Invitato.", "Invitado.", "Προσκλήθηκε."),
 ("gets the invite when you host this question again.", "riceverà l'invito quando ospiterai di nuovo questa domanda.",
  "recibirá la invitación cuando vuelvas a abrir una mesa con esta pregunta.", "θα λάβει την πρόσκληση όταν φιλοξενήσεις ξανά αυτή την ερώτηση."),
 ("Not this time. We'll let them know.", "Non questa volta. Glielo faremo sapere.", "Esta vez no. Se lo haremos saber.", "Όχι αυτή τη φορά. Θα τους ενημερώσουμε."),
 ("This looks like round 4 of", "Sembra il giro 4 di", "Parece la ronda 4 de", "Μοιάζει με τον γύρο 4 του"),
 ("Make it round 4", "Rendilo il giro 4", "Hazla la ronda 4", "Κάν' το γύρο 4"),
 ("Round 4 of", "Giro 4 di", "Ronda 4 de", "Γύρος 4 του"),
 ("It goes in the same Conversation, and everyone from round 3 is invited.",
  "Va nella stessa Conversazione e chi era al giro 3 viene invitato.",
  "Va en la misma Conversación y se invita a todos los de la ronda 3.",
  "Μπαίνει στην ίδια Συζήτηση και όλοι από τον γύρο 3 προσκαλούνται."),
 ("Keep it separate", "Tienilo separato", "Mantenerla aparte", "Κράτα το χωριστά"),
 ("Asked to join you on this question", "Ha chiesto di unirsi a te su questa domanda",
  "Pidió unirse a ti en esta pregunta", "Ζήτησε να συμμετάσχει μαζί σου σε αυτή την ερώτηση"),
 ("Invited", "Invitati", "Invitados", "Προσκλήθηκαν"),
 ("Invited:", "Invitati:", "Invitados:", "Προσκεκλημένοι:"),
 ("A chair is theirs once they say yes.", "Il posto è loro quando dicono di sì.", "La silla es suya cuando digan que sí.", "Η καρέκλα είναι δική τους μόλις πουν ναι."),
 ("They get it in their notifications.", "Lo ricevono nelle notifiche.", "Lo reciben en sus notificaciones.", "Το λαμβάνουν στις ειδοποιήσεις τους."),
]

def add_dict(h):
    k = h.find('window.TCI18N_DICT={') + len('window.TCI18N_DICT={')
    end = h.find('</script>', k); add = ''
    for en, it, es, el in NEW:
        if json.dumps(en, ensure_ascii=False) + ':' in h[k:end]: continue
        add += json.dumps(en, ensure_ascii=False) + ':' + json.dumps([it, es, el], ensure_ascii=False) + ','
    return h[:k] + add + h[k:]

def rep(h, old, new, n=1):
    if h.count(old) != n: sys.exit('anchor %d times: %r' % (h.count(old), old[:90]))
    return h.replace(old, new)

# ---------- library ----------
h = open(LIB, encoding='utf8').read()
if 'tc-asked' not in h:
    h = rep(h, '<button type="button" class="ok">Accept</button><button type="button">Decline</button>',
               '<button type="button" class="ok">Invite</button><button type="button">Not this time</button>', 2)
    h = rep(h, "var li=b.closest(\"li\"),ok=b.classList.contains(\"ok\"),n=li.dataset.n;",
               "var li=b.closest(\"li\"),ok=b.classList.contains(\"ok\"),n=li.dataset.n;/*tc-asked*/try{var A=JSON.parse(sessionStorage.getItem(\"tc-asked\")||'[\"Amara\",\"Yuki\"]').filter(function(x){return x!==n});if(ok)A.push(n);sessionStorage.setItem(\"tc-asked\",JSON.stringify(A))}catch(x){}")
    h = rep(h, "'<span>Accepted.</span> <span data-noi18n>'+n+'</span> <span>gets the invite for the next round.</span>'",
               "'<span>Invited.</span> <span data-noi18n>'+n+'</span> <span>gets the invite when you host this question again.</span>'")
    h = rep(h, "'<span>Declined. We\\'ll let them know.</span>'", "'<span>Not this time. We\\'ll let them know.</span>'")
    h = add_dict(h)
    open(LIB, 'w', encoding='utf8').write(h); print('library done')

# ---------- create ----------
CSS = '''<style id="tc-asked-css">#cpage .tcr{margin:10px 0 0}#cpage .tcr i{font-style:normal;color:#3DDC97;margin-right:5px}#cpage .tcr button{margin-left:4px}
#cpage .tcr button{all:unset;cursor:pointer;color:#17C3C8;font-weight:500;text-decoration:underline;text-underline-offset:3px}#cpage .tcr button:focus-visible{outline:2px solid #17C3C8;outline-offset:2px;border-radius:3px}
#cpage .tca{display:flex;align-items:center;gap:10px;padding:8px 0;cursor:pointer;font-size:14.5px}#cpage .tca input{width:18px;height:18px;accent-color:#17C3C8;margin:0}
#cpage .tca .tcav{width:30px;height:30px;border-radius:50%;background:var(--a);color:#fff;display:grid;place-items:center;font-size:13px;font-weight:600;flex:none}
#cpage .tca small{display:block;font-size:12.5px;color:var(--mute,#A9B0D6)}#cpage .tcinv{margin:14px 0 0;font-size:13.5px;color:#EEF1FF}#cpage .tcinv i{font-style:normal;color:#3DDC97;margin-right:6px}#cpage .tcinv small{color:#8E96C4;font-size:13px}</style>'''
JS = r'''/*tc-asked*/(function(){
  var CONV=[{q:"Is free will an illusion?",next:4}], AC={"Amara":"#E07A5F","Yuki":"#3D9BE9"}, round=0;
  function norm(s){return String(s||"").toLowerCase().replace(/[^a-z0-9]+/g," ").trim()}
  function e(s){return String(s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
  function asked(){try{var a=sessionStorage.getItem("tc-asked");return a?JSON.parse(a):["Amara","Yuki"]}catch(x){return ["Amara","Yuki"]}}
  function conv(){return CONV.filter(function(c){return norm(c.q)===norm(nt.title)})[0]}
  function upd(){
    var pg=document.getElementById("cpage"),box=pg&&pg.querySelector("#tcround"),inv=pg&&pg.querySelector("#tcasked");if(!box)return;
    var c=conv();
    if(!c){box.hidden=true;inv.hidden=true;round=0;return}
    var q='<span data-noi18n>“'+e(c.q)+'”</span>';
    box.hidden=false;
    box.innerHTML=round?'<p class="nvh tcr"><i>✓</i><span>Round 4 of</span> '+q+' <span>It goes in the same Conversation, and everyone from round 3 is invited.</span> <button type="button" data-rnd="0">Keep it separate</button></p>'
                      :'<p class="nvh tcr"><span>This looks like round 4 of</span> '+q+' <button type="button" data-rnd="1">Make it round 4</button></p>';
    var A=asked();inv.hidden=!A.length;
    if(!inv.dataset.ok){inv.dataset.ok=1;inv.innerHTML='<label class="l">Invite</label>'+A.map(function(n){return '<label class="tca"><input type="checkbox" checked data-n="'+e(n)+'"><span class="tcav" style="--a:'+(AC[n]||"#7C5CFF")+'" aria-hidden="true">'+e(n[0])+'</span><span><b data-noi18n>'+e(n)+'</b><small>Asked to join you on this question</small></span></label>'}).join("")}
  }
  var oc=openCreate;openCreate=function(){
    oc();var pg=document.getElementById("cpage"),ta=pg.querySelector("#ntq");if(!ta||pg.querySelector("#tcround"))return;
    ta.closest(".opt").insertAdjacentHTML("beforeend",'<div id="tcround" hidden></div>');
    pg.querySelector(".cform .acts").insertAdjacentHTML("beforebegin",'<div class="opt" id="tcasked" hidden></div>');
    if(document.getElementById("again-note")&&conv())round=4;
    ta.addEventListener("input",upd);
    pg.addEventListener("click",function(ev){var b=ev.target.closest("[data-rnd]");if(b){round=+b.dataset.rnd?4:0;upd();return}setTimeout(upd,0)});
    upd();if(typeof ntPreview==="function")ntPreview();
  };
  var dc=doCreate;doCreate=function(L){
    var pg=document.getElementById("cpage"),c=conv(),r=round,
        names=pg?[].slice.call(pg.querySelectorAll("#tcasked:not([hidden]) input:checked")).map(function(i){return i.dataset.n}):[];
    dc(L);
    var sh=document.getElementById("ntshare");if(!sh)return;
    var AC={"Amara":"#E07A5F","Yuki":"#3D9BE9"},ce=document.querySelectorAll(".ckfaces>em");
    names.slice(0,ce.length).forEach(function(x,k){var m=ce[k];m.className="tcpi";m.style.setProperty("--a",AC[x]||"#7C5CFF");m.textContent=x[0];m.title=x});
    var out="";
    if(r&&c)out+='<p class="ckwhen"><span>Round 4 of</span> <span data-noi18n>“'+e(c.q)+'”</span></p>';
    if(names.length)out+='<p class="tcinv"><i>✓</i><span>Invited</span> <span data-noi18n>'+e(names.join(", "))+'</span>. <small>They get it in their notifications.</small></p>';
    if(out)sh.insertAdjacentHTML("beforebegin",out);
  };
})();
'''
h = open(CRE, encoding='utf8').read()
if 'tc-asked' not in h:
    h = rep(h, '/* standalone create page: opens straight on the form;', JS + '/* standalone create page: opens straight on the form;')
    h = rep(h, '<style id="tcf-css">', CSS + '<style id="tcf-css">')
    h = add_dict(h)
    open(CRE, 'w', encoding='utf8').write(h); print('create done')

d = os.path.join(ROOT, 'i18n/dict-el.txt'); t = open(d, encoding='utf8').read()
for en, it, es, el in NEW:
    if ('\n' + en + '|') not in t: t = t.rstrip('\n') + '\n' + en + '|' + el + '\n'
open(d, 'w', encoding='utf8').write(t)

# ---------- preview card: who is invited (marker tc-asked-pv) ----------
PV = r"""/*tc-asked-pv*/(function(){var AC={"Amara":"#E07A5F","Yuki":"#3D9BE9"};
  function e(s){return String(s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
  var np=ntPreview;ntPreview=function(){np.apply(this,arguments);var pv=document.getElementById("ntprev");if(!pv)return;
    var box=document.getElementById("tcasked");if(!box||box.hidden)return;
    var n=[].slice.call(box.querySelectorAll("input:checked")).map(function(i){return i.dataset.n});
    var ems=pv.querySelectorAll(".pvc-faces>em");
    n.slice(0,ems.length).forEach(function(x,k){var m=ems[k];m.className="tcpi";m.style.setProperty("--a",AC[x]||"#7C5CFF");m.textContent=x[0];m.title=x})};
  document.addEventListener("change",function(ev){if(ev.target.closest&&ev.target.closest("#tcasked"))ntPreview()});
  document.addEventListener("input",function(ev){if(ev.target.id==="ntq")setTimeout(ntPreview,0)});
  document.addEventListener("click",function(ev){if(ev.target.closest&&ev.target.closest("#cpage"))setTimeout(ntPreview,0)});
})();
"""
PVCSS = '<style id="tc-asked-pv-css">#cpage .pvc-faces>em.tcpi,#cpage .ckfaces>em.tcpi{font-style:normal;display:grid;place-items:center;background:var(--a);color:#fff;font-size:13px;font-weight:600;opacity:.6;border:1.5px dashed rgba(238,241,255,.55)}</style>'
h = open(CRE, encoding='utf8').read()
if 'tc-asked-pv' not in h:
    h = rep(h, '/* standalone create page: opens straight on the form;', PV + '/* standalone create page: opens straight on the form;')
    h = rep(h, '<style id="tcf-css">', PVCSS + '<style id="tcf-css">')
    h = add_dict(h)
    open(CRE, 'w', encoding='utf8').write(h); print('preview done')
d = os.path.join(ROOT, 'i18n/dict-el.txt'); t = open(d, encoding='utf8').read()
for en, it, es, el in NEW:
    if ('\n' + en + '|') not in t: t = t.rstrip('\n') + '\n' + en + '|' + el + '\n'
open(d, 'w', encoding='utf8').write(t)

# ---------- Show table: pass invited names; table page shows them as pending (marker tc-asked-tbl) ----------
NEW2 = [("Pending", "In attesa", "Pendiente", "Σε αναμονή")]
h = open(CRE, encoding='utf8').read()
if 'tc-asked-nav' not in h:
    h = rep(h, '''    if(out)sh.insertAdjacentHTML("beforebegin",out);''',
               '''    if(out)sh.insertAdjacentHTML("beforebegin",out);
    /*tc-asked-nav*/if(names.length&&window.tcNewTable)window.tcNewTable+="&inv="+encodeURIComponent(names.join(","));''')
    open(CRE, 'w', encoding='utf8').write(h); print('create nav done')
TBL = os.path.join(ROOT, 'table-detail/timecapsule-table.html')
h = open(TBL, encoding='utf8').read()
if 'tc-asked-tbl' not in h:
    h = rep(h, 'st.kind="host";st.isNew=1;',
               'st.kind="host";st.isNew=1;/*tc-asked-tbl*/TABLES.host.pending=(h.get("inv")||"").split(",").filter(Boolean).slice(0,9);')
    h = rep(h, 'const frees=Array.from({length:free},()=>`<li class="free"><span class="pa"></span><div><b>Free chair</b></div></li>`).join("");',
               'const PAC={"Amara":"#E07A5F","Yuki":"#3D9BE9"},pend=(t.pending||[]).slice(0,Math.max(0,free));'
               'const frees=pend.map(n=>`<li class="free pend"><span class="pa" style="--a:${PAC[n]||"#7C5CFF"}">${n[0]}</span><div><b data-noi18n>${n}</b><small>Pending</small></div></li>`).join("")'
               '+Array.from({length:free-pend.length},()=>`<li class="free"><span class="pa"></span><div><b>Free chair</b></div></li>`).join("");')
    h = rep(h, '</head>', '<style id="tc-asked-tbl-css">.who2 li.pend .pa{display:grid;place-items:center;background:var(--a);color:#fff;font-size:13.5px;font-weight:600;opacity:.6;border:1.5px dashed rgba(238,241,255,.55);cursor:default}.who2 li.pend b{color:var(--mute)}</style></head>')
    k = h.find('window.TCI18N_DICT={') + len('window.TCI18N_DICT={')
    h = h[:k] + ''.join(json.dumps(en, ensure_ascii=False) + ':' + json.dumps([it, es, el], ensure_ascii=False) + ',' for en, it, es, el in NEW2) + h[k:]
    open(TBL, 'w', encoding='utf8').write(h); print('table done')
d = os.path.join(ROOT, 'i18n/dict-el.txt'); t = open(d, encoding='utf8').read()
for en, it, es, el in NEW2:
    if ('\n' + en + '|') not in t: t = t.rstrip('\n') + '\n' + en + '|' + el + '\n'
open(d, 'w', encoding='utf8').write(t)
