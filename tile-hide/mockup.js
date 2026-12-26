// Mock-up only: swipe a tile away to hide it from your own screen; a small tab brings it back.
const {chromium}=require('playwright');const fs=require('fs');
const U='file:///home/user/timecapsule/live-table/timecapsule-live-table.html',OUT='/tmp/chk/';
const eye='<svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg>';
const css=`.tc-tabs{display:flex;gap:8px;flex-wrap:wrap;justify-content:center;margin:10px 0 0}
.tc-tab{display:inline-flex;align-items:center;gap:7px;padding:7px 12px 7px 10px;border-radius:999px;border:1px solid rgba(255,255,255,.16);background:rgba(255,255,255,.06);color:#DDE1F7;font:600 13px/1 Sora,system-ui,sans-serif}
.tc-tab.sp{border-color:#3DDC84;box-shadow:0 0 0 3px rgba(61,220,132,.18)}
.tc-tip{position:absolute;z-index:9;left:50%;transform:translateX(-50%);padding:9px 14px;border-radius:12px;background:#0E1430;color:#fff;font:500 13px/1.35 Sora,system-ui,sans-serif;box-shadow:0 8px 22px rgba(0,0,0,.45);white-space:nowrap}
.tc-hidebtn{position:absolute;z-index:5;right:8px;top:8px;display:inline-flex;align-items:center;gap:6px;padding:6px 10px;border-radius:9px;background:rgba(14,20,48,.85);color:#fff;font:600 12px/1 Sora,system-ui,sans-serif}`;
(async()=>{const b=await chromium.launch();
const open=async(vp)=>{const p=await b.newPage({viewport:vp,deviceScaleFactor:2});await p.goto(U);await p.waitForTimeout(2000);await p.addStyleTag({content:css});
 await p.evaluate(()=>{window.__hide=[];const r=renderStage;renderStage=function(){r();window.__paint&&window.__paint()}});return p};
const tabs=(p,list,sp)=>p.evaluate(([list,sp,eye])=>{window.__paint=()=>{document.querySelectorAll('#stage .tile').forEach(t=>{if(list.includes(t.dataset.n))t.remove()});
 let w=document.querySelector('.tc-tabs');if(!w){w=document.createElement('div');w.className='tc-tabs';document.getElementById('stage').after(w)}
 w.innerHTML=list.map(n=>`<span class="tc-tab${n===sp?' sp':''}">${eye}${n===ME?'You':n}</span>`).join('')};window.__paint()},[list,sp,eye]);
const crop=async(p,f)=>{const s=await p.$('.stagewrap');await s.screenshot({path:OUT+f})};
// phone 1: mid-swipe with the one-time tip
let p=await open({width:390,height:1150});
await p.evaluate(()=>{window.__paint=()=>{const t=[...document.querySelectorAll('#stage .tile')].find(x=>x.dataset.n===ME);t.style.transform='translateX(-46%) rotate(-3deg)';t.style.opacity='.55';
 if(!document.querySelector('.tc-tip')){const s=document.querySelector('.stagewrap');s.style.position='relative';const d=document.createElement('div');d.className='tc-tip';d.textContent='Swipe a picture away to hide it from your screen';d.style.top=(t.offsetTop-46)+'px';s.appendChild(d)}};window.__paint()});
await crop(p,'th-1.png');await p.close();
p=await open({width:390,height:1150});await tabs(p,['Gabriele'],null);await crop(p,'th-2.png');await p.close();
p=await open({width:390,height:1150});await tabs(p,['Gabriele','Omar'],'Omar');await crop(p,'th-3.png');await p.close();
// desktop: mark on hover
p=await open({width:1440,height:900});
await p.evaluate((eye)=>{window.__paint=()=>{const t=[...document.querySelectorAll('#stage .tile')].find(x=>x.dataset.n===ME);if(!t.querySelector('.tc-hidebtn')){const d=document.createElement('span');d.className='tc-hidebtn';d.innerHTML=eye+'Hide';t.appendChild(d)}};window.__paint()},eye.replace('<circle cx="12" cy="12" r="3"/>','<circle cx="12" cy="12" r="3"/><path d="M4 4l16 16"/>'));
await crop(p,'th-4.png');await p.close();
const b64=f=>'data:image/png;base64,'+fs.readFileSync(OUT+f).toString('base64');
const items=[['1 · Swipe a picture away','th-1.png',330],['2 · It becomes a small tab','th-2.png',330],['3 · Works for anyone; the tab lights up when they speak','th-3.png',330],['On a computer: a small mark when you point at a picture','th-4.png',760]];
p=await b.newPage({viewport:{width:800,height:600},deviceScaleFactor:2});
await p.setContent(`<body style="margin:0;background:#12163A;font-family:Sora,system-ui,sans-serif;color:#C9CEEA;padding:36px;display:inline-flex;gap:32px;align-items:flex-start">${items.map(([l,f,w])=>`<div style="width:${w}px"><div style="font-size:16px;line-height:1.35;margin:0 0 14px;min-height:44px">${l}</div><img src="${b64(f)}" style="width:${w}px;display:block;border-radius:12px"></div>`).join('')}</body>`);
await p.waitForTimeout(300);await (await p.$('body')).screenshot({path:'/mnt/project-files/tile-hide/swipe-to-hide-mockup.png'});
await b.close();})();
