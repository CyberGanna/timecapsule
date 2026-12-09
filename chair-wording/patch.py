#!/usr/bin/env python3
"""Chair everywhere: the product says "chair", never "seat".

Idempotent. Run on every page after all other patches that add copy
(seat-sheet/, seat-note/, edit-table/, next-card/ ...), before fouc/.

    python3 chair-wording/patch.py            # every .html page in the repo
    python3 chair-wording/patch.py a.html ... # only these pages

Italian says "posto", Spanish "sitio" for these strings. Greek is paused:
existing Greek values are kept, new entries have none.
Left alone on purpose: two spoken lines in sample transcripts, the Admin
panel, and names inside the code (t.seats, .seat ...).
"""
import glob, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = ("admin/", "journey/", "node_modules/")

# visible English, old -> new (also renames dictionary keys)
TEXT = [
    ("A seat opened", "A chair opened"),
    ("would like a seat next round", "would like a chair next round"),
    ("Want a seat next round", "Want a chair next round"),
    ("Reserve your seat", "Save your chair"),
    ("Confirm seat", "Save chair"),
    ("Seat reserved.", "Chair saved."),
    ("Seat released.", "Chair given back."),
    ("Your seat at ", "Your chair at "),
    ("Cancel my seat", "Give up my chair"),
    (" of 6 seats", " of 6 chairs"),
    ("2 seats free", "2 chairs free"),
    ("3 seats free", "3 chairs free"),
    ("so others get a seat too", "so others get a chair too"),
    ("gives the seat to the next person", "gives the chair to the next person"),
    ("Finding your seat", "Finding your chair"),
    ('<span class="ctr">Seats <b>', '<span class="ctr">Chairs <b>'),
    ("so the same seat belongs to", "so the same chair belongs to"),
    ('aria-label="Fewer seats"', 'aria-label="Fewer chairs"'),
    ('aria-label="More seats"', 'aria-label="More chairs"'),
    ('?"seat":"seats"} free', '?"chair":"chairs"} free'),
]

# dictionary entries: key -> [it, es]  (Greek, if the entry has one, is kept)
DICT = {
    "A chair opened": ["Si è liberato un posto", "Se ha liberado un sitio"],
    "2 people would like a chair next round": ["2 persone vorrebbero un posto al prossimo giro", "2 personas quieren un sitio en la próxima ronda"],
    "Chair saved.": ["Posto tenuto.", "Sitio reservado."],
    "Chair given back.": ["Posto liberato.", "Sitio liberado."],
    "2 chairs free": ["2 posti liberi", "2 sitios libres"],
    "3 chairs free": ["3 posti liberi", "3 sitios libres"],
    "Chairs": ["Posti", "Sitios"],
    "More chairs": ["Più posti", "Más sitios"],
    "Fewer chairs": ["Meno posti", "Menos sitios"],
}
# added where the page has the pop-up and a dictionary
NEW = {
    "Save your chair": ["Tieni il tuo posto", "Reserva tu sitio"],
    "Save chair": ["Tieni posto", "Reservar sitio"],
    "Give up my chair": ["Cedi il mio posto", "Ceder mi sitio"],
}
RENAME = {"Seats": "Chairs", "More seats": "More chairs", "Fewer seats": "Fewer chairs"}

STR = r'"(?:[^"\\]|\\.)*"'
ENTRY = lambda k: re.compile(r'"' + re.escape(k) + r'":\s*\[\s*(' + STR + r'(?:\s*,\s*' + STR + r')*)\s*\]')
OPEN = "window.TCI18N_DICT={"


def js(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def patch(s):
    for a, b in TEXT:
        s = s.replace(a, b)
    if OPEN not in s:
        return s
    # old keys with no text left on the page: rename, or drop when the new key is there
    for old, new in RENAME.items():
        has_new = ENTRY(new).search(s) is not None
        def sub(m, new=new, has_new=has_new):
            return "\x00" if has_new else '"%s":[%s]' % (new, m.group(1))
        s = ENTRY(old).sub(sub, s)
        s = s.replace("\x00,", "").replace(",\x00", "").replace("\x00", "")
    # set Italian and Spanish, keep any Greek
    for k, (it, es) in DICT.items():
        def fix(m, k=k, it=it, es=es):
            vals = re.findall(STR, m.group(1))
            out = [js(it), js(es)] + vals[2:3]
            return '"%s":[%s]' % (k, ",".join(out))
        s = ENTRY(k).sub(fix, s)
    # new strings
    for k, (it, es) in NEW.items():
        if k in s and not ENTRY(k).search(s):
            s = s.replace(OPEN, OPEN + '"%s":[%s,%s],' % (k, js(it), js(es)))
    return s


def main():
    files = sys.argv[1:]
    if not files:
        files = [f for f in glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True)
                 if not os.path.relpath(f, ROOT).startswith(SKIP)]
    n = 0
    for f in sorted(files):
        s = open(f, encoding="utf-8").read()
        t = patch(s)
        if t != s:
            open(f, "w", encoding="utf-8").write(t)
            n += 1
            print("patched", os.path.relpath(f, ROOT))
    print(n, "pages changed")


if __name__ == "__main__":
    main()
