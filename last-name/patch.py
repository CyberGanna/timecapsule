#!/usr/bin/env python3
"""Settings > Account: First name + optional Last name, and who sees the last name.
Gabriele 2026-11-30. Idempotent. Run after rebuilding help/live-pages/settings.html."""
import json, sys, pathlib
p = pathlib.Path(__file__).resolve().parent.parent / 'help/live-pages/settings.html'
s = p.read_text(encoding='utf-8')
if 'LASTNAME-V1' in s:
    print('already patched'); sys.exit()

old_row = '<div class="row stack"><div class="tx"><b>Name</b><span>Shown at tables and on your profile.</span></div><span class="val" data-v="name">Gregory</span><button class="lnk" data-edit="name">Change</button></div>'
new_row = '<div class="row stack"><div class="tx"><b>Name</b><span>Your first name is shown at tables and on your profile. Your last name is optional.</span></div><span class="val" data-v="name">Gregory</span><button class="lnk" data-edit="name">Change</button></div>'
old_ed = '<div class="edit" data-ed="name"><label>Name<input value="Gregory" maxlength="40"></label>'
new_ed = ('<div class="edit" data-ed="name"><label>First name<input value="Gregory" maxlength="40" autocomplete="given-name"></label>'
          '<label>Last name<input value="" maxlength="40" autocomplete="family-name" placeholder="Optional"></label>')
pts = ('<div class="row" id="lnrow"><div class="tx"><b>Show my last name</b><span>Your first name is always shown. Under an alias, your last name never is.</span></div>'
       '<div class="pts" data-pts="lastname"><button aria-pressed="false">Everyone</button><button aria-pressed="true">People I\'ve sat with</button><button aria-pressed="false">Only me</button></div></div>')
for a in (old_row, old_ed): assert a in s, a[:60]
s = s.replace(old_row, new_row).replace(old_ed, new_ed)
# visibility row right after the name editor
i = s.index(new_ed); j = s.index('</div></div>', i) + len('</div></div>')
s = s[:j] + pts + s[j:]

old_js = "if(k==='name'){const v=inp[0].value.trim();if(!v)return;document.querySelector('[data-v=\"name\"]').textContent=v;document.querySelector('.me b').textContent=v;toast('Name saved')}"
new_js = ("/* LASTNAME-V1 */if(k==='name'){const v=inp[0].value.trim().replace(/\\s+/g,' '),l=(inp[1]?inp[1].value:'').trim().replace(/\\s+/g,' ');if(!v){inp[0].focus();return}"
          "const full=l?v+' '+l:v;document.querySelector('[data-v=\"name\"]').textContent=full;document.querySelector('.me b').textContent=full;toast('Name saved')}")
assert old_js in s
s = s.replace(old_js, new_js)

D = {
 "Your first name is shown at tables and on your profile. Your last name is optional.": [
   "Il tuo nome è visibile ai tavoli e sul tuo profilo. Il cognome è facoltativo.",
   "Tu nombre se muestra en las mesas y en tu perfil. El apellido es opcional.",
   "Το μικρό σου όνομα φαίνεται στα τραπέζια και στο προφίλ σου. Το επώνυμο είναι προαιρετικό."],
 "First name": ["Nome", "Nombre", "Μικρό όνομα"],
 "Last name": ["Cognome", "Apellido", "Επώνυμο"],
 "Optional": ["Facoltativo", "Opcional", "Προαιρετικό"],
 "Show my last name": ["Mostra il mio cognome", "Mostrar mi apellido", "Εμφάνιση επωνύμου"],
 "Your first name is always shown. Under an alias, your last name never is.": [
   "Il tuo nome è sempre visibile. Con un alias, il cognome non lo è mai.",
   "Tu nombre siempre se muestra. Con un alias, tu apellido nunca.",
   "Το μικρό σου όνομα φαίνεται πάντα. Με ψευδώνυμο, το επώνυμο ποτέ."],
 "Only me": ["Solo io", "Solo yo", "Μόνο εγώ"],
}
k = 'window.TCI18N_DICT={'
assert k in s
add = ''.join(json.dumps(a, ensure_ascii=False) + ':' + json.dumps(b, ensure_ascii=False) + ',' for a, b in D.items())
s = s.replace(k, k + add, 1)
p.write_text(s, encoding='utf-8')
print('patched')
