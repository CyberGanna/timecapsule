const {chromium}=require('playwright');
(async()=>{
const b=await chromium.launch();
for(const v of ['A','B']){
const p=await b.newPage({viewport:{width:1440,height:900},deviceScaleFactor:2});
await p.goto('file:///mnt/project-files/help/live-pages/agenda.html');
await p.waitForTimeout(2500);
await p.evaluate(()=>{[...document.querySelectorAll('button.jbtn')].filter(x=>x.offsetParent)[0].click()});
await p.waitForTimeout(1500);
await p.evaluate((v)=>{
 const jc=document.querySelector('#sheet .jc'), free=jc.querySelector('.jc-free');
 const cs=getComputedStyle(free);
 const d=document.createElement('div');
 if(v==='A'){
  d.style.cssText=`margin-top:18px;padding-top:16px;border-top:1px solid var(--line,#3A4175);font-size:${cs.fontSize};line-height:1.6;color:${cs.color};text-align:center`;
  d.textContent='Listen with curiosity. Make room for others. Disagreement is welcome.';
 }else{
  d.style.cssText=`margin-top:18px;padding-top:16px;border-top:1px solid var(--line,#3A4175);font-size:${cs.fontSize};line-height:1.9;color:${cs.color}`;
  const dot='<span style="display:inline-block;width:6px;height:6px;border-radius:50%;background:#19C3C3;margin-right:10px;position:relative;top:-2px"></span>';
  d.innerHTML=['Listen with curiosity.','Make room for others.','Disagreement is welcome.'].map(t=>'<div>'+dot+t+'</div>').join('');
 }
 jc.appendChild(d);
},v);
await p.waitForTimeout(300);
await (await p.$('#sheet')).screenshot({path:`join-${v}.png`});
await p.close();}
await b.close();})();
