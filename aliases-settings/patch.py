"""Settings: a real "Aliases" section (Gabriele 2026-11-30, option 2).
Saved aliases (up to 3) with Rename (inline) and Retire (inline confirm, Undo toast).
Sits after Privacy; joins the side menu automatically. Idempotent.
Usage: python3 aliases-settings/patch.py [files]  (default: both settings pages)"""
import sys, json
FILES = sys.argv[1:] or ['help/live-pages/settings.html', 'invite/pages/settings.html']

SECTION = '''
      <section class="sec" id="aliases" data-t="Aliases">
        <h2>Aliases<span class="cnt" id="acount"></span></h2>
        <p class="lead">Take a chair under another name. Nobody can link an alias to you, and its tables never show on your profile. You can keep up to 3.</p>
        <div class="ppl" id="al"></div>
        <div class="note"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 8v5M12 16h.01"/></svg><div>You choose an alias when you take a chair. Using the same alias again links those tables to each other.</div></div>
      </section>
'''

JS = r'''<style id="tc-aliases-css">
.pr .aav{display:grid;place-items:center;background:#2D3463;color:#EEF1FF;font-weight:500;font-size:16px;position:relative}
.pr .aav svg{position:absolute;inset:0}
.pr .aav b{position:relative;font-weight:500}
.pr.renaming .acts{display:none}
.pr .arn{flex-basis:100%;margin:8px 0 4px 52px;display:flex;gap:6px;flex-wrap:wrap;align-items:center}
.pr .arn input{flex:1 1 180px;min-width:0;height:36px;padding:0 12px;border-radius:10px;border:1px solid var(--line);background:var(--surface);color:var(--fg);font:inherit;font-size:14px}
.pr .arn input:focus{outline:2px solid var(--teal);outline-offset:1px}
.pr .arn small{flex-basis:100%;color:var(--mute);font-size:12.5px}
@media (max-width:640px){.pr .arn{margin-left:0}#al .pr .tx span{white-space:normal}}
</style>
<script id="tc-aliases-js">(function(){
var al=document.getElementById('al');if(!al)return;
var A=[{n:'Quiet Heron',k:'u3'},{n:'Blue Lantern',k:'u1'}];
var META={u3:'Used at 3 tables · last on 12 Nov 2026',u1:'Used at 1 table · 28 Oct 2026',u0:'Not used yet'};
var tr=function(k,n){return typeof T==='function'?T(k,n):(n==null?k:k.split('{n}').join(n))};
var es=function(x){return String(x).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})};
function pat(n){return '<span class="ph aav" aria-hidden="true"><svg viewBox="0 0 40 40"><defs><pattern id="ap'+n+'" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="4" height="8" fill="#7C5CFF" opacity=".28"/><rect x="4" width="4" height="8" fill="#17C3C8" opacity=".14"/></pattern></defs><rect width="40" height="40" fill="url(#ap'+n+')"/></svg><b>'+es(A[n].n.charAt(0))+'</b></span>'}
function render(){
  al.innerHTML=A.length?A.map(function(a,i){return '<div class="pr" data-ai="'+i+'">'+pat(i)+'<div class="tx"><b style="font-weight:500;font-size:14.5px" data-noi18n>'+es(a.n)+'</b><span>'+es(tr(META[a.k]))+'</span></div><div class="acts"><button class="btn" data-arn="'+i+'">'+es(tr('Rename'))+'</button><button class="btn redo" data-aret="'+i+'">'+es(tr('Retire'))+'</button></div></div>'}).join(''):'<div class="empty">'+es(tr('You have no aliases. You can choose one when you take a chair.'))+'</div>';
  var c=document.getElementById('acount');if(c)c.textContent=A.length||'';
}
if(typeof CF==='object')CF.aret={q:'Retire {n}?',m:'Nobody can use this name again. Its past tables and words stay under it.',yes:'Retire',cls:'red'};
function closeRn(){al.querySelectorAll('.pr.renaming').forEach(function(r){r.classList.remove('renaming');var x=r.querySelector('.arn');if(x)x.remove()})}
document.addEventListener('click',function(e){
  var rn=e.target.closest('[data-arn]');
  if(rn){var i=+rn.dataset.arn,row=rn.closest('.pr');if(typeof closeCf==='function')closeCf();closeRn();row.classList.add('renaming');
    var d=document.createElement('div');d.className='arn';d.setAttribute('data-noi18n','');
    d.innerHTML='<input maxlength="24" aria-label="'+es(tr('New name'))+'" value="'+es(A[i].n)+'"><button class="btn" data-x="no">'+es(tr('Cancel'))+'</button><button class="btn pri" data-x="yes">'+es(tr('Save'))+'</button><small>'+es(tr('The new name shows from your next table. Past tables keep the old one.'))+'</small>';
    row.appendChild(d);var inp=d.querySelector('input');inp.focus();inp.select();
    var save=function(){var v=inp.value.trim().replace(/\s+/g,' ');
      if(v.length<2){inp.focus();toast(tr('Use at least 2 characters'));return}
      if(A.some(function(a,j){return j!==i&&a.n.toLowerCase()===v.toLowerCase()})){inp.focus();toast(tr('You already have an alias with that name'));return}
      var old=A[i].n;A[i].n=v;render();if(v!==old)toast(tr('Renamed to {n}',v))};
    d.querySelector('[data-x=no]').onclick=function(){closeRn();rn.focus()};
    d.querySelector('[data-x=yes]').onclick=save;
    inp.addEventListener('keydown',function(k){if(k.key==='Enter')save();if(k.key==='Escape'){closeRn();rn.focus()}});
    return}
  var rt=e.target.closest('[data-aret]');
  if(rt){var j=+rt.dataset.aret,a=A[j];closeRn();openCf(rt,'aret',a.n,function(){A.splice(j,1);render();toast(tr('{n} retired',a.n),function(){A.splice(j,0,a);render()})});return}
},true);
render();
if(window.TCI18N&&TCI18N.refresh)setTimeout(function(){try{TCI18N.refresh()}catch(e){}},0);
})();</script>'''

DICT = {
 "Aliases": ["Alias", "Alias", "Ψευδώνυμα"],
 "Take a chair under another name. Nobody can link an alias to you, and its tables never show on your profile. You can keep up to 3.":
  ["Siediti con un altro nome. Nessuno può collegare un alias a te e i suoi tavoli non compaiono mai sul tuo profilo. Puoi tenerne fino a 3.",
   "Siéntate con otro nombre. Nadie puede relacionar un alias contigo y sus mesas nunca aparecen en tu perfil. Puedes guardar hasta 3.",
   "Κάτσε με άλλο όνομα. Κανείς δεν μπορεί να συνδέσει ένα ψευδώνυμο με σένα και τα τραπέζια του δεν εμφανίζονται ποτέ στο προφίλ σου. Μπορείς να κρατήσεις έως 3."],
 "You choose an alias when you take a chair. Using the same alias again links those tables to each other.":
  ["Scegli un alias quando ti siedi. Usare di nuovo lo stesso alias collega quei tavoli tra loro.",
   "Eliges un alias al sentarte. Usar el mismo alias otra vez relaciona esas mesas entre sí.",
   "Διαλέγεις ψευδώνυμο όταν παίρνεις καρέκλα. Αν χρησιμοποιήσεις ξανά το ίδιο, αυτά τα τραπέζια συνδέονται μεταξύ τους."],
 "Used at 3 tables · last on 12 Nov 2026": ["Usato a 3 tavoli · l'ultima il 12 nov 2026", "Usado en 3 mesas · la última el 12 nov 2026", "Σε 3 τραπέζια · τελευταία 12 Νοε 2026"],
 "Used at 1 table · 28 Oct 2026": ["Usato a 1 tavolo · 28 ott 2026", "Usado en 1 mesa · 28 oct 2026", "Σε 1 τραπέζι · 28 Οκτ 2026"],
 "Not used yet": ["Non ancora usato", "Aún no usado", "Δεν έχει χρησιμοποιηθεί"],
 "Rename": ["Rinomina", "Cambiar nombre", "Μετονομασία"],
 "Retire": ["Ritira", "Retirar", "Απόσυρση"],
 "New name": ["Nuovo nome", "Nuevo nombre", "Νέο όνομα"],
 "The new name shows from your next table. Past tables keep the old one.":
  ["Il nuovo nome compare dal prossimo tavolo. I tavoli passati tengono quello vecchio.",
   "El nuevo nombre aparece desde tu próxima mesa. Las mesas pasadas mantienen el anterior.",
   "Το νέο όνομα εμφανίζεται από το επόμενο τραπέζι. Τα προηγούμενα κρατούν το παλιό."],
 "Use at least 2 characters": ["Usa almeno 2 caratteri", "Usa al menos 2 caracteres", "Χρησιμοποίησε τουλάχιστον 2 χαρακτήρες"],
 "You already have an alias with that name": ["Hai già un alias con questo nome", "Ya tienes un alias con ese nombre", "Έχεις ήδη ψευδώνυμο με αυτό το όνομα"],
 "Renamed to {n}": ["Rinominato in {n}", "Ahora se llama {n}", "Μετονομάστηκε σε {n}"],
 "Retire {n}?": ["Ritirare {n}?", "¿Retirar {n}?", "Απόσυρση του {n};"],
 "Nobody can use this name again. Its past tables and words stay under it.":
  ["Nessuno potrà più usare questo nome. I suoi tavoli e le sue parole restano con questo nome.",
   "Nadie podrá volver a usar este nombre. Sus mesas y palabras pasadas se quedan con él.",
   "Κανείς δεν μπορεί να ξαναχρησιμοποιήσει αυτό το όνομα. Τα τραπέζια και τα λόγια του μένουν με αυτό."],
 "{n} retired": ["{n} ritirato", "{n} retirado", "{n}: αποσύρθηκε"],
 "You have no aliases. You can choose one when you take a chair.":
  ["Non hai alias. Puoi sceglierne uno quando ti siedi.", "No tienes alias. Puedes elegir uno al sentarte.", "Δεν έχεις ψευδώνυμα. Μπορείς να διαλέξεις ένα όταν παίρνεις καρέκλα."],
}

for f in FILES:
    s = open(f).read(); o = s
    if 'id="aliases"' not in s:
        a = s.find('<section class="sec" id="followers"')
        s = s[:a] + SECTION.strip() + '\n\n      ' + s[a:]
    add = ''.join(json.dumps(k, ensure_ascii=False) + ':' + json.dumps(v, ensure_ascii=False) + ','
                  for k, v in DICT.items() if json.dumps(k, ensure_ascii=False) + ':[' not in s)
    if add:
        s = s.replace('window.TCI18N_DICT={', 'window.TCI18N_DICT={' + add, 1)
    if 'id="tc-aliases-js"' not in s:
        s = s.replace('</body>', JS + '</body>', 1) if '</body>' in s else s + JS
    if s != o:
        open(f, 'w').write(s); print('patched', f)
    else:
        print('unchanged', f)

# Greek lines for the shared dictionary
d = 'i18n/dict-el.txt'
try:
    t = open(d).read()
    new = ''.join(f'{k}|{v[2]}\n' for k, v in DICT.items() if '{n}' not in k and f'\n{k}|' not in '\n' + t)
    if new:
        open(d, 'a').write(new); print('dict-el +', new.count('\n'))
except FileNotFoundError:
    pass
