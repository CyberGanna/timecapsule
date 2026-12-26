// Mock-up only, computer: point at a picture -> "Hide" mark; click -> picture becomes a small tab under the video.
const {chromium}=require('playwright');const fs=require('fs');
const U='file:///home/user/timecapsule/live-table/timecapsule-live-table.html',OUT='/tmp/chk/';
const eye=(slash)=>`<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>${slash?'<path d="M4 4l16 16"/>':''}</svg>`;
const css=`.tc-tabs{display:flex;gap:10px;justify-content:center;margin:14px 0 0}
.tc-tab{display:inline-flex;align-items:center;gap:8px;padding:9px 16px 9px 13px;border-radius:999px;border:1px solid rgba(255,255,255,.18);background:rgba(255,255,255,.07);color:#DDE1F7;font:600 14px/1 Sora,system-ui,sans-serif}
.tc-tab.sp{border-color:#3DDC84;box-shadow:0 0 0 3px rgba(61,220,132,.18)}
.tc-hidebtn{position:absolute;z-index:5;right:10px;top:10px;display:inline-flex;align-items:center;gap:7px;padding:8px 13px;border-radius:10px;background:rgba(14,20,48,.9);color:#fff;font:600 14px/1 Sora,system-ui,sans-serif;box-shadow:0 0 0 1px rgba(255,255,255,.18)}
.tc-cur{position:absolute;z-index:6;right:34px;top:30px;width:22px;height:22px}`;
const cur='<svg class="tc-cur" viewBox="0 0 24 24"><path d="M5 3l14 8-6 1.5L10 19z" fill="#fff" stroke="#0E1430" stroke-width="1.5" stroke-linejoin="round"/></svg>';
(async()=>{const b=await chromium.launch();
const open=async()=>{const p=await b.newPage({viewport:{width:1100,height:820},deviceScaleFactor:2});await p.goto(U);await p.waitForTimeout(2000);await p.addStyleTag({content:css});
 await p.evaluate(()=>{const r=renderStage;renderStage=function(){r();window.__paint&&window.__paint()}});return p};
const crop=async(p,f)=>{await (await p.$('.stagewrap')).screenshot({path:OUT+f})};
let p=await open();
await p.evaluate(([eye,cur])=>{window.__paint=()=>{const t=[...document.querySelectorAll('#stage .tile')].find(x=>x.dataset.n===ME);if(!t.querySelector('.tc-hidebtn')){t.insertAdjacentHTML('beforeend','<span class="tc-hidebtn">'+eye+'Hide</span>'+cur)}};window.__paint()},[eye(true),cur]);
await crop(p,'td-1.png');await p.close();
p=await open();
await p.evaluate((eye)=>{window.__paint=()=>{document.querySelectorAll('#stage .tile').forEach(t=>{if(t.dataset.n===ME)t.remove()});let w=document.querySelector('.tc-tabs');if(!w){w=document.createElement('div');w.className='tc-tabs';document.querySelector('.ctrl').after(w)}w.innerHTML='<span class="tc-tab">'+eye+'You</span>'};window.__paint()},eye(false));
await crop(p,'td-2.png');await p.close();
const b64=f=>'data:image/png;base64,'+fs.readFileSync(OUT+f).toString('base64');
p=await b.newPage({viewport:{width:800,height:600},deviceScaleFactor:2});
await p.setContent(`<body style="margin:0;background:#12163A;font-family:Sora,system-ui,sans-serif;color:#C9CEEA;padding:36px;display:inline-block">${[['1 · Point at a picture: a "Hide" mark appears in its corner','td-1.png'],['2 · Click it: the picture becomes a small tab under the buttons. Click the tab to bring it back.','td-2.png']].map(([l,f])=>`<div style="margin:0 0 34px"><div style="font-size:19px;margin:0 0 14px">${l}</div><img src="${b64(f)}" style="width:860px;display:block;border-radius:14px"></div>`).join('')}</body>`);
await p.waitForTimeout(300);await (await p.$('body')).screenshot({path:'/mnt/project-files/tile-hide/hide-on-computer-mockup.png'});
await b.close();})();
