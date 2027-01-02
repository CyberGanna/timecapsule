#!/usr/bin/env python3
"""Two-step sign-up and the first TimeCoins (Gabriele 2026-12-23).

1. Sign-up is two steps: name (+ photo and city, both optional), then topics, whose names
   are written along their orbits. It ends on three tables about those topics.
2. Everyone starts with 5 TimeCoins to use. Sign-up does not mention them; "Back it" does.
3. After the first table, a card at the top of the Tables page (new-user-tips/) opens
   #fill: a book (+2), a film (+2) and a photo (+1), each paid once. The city gives none.
   None of these coins count as reputation.
4. Backing a table on the Tables page now takes the coins from the balance, and only
   offers amounts the person has.
5. TimeCoins page, My universe, FAQ and Guides say the same.

Idempotent. Run after location/ and places/, colour-rule/, coins-sync/, help-preserve/ and table-ideas/;
then new-user-tips/patch.py; before lang-dormant/ and fouc/.
"""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
rd = lambda n: open(os.path.join(HERE, n), encoding="utf8").read()
def load(p): return open(os.path.join(ROOT, p), encoding="utf8").read()
def put(p, s): open(os.path.join(ROOT, p), "w", encoding="utf8").write(s); print("patched", p)
def rep(s, a, b, n=1):
    if b in s and (a not in b or s.count(a) == s.count(b)): return s
    assert s.count(a) == n, (s.count(a), a[:80])
    return s.replace(a, b)
def add_dict(s, N):
    key = "window.TCI18N_DICT={"; assert key in s
    for k, v in N.items():
        j = json.dumps(k, ensure_ascii=False)
        s = re.sub(re.escape(j) + r':\[[^\]]*\],', "", s)
        s = s.replace(key, key + j + ":" + json.dumps(v, ensure_ascii=False) + ",", 1)
    return s
N = {}
def t(en, it, es): N[en] = [it, es]; return en

# ---------------- sign-up ----------------
P = "onboarding/timecapsule-onboarding.html"
s = load(P)
s = re.sub(r'<style id="tc-2step-css">.*?</style><script id="tc-2step-js">.*?</script>', "", s, flags=re.S)
s = re.sub(r'<script id="tc-nut-js">.*?</script>\n?', "", s, flags=re.S)
if '<meta charset' not in s: s = '<meta charset="utf-8">' + s
s = rep(s, 'const STEPS=["welcome","name","place","topics","book","film","done"];', 'const STEPS=["welcome","name","topics","done","fill","book","film","place"];')
s = rep(s, "topics:vTopics,done:vDone}[step]()", "topics:vTopics,done:vDone,fill:()=>vFill()}[step]()")
s = rep(s, "meet people on your wavelength.\"]}[step];", "meet people on your wavelength.\"]}[step]||[\"\",\"\"];")
s = s.replace(' <p class="fine">We never sell or mine your data. A first name is enough to join.</p>\n', "")  # said on the next screen and on the home page
s = rep(s, 'font-size="9.5">${kind} · ${it.y}</text>', 'font-size="9.5">${kind}${it.y?` · ${it.y}`:""}</text>')  # typed by hand: no year
a = s.find("function fromHash()")
if a >= 0:
    b = s.index("render(false);\n</script>", a)
    s = s[:a] + "/* the page starts in onboarding-2step/signup.js */\n" + s[b + len("render(false);\n"):]
s = s.replace('<script src="../places/places.js"></script>', "").rstrip() + '<script src="../places/places.js"></script><style id="tc-2step-css">' + rd("signup.css") + '</style><script id="tc-2step-js">' + rd("signup.js") + "</script>\n"
put(P, s)

# ---------------- Tables page: pledges use the balance ----------------
for P in ("help/live-pages/agenda.html", "invite/pages/agenda.html"):
    s = load(P)
    if "tc-ideas-js" not in s: continue  # the invite copy has no "Tables people are asking for"
    s = rep(s, "function step(){return", "/*tc-2step: only what the person has*/const bal=()=>window.tcCoinsGet?tcCoinsGet():42,amt0=()=>bal()<10?5:10,move=n=>{if(window.tcCoinsSet)tcCoinsSet(bal()+n)};\nfunction step(){return")
    s = rep(s, 'aria-pressed="${v===amt}">${COIN}<span>${v}</span></button>`).join("")}</div>`}', 'aria-pressed="${v===amt}"${v>bal()?" disabled":""}>${COIN}<span>${v}</span></button>`).join("")}</div>${bal()<5?`<span class="tci-sm">You need at least 5 TimeCoins to use.</span>`:`<span class="tci-sm"><span>You have</span> <b>${bal()}</b> <span>TimeCoins to use</span></span>`}`}')
    s = rep(s, 'data-tci-hold>${asking', 'data-tci-hold${bal()<5?" disabled":""}>${asking')
    s = rep(s, "asking=false;amt=10;", "asking=false;amt=amt0();")
    s = rep(s, "open=-1;amt=10;", "open=-1;amt=amt0();")
    s = rep(s, "confirmPledge(()=>{IDEAS.unshift(", "confirmPledge(()=>{move(-amt);IDEAS.unshift(")
    s = rep(s, "if(x){x.backed=amt;", "if(x){move(-amt);x.backed=amt;")
    s = rep(s, "const x=IDEAS[+d.tciBack];if(x){if(x.mine)", "const x=IDEAS[+d.tciBack];if(x){move(x.backed);if(x.mine)")
    s = rep(s, ".tci-step{", ".tci-amts button:disabled,.tci-b:disabled{opacity:.4;cursor:default}\n.tci-step{")
    s = add_dict(s, {"You have": ["Hai", "Tienes"], "TimeCoins to use": ["TimeCoins da usare", "TimeCoins para usar"], "You need at least 5 TimeCoins to use.": ["Ti servono almeno 5 TimeCoins da usare.", "Necesitas al menos 5 TimeCoins para usar."]})
    put(P, s)

# ---------------- My universe: the same screen stays available ----------------
P = "help/live-pages/myuniverse.html"
s = load(P)
s = re.sub(r'<script id="tc-2step-mu">.*?</script>', "", s, flags=re.S)
MU = '''<script id="tc-2step-mu">/* after the first table, until book, film and photo are in: a line that opens the same screen */
(function(){try{var L=localStorage;if(!L.getItem("tc-new")||!L.getItem("tc-first-table"))return;var p=(JSON.parse(L.getItem("tc-ob")||"{}")||{}).paid||{},n=(p.book?0:2)+(p.film?0:2)+(p.photo?0:1);if(!n)return;
var h=document.getElementById("addForm");if(!h)return;var I={it:0,es:1}[(window.TCI18N&&TCI18N.lang)||"en"],a=document.createElement("a");
a.href="../../onboarding/timecapsule-onboarding.html#fill";a.target="_top";a.setAttribute("data-noi18n","");a.style.cssText="display:inline-flex;align-items:center;flex-wrap:wrap;gap:4px 8px;min-height:44px;margin:4px 0 12px;color:#17C3C8;font-size:15px;text-decoration:none";
a.innerHTML=(["Completa il tuo universo","Completa tu universo"][I]||"Complete your universe")+' <span style="color:#F0C858;font-weight:500">+'+n+" TimeCoin"+(n===1?"":"s")+"</span>";h.parentNode.insertBefore(a,h)}catch(e){}})();</script>'''
i = s.rfind("</body>"); s = s[:i] + MU + s[i:]
put(P, s)

# ---------------- TimeCoins page ----------------
P = "timecoins/timecapsule-timecoins.html"
s = load(P); N = {}
s = rep(s, '<small class="only-new">Your first coins come after your first table.</small>', '<small class="only-new">' + t("Your first awards come after your first table.", "I primi premi arrivano dopo il tuo primo tavolo.", "Tus primeros premios llegan después de tu primera mesa.") + "</small>")
s = rep(s, "$('#useN').textContent=fmt(newbie?0:use)", "$('#useN').textContent=fmt(newbie?5:use)")
s = rep(s, "const bal=newbie?0:use;", "const bal=newbie?5:use;")
t("A gift to start with", "Un regalo per iniziare", "Un regalo para empezar")
s = rep(s, "const rows=newbie?[]:H.filter(", "const rows=(newbie?[['in','Today','A gift to start with','Not counted as reputation',5]]:H).filter(")
s = rep(s, "    <li><b>Inviting friends.</b>", "    <li><b>" + t("Getting started.", "Per iniziare.", "Para empezar.") + "</b> " + t("5 for everyone who joins. After the first table, 5 more for adding to your universe: 2 for a book, 2 for a film, 1 for a photo. Each is given once, goes to To use only and never counts as reputation.", "5 per chiunque si iscriva. Dopo il primo tavolo, altri 5 per arricchire il tuo universo: 2 per un libro, 2 per un film, 1 per una foto. Ognuno si riceve una volta sola, va solo in Da usare e non conta mai come reputazione.", "5 para quien se une. Después de la primera mesa, 5 más por ampliar tu universo: 2 por un libro, 2 por una película, 1 por una foto. Cada uno se da una sola vez, va solo a Para usar y nunca cuenta como reputación.") + "</li>\n    <li><b>Inviting friends.</b>")
put(P, add_dict(s, N))

# ---------------- FAQ ----------------
P = "help/timecapsule-faq.html"
s = load(P); N = {}
def qa(q, a, mark): return ' <details><!--tc-2step:' + mark + '--><summary><span>' + t(*q) + '</span><svg><use href="#i-plus"/></svg></summary><p>' + t(*a) + "</p></details>\n"
s = re.sub(r' <details><!--tc-2step:.*?</details>\n', "", s, flags=re.S)
def before(s, q, block):
    i = s.index("<summary><span>" + q + "</span>"); j = s.rindex(" <details", 0, i); return s[:j] + block + s[j:]
s = before(s, "Where do I start?", qa(
    ("What do I need to sign up?", "Cosa serve per iscriversi?", "¿Qué necesito para registrarme?"),
    ("Two short steps. First, your first name, with a photo and your city if you like. Then up to five topics you love to talk about, and we show you tables about them. You need to be 16 or older. If you sign up with email, we send you a link to confirm your address before your first chair. Books and films can wait until after your first table.",
     "Due passi brevi. Prima il tuo nome, con una foto e la tua città se vuoi. Poi fino a cinque temi di cui ami parlare, e ti mostriamo i tavoli che ne parlano. Devi avere almeno 16 anni. Se ti iscrivi con l'email, ti mandiamo un link per confermare l'indirizzo prima del tuo primo posto. Libri e film possono aspettare fino a dopo il primo tavolo.",
     "Dos pasos cortos. Primero, tu nombre, con una foto y tu ciudad si quieres. Luego, hasta cinco temas de los que te encanta hablar, y te mostramos mesas sobre ellos. Debes tener al menos 16 años. Si te registras con el correo, te enviamos un enlace para confirmar tu dirección antes de tu primera silla. Los libros y las películas pueden esperar hasta después de tu primera mesa."), "signup"))
s = before(s, "Can I buy TimeCoins?", qa(
    ("Do I get TimeCoins when I join?", "Ricevo TimeCoins quando mi iscrivo?", "¿Recibo TimeCoins al unirme?"),
    ("Yes, 5 to start with. They're yours to use, enough to back a table you'd love to see. After your first table you can receive 5 more by adding to your universe: 2 for a book, 2 for a film and 1 for a photo. Each is given once, and none of them count toward your reputation.",
     "Sì, 5 per iniziare. Sono tuoi da usare, abbastanza per sostenere un tavolo che ti piacerebbe vedere. Dopo il primo tavolo puoi riceverne altri 5 arricchendo il tuo universo: 2 per un libro, 2 per un film e 1 per una foto. Ognuno si riceve una volta sola e nessuno conta per la tua reputazione.",
     "Sí, 5 para empezar. Son tuyos para usar, suficientes para apoyar una mesa que te encantaría ver. Después de tu primera mesa puedes recibir 5 más ampliando tu universo: 2 por un libro, 2 por una película y 1 por una foto. Cada uno se da una sola vez y ninguno cuenta para tu reputación."), "coins"))
s = before(s, "Is my data sold?", qa(
    ("Do I have to share my city?", "Devo condividere la mia città?", "¿Tengo que compartir mi ciudad?"),
    ("No, it's optional. If you add it, it shows on your profile and puts you on the globe. You pick it from a list: we never read your device's location. In Settings you can show only your country, or hide it.",
     "No, è facoltativa. Se la aggiungi, appare sul tuo profilo e ti mette sul globo. La scegli da un elenco: non leggiamo mai la posizione del tuo dispositivo. Nelle Impostazioni puoi mostrare solo il paese, o nasconderla.",
     "No, es opcional. Si la añades, aparece en tu perfil y te sitúa en el globo. La eliges de una lista: nunca leemos la ubicación de tu dispositivo. En Ajustes puedes mostrar solo tu país, u ocultarla."), "city"))
s = rep(s, "<p>Not yet. Today TimeCoins come only from people at your tables and from inviting friends. In the future you may be able to buy coins to pay for extra services, but bought coins never count toward your reputation.</p>",
    "<p>" + t("Not yet. Today TimeCoins come from people at your tables, from inviting friends and from the few you receive when you start. In the future you may be able to buy coins to pay for extra services, but bought coins never count toward your reputation.",
    "Non ancora. Oggi i TimeCoins arrivano dalle persone ai tuoi tavoli, dagli amici che inviti e dai pochi che ricevi all'inizio. In futuro potresti poterne comprare per pagare servizi extra, ma quelli comprati non contano mai per la tua reputazione.",
    "Todavía no. Hoy los TimeCoins vienen de las personas de tus mesas, de los amigos que invitas y de los pocos que recibes al empezar. En el futuro quizá puedas comprar para pagar servicios extra, pero los comprados nunca cuentan para tu reputación.") + "</p>")
put(P, add_dict(s, N))

# ---------------- Guides ----------------
P = "help/timecapsule-guides.html"
s = load(P); N = {}
s = re.sub(r'  <li class="ob2">.*?<!--/ob2--></li>\n', "", s, flags=re.S)
def li(h, p, mini): return '  <li class="ob2"><div class="body"><h2>' + t(*h) + "</h2><p>" + t(*p) + '</p>\n   <div class="mini">' + mini + "</div></div><!--/ob2--></li>\n"
def before_step(s, h, block):
    i = s.index("<h2>" + h + "</h2>"); j = s.rindex("  <li", 0, i); return s[:j] + block + s[j:]
s = before_step(s, "Find a table", li(
    ("Say hello in two steps", "Presentati in due passi", "Preséntate en dos pasos"),
    ("Sign up with your first name, and add a photo and your city if you like. Then pick up to five topics you love to talk about. We show you tables about them.",
     "Iscriviti con il tuo nome e, se vuoi, aggiungi una foto e la tua città. Poi scegli fino a cinque temi di cui ami parlare. Ti mostriamo i tavoli che ne parlano.",
     "Regístrate con tu nombre y, si quieres, añade una foto y tu ciudad. Luego elige hasta cinco temas de los que te encanta hablar. Te mostramos mesas sobre ellos."),
    '<span class="pill on">Philosophy</span><span class="pill on">History</span><span class="pill">Music</span>'))
i = s.index("<h2>Rate and award</h2>"); j = s.index(" </ol>", i)
s = s[:j] + li(
    ("Add to your universe", "Arricchisci il tuo universo", "Amplía tu universo"),
    ("Back on the Tables page, add a book, a film or a photo. The people you just met can see them, and they help others on your wavelength find you. The first time, you receive up to 5 TimeCoins to use.",
     "Tornando alla pagina Tavoli, aggiungi un libro, un film o una foto. Le persone che hai appena incontrato possono vederli, e aiutano chi è sulla tua lunghezza d'onda a trovarti. La prima volta ricevi fino a 5 TimeCoins da usare.",
     "De vuelta en la página Mesas, añade un libro, una película o una foto. Las personas que acabas de conocer pueden verlos, y ayudan a que te encuentren quienes están en tu onda. La primera vez recibes hasta 5 TimeCoins para usar."),
    '<span class="ub teal">' + t("Add to my profile", "Aggiungi al mio profilo", "Añadir a mi perfil") + "</span>") + s[j:]
OLD, NEW = "TimeCoins are how people say thank you after a table. You earn them only from other people, never with money.", t(
    "TimeCoins are how people say thank you after a table. Apart from a few to get you started, they come only from other people, and money can't buy them.",
    "I TimeCoins sono il modo in cui le persone ringraziano dopo un tavolo. A parte qualcuno per iniziare, arrivano solo dagli altri, e non si comprano con il denaro.",
    "Los TimeCoins son la forma en que las personas dan las gracias después de una mesa. Salvo unos pocos para empezar, vienen solo de otras personas, y no se compran con dinero.")
s = rep(s, OLD + "</p>", NEW + "</p>")
s = before_step(s, "8 coins after every table", li(
    ("A few to start with", "Qualcuno per iniziare", "Unos pocos para empezar"),
    ("You start with 5 TimeCoins to use, enough to back a table you'd love to see. After your first table, a book, a film and a photo in your universe bring you 5 more, once. These coins never count toward your reputation.",
     "Inizi con 5 TimeCoins da usare, abbastanza per sostenere un tavolo che ti piacerebbe vedere. Dopo il primo tavolo, un libro, un film e una foto nel tuo universo te ne portano altri 5, una volta sola. Questi TimeCoins non contano mai per la tua reputazione.",
     "Empiezas con 5 TimeCoins para usar, suficientes para apoyar una mesa que te encantaría ver. Después de tu primera mesa, un libro, una película y una foto en tu universo te dan 5 más, una sola vez. Estos TimeCoins nunca cuentan para tu reputación."),
    '<div class="aw"><div><span>' + t("Book", "Libro", "Libro") + '</span><span>+2</span></div><div><span>' + t("Film", "Film", "Película") + '</span><span>+2</span></div><div><span>' + t("Photo", "Foto", "Foto") + "</span><span>+1</span></div></div>"))
put(P, add_dict(s, N))

# ---------------- Profile: "See my profile" shows what the person added ----------------
P = "profile/timecapsule-profile-v2.html"
s = load(P)
s = re.sub(r'<script id="tc-2step-pf">.*?</script>\n?', "", s, flags=re.S)
i = s.rindex("</body>")
put(P, s[:i] + '<script id="tc-2step-pf">' + rd("profile.js") + "</script>\n" + s[i:])
