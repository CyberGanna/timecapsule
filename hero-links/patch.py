"""Tables page on desktop: the same two links as on phones, in the intro copy (Gabriele 2026-12-24,
screenshot of the desktop intro: "Shall we have here the same links as on mobile? Host or suggest?").
Above 640px the intro gets a third line, "Host your table today, or suggest a table.":
- "Host your table today" opens Host a table (the page's own Host button action);
- "suggest a table" scrolls to "Tables people are asking for" (when a filter hides that row, the
  page goes back to "All" first).
Same wording, same teal links and same IT/ES/EL strings as tables-phone-v2/ (which keeps drawing
them on phones; this patch does nothing at 640px and below). Strings carry their own translations
(data-noi18n), so no dictionary lines are needed.
Idempotent. ORDER after a rebuild of agenda.html: after tables-phone-v2/ and width-switch/; before
lang-dormant/ and fouc/.
  python3 hero-links/patch.py            (both copies)
  python3 hero-links/patch.py <file>
"""
import pathlib, re, sys
root = pathlib.Path(__file__).resolve().parent.parent
CSS = """@media (min-width:641px){
.wrap>.hero .hl-cta{color:#EEF1FF}
.wrap>.hero .hl-cta a{color:var(--teal,#17C3C8);font-weight:500;text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:4px;text-decoration-color:rgba(23,195,200,.5);cursor:pointer;border-radius:4px}
.wrap>.hero .hl-cta a:hover{text-decoration-color:#17C3C8}
.wrap>.hero .hl-cta a:focus-visible{outline:2px solid #17C3C8;outline-offset:3px}
#tc-ideas{scroll-margin-top:84px}
}
@media (max-width:640px){.hl-cta,.hl-br{display:none!important}}"""
JS = r"""(function(){
if(window.matchMedia("(max-width:640px)").matches)return;
var G=function(n){try{return(0,eval)(n)}catch(e){return undefined}};
var L=(window.TCI18N&&TCI18N.lang)||"en",LI={it:0,es:1,el:2}[L];
var D={"Host your table today":["Ospita il tuo tavolo oggi","Organiza tu mesa hoy","Φιλοξένησε το τραπέζι σου σήμερα"],
", or ":[", oppure ",", o ",", ή "],
"suggest a table":["suggerisci un tavolo","sugiere una mesa","πρότεινε ένα τραπέζι"]};
function t(s){return LI==null?s:((D[s]||[])[LI]||s)}
function E(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
var hp=document.querySelector(".wrap>.hero p");
if(!hp||hp.querySelector(".hl-cta,.tp2-cta"))return;
var br=document.createElement("br");br.className="hl-br";
var c=document.createElement("span");c.className="hl-cta";c.setAttribute("data-noi18n","");
c.innerHTML='<a role="button" tabindex="0" data-hl="host">'+E(t("Host your table today"))+'</a>'+E(t(", or "))+'<a role="button" tabindex="0" data-hl="suggest">'+E(t("suggest a table"))+'</a>.';
hp.appendChild(br);hp.appendChild(c);
function ideas(){return document.getElementById("tc-ideas")}
function act(w){
 if(w==="host"){var b=document.getElementById("create2");if(b)b.click();else{var f=G("openCreate");if(f)f()}return}
 if(!ideas()){var S=G("S"),r=G("render");if(S&&r){S.day="all";try{r()}catch(e){}}}
 var s=ideas();if(s)s.scrollIntoView({behavior:window.matchMedia("(prefers-reduced-motion:reduce)").matches?"auto":"smooth",block:"start"})}
document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest("[data-hl]");if(a){e.preventDefault();act(a.dataset.hl)}});
document.addEventListener("keydown",function(e){var a=e.target.closest&&e.target.closest("[data-hl]");if(a&&(e.key==="Enter"||e.key===" ")){e.preventDefault();act(a.dataset.hl)}});
})();"""
files = [pathlib.Path(a) for a in sys.argv[1:]] or [root / "help/live-pages/agenda.html", root / "invite/pages/agenda.html"]
for f in files:
    s = f.read_text()
    s = re.sub(r'<style id="tc-hl">.*?</style><script id="tc-hl-js">.*?</script>', '', s, flags=re.S)
    block = '<style id="tc-hl">' + CSS + '</style><script id="tc-hl-js">' + JS + '</script>'
    i = s.rindex('</body>')
    f.write_text(s[:i] + block + s[i:])
    print("hero-links patched", f)
