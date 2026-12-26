#!/usr/bin/env python3
"""Location: people say where they are based.
Gabriele 2026-12-10. Until now no page let anyone enter a city; cities were sample data.
 - Sign-up: new optional step "Where are you based?" after the name (5 steps).
 - Settings > Account: Location row (city + country, typed by hand) and
   "Show my location" = City / Country only / Hidden.
The device location is never read.
Idempotent. Re-run after rebuilding the pages, before fouc/."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MARK = "tc-location"


def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70])
    return s.replace(a, b)


# ---------------- sign-up ----------------
CITIES = [("Amsterdam", "Netherlands"), ("Athens", "Greece"), ("Austin", "United States"), ("Bangkok", "Thailand"),
          ("Barcelona", "Spain"), ("Beirut", "Lebanon"), ("Berlin", "Germany"), ("Bogotá", "Colombia"),
          ("Boston", "United States"), ("Buenos Aires", "Argentina"), ("Cairo", "Egypt"), ("Cape Town", "South Africa"),
          ("Chicago", "United States"), ("Copenhagen", "Denmark"), ("Dublin", "Ireland"), ("Istanbul", "Turkey"),
          ("Kyoto", "Japan"), ("Lagos", "Nigeria"), ("Lisbon", "Portugal"), ("London", "United Kingdom"),
          ("Los Angeles", "United States"), ("Lugano", "Switzerland"), ("Madrid", "Spain"), ("Melbourne", "Australia"),
          ("Mexico City", "Mexico"), ("Milan", "Italy"), ("Montreal", "Canada"), ("Mumbai", "India"),
          ("Nairobi", "Kenya"), ("Naples", "Italy"), ("New York", "United States"), ("Paris", "France"),
          ("Rabat", "Morocco"), ("Rome", "Italy"), ("San Francisco", "United States"), ("São Paulo", "Brazil"),
          ("Seoul", "South Korea"), ("Singapore", "Singapore"), ("Stockholm", "Sweden"), ("Sydney", "Australia"),
          ("Thessaloniki", "Greece"), ("Tokyo", "Japan"), ("Toronto", "Canada"), ("Vienna", "Austria"),
          ("Zurich", "Switzerland")]

OB_JS = """
/* %s: optional step "Where are you based?" */
const CITIES=%s;
const PIN='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>';
function vPlace(){
 const body=S.city?`<div class="chosen place"><span class="pin">${PIN}</span><div class="cinfo"><h2>${esc(S.city)}</h2>${S.country?`<p class="by">${esc(S.country)}</p>`:""}<button class="change" type="button" data-act="clearcity">Choose another</button></div></div>`
  :`<div class="search">${ICON.search}<input class="inp" id="cq" autocomplete="off" placeholder="Search your city" value="${esc(S.q)}" aria-label="Search your city"></div><div id="results"></div>`;
 return `<section class="step">${prog(2)}
 <h1>Where are you based?</h1>
 <p class="lead">Your city shows on your profile and puts your tables on the map.</p>
 ${body}
 <p class="fine">You type it yourself. We never read your device's location. In Settings you can show only your country, or hide it.</p>
 ${bar(`${backBtn}<span class="spacer"></span><button class="skip" type="button" data-act="skip">Skip</button><button class="primary" type="button" data-act="next" ${S.city?"":"disabled"}>Continue</button>`)}
 </section>`}
function placeRes(){
 const box=$("#results"),q=S.q.trim().toLowerCase();if(!box)return;
 if(!q){box.innerHTML="";return}
 const m=CITIES.map((c,i)=>[c,i]).filter(([c])=>(c[0]+" "+c[1]).toLowerCase().includes(q)).slice(0,6);
 const exact=m.some(([c])=>c[0].toLowerCase()===q);
 box.innerHTML=`<ul class="res">${m.map(([c,i])=>`<li><button type="button" data-city="${i}"><span class="add pinb">${PIN}</span><span class="t"><b>${esc(c[0])}</b><small>${esc(c[1])}</small></span></button></li>`).join("")}
  ${exact?"":`<li><button type="button" data-cityadd="1"><span class="add">+</span><span class="t"><b>Use “${esc(S.q.trim())}”</b><small>Can’t find it? Type it your way</small></span></button></li>`}</ul>`;
}
document.addEventListener("click",e=>{
 const a=e.target.closest("[data-city],[data-cityadd],[data-act=clearcity]");if(!a)return;
 if(a.dataset.city){const c=CITIES[+a.dataset.city];S.city=c[0];S.country=c[1]}
 else if(a.dataset.cityadd){S.city=S.q.trim();S.country=""}
 else{S.city="";S.country=""}
 S.q="";render(a.dataset.act==="clearcity")});
document.addEventListener("input",e=>{if(e.target.id==="cq"){S.q=e.target.value;placeRes()}});
document.addEventListener("keydown",e=>{if(e.key==="Enter"&&e.target.id==="cq"){const f=document.querySelector("#results [data-city],#results [data-cityadd]");if(f)f.click()}});
"""

OB_CSS = """<style id="%s">
.chosen.place{align-items:center}
.chosen.place .pin{flex:none;width:56px;height:56px;border-radius:50%%;display:grid;place-items:center;background:rgba(23,195,200,.14);color:#17C3C8}
.chosen.place .pin svg{width:26px;height:26px}
.res .add.pinb{color:#17C3C8}
.res .add.pinb svg{width:18px;height:18px}
.summary .pk svg{flex:none}
.prog .bars{grid-template-columns:repeat(5,1fr)!important}
</style>
"""


def onboarding(s):
    s = rep(s, 'const STEPS=["welcome","name","topics","book","film","done"];',
            'const STEPS=["welcome","name","place","topics","book","film","done"];')
    s = rep(s, 'const S={i:0,name:"",photo:"",', 'const S={i:0,city:"",country:"",name:"",photo:"",')
    s = rep(s, 'Object.assign(S,{i:0,name:"",', 'Object.assign(S,{i:0,city:"",country:"",name:"",')
    s = rep(s, '<small>Step ${n} of 4</small><div class="bars">${[1,2,3,4].map(',
            '<small>Step ${n} of 5</small><div class="bars">${[1,2,3,4,5].map(')
    s = rep(s, '${prog(isB?3:4)}', '${prog(isB?4:5)}')
    s = rep(s, 'return `<section class="step">${prog(2)}\n <h1>What do you love to talk about?</h1>',
            'return `<section class="step">${prog(3)}\n <h1>What do you love to talk about?</h1>')
    s = rep(s, '{welcome:vWelcome,name:vName,book:', '{welcome:vWelcome,name:vName,place:vPlace,book:')
    s = rep(s, 'if(step==="book"||step==="film")results(step);',
            'if(step==="book"||step==="film")results(step);if(step==="place")placeRes();')
    s = rep(s, 'const f=$("#nm")||$("#q");', 'const f=$("#nm")||$("#q")||$("#cq");')
    s = rep(s, 'if(step==="topics")S.topics=[]}go(1)}',
            'if(step==="topics")S.topics=[];if(step==="place"){S.city="";S.country=""}}go(1)}')
    s = rep(s, '  topics:["Your orbits","Each topic becomes an orbit around you."],',
            '  place:["Your corner of the world","Tables happen everywhere. Your city tells people where you are joining from."],\n'
            '  topics:["Your orbits","Each topic becomes an orbit around you."],')
    # the city joins the summary on the last screen
    s = rep(s, 'const picks=[S.book&&', 'const picks=[S.city&&`<span class="pk">${PIN}${esc(S.city)}</span>`,S.book&&')
    # the new functions go right before the first render
    a = 'function fromHash(){'
    s = rep(s, a, OB_JS % (MARK, json.dumps(CITIES, ensure_ascii=False)) + a)
    a = '<div class="app">'
    s = rep(s, a, OB_CSS % MARK + a)
    return s


# ---------------- Settings ----------------
ST_ROWS = (
    '<div class="row stack" id="locrow"><div class="tx"><b>Location</b><span>The city you are based in. You type it yourself. '
    'We never read your device\'s location.</span></div><span class="val" data-v="loc">Zurich, Switzerland</span>'
    '<button class="lnk" data-edit="loc">Change</button></div>'
    '<div class="edit" data-ed="loc"><label>City<input value="Zurich" maxlength="60" autocomplete="address-level2"></label>'
    '<label>Country<input value="Switzerland" maxlength="60" autocomplete="country-name"></label>'
    '<div class="acts"><button class="btn pri" data-save="loc">Save</button><button class="btn" data-cancel>Cancel</button></div></div>'
    '<div class="row" id="locvis"><div class="tx"><b>Show my location</b><span>On your profile, the People page and the map.</span></div>'
    '<div class="pts" data-pts="loc"><button aria-pressed="true">City</button><button aria-pressed="false">Country only</button>'
    '<button aria-pressed="false">Hidden</button></div></div>\n          ')

ST_JS = """<script id="%s">(function(){
/* Location row: typed by hand, never from the device. */
var city="Zurich",country="Switzerland";
function vis(){var b=document.querySelectorAll('[data-pts="loc"] button'),i=0;b.forEach(function(x,n){if(x.getAttribute("aria-pressed")==="true")i=n});return i}
function paint(){
 var v=document.querySelector('[data-v="loc"]');if(v)v.textContent=[city,country].filter(Boolean).join(", ");
 var m=document.querySelector(".me .tx span");if(!m)return;
 var k=vis(),shown=k===0?(city||country):k===1?country:"";
 var el=document.getElementById("meloc");
 if(!el){m.innerHTML='<span id="meloc"></span><span id="mesep"> · </span><span id="mesince">member since March 2026</span>';el=document.getElementById("meloc")}
 el.textContent=shown;document.getElementById("mesep").hidden=!shown;
}
document.addEventListener("click",function(e){
 var sv=e.target.closest('[data-save="loc"]');
 if(sv){var inp=sv.closest(".edit").querySelectorAll("input"),c=inp[0].value.trim().replace(/\\s+/g," "),n=inp[1].value.trim().replace(/\\s+/g," ");
  city=c;country=n;paint();if(typeof toast==="function")toast("Location saved");return}
 if(e.target.closest('[data-pts="loc"] button'))setTimeout(paint,0);
});
paint();
})();</script>
"""

ST_DICT = {
    "Location": ["Luogo", "Ubicación", "Location"],
    "The city you are based in. You type it yourself. We never read your device's location.": [
        "La città in cui vivi. La scrivi tu. Non leggiamo mai la posizione del tuo dispositivo.",
        "La ciudad en la que vives. La escribes tú. Nunca leemos la ubicación de tu dispositivo.",
        "The city you are based in. You type it yourself. We never read your device's location."],
    "City": ["Città", "Ciudad", "City"],
    "Country": ["Paese", "País", "Country"],
    "Show my location": ["Mostra dove sono", "Mostrar dónde estoy", "Show my location"],
    "On your profile, the People page and the map.": [
        "Sul tuo profilo, nella pagina Persone e sulla mappa.",
        "En tu perfil, en la página Personas y en el mapa.",
        "On your profile, the People page and the map."],
    "Country only": ["Solo il paese", "Solo el país", "Country only"],
    "Hidden": ["Nascosto", "Oculto", "Hidden"],
    "Location saved": ["Luogo salvato", "Ubicación guardada", "Location saved"],
    "member since March 2026": ["iscritto da marzo 2026", "miembro desde marzo de 2026", "member since March 2026"],
}


def settings(s):
    a = '<div class="row stack"><div class="tx"><b>Email</b>'
    s = rep(s, a, ST_ROWS + a)
    k = 'window.TCI18N_DICT={'
    assert k in s
    have = lambda key: (json.dumps(key, ensure_ascii=False) + ':[') in s
    add = ''.join(json.dumps(x, ensure_ascii=False) + ':' + json.dumps(y, ensure_ascii=False) + ','
                  for x, y in ST_DICT.items() if not have(x))
    s = s.replace(k, k + add, 1)
    i = s.rindex('</script>') + len('</script>')
    return s[:i] + '\n' + ST_JS % MARK + s[i:]


JOBS = [("onboarding/timecapsule-onboarding.html", onboarding),
        ("help/live-pages/settings.html", settings),
        ("invite/pages/settings.html", settings)]
for rel, fn in JOBS:
    p = os.path.join(ROOT, rel)
    s = open(p, encoding="utf8").read()
    if MARK in s:
        continue
    open(p, "w", encoding="utf8").write(fn(s))
    print("patched", rel)
