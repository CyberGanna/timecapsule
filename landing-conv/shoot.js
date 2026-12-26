// Takes the two pictures of the big Conversations card for the home page.
//   node landing-conv/shoot.js     (then python3 landing-conv/patch.py)
const { chromium } = require('playwright');
const path = require('path');
const root = path.dirname(__dirname);
(async () => {
  const b = await chromium.launch();
  for (const [name, w, h] of [['card-desk', 1260, 1000], ['card-phone', 420, 1200]]) {
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 2 });
    await p.goto('file://' + path.join(root, 'help/live-pages/discussions.html'));
    await p.waitForSelector('a.feat');
    await p.waitForTimeout(3000);
    await p.addStyleTag({ content: 'a.feat{box-shadow:none!important;border-radius:0!important}' });
    const e = await p.$('a.feat');
    await e.screenshot({ path: path.join(__dirname, name + '.jpg'), type: 'jpeg', quality: 84 });
    console.log(name, await e.boundingBox());
  }
  await b.close();
})();
