"""Languages are dormant (Gabriele 2026-12-14: "Take toggles and options for languages off everywhere.
Keep translating but leave dormant").

Nothing is deleted: the tc-i18n script, every dictionary and every picker stay in the files.
This patch only switches them off:
- shared tc-i18n core: the site opens in English whatever the saved choice, browser language or
  #lang link says, and no picker is added (avatar menu, page header, landing footer, sign-in header);
- Settings: the "App language" row is hidden and the section is called "Time";
- Host a table (page and the form on the Tables page): the Language field is hidden, on every width;
- Tables and Search: the language filter is hidden;
- FAQ: "Which languages can I use?" is hidden; Guides no longer tell the host to choose a language;
- Trust meter: its own EN/IT/ES buttons are hidden.
New strings still get their IT/ES lines in the dictionaries, as before.

TO WAKE LANGUAGES UP AGAIN: run `python3 lang-dormant/patch.py --wake`. It removes the switch
from the core and un-hides everything this patch hid (marked data-tc-lang-dormant).

Idempotent. Run after every other patch of a rebuilt page and before fouc/.
Usage: python3 lang-dormant/patch.py [--wake] [files...]; default = every file in the repository that needs it."""
import os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
args = sys.argv[1:]
WAKE = '--wake' in args
FILES = [a for a in args if a != '--wake'] or sorted(set(
    subprocess.run(['git', 'ls-files', '*.html', '*.js'], capture_output=True, text=True).stdout.split()))
HID = ' hidden data-tc-lang-dormant style="display:none!important"'

# (awake text, dormant text): the shared core
P_A = 'try{if(W.parent!==W&&W.parent.TCI18N)L=W.parent.TCI18N.lang}catch(e){}'
CORE = [
    (P_A, P_A + '/*tc-dormant*/var ON=!!W.TCI18N_ON;if(!ON)L="en";'),
    ('function setLang(l){if(!OK[l])l="en";', 'function setLang(l){if(!OK[l])l="en";/*tc-dormant*/if(!ON)l="en";'),
    ('function addLP(){', 'function addLP(){/*tc-dormant*/if(!ON)return;'),
]
# (awake text, dormant text): things on single pages
def hide(tag_start):
    return (tag_start, tag_start + HID)
PAGE = [
    hide('<div class="row wide"'),  # only the App language row, see ctx below
    hide('<select class="lang" id="lang" aria-label="Language"'),
    hide('<select class="lang" id="lng" aria-label="Language"'),
    hide('<div class="lang" role="group" aria-label="Language"'),
    hide('<details'),               # only the languages question, see ctx below
    hide('<div class="opt"'),       # only the Language field of Host a table, see ctx below
]
CTX = {  # the hide applies only where the tag is followed by this text
    '<div class="row wide"': '><div class="tx"><b>App language</b>',
    '<details': '><summary><span>Which languages can I use?</span>',
    '<div class="opt"': '><label class="l" for="ntl">Language</label>',
}
TEXT = [
    ('data-t="Language and time">', 'data-t="Time"><!--tc-lang-dormant-->'),
    ('<h2>Language and time</h2>', '<h2>Time</h2><!--tc-lang-dormant-->'),
    # trust meter has its own small language code
    ('var m=(location.hash||"").match(/lang=(en|it|es)/);if(m)L=m[1];else{var s=ls("tc-lang");if(s==="it"||s==="es")L=s}',
     'var m=(location.hash||"").match(/lang=(en|it|es)/);if(m)L=m[1];else{var s=ls("tc-lang");if(s==="it"||s==="es")L=s}/*tc-dormant*/L="en";'),
    # Guides: the host no longer chooses a language (sentence and its IT/ES lines)
    ('Choose up to eight chairs and the language you will speak. Every table is filmed', 'Choose up to eight chairs. Every table is filmed'),
    ('Scegli fino a otto sedie e la lingua che parlerai. Ogni tavolo viene filmato', 'Scegli fino a otto sedie. Ogni tavolo viene filmato'),
    ('Elige hasta ocho sillas y el idioma que hablarás. Todas las mesas se graban', 'Elige hasta ocho sillas. Todas las mesas se graban'),
]

def sub(s, a, b, ctx=''):
    """a+ctx -> b+ctx everywhere, never twice."""
    if WAKE:
        return s.replace(b + ctx, a + ctx)
    return s.replace(b + ctx, a + ctx).replace(a + ctx, b + ctx)

n = 0
for rel in FILES:
    if rel.startswith('lang-dormant/'): continue
    try: s = o = open(rel, encoding='utf8').read()
    except (UnicodeDecodeError, FileNotFoundError, IsADirectoryError): continue
    if 'var KEY="tc-lang"' in s:
        for a, b in CORE: s = sub(s, a, b)
    for a, b in PAGE: s = sub(s, a, b, CTX.get(a, ''))
    for a, b in TEXT:
        if WAKE and a.startswith(('Choose', 'Scegli', 'Elige')): continue   # the Guides sentence is a copy change, kept
        s = sub(s, a, b)
    if s != o:
        open(rel, 'w', encoding='utf8').write(s); n += 1; print('woken' if WAKE else 'patched', rel)
print(n, 'files changed')
