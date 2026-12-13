"""Tables page: Listen in opens a floating audio player at the bottom
(keep scrolling while you listen), with Video to see the table and
"Enter as listener" (was "Full view" until 2026-12-13, Gabriele: confusing; shown only when the table is full, otherwise the button is "Join table") to go into the Live Table as a listener (Gabriele 2026-11-30).
Usage: python3 listen-bar/patch.py help/live-pages/agenda.html"""
import json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
CSS = open(os.path.join(H, "bar.css")).read(); JS = open(os.path.join(H, "bar.js")).read()
DICT = {"Listening": ["In ascolto", "Escuchando", "Ακούς"],
 "Listening to a live table": ["In ascolto di un tavolo dal vivo", "Escuchando una mesa en vivo", "Ακούς ένα ζωντανό τραπέζι"],
 "Video": ["Video", "Vídeo", "Βίντεο"], "Hide video": ["Nascondi video", "Ocultar vídeo", "Απόκρυψη βίντεο"],
 "Enter as listener": ["Entra in ascolto", "Entra a escuchar", "Πλήρης προβολή"],
 "Join table": ["Entra al tavolo", "Unirse a la mesa", "Μπες στο τραπέζι"],
 "Pause": ["Pausa", "Pausa", "Παύση"], "Play": ["Riproduci", "Reproducir", "Αναπαραγωγή"],
 "Stop listening": ["Smetti di ascoltare", "Dejar de escuchar", "Σταμάτα να ακούς"]}
for f in sys.argv[1:]:
    s = open(f, encoding="utf-8").read()
    s = re.sub(r'<style id="tc-lbar-css">.*?</style>', '', s, flags=re.S)
    s = re.sub(r'<script id="tc-lbar">.*?</script>', '', s, flags=re.S)
    s = s.replace('class="jbtn ghost lsn" href=', 'class="jbtn ghost lsn" data-lid="${t.id}" href=')
    s = s.replace('class="jbtn lsn solo" href=', 'class="jbtn lsn solo" data-lid="${t.id}" href=')
    d = '(function(D,N){if(!D)return;for(var k in N)if(!(k in D))D[k]=N[k]})(window.TCI18N_DICT,' + json.dumps(DICT, ensure_ascii=False) + ');\n'
    i = s.rindex("</body>"); s = s[:i] + '<style id="tc-lbar-css">' + CSS + '</style><script id="tc-lbar">' + d + JS + "</script>" + s[i:]
    open(f, "w", encoding="utf-8").write(s); print("patched", f, s.count('data-lid="${t.id}"'))
