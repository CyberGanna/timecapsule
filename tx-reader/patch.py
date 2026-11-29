"""Library page: long transcripts get named chapters, a short preview and a
full-page reader (chapters as pages, search, filter by person); table notes
jump to the moment they were said (Gabriele 2026-11-29).
Usage: python3 tx-reader/patch.py library/timecapsule-library.html"""
import os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
CSS = open(os.path.join(H, "reader.css")).read()
JS = open(os.path.join(H, "reader.js")).read()
DICT = {"Chapters": ["Capitoli", "Capítulos", "Κεφάλαια"],
 "Read the whole transcript": ["Leggi tutta la trascrizione", "Lee la transcripción completa", "Διάβασε όλη την απομαγνητοφώνηση"],
 "Back to the Conversation": ["Torna alla conversazione", "Volver a la conversación", "Πίσω στη συζήτηση"],
 "Search the transcript": ["Cerca nella trascrizione", "Buscar en la transcripción", "Αναζήτηση στην απομαγνητοφώνηση"],
 "Everyone": ["Tutti", "Todos", "Όλοι"],
 "Chapter": ["Capitolo", "Capítulo", "Κεφάλαιο"],
 "Previous": ["Precedente", "Anterior", "Προηγούμενο"],
 "Next": ["Successivo", "Siguiente", "Επόμενο"],
 "No lines match": ["Nessuna riga corrisponde", "Ninguna línea coincide", "Καμία γραμμή δεν ταιριάζει"],
 "Whole conversation": ["Tutta la conversazione", "Toda la conversación", "Όλη η συζήτηση"],
 "Round": ["Round", "Ronda", "Γύρος"]}
import json
for f in sys.argv[1:]:
    s = open(f, encoding="utf-8").read()
    s = re.sub(r'<style id="tc-reader-css">.*?</style>', '', s, flags=re.S)
    s = re.sub(r'/\*tc-reader-start\*/.*?/\*tc-reader-end\*/\n', '', s, flags=re.S)
    s = s.replace("</head>", '<style id="tc-reader-css">' + CSS + "</style></head>", 1)
    add = json.dumps(DICT, ensure_ascii=False)
    js = '(function(D,N){if(!D)return;for(var k in N)if(!(k in D))D[k]=N[k]})(window.TCI18N_DICT,' + add + ');\n' + JS
    # inside the page's main script, so it can use render, S, D, line...
    a = s.index("function render(){"); e = s.index("</script>", a)
    k = s.rindex("})();", a, e)
    s = s[:k] + "/*tc-reader-start*/" + js + "/*tc-reader-end*/\n" + s[k:]
    open(f, "w", encoding="utf-8").write(s); print("patched", f)
