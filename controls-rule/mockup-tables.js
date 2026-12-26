// Mock-up only: the Tables page today and with the controls rule (phone: tabs as buttons; desktop: topic dropdown as a quiet menu).
const {chromium,devices}=require('playwright');const path=require('path');
const PAGE='file://'+path.resolve(__dirname,'../help/live-pages/agenda.html');
const SVG='<svg viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.6" style="width:12px;height:12px;flex:none"><path d="M2 4l4 4 4-4"/></svg>';
const HIDE='.e-chip{display:none!important}[hidden]{display:none!important}';
const BTN=`html body #days{gap:6px!important;border:0!important}html body #days .day{border:1px solid #3A4175!important;border-radius:10px!important;padding:8px 13px!important;background:none!important;color:#EEF1FF!important;margin:0!important;height:auto!important}
html body #days .day::after,html body #days .day::before{display:none!important}html body #days .day b{font-weight:500!important;color:inherit!important}
html body #days .day[aria-pressed=true]{background:#EEF1FF!important;border-color:#EEF1FF!important;color:#1B2144!important}html body #days .day .cnt{color:#9AA3CF!important;background:none!important}`;
const Q=`.sels select{display:none!important}.q{display:inline-flex;align-items:center;gap:6px;color:#9AA3CF;font-size:15px;white-space:nowrap}`;
(async()=>{const b=await chromium.launch();const shots=[];
const ph=await b.newContext({...devices['iPhone 13'],deviceScaleFactor:2});
for(const [label,css] of [['Phone, today',HIDE],['Phone, tabs as buttons',HIDE+BTN]]){const p=await ph.newPage();await p.goto(PAGE);await p.waitForTimeout(1500);await p.addStyleTag({content:css});await p.waitForTimeout(300);
 shots.push([label,(await p.screenshot({clip:{x:0,y:0,width:390,height:470}})).toString('base64'),390])}
const dk=await b.newContext({viewport:{width:1280,height:800},deviceScaleFactor:1.5});
for(const [label,css,fn] of [['Desktop, today',HIDE,()=>{}],['Desktop, with the rule',HIDE+Q,(svg)=>{document.querySelector('.sels').insertAdjacentHTML('beforeend','<span class="q">All topics'+svg+'</span>')}]]){const p=await dk.newPage();await p.goto(PAGE);await p.waitForTimeout(1500);await p.addStyleTag({content:css});await p.evaluate(fn,SVG);await p.waitForTimeout(300);
 shots.push([label,(await p.screenshot({clip:{x:0,y:60,width:1280,height:360}})).toString('base64'),1280])}
const p=await (await b.newContext({deviceScaleFactor:1})).newPage();
const cell=([n,d,w])=>`<div><div style="color:#EEF1FF;font-size:26px;font-weight:600;margin:0 0 14px 4px">${n}</div><img src="data:image/png;base64,${d}" style="width:${w==390?546:1128}px;border-radius:22px;display:block"></div>`;
await p.setContent(`<body style="margin:0;background:#12162F;font-family:system-ui,sans-serif"><div style="padding:36px;width:max-content;display:grid;gap:36px"><div style="display:flex;gap:36px">${shots.slice(0,2).map(cell).join('')}</div>${shots.slice(2).map(cell).join('')}</div></body>`);
await p.waitForTimeout(300);await (await p.$('body>div')).screenshot({path:path.join(__dirname,'tables-with-rule.png')});await b.close()})();
