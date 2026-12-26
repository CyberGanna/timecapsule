// Mock-up only: the proposed one rule for toggles, filters and menus, drawn on My conversations and People (phone).
const {chromium,devices}=require('playwright');const path=require('path');
const CHEV="url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 12 12' fill='none' stroke='%239AA3CF' stroke-width='1.6'%3E%3Cpath d='M2 4l4 4 4-4'/%3E%3C/svg%3E\")";
const SVG='<svg viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.6" style="width:12px;height:12px;flex:none"><path d="M2 4l4 4 4-4"/></svg>';
const QCSS=`.q{display:inline-flex!important;align-items:center;gap:6px;color:#9AA3CF!important;font-size:15px!important;font-weight:400!important;white-space:nowrap;flex:none}.qrow{display:flex;gap:24px;margin:14px 0 4px}`;
const HIDE=`.e-chip{display:none!important}[hidden]{display:none!important}`;
const SETS=[
 ['myconversations','My conversations, today',HIDE,()=>{}],
 ['myconversations','My conversations, with the rule',HIDE+QCSS+`.roles{display:none!important}.dcnt{display:flex!important;align-items:center;justify-content:space-between}`,
   (svg)=>{const c=document.getElementById('dcnt');c.innerHTML='<span>'+c.innerHTML+'</span><span class="q">All'+svg+'</span>'}],
 ['people','People, today',HIDE,()=>{}],
 ['people','People, with the rule',HIDE+QCSS+`.sels{display:none!important}`,
   (svg)=>{const s=document.querySelector('.sels');s.insertAdjacentHTML('afterend','<div class="qrow">'+[...s.querySelectorAll('select')].map(x=>'<span class="q">'+x.selectedOptions[0].textContent+svg+'</span>').join('')+'</div>')}],
 ['chats','Chats, today',HIDE,()=>{}],
 ['chats','Chats, with the rule',HIDE+`.filters button{border-radius:10px!important;background:none!important;color:#EEF1FF!important;border:1px solid #3A4175!important;font-weight:500}
   .filters button[aria-pressed=true]{background:#EEF1FF!important;color:#1B2144!important;border-color:#EEF1FF!important}`,()=>{}],
 ['discussions','Conversations, today',HIDE,()=>{scrollTo(0,150)}],
 ['discussions','Conversations, with the rule',HIDE+QCSS+`.sort{display:none!important}.cntrow{display:flex!important;align-items:center;justify-content:space-between}`,
   (svg)=>{document.querySelector('.cntrow').insertAdjacentHTML('beforeend','<span class="q">Recent'+svg+'</span>');scrollTo(0,150)}],
];
(async()=>{const b=await chromium.launch();const c=await b.newContext({...devices['iPhone 13'],deviceScaleFactor:2});const shots=[];
for(const [pg,label,css,fn] of SETS){const p=await c.newPage();await p.goto('file://'+path.resolve(__dirname,'../help/live-pages/'+pg+'.html'));await p.waitForTimeout(1400);
 await p.addStyleTag({content:css});await p.evaluate(fn,SVG);await p.waitForTimeout(300);
 shots.push([label,(await p.screenshot({clip:{x:0,y:0,width:390,height:470}})).toString('base64')]);await p.close()}
const p=await (await b.newContext({deviceScaleFactor:1})).newPage();
await p.setContent(`<body style="margin:0;background:#12162F;font-family:system-ui,sans-serif"><div style="display:grid;grid-template-columns:repeat(4,max-content);gap:36px;padding:36px;width:max-content">${shots.map(([n,d])=>`<div><div style="color:#EEF1FF;font-size:26px;font-weight:600;margin:0 0 16px 4px">${n}</div><img src="data:image/png;base64,${d}" style="width:468px;border-radius:26px;display:block"></div>`).join('')}</div></body>`);
await p.waitForTimeout(300);await (await p.$('body>div')).screenshot({path:path.join(__dirname,'one-rule-mockup.png')});await b.close()})();
