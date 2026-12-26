const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:2100,height:1000},deviceScaleFactor:2});
await p.goto('file:///tmp/hs/mock.html');await p.waitForTimeout(1500);await p.evaluate(()=>document.fonts.ready);
for(const [id,n] of [['A','option-a-three-steps'],['B','option-b-one-question-per-screen'],['C','option-c-one-short-screen']]){await p.locator('#'+id).screenshot({path:'/mnt/project-files/host-steps/'+n+'.png'});}
await b.close()})();
