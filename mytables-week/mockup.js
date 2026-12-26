// Mock-up only: draws a week strip (A) and a month grid (B) on the real My tables page and puts them side by side.
const {chromium,devices}=require('playwright');const path=require('path');
const PAGE='file://'+path.resolve(__dirname,'../help/live-pages/mytables.html');
const CSS=`.e-chip,.proto,[class*=proto]{display:none!important}
.mw{margin:14px 0 2px;font-family:inherit}
.mw-week{display:grid;grid-template-columns:repeat(7,1fr);gap:2px}
.mw-d{display:flex;flex-direction:column;align-items:center;gap:5px;padding:6px 0 8px;border-radius:12px;color:#9AA3CF}
.mw-d small{font-size:11.5px;letter-spacing:.04em}
.mw-d b{font-size:16px;font-weight:500;color:#EEF1FF;width:34px;height:34px;display:grid;place-items:center;border-radius:50%}
.mw-d.today b{background:#EEF1FF;color:#1B2144;font-weight:600}
.mw-d i{display:flex;gap:3px;height:5px}.mw-d i u{width:5px;height:5px;border-radius:50%;background:#17C3C8}
.mw-d.none b{color:#7F88B8}
.mw-h{display:flex;justify-content:space-between;align-items:center;margin:2px 2px 8px;color:#EEF1FF;font-size:15px;font-weight:500}.mw-h span{color:#9AA3CF;font-size:18px;letter-spacing:14px}
.mw-m{display:grid;grid-template-columns:repeat(7,1fr);row-gap:2px}
.mw-m small{text-align:center;font-size:11px;color:#7F88B8;padding-bottom:4px}
.mw-m .c{display:flex;flex-direction:column;align-items:center;gap:2px;height:40px;color:#7F88B8;font-size:14px}
.mw-m .c b{font-weight:400;width:28px;height:28px;display:grid;place-items:center;border-radius:50%}
.mw-m .c.has b{color:#EEF1FF}.mw-m .c.today b{background:#EEF1FF;color:#1B2144;font-weight:600}
.mw-m .c i{display:flex;gap:3px;height:4px}.mw-m .c i u{width:4px;height:4px;border-radius:50%;background:#17C3C8}`;
const CALM=`.bar{display:flex!important;align-items:flex-end;justify-content:space-between;border-bottom:1px solid #2F3667;margin-bottom:0!important;padding:0!important;gap:0!important}
.bar .roles{display:none!important}
.bar .tabs{display:flex;gap:26px;background:none!important;border:0!important;padding:0!important}
.bar .tab{background:none!important;border:0!important;border-radius:0!important;box-shadow:none!important;padding:10px 0 11px!important;margin:0 0 -1px!important;color:#9AA3CF!important;border-bottom:2px solid transparent!important;font-size:16px!important;height:auto!important;min-height:0!important}
.bar .tab b{color:inherit!important;font-weight:500!important}.bar .tab span{color:#7F88B8!important;background:none!important;margin-left:6px;font-size:13px}
.bar .tab[aria-pressed=true]{color:#EEF1FF!important;border-bottom-color:#EEF1FF!important}
.bar .tab .todo{position:static!important;display:inline-block;width:7px;height:7px;margin:0 0 8px 4px;border:0!important}
.mw-all{color:#9AA3CF;font-size:14.5px;padding:10px 0 12px;display:flex;align-items:center;gap:6px}.mw-all svg{width:12px;height:12px}
.mw{margin-top:10px!important}`;
const week=()=>{const d=[['SAT',26,2],['SUN',27,1],['MON',28,1],['TUE',29,1],['WED',30,0],['THU',31,0],['FRI',1,0]];
 return '<div class="mw"><div class="mw-week">'+d.map((x,i)=>`<div class="mw-d${i==0?' today':''}${x[2]?'':' none'}"><small>${x[0]}</small><b>${x[1]}</b><i>${'<u></u>'.repeat(x[2])}</i></div>`).join('')+'</div></div>'};
const month=()=>{const n={26:2,27:1,28:1,29:1};let h='<div class="mw"><div class="mw-h">December 2026<span>‹›</span></div><div class="mw-m">'+['M','T','W','T','F','S','S'].map(x=>`<small>${x}</small>`).join('');
 h+='<div class="c"></div>';for(let i=1;i<=31;i++)h+=`<div class="c${n[i]?' has':''}${i==26?' today':''}"><b>${i}</b><i>${'<u></u>'.repeat(n[i]||0)}</i></div>`;return h+'</div></div>'};
(async()=>{const b=await chromium.launch();const c=await b.newContext({...devices['iPhone 13'],deviceScaleFactor:2});const shots=[];
const SETS=process.argv[2]=='calm'?[['week',week()],['calm',week()]]:[['today',''],['week',week()],['month',month()]];
for(const [name,html] of SETS){const p=await c.newPage();await p.goto(PAGE);await p.waitForTimeout(1500);
 await p.addStyleTag({content:CSS+(name=='calm'?CALM:'')});
 if(name=='calm')await p.evaluate(()=>{document.querySelector('.bar').insertAdjacentHTML('beforeend','<span class="mw-all">All<svg viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M2 4l4 4 4-4"/></svg></span>')});
 await p.evaluate(h=>{document.querySelectorAll('*').forEach(e=>{if(e.children.length<4&&/^\s*Regular\s*New user\s*$/.test(e.textContent))e.style.display='none'});
  if(h){const s=document.querySelector('section.sec');s.insertAdjacentHTML('beforebegin',h)}},html);
 await p.waitForTimeout(300);const buf=await p.screenshot();shots.push([name,buf.toString('base64')]);await p.close()}
const lab={today:'Today',week:process.argv[2]=='calm'?'Week strip, toggles as now':'A · Week strip',month:'B · Month',calm:'Week strip, calmer'};
const p=await (await b.newContext({deviceScaleFactor:1})).newPage();
await p.setContent(`<body style="margin:0;background:#12162F;font-family:system-ui,sans-serif"><div style="display:flex;gap:36px;padding:36px;width:max-content">${shots.map(([n,d])=>`<div><div style="color:#EEF1FF;font-size:30px;font-weight:600;margin:0 0 18px 4px">${lab[n]}</div><img src="data:image/png;base64,${d}" style="width:585px;border-radius:28px;display:block"></div>`).join('')}</div></body>`);
await p.waitForTimeout(300);const el=await p.$('body>div');await el.screenshot({path:path.join(__dirname,process.argv[2]=='calm'?'my-tables-week-calmer.png':'my-tables-calendar-mockup.png')});await b.close()})();
