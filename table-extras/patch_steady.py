"""Table page extras stepper (Gabriele 2026-12-24: "Make the - and + box bigger and when I click on them on
mobile keep it fixed. It keeps jumping now.").
- The − and + buttons are 48 x 44 px (were 32 x 30), the number is larger.
- A tap on − or + now redraws only the stepper itself. Before, it redrew the whole page and put the scroll
  position back, which made the screen jump on phones.
Covers the chairs stepper and the time stepper. Run after patch_free8.py. Idempotent (marker tc-xsteady)."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = os.path.join(ROOT, 'table-detail/timecapsule-table.html')
def rep(h, old, new):
    if h.count(old) != 1: sys.exit('anchor %d: %r' % (h.count(old), old[:80]))
    return h.replace(old, new)
h = open(F, encoding='utf8').read()
if 'tc-xsteady' in h: print('already applied'); sys.exit()
h = rep(h, '''if(b.dataset.xt){tcM+= +b.dataset.xt;var y1=scrollY;render();scrollTo(0,y1);var g=document.querySelector('.tcst [data-xt="'+b.dataset.xt+'"]:not([disabled])');if(g)g.focus();return}if(b.dataset.xs){tcN+= +b.dataset.xs;var y0=scrollY;render();scrollTo(0,y0);var f=document.querySelector('.tcst [data-xs="'+b.dataset.xs+'"]:not([disabled])');if(f)f.focus();return}''',
 '''/*tc-xsteady: redraw only the stepper, so the page does not move*/if(b.dataset.xt||b.dataset.xs){var kk=b.dataset.xt?"time":"chairs",at=b.dataset.xt?'data-xt="'+b.dataset.xt+'"':'data-xs="'+b.dataset.xs+'"';if(b.dataset.xt)tcM+= +b.dataset.xt;else tcN+= +b.dataset.xs;var bx=b.closest(".tcxc");if(bx){var pa=bx.parentNode;bx.outerHTML=tcX(kk,t);var nb=pa.querySelector('.tcst ['+at+']:not([disabled])');if(nb){try{nb.focus({preventScroll:true})}catch(x){}}}else{var y1=scrollY;render();scrollTo(0,y1)}return}''')
h = rep(h, '<style id="tc-extras-css">', '<style id="tc-extras-css">.facts2 .tcxc .tcst{border-radius:12px}.facts2 .tcxc .tcst button{min-height:44px!important;width:48px!important;font-size:21px!important;touch-action:manipulation}.facts2 .tcxc .tcst b{min-width:40px!important;font-size:17px}.facts2 .tcx2 .tcrow{min-height:46px}')
open(F, 'w', encoding='utf8').write(h); print('done')
