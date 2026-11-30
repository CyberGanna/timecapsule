"""Language lives in Settings only (Gabriele 2026-11-30).
- No language picker in the avatar menu or page headers any more.
- First visit opens in the browser's language when it is EN/IT/ES/EL (no saved choice, no #lang), else English.
- Signed-out pages (landing, sign-in, or <html data-tc-public>) keep one quiet "🌐 English ▾" select: landing footer, sign-in header.
Patches the shared tc-i18n core in every page and in i18n/i18n-core.js. Idempotent (marker tc-lsel)."""
import os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
FILES = sys.argv[1:] or [f for f in subprocess.run(['grep', '-rlI', 'var KEY="tc-lang"', '.', '--exclude-dir=.git',
        '--exclude-dir=lang-settings'], capture_output=True).stdout.decode().split()]
A = 'else{var s=ls(KEY);if(s&&OK[s])L=s}}catch(e){}'
A2 = ('else{var s=ls(KEY);if(s&&OK[s])L=s;else{var nl=((navigator.languages&&navigator.languages[0])||navigator.language||"")'
      '.slice(0,2).toLowerCase();if(OK[nl])L=nl}}}catch(e){}')
B = 'if(menu){var hr=menu.querySelector("hr");menu.insertBefore(mkLP("m"),hr||null)}'
B2 = 'if(!PUB){syncLP();return}var ft=document.querySelector(".tcf-in");if(ft){ft.appendChild(mkSel())}'
C = 'var lp=mkLP("h"),tt=h.querySelector(".ttl")'
C2 = 'var lp=mkSel(),tt=h.querySelector(".ttl")'
D = 'function addLP(){'
GLOBE = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><circle cx="12" cy="12" r="9"/>'
         '<path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z"/></svg>')
D2 = ('/*tc-lsel*/var PUB=/(landing|signin)/i.test(location.pathname)||document.documentElement.hasAttribute("data-tc-public");'
      'var NM={en:"English",it:"Italiano",es:"Español",el:"Ελληνικά"};'
      'function mkSel(){var d=document.createElement("label");d.className="tc-lp tc-lsel";d.setAttribute("data-noi18n","");'
      "d.innerHTML='" + GLOBE.replace('/', '\\/') + "<select aria-label=\"Language\">'+[\"en\",\"it\",\"es\",\"el\"].map(function(k){return '<option value=\"'+k+'\">'+NM[k]+'<\\/option>'}).join(\"\")+'<\\/select>';"
      'var s=d.querySelector("select");s.value=L;s.addEventListener("change",function(){setLang(s.value)});'
      'if(!document.getElementById("tc-lsel-css")){var c=document.createElement("style");c.id="tc-lsel-css";c.textContent='
      '".tc-lsel{display:inline-flex;align-items:center;gap:6px;color:#A9B0D6;font-size:13px;cursor:pointer}.tc-lsel:hover{color:#EEF1FF}'
      '.tc-lsel svg{width:15px;height:15px;flex:none}.tc-lsel select{-webkit-appearance:none;appearance:none;background:none;border:0;color:inherit;'
      'font:inherit;cursor:pointer;padding:4px 16px 4px 0;background-image:url(\\"data:image/svg+xml;utf8,<svg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 10 6\'>'
      '<path d=\'M1 1l4 4 4-4\' fill=\'none\' stroke=\'%23A9B0D6\' stroke-width=\'1.5\'/></svg>\\");background-repeat:no-repeat;background-position:right center;'
      'background-size:9px 6px}.tc-lsel select:focus-visible{outline:2px solid #17C3C8;outline-offset:2px;border-radius:4px}.tc-lsel option{color:#1B2144;background:#fff}'
      '.tcf-in .tc-lsel{margin-left:auto}";document.head.appendChild(c)}return d}'
      'function addLP(){')
E2 = 'var s=document.getElementById("applang");if(s)s.value=L}'
E3 = 'var s=document.getElementById("applang");if(s)s.value=L;var q=document.querySelectorAll(".tc-lsel select");for(var k=0;k<q.length;k++)q[k].value=L}'
for rel in FILES:
    p = os.path.join(ROOT, rel); s = o = open(p, encoding='utf8').read()
    if '/*tc-lsel*/' in s: print('unchanged', rel); continue
    miss = [n for n, x in (('A', A), ('B', B), ('C', C), ('D', D), ('E', E2)) if x not in s]
    if miss: print('SKIP', rel, miss); continue
    s = s.replace(A, A2, 1).replace(B, B2, 1).replace(C, C2, 1).replace(D, D2, 1).replace(E2, E3, 1)
    open(p, 'w', encoding='utf8').write(s); print('patched', rel)
