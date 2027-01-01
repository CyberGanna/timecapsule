// Measures every two-chairs logo on every page against the rule: the chairs are 1.2437 x the
// size of "sitdown" high, and stand centred on the wordmark. Run from the repository root:
//   python3 -m http.server 8765 &   (the real app pages use /app/ paths)
//   git ls-files -m '*.html' | BASE=http://localhost:8765 node chairs-logo/check.js
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const files = require('fs').readFileSync(0, 'utf8').split('\n').filter(Boolean);
  const b = await chromium.launch();
  const seen = {};
  for (const [w, h] of [[1280, 800], [390, 780]]) {
    const ctx = await b.newContext({ viewport: { width: w, height: h } });
    for (const f of files) {
      const p = await ctx.newPage();
      try {
        await p.goto((process.env.BASE || 'file://' + path.resolve('.')) + '/' + f, { waitUntil: 'load', timeout: 20000 });
        await p.waitForTimeout(400);
        const rows = await p.evaluate(() => [...document.querySelectorAll('svg.sdc')].map(s => {
          let a = s.parentElement, t = null;
          while (a && !(t = a.querySelector('.sds'))) a = a.parentElement;
          const r = s.getBoundingClientRect(), fs = t ? parseFloat(getComputedStyle(t).fontSize) : 0;
          const tr = t ? t.getBoundingClientRect() : null;
          const sel = (s.parentElement.className || s.parentElement.tagName) + '';
          const i = t && t.querySelector('i'), bb = t && t.querySelector('b');
          return { sel, mw: r.width, mh: r.height, fs, shown: r.width > 0, tshown: !!tr && tr.width > 0,
            dy: tr && tr.width ? (r.top + r.height / 2) - (tr.top + tr.height / 2) : null,
            gap: tr && tr.width ? tr.left - r.right : null,
            wi: i && bb ? i.getBoundingClientRect().width / bb.getBoundingClientRect().width : null };
        }));
        for (const r of rows) {
          if (!r.shown) continue;
          const want = 1.2437 * r.fs, bad = Math.abs(r.mh - want) > 0.6 || (r.dy !== null && Math.abs(r.dy) > 1);
          const k = [w, r.sel, r.fs, r.mw.toFixed(1), r.mh.toFixed(1), 'want ' + want.toFixed(1), 'dy ' + (r.dy === null ? '-' : r.dy.toFixed(1)), 'gap ' + (r.gap === null ? '-' : r.gap.toFixed(1)), bad ? 'BAD' : 'ok'].join(' | ');
          (seen[k] = seen[k] || []).push(f);
        }
      } catch (e) { console.log('ERR', f, String(e).slice(0, 80)); }
      await p.close();
    }
    await ctx.close();
  }
  for (const k of Object.keys(seen).sort()) console.log(k, ' x' + seen[k].length, seen[k].slice(0, 3).join(', '));
  await b.close();
})();
