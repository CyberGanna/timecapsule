"""Invite people you've met (Gabriele 2026-11-18): one shared picker for the Invite panels.

tcIPK(el, {title}) renders a search box; typing suggests people from your past tables
("Met at ..."), you pick a few as chips, then Send invites. Self-contained CSS + JS.
"""
PEOPLE = [  # name, colour, last table you shared
    ('Yuki', '#E07A5F', 'Where is home?'), ('Lena', '#17C3C8', 'Where is home?', 'f'), ('Omar', '#F2C14E', 'Where is home?'),
    ('Ana', '#7C5CFF', 'Where is home?'), ('Jonas', '#5FA8E0', 'Where is home?'), ('Mia', '#E05FA8', 'Is happiness a skill?', 'f'),
    ('Kofi', '#3DBE8B', 'Is happiness a skill?'), ('Elif', '#C9A0FF', 'Is happiness a skill?'), ('Amara', '#FF8A5C', 'Is happiness a skill?'),
    ('Gregory', '#8E7CFF', 'Is happiness a skill?'), ('David', '#4FC3F7', 'Green technology versus nuclear'),
    ('Tom', '#F28C8C', 'Stoics at the kitchen table'), ('Priya', '#FFB74D', 'Is free will an illusion?', 'f'),
    # tc-nameorder: a 4th value 'f' = someone you follow; an empty table = a member you never sat with
    ('Tomas', '#9BE7C4', '', 'f'), ('Tommy', '#FFD166', ''),
    ('Marco', '#81C784', 'Stoicism for hard times'), ('Sofia', '#BA68C8', 'Stoicism for hard times'), ('Elena', '#4DB6AC', 'Is free will an illusion?'),
]
STRINGS = {  # English: [it, es, el]
    'Invite people': ['Invita persone', 'Invitar personas', 'Κάλεσε ανθρώπους'],
    'Invite': ['Invita', 'Invitar', 'Πρόσκληση'],
    "Invite people you've met": ['Invita persone che hai conosciuto', 'Invita a personas que conociste', 'Κάλεσε ανθρώπους που γνώρισες'],
    'Type a name': ['Scrivi un nome', 'Escribe un nombre', 'Γράψε ένα όνομα'],
    'Following': ['Segui', 'Sigues', None],
    'Met at': ['Conosciuto a', 'Os conocisteis en', 'Γνωριστήκατε στο'],
    'Send invites': ['Invia gli inviti', 'Enviar invitaciones', 'Στείλε τις προσκλήσεις'],
    'Send invite': ["Invia l'invito", 'Enviar invitación', 'Στείλε την πρόσκληση'],
    'Nobody by that name at your past tables. Send them the link instead.': ['Nessuno con questo nome ai tuoi tavoli passati. Mandagli il link.', 'Nadie con ese nombre en tus mesas pasadas. Envíale el enlace.', 'Κανείς με αυτό το όνομα στα περασμένα τραπέζια σου. Στείλε του τον σύνδεσμο.'],
    'Invited': ['Invitati', 'Invitados', 'Προσκλήθηκαν'],
    'They have been notified.': ['Hanno ricevuto la notifica.', 'Ya se les ha notificado.', 'Έχουν ειδοποιηθεί.'],
    'Send the link': ['Manda il link', 'Enviar el enlace', None],
    'or': ['oppure', 'o', None],
    'Send link': ['Manda link', 'Enviar enlace', None],
    'Or send the link': ['Oppure manda il link', 'O envía el enlace', 'Ή στείλε τον σύνδεσμο'],
    'Remove': ['Togli', 'Quitar', 'Αφαίρεση'],
    'Your table is open!': ['Il tuo tavolo è aperto!', '¡Tu mesa está abierta!', 'Το τραπέζι σου άνοιξε!'],
    'Later': ['Più tardi', 'Más tarde', 'Αργότερα'],
    'Go to my table': ['Vai al mio tavolo', 'Ir a mi mesa', 'Πήγαινε στο τραπέζι μου'],
    "is on the Tables page. You host. Invite people who'd love this topic.": ['è nella pagina Tavoli. Ospiti tu. Invita chi amerebbe questo tema.', 'está en la página Mesas. Eres el anfitrión. Invita a quien le encante este tema.', 'είναι στη σελίδα Τραπέζια. Φιλοξενείς εσύ. Κάλεσε όσους θα αγαπούσαν αυτό το θέμα.'],
}
CSS = '''<style id="tc-ipk-css">.ipk{text-align:left;margin:0}#ipkw{margin-top:18px}.ipk .ipl{display:block;margin:0 0 8px;font-size:11.5px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:#8E96C4}
.ipk .ipb{display:flex;flex-wrap:wrap;align-items:center;gap:6px;min-height:44px;padding:5px 8px;border-radius:12px;border:1px solid #3A4175;background:rgba(255,255,255,.03);cursor:text}
.ipk .ipb:focus-within{border-color:#17C3C8}.ipk input{flex:1;min-width:120px;border:0;background:none;outline:none;color:#EEF1FF;font:inherit;font-size:14px;padding:6px 4px}
.ipk input::placeholder{color:#8E96C4}.ipk .chip{display:inline-flex;align-items:center;gap:6px;height:30px;padding:0 4px 0 3px;border-radius:999px;background:#2C3366;color:#EEF1FF;font-size:13px}
.ipk .chip button{all:unset;cursor:pointer;width:20px;height:20px;border-radius:50%;display:grid;place-items:center;color:#8E96C4;font-size:15px;line-height:1}.ipk .chip button:hover{color:#EEF1FF;background:rgba(255,255,255,.08)}
.ipk .ia{flex:none;width:24px;height:24px;border-radius:50%;display:grid;place-items:center;font-size:11.5px;font-weight:600;color:#121633;background:var(--a)}
.ipk ul{list-style:none;margin:6px 0 0;padding:4px;border-radius:12px;border:1px solid #3A4175;background:#20264A}.ipk li{display:flex;align-items:center;gap:10px;padding:8px 10px;border-radius:8px;cursor:pointer;color:#EEF1FF;font-size:14px}
.ipk li .ia{width:30px;height:30px;font-size:13px}.ipk li small{display:block;color:#8E96C4;font-size:12px}.ipk li[aria-selected=true],.ipk li:hover{background:rgba(255,255,255,.06)}.ipk li.none{cursor:default;color:#8E96C4;font-size:13px}.ipk li.none:hover{background:none}
.ipk .ips{all:unset;box-sizing:border-box;cursor:pointer;display:inline-flex;align-items:center;justify-content:center;margin-top:10px;height:40px;padding:0 18px;border-radius:10px;background:#17C3C8;color:#0E1430;font-size:14px;font-weight:600}
.ipk .ips:focus-visible{outline:2px solid #EEF1FF;outline-offset:2px}.ipk .ipd{margin:10px 0 0;font-size:13.5px;color:#EEF1FF}.ipk .ipd i{font-style:normal;color:#3DDC97;margin-right:6px}.ipk .ipd small{color:#8E96C4;font-size:13px}
.iporl{margin:18px 0 8px!important;font-size:11.5px!important;line-height:1.4!important;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:#8E96C4;text-align:left}
.ipk .ipw{display:contents}
.ipk-c{display:grid;grid-template-columns:minmax(0,1fr) auto auto;column-gap:12px}.ipk-c .ipl,.ipk-c .ipm{grid-column:1/-1}.ipk-c .ipb{grid-column:1;grid-row:2;flex-wrap:nowrap;box-sizing:border-box;min-height:46px}.ipk-c ul{grid-column:1;grid-row:3}
.ipk-c .ipw{flex:1;min-width:0;display:flex;flex-wrap:wrap;align-items:center;gap:6px}.ipk-c .ipc{display:contents}.ipk-c input{min-width:30px;width:30px}.ipk-c .ipf{flex:none;align-self:flex-end;display:flex}
.ipk-c .ips{display:grid;place-items:center;margin:0;width:34px;height:34px;padding:0;border-radius:9px}.ipk-c .ips svg{width:18px;height:18px;display:block}.ipk-c .ips[disabled]{opacity:.45;cursor:default}
.ipk-c .ipor{grid-column:2;grid-row:2;align-self:start;line-height:46px;font-size:13.5px;color:#8E96C4}
.ipk-c .ipx{grid-column:3;grid-row:2;align-self:start;position:relative;min-width:136px}
.ipk-c .ipo{all:unset;box-sizing:border-box;cursor:pointer;width:100%;height:46px;display:flex;align-items:center;justify-content:space-between;gap:8px;color:#EEF1FF;font-size:15px;font-weight:400;white-space:nowrap}
.ipk-c .ipo{padding-left:22px}.ipk-c .ipo:focus-visible{outline:2px solid #17C3C8;outline-offset:3px;border-radius:6px}.ipk-c .ipo svg{width:12px;height:12px;flex:none;color:#9AA3CF;transition:transform .2s}.ipk-c .ipo[aria-expanded=true] svg{transform:rotate(180deg)}
.ipk-c .ipn{position:absolute;z-index:25;top:44px;left:0;right:0;margin:0;padding:5px;list-style:none;border:1px solid #3A4175;border-radius:14px;background:#20264A;box-shadow:0 18px 44px rgba(0,0,0,.5)}
.ipk-c .ipn[hidden]{display:none}.ipk-c .ipn li{display:block;margin:0;padding:0;border-radius:0;background:none;border-bottom:1px solid rgba(255,255,255,.14)}.ipk-c .ipn li:last-child{border-bottom:0}.ipk-c .ipn li:hover{background:none}.ipk-c .ipn li{position:relative}
.ipk-c .ipn button{all:unset;box-sizing:border-box;cursor:pointer;display:flex;align-items:center;gap:10px;width:100%;padding:9px 9px;margin:2px 0;border-radius:7px;color:#EEF1FF;font-size:14px;white-space:nowrap}.ipk-c .ipn svg{width:18px;height:18px;flex:none}.ipk-c .ipn button:hover{background:rgba(255,255,255,.07)}.ipk-c .ipn button:focus-visible{outline:2px solid #17C3C8;outline-offset:-2px}
.ipk-c .ipo-s{display:none}@media(max-width:480px){.ipk-c{column-gap:9px}.ipk-c .ipx{min-width:106px}.ipk-c .ipo{padding-left:10px}.ipk-c .ipn svg{display:none}.ipk-c .ipo-l{display:none}.ipk-c .ipo-s{display:inline}.ipk-c .ipo{font-size:16px}.ipk-c .ipn button{font-size:15px}}</style>'''
JS = '''<script id="tc-ipk">
window.tcIPK=function(root,o){
  var C=!!(o&&o.compact); /* compact: the Invite page's one-line layout */
  var PP=%s, sel=[], act=-1, list=[];
  var esc=function(s){return String(s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})};
  var ia=function(p){return '<span class="ia" style="--a:'+p[1]+'" aria-hidden="true">'+p[0][0]+'</span>'};
  root.innerHTML='<div class="ipk"><label class="ipl" for="ipkq">Invite people you\\'ve met</label><div class="ipb"><span class="ipw"><span class="ipc"></span><input id="ipkq" autocomplete="off" placeholder="Type a name" role="combobox" aria-expanded="false" aria-controls="ipkl"></span></div><ul id="ipkl" role="listbox" hidden></ul><div class="ipf"></div><div class="ipm"></div></div>';
  var K=root.firstChild;
  if(C){K.classList.add("ipk-c");K.querySelector(".ipb").appendChild(K.querySelector(".ipf"));
    K.querySelector(".ipb").insertAdjacentHTML("afterend",'<span class="ipor">or</span><span class="ipx"><button type="button" class="ipo" aria-haspopup="menu" aria-expanded="false"><span class="ipo-l">Send the link</span><span class="ipo-s">Send link</span><svg viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M2 4l4 4 4-4"/></svg></button></span>')}
  var q=root.querySelector("input"),ul=root.querySelector("ul"),chips=root.querySelector(".ipc"),foot=root.querySelector(".ipf"),msg=root.querySelector(".ipm");
  function draw(){
    chips.innerHTML=sel.map(function(p){return '<span class="chip">'+ia(p)+'<span data-noi18n>'+esc(p[0])+'</span><button type="button" data-rm="'+esc(p[0])+'" aria-label="Remove">×</button></span>'}).join("");
    var lab=sel.length>1?'Send invites':'Send invite';
    foot.innerHTML=C?'<button type="button" class="ips" aria-label="'+lab+'"'+(sel.length?'':' disabled')+'><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></button>':sel.length?'<button type="button" class="ips">'+lab+'</button>':"";
    q.placeholder=sel.length?"":"Type a name";
  }
  function sug(){
    var v=q.value.trim().toLowerCase();
    if(!v){ul.hidden=true;q.setAttribute("aria-expanded","false");return}
    list=PP.filter(function(p){return sel.indexOf(p)<0&&p[0].toLowerCase().indexOf(v)>=0}).sort(function(a,b){var k=function(p){return (p[3]?0:p[2]?1:2)*100+p[0].toLowerCase().indexOf(v)};return k(a)-k(b)||a[0].localeCompare(b[0])}).slice(0,5);
    act=list.length?0:-1;
    ul.innerHTML=list.length?list.map(function(p,i){return '<li role="option" data-i="'+i+'" aria-selected="'+(i==act)+'">'+ia(p)+'<span><span data-noi18n>'+esc(p[0])+'</span>'+(p[2]?'<small><span>Met at</span> <span data-noi18n>'+esc(p[2])+'</span></small>':p[3]?'<small>Following</small>':'')+'</span></li>'}).join(""):'<li class="none">Nobody by that name at your past tables. Send them the link instead.</li>';
    ul.hidden=false;q.setAttribute("aria-expanded","true");
  }
  function pick(i){var p=list[i];if(!p)return;sel.push(p);q.value="";ul.hidden=true;msg.innerHTML="";draw();q.focus()}
  function hi(){ul.querySelectorAll("li[data-i]").forEach(function(li){li.setAttribute("aria-selected",String(+li.dataset.i==act))})}
  q.addEventListener("input",sug);
  q.addEventListener("keydown",function(e){
    if(e.key=="ArrowDown"&&list.length){e.preventDefault();act=(act+1)%%list.length;hi()}
    else if(e.key=="ArrowUp"&&list.length){e.preventDefault();act=(act-1+list.length)%%list.length;hi()}
    else if(e.key=="Enter"&&!ul.hidden&&act>=0){e.preventDefault();pick(act)}
    else if(e.key=="Backspace"&&!q.value&&sel.length){sel.pop();draw()}
    else if(e.key=="Escape"&&!ul.hidden){e.stopPropagation();ul.hidden=true}
  });
  ul.addEventListener("mousedown",function(e){var li=e.target.closest("li[data-i]");if(li){e.preventDefault();pick(+li.dataset.i)}});
  root.querySelector(".ipb").addEventListener("click",function(e){var b=e.target.closest("[data-rm]");if(b){e.stopPropagation();sel=sel.filter(function(p){return p[0]!=b.dataset.rm});draw();q.focus();return}q.focus()});
  foot.addEventListener("click",function(e){if(!e.target.closest(".ips")||!sel.length)return;var n=sel.map(function(p){return p[0]});
    msg.innerHTML='<p class="ipd"><i>✓</i><span>Invited</span> <span data-noi18n>'+esc(n.join(", "))+'</span>. <small>They have been notified.</small></p>';sel=[];draw()});
  if(C){ /* the link options (everything after the picker) stay closed until Send the link is pressed */
    var opt=root.querySelector(".ipo"),sib=[];for(var n=root.nextElementSibling;n;n=n.nextElementSibling)sib.push(n);
    /* no row of big buttons and no list in the page: Send the link is a word with a small arrow that opens a small menu
       OVER the page, exactly as wide as the button, the names divided by lines; each name presses the page's own (hidden) button */
    var src=[];sib.forEach(function(n){n.style.display="none";[].push.apply(src,n.querySelectorAll("button,a"))});
    var menu=document.createElement("ul");menu.className="ipn";menu.setAttribute("role","menu");menu.hidden=true;
    menu.innerHTML=src.map(function(b,i){return '<li role="none"><button type="button" role="menuitem" data-n="'+i+'">'+((b.querySelector("svg")||{}).outerHTML||"")+'<span>'+esc(b.textContent.trim())+'</span></button></li>'}).join("");opt.parentNode.appendChild(menu);
    var links=function(v){menu.hidden=!v;opt.setAttribute("aria-expanded",String(v))};
    opt.addEventListener("click",function(e){e.stopPropagation();links(menu.hidden)});
    menu.addEventListener("click",function(e){e.stopPropagation();var b=e.target.closest("[data-n]");if(b){links(false);src[+b.dataset.n].click()}});
    /* a tap outside only closes it; nothing underneath reacts */
    document.addEventListener("click",function(e){if(!menu.hidden&&!opt.parentNode.contains(e.target)){e.preventDefault();e.stopPropagation();links(false)}},true);
    document.addEventListener("keydown",function(e){if(e.key=="Escape"&&!menu.hidden){links(false);opt.focus()}})}
  draw();
};
</script>'''


def snippet():
    import json
    return CSS + JS % json.dumps([list(p) for p in PEOPLE])


def add_strings(s):
    import json
    add = ''.join('%s:%s,' % (json.dumps(k), json.dumps(v, ensure_ascii=False)) for k, v in STRINGS.items())
    assert 'window.TCI18N_DICT={' in s
    return s.replace('window.TCI18N_DICT={', 'window.TCI18N_DICT={' + add, 1)
