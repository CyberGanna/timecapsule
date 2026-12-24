#!/usr/bin/env python3
"""Only real cities (Gabriele 2026-12-23): the city in Settings is picked from the world list
(places.js), never free text, and the list is credited in Terms & Privacy.
Sign-up uses the same search through onboarding-2step/.
Idempotent. Run after location/, before lang-dormant/ and fouc/. The data comes from build.py."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
def load(p): return open(os.path.join(ROOT, p), encoding="utf8").read()
def put(p, s): open(os.path.join(ROOT, p), "w", encoding="utf8").write(s); print("patched", p)
def add_dict(s, N):
    key = "window.TCI18N_DICT={"; assert key in s
    for k, v in N.items():
        j = json.dumps(k, ensure_ascii=False)
        s = re.sub(re.escape(j) + r":\[[^\]]*\],", "", s)
        s = s.replace(key, key + j + ":" + json.dumps(v, ensure_ascii=False) + ",", 1)
    return s
OLD = "The city you are based in. You type it yourself. We never read your device's location."
SUB = "The city you are based in. We never read your device's location."
N = {
    SUB: ["La città in cui vivi. Non leggiamo mai la posizione del tuo dispositivo.", "La ciudad en la que vives. Nunca leemos la ubicación de tu dispositivo."],
    "Search your city": ["Cerca la tua città", "Busca tu ciudad"],
    "We can't find that place. Try the nearest town.": ["Non troviamo questo luogo. Prova con la città più vicina.", "No encontramos ese lugar. Prueba con la ciudad más cercana."],
    "We can't find that place. Try the nearest town, or leave it empty.": ["Non troviamo questo luogo. Prova con la città più vicina, o lascia vuoto.", "No encontramos ese lugar. Prueba con la ciudad más cercana, o déjalo vacío."],
    "Choose your city from the list, or leave it empty.": ["Scegli la tua città dall'elenco, o lascia vuoto.", "Elige tu ciudad de la lista, o déjalo vacío."],
    "The list of places didn't load. Check your connection and try again.": ["L'elenco dei luoghi non si è caricato. Controlla la connessione e riprova.", "La lista de lugares no se ha cargado. Comprueba tu conexión e inténtalo de nuevo."],
    "Not added": ["Non aggiunto", "No añadida"],
}
EDIT = ('<div class="edit" data-ed="loc"><label>City<input value="Zurich, Switzerland" maxlength="80" autocomplete="off" placeholder="Search your city"></label>'
        '<ul class="tcpl" id="locres"></ul><p class="tcpl-m" id="locmsg" role="status"></p><div class="acts">')
CSS = """<style id="tc-places-css">
.tcpl{list-style:none;margin:0;padding:0;display:grid;gap:2px;max-width:420px}.tcpl:empty,.tcpl-m:empty{display:none}
.tcpl button{all:unset;box-sizing:border-box;width:100%;display:flex;align-items:center;gap:12px;padding:8px 10px;border-radius:10px;cursor:pointer}
.tcpl button:hover{background:rgba(238,241,255,.06)}.tcpl button:focus-visible{box-shadow:0 0 0 2px #17C3C8}
.tcpl svg{width:20px;height:20px;flex:none;color:#17C3C8}.tcpl span{display:grid;gap:2px;min-width:0}.tcpl b{font-weight:500;font-size:15px}.tcpl small{font-size:13px;color:var(--mute)}
.tcpl-m{margin:0;font-size:14px;line-height:1.45}
</style>"""
JS = CSS + """<script src="../../places/places.js"></script><script id="tc-location">(function(){
/* Location row: a real place picked from the list (places/), never from the device. */
var box=document.querySelector('[data-ed="loc"]'),inp=box.querySelector("input"),T=window.TCI18N&&TCI18N.t?TCI18N.t:function(s){return s};
var now={city:"Zurich",country:"Switzerland",lat:47.37,lng:8.55},next=now,field;
function text(p){return p?p.city+", "+p.country:""}
function open(){next=now;inp.value=text(now);document.getElementById("locres").innerHTML="";document.getElementById("locmsg").textContent="";field.reset()}
function vis(){var b=document.querySelectorAll('[data-pts="loc"] button'),i=0;b.forEach(function(x,n){if(x.getAttribute("aria-pressed")==="true")i=n});return i}
function paint(){
 var v=document.querySelector('[data-v="loc"]');if(v)v.textContent=text(now)||T("Not added");
 var m=document.querySelector(".me .tx span");if(!m)return;
 var k=vis(),shown=!now?"":k===0?now.city:k===1?now.country:"";
 var el=document.getElementById("meloc");
 if(!el){m.innerHTML='<span id="meloc"></span><span id="mesep"> · </span><span id="mesince">member since March 2026</span>';el=document.getElementById("meloc")}
 el.textContent=shown;document.getElementById("mesep").hidden=!shown;
}
field=TCPlaces.attach(inp,{list:document.getElementById("locres"),msg:document.getElementById("locmsg"),picked:true,pick:function(p){next=p},clear:function(){next=null}});
document.addEventListener("click",function(e){
 if(e.target.closest('[data-save="loc"]')){if(!field.ok()){e.stopImmediatePropagation();e.preventDefault();return}now=next;setTimeout(paint,0);return}
 if(e.target.closest('[data-edit="loc"],[data-ed="loc"] [data-cancel]'))open();
 if(e.target.closest('[data-pts="loc"] button'))setTimeout(paint,0);
},true);
paint();
})();</script>"""
for P in ("help/live-pages/settings.html", "invite/pages/settings.html"):
    s = load(P); assert 'id="tc-location"' in s
    s = s.replace('</b><span>' + OLD, '</b><span>' + SUB)
    s, n = re.subn(r'<div class="edit" data-ed="loc">.*?<div class="acts">', lambda m: EDIT, s, flags=re.S); assert n == 1
    s = re.sub(r'<style id="tc-places-css">.*?</style><script src="../../places/places.js"></script>', "", s, flags=re.S)
    s, n = re.subn(r'<script id="tc-location">.*?</script>', lambda m: JS, s, flags=re.S); assert n == 1
    put(P, add_dict(s, N))
P = "legal/timecapsule-legal.html"
s = load(P)
s = re.sub(r'<p class="tc-geo"[^>]*>.*?</p>\n', "", s, flags=re.S)
a = '<div class="next"><a href="#terms">'; assert s.count(a) == 1
s = s.replace(a, '<p class="tc-geo" style="margin:32px 0 0;font-size:13px;opacity:.7"><span>City names and positions from</span> <a href="https://www.geonames.org/" target="_blank" rel="noopener">GeoNames</a> (<a href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener">CC BY 4.0</a>).</p>\n' + a)
put(P, add_dict(s, {"City names and positions from": ["Nomi e posizioni delle città da", "Nombres y posiciones de las ciudades de"]}))
