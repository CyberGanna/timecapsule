/* tc-2step: two-step sign-up, 5 welcome TimeCoins, and "Who else is on your wavelength?" after the first table.
   Replaces the name, topics and done screens of the page; the book, film and city screens are reused
   as sub-screens of #fill. State is kept per browser: tc-ob (answers), tc-coins (balance to use). */
const LSG=k=>{try{return localStorage.getItem(k)}catch(e){return null}},LSS=(k,v)=>{try{localStorage.setItem(k,v)}catch(e){}},LSD=k=>{try{localStorage.removeItem(k)}catch(e){}};
const PAY={book:2,film:2,photo:1};
let OB={paid:{}};

/* the same 15 topics as the tables */
const MOVE={Climate:"Science",Design:"Craft",Memoir:"Books & Films",Repair:"Craft"};
for(const k in TOPICS)delete TOPICS[k];
Object.assign(TOPICS,{Philosophy:"#F29BD0",Religion:"#B99BFF",Home:"#5FE0DE",Craft:"#FF9478",Energy:"#6CB8FF",Travel:"#D9E35F",Science:"#8BE38B",History:"#E8B577",Society:"#FFD166",Wellbeing:"#9BE7C4","Books & Films":"#FFA8A8","Work & Tech":"#A9B8D9",Languages:"#E8E4D8",Art:"#FF6F91",Music:"#9FA8FF"});
[...BOOKS,...FILMS].forEach(b=>{b.tp=[...new Set(b.tp.map(t=>MOVE[t]||t))]});

/* sample tables, the same ones as on the Tables page: min = minutes from now, day+h = later this week */
const TBL=[
 {id:16,title:"Who owns the past? Museums and stolen objects",theme:"History",host:"Omar",country:"Egypt",live:33,seats:8,people:["Omar","Sofia","David","Mia","Kofi"]},
 {id:3,title:"Home batteries: are they worth it yet?",theme:"Energy",host:"Jonas",country:"United States",live:8,seats:6,people:["Jonas","Elif","Marco"]},
 {id:18,title:"What makes a good question?",theme:"Science",host:"Sofia",country:"Italy",live:5,seats:8,people:["Sofia","Priya","Marco"]},
 {id:19,title:"Learning a craft as an adult",theme:"Craft",host:"Ana",country:"Spain",min:10,seats:6,people:["Ana","Jonas","Lena"]},
 {id:14,title:"Does travel still change us?",theme:"Travel",host:"Priya",country:"India",min:20,seats:8,people:["Priya","Lena","Jonas","Mia"]},
 {id:20,title:"Is happiness a skill?",theme:"Philosophy",host:"Mia",country:"France",min:30,seats:8,people:["Mia","Kofi","Elif","Omar","Yuki"]},
 {id:15,title:"Can we be good without God? A conversation for believers, doubters and everyone in between",theme:"Religion",host:"Elif",country:"Turkey",min:45,seats:6,people:["Elif","Omar","Ana"]},
 {id:9,title:"Small homes, big lives",theme:"Home",host:"Yuki",country:"Japan",day:1,h:[19,0],seats:8,people:["Yuki","Sofia"]},
 {id:30,title:"Can we still disagree without hating each other?",theme:"Society",host:"Lena",country:"Germany",day:1,h:[20,0],seats:8,people:["Lena","Omar","Priya"]},
 {id:31,title:"Rest is not laziness",theme:"Wellbeing",host:"Yuki",country:"Japan",day:2,h:[9,0],seats:6,people:["Yuki","Mia"]},
 {id:32,title:"The book that changed your mind",theme:"Books & Films",host:"Sofia",country:"Italy",day:2,h:[19,30],seats:8,people:["Sofia","David","Elif","Tom"]},
 {id:34,title:"Slow Italian for beginners",theme:"Languages",host:"Marco",country:"Italy",day:3,h:[10,0],seats:6,people:["Marco","Ana","Yuki"]},
 {id:33,title:"Will AI change what work means?",theme:"Work & Tech",host:"Jonas",country:"United States",day:3,h:[18,30],seats:8,people:["Jonas","Kofi"]},
 {id:35,title:"Why do we keep making art?",theme:"Art",host:"Mia",country:"France",day:4,h:[19,0],seats:8,people:["Mia","Gabriele"]},
 {id:36,title:"Songs that carry a place",theme:"Music",host:"Kofi",country:"Ghana",day:5,h:[20,0],seats:8,people:["Kofi","Sofia","Omar"]}];
const TABLES_URL="../help/live-pages/agenda.html",PROFILE_URL="../profile/timecapsule-profile-v2.html#new&me";
function startOf(t){if(t.live)return null;const d=new Date();if(t.min)return new Date(Math.ceil((+d+t.min*6e4)/3e5)*3e5);d.setDate(d.getDate()+t.day);d.setHours(t.h[0],t.h[1],0,0);return d}
function whenOf(t){if(t.live)return '<span class="live">LIVE</span>';if(t.min)return `In ${Math.round((startOf(t)-Date.now())/6e4)} min`;const d=startOf(t),hm=d.toTimeString().slice(0,5);return (t.day===1?"Tomorrow":d.toLocaleDateString("en-GB",{weekday:"long"}))+" · "+hm}
function linkOf(t){const at=startOf(t),d={id:t.id,title:t.title,theme:t.theme,host:t.host,country:t.country,seats:t.seats,people:t.people,talk:null,live:t.live||0,at:at?+at:0,pic:null,in:0};
 return "../table-detail/timecapsule-table.html#"+(t.live?"live&":"")+"tbd="+btoa(unescape(encodeURIComponent(JSON.stringify(d)))).replace(/\+/g,"-").replace(/\//g,"_").replace(/=+$/,"")}
/* "View" opens the table right there, on the welcome screen (Gabriele 2026-12-24: the table's own page is too much
   to learn for someone who has just arrived): who is there, what happens, and one thing to do.
   A chair saved here is kept in tc-saved; the Tables page reads it (new-user-tips/tables.js) */
const FACE={Gabriele:"1500648767791-00dcc994a43e",Lena:"1508214751196-bcfd4ca60f91",Tom:"1506277886164-e25aa3f4ef7f",Ana:"1531123897727-8f129e1688ce",Sofia:"1580489944761-15a19d654956",Marco:"1547425260-76bcadfb4f2c",Jonas:"1463453091185-61582044d556",Yuki:"1534528741775-53994a69daeb",Kofi:"1566492031773-4f4e44671857",Mia:"1520813792240-56fc4a3765a7",Elif:"1531746020798-e6953c6e8e04",David:"1542909168-82c3e7fdca5c",Omar:"1758874574397-e56dfcfc116d",Priya:"1767607740661-05e668190cdc"};
const savedIds=()=>{try{return JSON.parse(LSG("tc-saved"))||[]}catch(e){return []}};
const listenOf=t=>"../live-table/timecapsule-live-table.html#listen&"+linkOf(t).split("#live&")[1];
function moreOf(t){const o=t.people.filter(p=>p!==t.host),n=o.length>2?o.slice(0,o.length===3?3:2):o,left=o.length-n.length,
  names=left?n.join(", ")+` and ${left} others`:n.length>1?n.slice(0,-1).join(", ")+" and "+n[n.length-1]:n[0],one=o.length===1;
 return `<div class="ppl"><span class="fc" aria-hidden="true">${t.people.map(p=>`<i>${p[0]}<img src="https://images.unsplash.com/photo-${FACE[p]}?w=96&h=96&fit=crop&crop=faces&q=80&auto=format" alt="" loading="lazy" onerror="this.remove()"></i>`).join("")}</span><p><strong>${t.host}</strong> hosts from ${t.country.replace(/^United/,"the United")}. ${names} ${t.live?one?"is there":"are there":one?"is coming":"are coming"}.</p></div>
 <p>${t.live?`They have been talking for ${t.live} minutes. You can just listen, and join when you feel like talking.`:"You meet on video and talk for about an hour."}</p>
 <div class="do">${doOf(t)}</div>
 <p class="s">Tables are filmed. When the conversation ends, the people at the table decide whether to preserve it.</p>`}
function doOf(t){return t.live?`<a class="b" href="${listenOf(t)}" target="_top">Listen in</a><a class="b q" href="${linkOf(t)}&ask=join" target="_top">Join table</a>`
 :savedIds().includes(t.id)?`<span class="done" role="status"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>Chair saved</span><button type="button" class="undo" data-chair="0">Give it back</button>`
 :`<button type="button" class="b" data-chair="1">Save a chair</button><span class="s">Free. You can give it back anytime.</span>`}
document.addEventListener("click",e=>{const h=e.target.closest(".tb .h"),c=e.target.closest(".tb [data-chair]");
 if(h){const on=h.getAttribute("aria-expanded")!=="true";
  document.querySelectorAll(".tb .h").forEach(x=>{const o=on&&x===h;x.setAttribute("aria-expanded",o);x.nextElementSibling.hidden=!o;x.querySelector(".b").textContent=o?"Close":"View"});
  document.querySelector(".step").classList.toggle("opened",on);
  if(on){const li=h.parentNode,bar=document.querySelector(".actions.bar"),end=innerWidth<901&&bar?bar.getBoundingClientRect().top:innerHeight,over=li.getBoundingClientRect().bottom+14-end;
   if(over>0)window.scrollBy({top:Math.min(over,li.getBoundingClientRect().top-14),behavior:matchMedia("(prefers-reduced-motion:reduce)").matches?"auto":"smooth"})}}
 if(c){const li=c.closest("li"),t=TBL.find(x=>x.id===+li.dataset.tid),ids=savedIds().filter(i=>i!==t.id);if(c.dataset.chair==="1")ids.push(t.id);
  LSS("tc-saved",JSON.stringify(ids));const d=li.querySelector(".do");d.innerHTML=doOf(t);d.querySelector("button").focus({preventScroll:true})}});
function forYou(){const mine=TBL.filter(t=>S.topics.includes(t.theme));return mine.concat(TBL.filter(t=>!mine.includes(t))).slice(0,3)}

/* ---------- saved answers ---------- */
const KEEP=["name","city","country","lat","lng","topics","book","film","photo"];
function save(){if(!S.city)S.country=S.lat=S.lng="";KEEP.forEach(k=>OB[k]=S[k]);LSS("tc-ob",JSON.stringify(OB))}
function fresh(){OB={paid:{}};LSD("tc-ob");tcMail.clear();mailOpen=false}
/* A photo is made small (256 x 256) straight from the file, before it is shown or saved. Phone cameras make files of
   5 to 20 MB: putting one of those in the page as text first is what failed on phones (Gabriele 2026-12-24).
   The listener sits on the field itself, so it still answers if the page was redrawn while the camera was open. */
let shrinking=false,badPhoto=false;
function takePhoto(file){if(!file)return;const url=URL.createObjectURL(file),im=new Image(),turn=takePhoto.n=(takePhoto.n||0)+1;
 const done=ok=>{URL.revokeObjectURL(url);if(turn!==takePhoto.n)return;shrinking=false;badPhoto=!ok;if(ok)save();render(false);badPhoto=false};
 shrinking=true;const say=$(".phl small");if(say)say.textContent="Adding your photo…";
 im.onload=()=>{let ok=false;try{const c=document.createElement("canvas"),k=Math.max(256/im.naturalWidth,256/im.naturalHeight),w=im.naturalWidth*k,h=im.naturalHeight*k;c.width=c.height=256;c.getContext("2d").drawImage(im,(256-w)/2,(256-h)/2,w,h);const u=c.toDataURL("image/jpeg",.85);if(u.length>1000){S.photo=u;ok=true}}catch(e){}done(ok)};
 im.onerror=()=>done(false);im.src=url}
function photoField(){const f=$("#photo");if(f)f.onchange=e=>{e.stopPropagation();takePhoto(f.files[0])}}
/* reaching "These tables are for you" makes this browser a new member, once, with 5 TimeCoins to use.
   The screen does not mention them (Gabriele 2026-12-23: too much new information); "Back it" on the Tables page does */
function welcome(){if(OB.member)return;OB.member=1;LSS("tc-new","1");LSS("tc-new-name",S.name.trim().split(/\s+/)[0]||"");LSS("tc-coins","5");
 ["tc-nut1","tc-nut1-n","tc-nut2","tc-first-table","tc-nut3","tc-nut3-n","tc-saved"].forEach(LSD)}
/* a book, a film and a photo each give TimeCoins to use, once */
function pay(){for(const k in PAY)if(S[k]&&!OB.paid[k]){OB.paid[k]=1;const n=LSG("tc-coins");LSS("tc-coins",String((n===null?42:+n||0)+PAY[k]))}}

/* ---------- screens ---------- */
prog=n=>n>2?"":`<div class="prog"><small>Step ${n} of 2</small><div class="bars">${[1,2].map(i=>`<i class="${i<=n?"on":""}"></i>`).join("")}</div></div>`;
const vWelcome0=vWelcome;
/* "Continue with email" opens the address right there; the link is sent and sign-up goes on (email-link/gate.js) */
let mailOpen=false;
const vMail=()=>`<form class="mail" id="mailf" novalidate><label for="em">Your email</label><input class="inp" id="em" type="email" inputmode="email" autocomplete="email" autocapitalize="off" spellcheck="false" placeholder="name@example.com" value="${esc((tcMail.get()||{}).a||"")}" aria-describedby="emh"><p class="cmsg" id="emh" role="status"></p><button class="primary" type="submit">Continue</button></form>`;
vWelcome=()=>vWelcome0().replace(/<button class="a2"[^>]*>((?:(?!<\/button>).)*Continue with email)<\/button>/s,(m,b)=>mailOpen?vMail():`<button class="a2" type="button" id="mailb">${b}</button>`).replace("</section>",`<p class="fine">By continuing, you confirm you're 16 or older and accept our <a href="../legal/timecapsule-legal.html" target="_top">Terms &amp; Privacy</a>.</p></section>`);
const cityText=()=>S.city?S.city+(S.country?", "+S.country:""):"";
vName=()=>`<section class="step">${prog(1)}
 <h1>What should we call you at the table?</h1>
 ${tcMail.pending()?`<p class="fine sent">We sent a link to <b>${esc(tcMail.pending())}</b>. Open it when you have a moment, there is no need to do it now. <button type="button" class="wrong" id="mailx">Wrong address?</button></p>`:""}
 <div class="who">
  <label class="ph" id="phBox" title="Add a photo">${S.photo?`<img src="${S.photo}" alt="">`:`<span id="phIni">${esc(initials())}</span>`}<span class="cam">${ICON.cam}</span><input type="file" id="photo" accept="image/*" aria-label="Add a photo"></label>
  <div class="phl"><b>${S.photo?"Looking good":"Add a photo"}</b><small>${badPhoto?"This photo could not be opened. Try another one.":S.photo?"Tap the photo to change it.":"Optional. A friendly face helps people say hello."}</small></div>
 </div>
 <div class="field"><label for="nm">First name</label><input class="inp" id="nm" maxlength="30" autocomplete="given-name" placeholder="e.g. Gabriele" value="${esc(S.name)}"></div>
 <p class="fine near">People see this name. A first name is enough.</p>
 <div class="field"><label for="ct">City <span class="opt">· optional</span></label><div class="city">${PIN}<input class="inp" id="ct" maxlength="60" autocomplete="off" placeholder="Search your city" value="${esc(cityText()||typed)}"><ul class="res" id="ctres"></ul></div><p class="cmsg" id="ctmsg" role="status"></p></div>
 <p class="fine near">Puts you on the globe. We never read your device's location, and you can hide your city anytime in Settings.</p>
 ${bar(`${backBtn}<span class="spacer"></span><button class="primary" type="button" data-act="next" id="go" ${S.name.trim()?"":"disabled"}>Continue</button>`)}
</section>`;
vTopics=()=>{const full=S.topics.length>=5;
 return `<section class="step">${prog(2)}
 <h1>What do you love to talk about?</h1>
 <p class="lead">Pick up to five. We'll show you tables about them first.</p>
 <div class="tgroup"><div class="pick">${Object.keys(TOPICS).map(t=>`<button type="button" data-topic="${esc(t)}" style="--c:${TOPICS[t]}" aria-pressed="${S.topics.includes(t)}" ${full&&!S.topics.includes(t)?"disabled":""}>${esc(t)}</button>`).join("")}</div></div>
 <span class="count">${S.topics.length} of 5 picked</span>
 ${bar(`${backBtn}<span class="spacer"></span><button class="skip enter" type="button" data-act="enter">Just enter</button><button class="primary" type="button" data-act="next" ${S.topics.length?"":"disabled"}>See tables for you</button>`)}
</section>`};
vDone=()=>`<section class="step">
 <h1>Welcome, ${esc(S.name.trim()||"friend")}. ${S.topics.length?"These tables are for you.":"Here is what's coming up."}</h1>
 <ul class="tb">${forYou().map(t=>`<li data-tid="${t.id}" style="--c:${TOPICS[t.theme]}"><button type="button" class="h" aria-expanded="false" aria-controls="tb${t.id}"><span class="m"><i></i>${esc(t.theme)} · ${t.live?whenOf(t):`<em class="when">${whenOf(t)}</em>`}</span><b>${esc(t.title)}</b><small>${t.seats-t.people.length} chairs left</small><span class="b q">View</span></button><div class="more" id="tb${t.id}" hidden>${moreOf(t)}</div></li>`).join("")}</ul>
 ${bar(`<a class="primary" href="${TABLES_URL}" target="_top">Just enter</a>`)}
</section>`;
function vFill(){
 const row=(k,ic,t,sub,has)=>`<li><button type="button" class="r" data-fill="${k}">${ic}<span class="t"><b>${t}</b><small>${has||sub}</small></span>${has?'<span class="ok">Added</span>':PAY[k]?`<span class="coin" aria-label="${PAY[k]} TimeCoins">+${PAY[k]}</span>`:'<span class="go">Add</span>'}</button></li>`;
 const left=Object.keys(PAY).reduce((n,k)=>n+(OB.paid[k]?0:PAY[k]),0);
 return `<section class="step"><h1>${LSG("tc-first-table")?"That was your first table. ":""}Who else is on your wavelength?</h1>
 <p class="lead">Add what moves you to your profile. It helps the right people find you.</p>
 <ul class="fill">
 ${row("book",ICON.book,"A book that stayed with you","Becomes a star on one of your orbits",S.book&&esc(S.book.t))}
 ${row("film",ICON.film,"A film you could watch again","Joins your book as a star",S.film&&esc(S.film.t))}
 <li><label class="r">${S.photo?`<img class="av" src="${S.photo}" alt="">`:ICON.cam}<span class="t"><b>A photo</b><small>A friendly face helps people say hello</small></span>${S.photo?'<span class="ok">Added</span>':'<span class="coin" aria-label="1 TimeCoin">+1</span>'}<input type="file" id="photo" accept="image/*" aria-label="Add a photo"></label></li>
 ${row("place",PIN,"Your city","Puts you on the globe",esc(cityText()))}</ul>
 <p class="fine">${left?`${left===5?"Complete your universe for 5 TimeCoins to use, enough to back a table you'd love to see.":`${left} more TimeCoin${left===1?"":"s"} to use when you complete your universe.`} They don't count toward your reputation.`:`Your universe has begun, and your 5 TimeCoins are ready to use. <a href="${TABLES_URL}#ideas" target="_top">Back a table you'd love to see</a>.`}</p>
 ${bar(added()?`<a class="primary" href="${PROFILE_URL}" target="_top">See my profile</a><a class="quiet" href="${TABLES_URL}" target="_top">See all tables</a>`:`<a class="primary" href="${TABLES_URL}" target="_top">See all tables</a>`)}</section>`}
/* did they add anything here? had = what sign-up already gave them */
function added(){return !!(S.book||S.film||(S.photo&&!OB.had.photo)||(S.city&&!OB.had.city))}

/* the book, film and city screens, opened from #fill: no step count, no Skip, and they come back to it */
const SUB=["book","film","place"],bare=h=>h.replace(/<button class="skip"[^>]*>Skip<\/button>/,"").replace(">Continue<",">Done<");
const vPick0=vPick,vPlace0=vPlace;
vPick=k=>bare(vPick0(k));
vPlace=()=>bare(vPlace0()).replace(/<div class="prog">.*?<\/div><\/div>/,"").replace('<div id="results"></div>','<div><ul class="res" id="ctres"></ul><p class="cmsg" id="ctmsg" role="status"></p></div>').replace("You type it yourself. We","We");
const at=n=>STEPS.indexOf(n),here=()=>location.hash.slice(1).split("&")[0];
go=d=>{const s=STEPS[S.i];if(s==="name"&&d>0&&CT&&!CT.ok())return;typed="";S.i=SUB.includes(s)?at("fill"):Math.max(0,Math.min(at("done"),S.i+d));S.q="";render();window.scrollTo({top:0})};

/* topic names written along their orbits */
const draw0=drawUni;
drawUni=()=>{draw0();
 const names=S.topics.slice(0,5),K=.38;[S.book,S.film].forEach(b=>{if(b&&b.tp&&b.tp.length&&!names.some(t=>b.tp.includes(t)))names.push(b.tp[0])});
 const stp=names.length>4?Math.floor(100/(names.length-1)):28,spot=[[1,.56],[0,.33],[1,.70],[0,.42],[1,.34],[0,.6],[1,.5]],fs=innerWidth<901?12.5:11.5;
 $("#u").insertAdjacentHTML("beforeend",names.map((t,i)=>{const rx=70+i*stp,ry=rx*K,[bot,o]=spot[i%7];
  const tx=(fill,extra)=>`<text dy="3.8" font-size="${fs}" font-weight="500" letter-spacing=".5" text-anchor="middle" fill="${fill}" ${extra}><textPath href="#ob${i}" startOffset="${o*100}%">${esc(t)}</textPath></text>`;
  return `<g transform="rotate(-14 200 200)" aria-hidden="true"><path id="ob${i}" d="M${200-rx} 200 A${rx} ${ry} 0 0 ${bot?0:1} ${200+rx} 200" fill="none"/>${tx("#222856",`stroke="#222856" stroke-width="${i?7:3}" stroke-linejoin="round"`)}${tx(TOPICS[t],"")}</g>`}).join(""));
 const nm=S.name.trim(),cap={welcome:["Everyone here carries a small universe","The topics you love become orbits around your name. Yours starts in a minute."],
  name:["This is you",S.city?`${S.city} is now your dot on the globe.`:"Your name sits at the centre of your universe."],
  topics:["Your orbits","Each topic is an orbit. People who share one are close to you."],
  done:[nm?nm+"'s universe":"Your universe","Where your orbits cross someone else's, there's a conversation waiting."],
  fill:[nm?nm+"'s universe":"Your universe","Where your orbits cross someone else's, there's a conversation waiting."]}[STEPS[S.i]];
 if(cap){$("#ucapB").textContent=cap[0];$("#ucapS").textContent=cap[1]}};

const render0=render;
render=(focus=true)=>{const s=STEPS[S.i];if(s==="done")welcome();if(s==="fill"){if(!OB.had)OB.had={photo:!!S.photo,city:!!S.city};pay()}
 render0(focus);cityField();photoField();if(s==="fill")LSS("tc-uni",$("#u").outerHTML);if(S.i>0)save()};

/* city field on step 1 and on the city screen of #fill: only a place picked from the list is kept (places/) */
let CT=null,typed="";
placeRes=()=>{};
function cityField(){const f=$("#ct")||$("#cq");CT=null;if(!f)return;const step1=f.id==="ct";
 CT=TCPlaces.attach(f,{list:$("#ctres"),msg:$("#ctmsg"),picked:!!S.city,
  pick:p=>{S.city=p.city;S.country=p.country;S.lat=p.lat;S.lng=p.lng;typed=S.q="";save();if(step1)drawUni();else render(false)},
  clear:()=>{typed=f.value;if(S.city){S.city="";drawUni()}save()}})}
document.addEventListener("input",e=>{if(e.target.id==="nm")save()});
document.addEventListener("keydown",e=>{if(e.key==="Enter"&&e.target.id==="ct"&&S.name.trim())go(1)});
document.addEventListener("click",e=>{const b=e.target.closest(".auth button");if(!b)return;
 if(b.id==="mailb"){mailOpen=true;render(false);$("#em").focus()}else if(b.type!=="submit"){tcMail.clear();mailOpen=false} /* Apple and Google: already confirmed */},true);
document.addEventListener("click",e=>{if(e.target.id!=="mailx")return;mailOpen=true;S.i=at("welcome");render(false);window.scrollTo({top:0});$("#em").focus();$("#em").select()});
document.addEventListener("submit",e=>{if(e.target.id!=="mailf")return;e.preventDefault();const v=$("#em").value.trim();
 if(!tcMail.valid(v)){$("#emh").textContent="This doesn't look like an email address.";$("#em").setAttribute("aria-invalid","true");$("#em").focus();return}
 $("#em").removeAttribute("aria-invalid");const on=a=>{if((tcMail.get()||{}).a!==a)tcMail.send(a);go(1)};
 if((tcMail.get()||{}).a===v||!tcMail.ask($("#emh"),v,on))on(v)});
/* "Just enter" on the topics screen: straight to the Tables page, without the welcome screen */
document.addEventListener("click",e=>{if(e.target.closest("[data-act=enter]")){welcome();const t=Date.now();(function leave(){if(shrinking&&Date.now()-t<3000)return setTimeout(leave,50);save();location.href=TABLES_URL})()}});
document.addEventListener("click",e=>{const f=e.target.closest("[data-fill]");
 if(f){S.i=at(f.dataset.fill);S.q="";render();window.scrollTo({top:0})}});
$("#restart").addEventListener("click",fresh);

/* a reload or a link to a later screen keeps the answers; opening the page without one starts again */
function load(){const i=at(here());
 if(i>0){try{const o=JSON.parse(LSG("tc-ob"));if(o)OB=Object.assign({paid:{}},o)}catch(e){}
  if(!OB.lat)OB.city=OB.country="";
  KEEP.forEach(k=>{if(OB[k])S[k]=OB[k]});
  if(!S.name){S.name="Gabriele";if(i>=at("done"))S.topics=["Philosophy","History","Home"]}
  S.i=i}else fresh();
 render(false)}
window.addEventListener("hashchange",()=>{const i=at(here());if(i>=0&&i!==S.i){S.i=i;render()}});
load();
