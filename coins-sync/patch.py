"""One TimeCoins balance everywhere (Gabriele, 2026-11-29: menu said 14, TimeCoins page said 640).
The spendable balance ("To use") lives in localStorage 'tc-coins' (prototype default 42).
Every page with the avatar-menu coins line shows it; the TimeCoins page "To use" and the Table page extras
read and write it. Prototype reset: add #coins=42 (any number) to any page URL. "Received" (reputation) is separate and unchanged.
Idempotent (marker tc-coins-sync). Run after menu/patch_coins_link.py, timecoins and table-extras patches.
"""
import os, glob, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JS = ('<script id="tc-coins-sync">(function(){var K="tc-coins",D=42;try{var m=/[#&]coins=(\\d+)/.exec(location.hash);if(m)localStorage.setItem(K,m[1])}catch(e){}'
      'window.tcCoinsGet=function(){try{var v=localStorage.getItem(K);return v===null?D:Math.max(0,parseInt(v,10)||0)}catch(e){return D}};'
      'function show(){var n=tcCoinsGet();document.querySelectorAll(".tch-coins").forEach(function(a){a.textContent="● "+n+" TimeCoins"})}'
      'window.tcCoinsSet=function(n){try{localStorage.setItem(K,String(n))}catch(e){}show()};'
      'if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",show);else show();'
      'addEventListener("pageshow",show);addEventListener("storage",function(e){if(e.key===K)show()});'
      'new MutationObserver(function(){var n="● "+tcCoinsGet()+" TimeCoins";document.querySelectorAll(".tch-coins").forEach(function(a){if(a.textContent!==n)a.textContent=n})}).observe(document.documentElement,{childList:true,subtree:true})'
      '})();</script>')
def rep(h, old, new, f):
    if h.count(old) != 1: sys.exit('%s: anchor %d %r' % (f, h.count(old), old[:70]))
    return h.replace(old, new)
n = 0
for f in glob.glob(os.path.join(ROOT, '**/*.html'), recursive=True):
    rel = os.path.relpath(f, ROOT).replace(os.sep, '/')
    if rel.startswith(('profile-options/', 'node_modules/', '.git/')): continue
    s = open(f, encoding='utf8', errors='surrogateescape').read()
    if 'class="tch-coins"' not in s and rel != 'timecoins/timecapsule-timecoins.html': continue
    if 'tc-coins-sync' in s: continue
    i = s.find('</head>')
    s = s[:i] + JS + s[i:] if i >= 0 else JS + s
    if rel == 'timecoins/timecapsule-timecoins.html':
        s = rep(s, '<span id="useN">640</span>', '<span id="useN">42</span>', rel)
        s = rep(s, 'let use=640,', 'let use=(window.tcCoinsGet?tcCoinsGet():42),', rel)
        s = rep(s, "use-=c;const r=", "use-=c;window.tcCoinsSet&&tcCoinsSet(use);const r=", rel)
    if rel == 'table-detail/timecapsule-table.html':
        s = rep(s, 'var tcCoins=42,', 'var tcCoins=(window.tcCoinsGet?tcCoinsGet():42),', rel)
        s = rep(s, 'document.querySelectorAll(".tch-coins").forEach(function(a){a.textContent="● "+tcCoins+" TimeCoins"})',
                   'window.tcCoinsSet?tcCoinsSet(tcCoins):document.querySelectorAll(".tch-coins").forEach(function(a){a.textContent="● "+tcCoins+" TimeCoins"})', rel)
    open(f, 'w', encoding='utf8', errors='surrogateescape').write(s); n += 1
print(n, 'files')
