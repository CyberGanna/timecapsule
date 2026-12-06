"""Films are grouped by GENRE, books keep the table topics (Karim 2026-12-06).
Profile v2: the Films map has one planet per genre. My universe: films sit in genre groups,
and Add (Film) asks for a Genre from a fixed list instead of a Topic (no "New topic" for films).
Genres (TMDB-style, so a real back end can set them automatically): see GENRES below.
Idempotent. Usage: python3 film-genres/patch.py   (run before fouc/; re-run after rebuilding either page)."""
import re,json,pathlib
root=pathlib.Path(__file__).resolve().parent.parent
GENRES=[("Drama","#FF8FA3"),("Comedy","#FFD166"),("Documentary","#7FD1AE"),("Sci-fi & fantasy","#8EA8FF"),
        ("Thriller & crime","#B79CFF"),("Romance","#FFB4A2"),("Animation","#7FE3F0"),("History & war","#D9C08A")]
FILMS={"Drama":[["Tokyo Story","Yasujiro Ozu"],["Paris, Texas","Wim Wenders"],["The Seventh Seal","Ingmar Bergman"],["Of Gods and Men","Xavier Beauvois"],["My Dinner with Andre","Louis Malle"],["The Motorcycle Diaries","Walter Salles"]],
 "Documentary":[["Koyaanisqatsi","Godfrey Reggio"],["Jiro Dreams of Sushi","David Gelb"]],
 "Sci-fi & fantasy":[["Stalker","Andrei Tarkovsky"],["2001: A Space Odyssey","Stanley Kubrick"]],
 "Animation":[["Waking Life","Richard Linklater"],["Spirited Away","Hayao Miyazaki"]],
 "Romance":[["Before Sunrise","Richard Linklater"],["In the Mood for Love","Wong Kar-wai"]],
 "Comedy":[["The Grand Budapest Hotel","Wes Anderson"]],
 "Thriller & crime":[["12 Angry Men","Sidney Lumet"],["Rashomon","Akira Kurosawa"]],
 "History & war":[["The Battle of Algiers","Gillo Pontecorvo"]]}
DICT={"Drama":["Dramma","Drama","Δράμα"],"Comedy":["Commedia","Comedia","Κωμωδία"],"Documentary":["Documentario","Documental","Ντοκιμαντέρ"],
 "Sci-fi & fantasy":["Fantascienza e fantasy","Ciencia ficción y fantasía","Επιστημονική φαντασία και φάντασι"],
 "Thriller & crime":["Thriller e gialli","Suspense y crimen","Θρίλερ και αστυνομικά"],"Romance":["Sentimentale","Romántica","Ρομαντικές"],
 "Animation":["Animazione","Animación","Κινούμενα σχέδια"],"History & war":["Storia e guerra","Historia y guerra","Ιστορία και πόλεμος"],
 "Genre":["Genere","Género","Είδος"],"genre":["genere","género","είδος"],"genres":["generi","géneros","είδη"],
 "The books and films that shape how you think. Books are organized by topic, films by genre. Add a favourite and it becomes part of the map on your profile.":
 ["I libri e i film che formano il tuo modo di pensare. I libri sono organizzati per argomento, i film per genere. Aggiungi un preferito e diventerà parte della mappa sul tuo profilo.",
  "Los libros y las películas que forman tu manera de pensar. Los libros se organizan por tema y las películas por género. Añade un favorito y pasará a formar parte del mapa de tu perfil.",
  "Τα βιβλία και οι ταινίες που διαμορφώνουν τη σκέψη σου. Τα βιβλία οργανώνονται ανά θέμα, οι ταινίες ανά είδος. Πρόσθεσε ένα αγαπημένο και θα γίνει μέρος του χάρτη στο προφίλ σου."]}
DJS='<script id="tc-fgen-dict">(function(D,N){if(!D)return;for(var k in N)D[k]=N[k];try{window.TCI18N&&TCI18N.refresh&&TCI18N.refresh()}catch(e){}})(window.TCI18N_DICT,'+json.dumps(DICT,ensure_ascii=False)+')</script>'
DIN='/*tc-fgen-dict*/(function(D,N){if(!D)return;for(var k in N)D[k]=N[k]})(window.TCI18N_DICT,'+json.dumps(DICT,ensure_ascii=False)+');/*/tc-fgen-dict*/'
def dict_block(s):
    # merged into the dictionary just before the translator starts (it caches misses)
    s=re.sub(r'<script id="tc-fgen-dict">.*?</script>','',s,flags=re.S)
    s=re.sub(r'/\*tc-fgen-dict\*/.*?/\*/tc-fgen-dict\*/','',s,flags=re.S)
    m=re.search(r'\(function\(\)\{\s*var W=window;if\(W\.TCI18N\)return;',s)
    assert m,'translator not found'
    return s[:m.start()]+DIN+s[m.start():]
G=[{"n":n,"c":c} for n,c in GENRES]

# ---- Profile v2 ----
p=root/'profile/timecapsule-profile-v2.html'; s=p.read_text()
groups=[{"n":n,"c":c,"b":[[f[0],f[1].split()[-1],"","film"] for f in FILMS.get(n,[])]} for n,c in GENRES]
groups=[g for g in groups if g["b"]]
new='/*film-genres*/T.push.apply(T,'+json.dumps(groups,ensure_ascii=False)+');'
s,n1=re.subn(r'\(function\(F\)\{T\.forEach\(function\(t\)\{\(F\[t\.n\]\|\|\[\]\)\.forEach\(function\(f\)\{t\.b\.push\(\[f\[0\],f\[1\],"","film"\]\)\}\)\}\)\}\)\(\{.*?\}\);',lambda m:new,s,count=1,flags=re.S)
s,n2=re.subn(r'/\*film-genres\*/T\.push\.apply\(T,.*?\);(?=var RT=)',lambda m:new,s,count=1,flags=re.S)
assert n1 or n2,'profile films block not found'
p.write_text(dict_block(s));print('profile',n1,n2)

# ---- My universe ----
p=root/'help/live-pages/myuniverse.html'; s=p.read_text()
s=re.sub(r'const FILMS=\{.*?\};(const GENRES=.*?;)?','const FILMS={};const GENRES='+json.dumps([dict(g,f=FILMS.get(g["n"],[])) for g in G],ensure_ascii=False)+';',s,count=1,flags=re.S)
s=s.replace('const KEY="tc-myuni-readings-v3";','const KEY="tc-myuni-readings-v4";')
OLD_SEED='imp:["yes","maybe","yes"][j%3]})))}))}'
if OLD_SEED in s and 'GENRES.map' not in s:
    s=s.replace(OLD_SEED,OLD_SEED[:-1]+'.concat(GENRES.map(g=>({n:g.n,c:g.c,g:1,b:g.f.map((x,j)=>({t:x[0],a:x[1],k:"film",imp:["yes","maybe","yes"][j%3]}))})))}',1)
assert 'GENRES.map' in s
s=s.replace('<label><span>Topic</span><select id="fTop">','<label><span id="fTopL">Topic</span><select id="fTop">')
OLD_FILL='function fillTopics(sel){const o=R.map((t,i)=>`<option value="${i}">${esc(t.n)}</option>`).join("")+`<option value="new">New topic…</option>`;$("fTop").innerHTML=o;if(sel!=null)$("fTop").value=sel}'
NEW_FILL='function fillTopics(sel){const f=kind==="film";const o=R.map((t,i)=>(!!t.g===f)?`<option value="${i}">${esc(window.TCI18N?TCI18N.t(t.n):t.n)}</option>`:"").join("")+(f?"":`<option value="new">New topic…</option>`);$("fTop").innerHTML=o;$("fTopL").textContent=f?"Genre":"Topic";$("fNewL").hidden=true;if(sel!=null&&[...$("fTop").options].some(x=>x.value==String(sel)))$("fTop").value=sel}'
s=s.replace(OLD_FILL,NEW_FILL)
OLD_KIND='$("fAl").textContent=k==="film"?"Director":"Author"}'
if OLD_KIND in s: s=s.replace(OLD_KIND,'$("fAl").textContent=k==="film"?"Director":"Author";fillTopics()}',1)
# opening the form: setKind (which fills the list) after fillTopics(0)
s=s.replace('$("n-topics-l").textContent=nt===1?"topic":"topics";','$("n-topics-l").textContent=K.kind==="film"?(nt===1?"genre":"genres"):(nt===1?"topic":"topics");')
s=s.replace('The books and films that shape how you think, organized by topic. Add a favourite and it becomes part of the map on your profile.','The books and films that shape how you think. Books are organized by topic, films by genre. Add a favourite and it becomes part of the map on your profile.')
for k in [NEW_FILL,'fillTopics()}','"genres"','films by genre']: assert k in s,k
p.write_text(dict_block(s));print('myuniverse ok')

# ---- orbits fit the map whatever the number of planets (8 genres overflowed; 6 topics unchanged) ----
p=root/'profile/timecapsule-profile-v2.html'; s=p.read_text()
OLD='var rx=40+RK.indexOf(i)*25;';NEW='var rx=40+RK.indexOf(i)*Math.min(25,125/Math.max(1,T.length-1));'
if OLD in s: s=s.replace(OLD,NEW,1); p.write_text(s)
assert NEW in s; print('orbits fit')
