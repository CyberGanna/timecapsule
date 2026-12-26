const {chromium}=require('playwright');const fs=require('fs');
const img=k=>'data:image/png;base64,'+fs.readFileSync(`/tmp/jc/v${k}.png`).toString('base64');
const rows=[['0','Today','The space under the host line is empty. Free chairs are faint grey circles.'],
['A','A · Who is speaking','A line in the empty space names the person speaking, with moving sound bars. The same face gets a green ring in the row. Free chairs turn teal with a plus, and the first one glows softly.'],
['B','B · Faces first','The faces grow and move up into the space, host largest, like the live cards on the phone. Free chairs sit right next to them in teal. One line says who is speaking and how many chairs are left.'],
['C','C · Life at the table','Two quiet lines: who just pulled up a chair, and how many are listening in. Your own face waits faintly in the first free chair, with "A chair is waiting for you".']];
const html=`<body style="margin:0;background:#1B2144;font-family:Sora,system-ui,sans-serif;color:#EEF1FF;padding:36px 40px 20px;width:1168px">
<div style="font-size:26px;font-weight:600">Big cards on the Tables page: three ways to bring them alive</div>
<div style="font-size:14.5px;color:#A9B0D6;margin:8px 0 6px">Mock-up only. In every option "chairs left" is teal and "Go back in" becomes a full teal button.</div>
${rows.map(r=>`<div style="margin-top:34px"><div style="font-size:20px;font-weight:600;color:${r[0]=='0'?'#A9B0D6':'#17C3C8'}">${r[1]}</div><div style="font-size:14.5px;color:#C9CFF0;margin:6px 0 10px;max-width:900px;line-height:1.5">${r[2]}</div><img src="${img(r[0])}" style="width:1168px;display:block;margin-left:-14px"></div>`).join('')}</body>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1248,height:800},deviceScaleFactor:2});await p.setContent(html);await p.waitForTimeout(800);await p.screenshot({path:'/mnt/project-files/join-card-dynamic/big-cards-options.png',fullPage:true});await b.close()})();
