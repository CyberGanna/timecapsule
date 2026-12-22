// Takes the two pictures of real Conversations cards used in steps 2 and 3 of "How it works"
// on the home page: the big card and a piece of the page with small cards.
//   node landing-123/shoot.js     (then python3 landing-123/patch.py)
// Run again whenever the Conversations cards change.
const { chromium } = require('playwright');
const path = require('path');
const root = path.dirname(__dirname);
const BIGW = +process.env.BIGW || 570;
(async () => {
  const b = await chromium.launch();
  const url = 'file://' + path.join(root, 'help/live-pages/discussions.html');
  // the big card, in its stacked layout, with a two-line summary so it fits the step picture,
  // and without its quote (Gabriele, 2026-12-22)
  let p = await b.newPage({ viewport: { width: BIGW, height: 1000 }, deviceScaleFactor: 2 });
  await p.goto(url);
  await p.waitForSelector('a.feat');
  await p.waitForTimeout(3000);
  await p.addStyleTag({ content: '[hidden]{display:none!important}a.feat{box-shadow:none!important;border-radius:0!important}a.feat .sum{-webkit-line-clamp:2!important}a.feat blockquote,a.feat cite{display:none!important}' });
  let e = await p.$('a.feat');
  await e.screenshot({ path: path.join(__dirname, 'big-card.jpg'), type: 'jpeg', quality: 80 });
  console.log('big-card', await e.boundingBox());
  await p.close();
  // three small cards across, and the top of the next row
  p = await b.newPage({ viewport: { width: 1260, height: 2400 }, deviceScaleFactor: 2 });
  await p.goto(url);
  await p.waitForSelector('.grid a.card');
  await p.addStyleTag({ content: '[hidden]{display:none!important}' });
  await p.evaluate(() => document.querySelectorAll('img[loading]').forEach(i => i.loading = 'eager'));
  await p.waitForTimeout(4000);
  const r = await p.evaluate(() => {
    const c = [...document.querySelectorAll('.grid a.card')].slice(0, 3).map(a => a.getBoundingClientRect());
    return { x: c[0].x, y: c[0].y + scrollY, w: c[2].right - c[0].x, h: c[0].height };
  });
  const m = 18, w = r.w + 2 * m, h = Math.round(w * 272 / 334);
  await p.screenshot({ path: path.join(__dirname, 'small-cards.jpg'), type: 'jpeg', quality: 78, fullPage: true,
    clip: { x: r.x - m, y: r.y - m, width: w, height: h } });
  console.log('small-cards', r, w, h);
  await b.close();
})();
// The patch embeds both pictures as they are; to keep the page light, scale big-card.jpg to
// 1000 px wide and small-cards.jpg to 1240 px wide before running it.
