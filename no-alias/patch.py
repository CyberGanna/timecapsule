#!/usr/bin/env python3
"""Alias is dropped from the product (Gabriele 2026-12-09: "Let's drop it. Keep it in case I want to bring it back.").
People sit as themselves; after a table the only choice is As myself | Anonymous.

This patch takes Alias OUT OF VIEW without deleting it, so it can come back:
  * alias blocks get the attribute data-tc-no-alias (hidden by one CSS rule): the "Show me at the table as"
    choice in the take-a-chair / join / host sheets, the "You're back as" line, the Live Table join choice,
    Settings > Aliases, the FAQ entry and the Guides line;
  * the saved-conversation prototype can no longer be put in "sat under an alias" (no "As my alias" choice);
  * sentences that mention an alias are reworded (EN/IT/ES; Greek is paused, so reworded sentences show in English
    in Greek unless the old Greek could simply be cut shorter).
Nothing else is removed: alias code, dictionary strings, the alias patch folders and aliases/ mock-ups all stay.

Usage:  python3 no-alias/patch.py            take Alias out (idempotent)
        python3 no-alias/patch.py --restore  bring Alias back (exact reverse)
ORDER: run AFTER every alias patch (alias-nudge, alias-help, aliases-settings, alias-sugmenu, alias-appear,
appear-line, satlock, join-sheet ...) and BEFORE fouc/. Re-run after rebuilding any page.
Admin, the aliases/ mock-ups, page sources (src/, body.html, content.txt, dict-*.txt) are not touched."""
import sys, re, json, subprocess, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
RESTORE = '--restore' in sys.argv
SKIP = re.compile(r'(^|/)([\w-]*body\.html|world-base\.html|timecapsule-signin-src\.html)$|/src/|^aliases/|^admin/|^profile-options/|/mockups?/|^no-alias/')
FILES = [f for f in subprocess.run(['git', 'ls-files', '*.html'], capture_output=True, text=True).stdout.split() if not SKIP.search(f)]
M = 'data-tc-no-alias'
CSS = '<style id="tc-no-alias">[data-tc-no-alias]{display:none!important}</style>'

# 1. Blocks taken out of view, and switches turned off: (old, new). Every "new" is unique, so --restore is exact.
HIDE = [
 # take-a-chair, join and host sheets (Tables page, Table page, Host a table)
 ('<div class="opt"><label class="l">Show me at the table as</label>', '<div class="opt" %s><label class="l">Show me at the table as</label>' % M),
 # "You're back as <name>" when you rejoin: no choice left, so no line
 ('function tcSatHTML(t){const r=tcSatGet(t);me.mode=r.mode;', 'function tcSatHTML(t){const r=tcSatGet(t);me.mode="name"/*tc-no-alias*/;'),
 ('<div class="opt sat"><label class="l">You\'re back as</label>', '<div class="opt sat" %s><label class="l">You\'re back as</label>' % M),
 # confirmation sentence and toast no longer say who you sit as
 (' is saved. You\'ll sit as ${as}.${rem?', ' is saved.<!--tc-no-alias-->${rem?'),
 ('toast(`You\'re in as ${me.mode==="alias"?me.alias:"Gabriele"}. Say hello!`)', 'toast(/*tc-no-alias*/`You\'re in. Say hello!`)'),
 # Live Table "Ready to join?" sheet
 ('\'<p class="lab">Show me at the table as</p><div class="seg">', '\'<div %s><p class="lab">Show me at the table as</p><div class="seg">' % M),
 ('<small>Only the host can see it&#39;s you.</small></div>\'+', '<small>Only the host can see it&#39;s you.</small></div></div><!--tc-no-alias-->\'+'),
 # Settings > Aliases (class changed so the section menu no longer lists it)
 ('<section class="sec" id="aliases" data-t="Aliases">', '<section class="sec-off" %s id="aliases" data-t="Aliases">' % M),
 # FAQ "How do aliases work?" and the Guides line
 ('<details><!--tc-alias-faq-->', '<details %s><!--tc-alias-faq-->' % M),
 ('<p><!--tc-alias-help-->', '<p %s><!--tc-alias-help-->' % M),
 # saved conversation: prototype switch "Sat as: Name | Alias" and the #alias=1 link are off
 ('S.alias=/[#&]alias=1\\b/.test(location.hash);var ALN=', 'S.alias=false/*tc-no-alias*/&&/[#&]alias=1\\b/.test(location.hash);var ALN='),
 ('$("aliasLbl").hidden=!g;', '$("aliasLbl").hidden=true/*tc-no-alias*/||!g;'),
]

# 2. Sentences reworded: old English -> (new English, Italian, Spanish[, Greek only where the old Greek is simply cut]).
COPY = {
 "We never sell or mine your data. You can join with a first name or an alias.":
  ["We never sell or mine your data. A first name is enough to join.",
   "Non vendiamo né sfruttiamo mai i tuoi dati. Per entrare basta il tuo nome.",
   "Nunca vendemos ni explotamos tus datos. Para unirte basta con tu nombre."],
 "Faces make it a real table. You can join with an alias instead of your name.":
  ["Faces make it a real table.", "I volti lo rendono un vero tavolo.", "Las caras hacen que sea una mesa de verdad."],
 "Your first name is always shown. Under an alias, your last name never is.":
  ["Your first name is always shown.", "Il tuo nome è sempre visibile.", "Tu nombre siempre se muestra.", "Το μικρό σου όνομα φαίνεται πάντα."],
 "List me on the People page once I've sat at a table. Tables I join under an alias never count.":
  ["List me on the People page once I've sat at a table.",
   "Mostrami nella pagina Persone dopo che mi sono seduto a un tavolo.",
   "Mostrarme en la página Personas cuando me haya sentado a una mesa."],
 "No. Use your first name or an alias. You can choose how you appear each time you save a chair.":
  ["A first name is enough. Your last name is optional, and you choose in Settings whether it shows.",
   "Basta il tuo nome. Il cognome è facoltativo e scegli in Impostazioni se mostrarlo.",
   "Basta con tu nombre. El apellido es opcional y eliges en Ajustes si se muestra."],
 "If the table starts later, choose Save a chair. You can sit as your first name or an alias, and we remind you before it starts. If plans change, give up your chair in My tables so someone else can sit.":
  ["If the table starts later, choose Save a chair. We remind you before it starts. If plans change, give up your chair in My tables so someone else can sit.",
   "Se il tavolo inizia più tardi, scegli Tieni un posto. Te lo ricordiamo prima dell'inizio. Se cambi programma, cedi il posto in I miei tavoli così può sedersi qualcun altro.",
   "Si la mesa empieza más tarde, elige Reservar sitio. Te lo recordamos antes de que empiece. Si cambian tus planes, cede tu sitio en Mis mesas para que se siente otra persona.",
   "Αν το τραπέζι ξεκινά αργότερα, διάλεξε Κράτα μια καρέκλα. Σου το θυμίζουμε πριν ξεκινήσει. Αν αλλάξουν τα σχέδια, άφησε την καρέκλα σου στα Τραπέζια μου για να κάτσει κάποιος άλλος."],
 "A first name or an alias is fine. Pretending to be a real someone else is not.":
  ["A first name is fine. Pretending to be a real someone else is not.",
   "Va bene il solo nome. Fingersi un'altra persona reale no.",
   "Basta con un nombre. Hacerse pasar por otra persona real, no."],
 "When a host chooses Keep a transcript of the conversation, you allow us to store it and show it to the people who were at the table, with each line credited to the name or alias you used.":
  ["When a host chooses Keep a transcript of the conversation, you allow us to store it and show it to the people who were at the table, with each line credited to your name.",
   "Quando chi ospita sceglie Conserva una trascrizione della conversazione, ci autorizzi a conservarla e a mostrarla a chi era al tavolo, con ogni frase attribuita al tuo nome.",
   "Cuando el anfitrión elige Guardar una transcripción de la conversación, nos permites guardarla y mostrarla a quienes estuvieron en la mesa, con cada frase atribuida a tu nombre."],
 "Account: your email, the name or alias you choose, your photo if you add one, and how you sign in (Apple, Google or email).":
  ["Account: your email, your name, your photo if you add one, and how you sign in (Apple, Google or email).",
   "Account: la tua email, il tuo nome, la foto se ne aggiungi una, e come accedi (Apple, Google o email).",
   "Cuenta: tu correo, tu nombre, tu foto si la añades y cómo inicias sesión (Apple, Google o correo)."],
 "Other members see your name or alias, photo, city, topics, ratings, and the open tables you host.":
  ["Other members see your name, photo, city, topics, ratings, and the open tables you host.",
   "Gli altri membri vedono il tuo nome, la foto, la città, i temi, le valutazioni e i tavoli aperti che ospiti.",
   "Los demás miembros ven tu nombre, foto, ciudad, temas, valoraciones y las mesas abiertas que organizas."],
 "Join with your first name or an alias. No other personal details needed.":
  ["Join with your first name. No other personal details needed.",
   "Entra con il tuo nome. Nessun altro dato personale richiesto.",
   "Únete con tu nombre. No hace falta ningún otro dato personal.",
   "Μπες με το μικρό σου όνομα. Δεν χρειάζονται άλλα προσωπικά στοιχεία."],
 "First name or alias is enough.":
  ["A first name is enough.", "Basta il nome.", "Basta tu nombre.", "Αρκεί ένα μικρό όνομα."],
 # onboarding label (that page is English only)
 '<label for="nm">First name or alias</label>': ['<label for="nm">First name</label>'],
}

def swap_text(s, old, new):
    """Replace old with new everywhere except where old is a dictionary key ("old":[...),
    or (on restore) where old is only the start of the longer sentence it is being turned back into."""
    out, i, n = [], 0, 0
    while True:
        j = s.find(old, i)
        if j < 0: break
        is_key = (s[j-1:j] == '"' and re.match(r'"\s*:\s*\[', s[j+len(old):j+len(old)+6])) or (new.startswith(old) and s.startswith(new, j))
        out.append(s[i:j]); out.append(old if is_key else new); n += 0 if is_key else 1
        i = j + len(old)
    out.append(s[i:])
    return ''.join(out), n

def dict_add(s, k, tr):
    jk = json.dumps(k, ensure_ascii=False)
    if 'window.TCI18N_DICT={' not in s or re.search(re.escape(jk) + r'\s*:\s*\[', s): return s
    return s.replace('window.TCI18N_DICT={', 'window.TCI18N_DICT={' + jk + ':' + json.dumps(tr, ensure_ascii=False) + ',', 1)

hits = {}
for f in FILES:
    s = o = open(f, encoding='utf8').read()
    for a, b in HIDE:
        if RESTORE: a, b = b, a
        if a in s: s = s.replace(a, b); hits[a] = hits.get(a, 0) + 1
    for old, v in COPY.items():
        new = v[0]
        if RESTORE:
            s, n = swap_text(s, new, old)
        else:
            s, n = swap_text(s, old, new)
            if n and len(v) > 1: s = dict_add(s, new, v[1:])
        if n: hits[old] = hits.get(old, 0) + 1
    if RESTORE:
        s = s.replace(CSS, '')
    elif M in s and 'id="tc-no-alias"' not in s:
        s = s.replace('</body>', CSS + '</body>', 1) if '</body>' in s else s + CSS
    if s != o:
        open(f, 'w', encoding='utf8').write(s); print('restored' if RESTORE else 'patched', f)
if not RESTORE:
    for a, _ in HIDE: hits.setdefault(a, 0)
    for a in COPY: hits.setdefault(a, 0)
    print('rules that changed nothing this run:', sum(1 for v in hits.values() if not v), 'of', len(hits))
