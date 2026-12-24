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
const TABLES_URL="../help/live-pages/agenda.html";
function startOf(t){if(t.live)return null;const d=new Date();if(t.min)return new Date(Math.ceil((+d+t.min*6e4)/3e5)*3e5);d.setDate(d.getDate()+t.day);d.setHours(t.h[0],t.h[1],0,0);return d}
function whenOf(t){if(t.live)return '<span class="live">LIVE</span>';if(t.min)return `In ${Math.round((startOf(t)-Date.now())/6e4)} min`;const d=startOf(t),hm=d.toTimeString().slice(0,5);return (t.day===1?"Tomorrow":d.toLocaleDateString("en-GB",{weekday:"long"}))+" · "+hm}
function linkOf(t){const at=startOf(t),d={id:t.id,title:t.title,theme:t.theme,host:t.host,country:t.country,seats:t.seats,people:t.people,talk:null,live:t.live||0,at:at?+at:0,pic:null,in:0};
 return "../table-detail/timecapsule-table.html#"+(t.live?"live&":"")+"tbd="+btoa(unescape(encodeURIComponent(JSON.stringify(d)))).replace(/\+/g,"-").replace(/\//g,"_").replace(/=+$/,"")}
function forYou(){const mine=TBL.filter(t=>S.topics.includes(t.theme));return mine.concat(TBL.filter(t=>!mine.includes(t))).slice(0,3)}

/* ---------- saved answers ---------- */
const KEEP=["name","city","country","topics","book","film","photo"];
function save(){KEEP.forEach(k=>OB[k]=S[k]);LSS("tc-ob",JSON.stringify(OB))}
function fresh(){OB={paid:{}};LSD("tc-ob")}
/* photos are kept small so they fit in the browser's storage */
let shrinking=false;
function shrink(){if(shrinking||!S.photo||S.photo.length<9e4)return;shrinking=true;const im=new Image();
 im.onload=()=>{const c=document.createElement("canvas"),k=Math.max(256/im.width,256/im.height);c.width=c.height=256;c.getContext("2d").drawImage(im,(256-im.width*k)/2,(256-im.height*k)/2,im.width*k,im.height*k);S.photo=c.toDataURL("image/jpeg",.85);shrinking=false;render(false)};
 im.onerror=()=>{shrinking=false};im.src=S.photo}
/* reaching "These tables are for you" makes this browser a new member, once, with 5 TimeCoins to use */
function welcome(){if(OB.member)return;OB.member=1;LSS("tc-new","1");LSS("tc-new-name",S.name.trim().split(/\s+/)[0]||"");LSS("tc-coins","5");
 ["tc-nut1","tc-nut1-n","tc-nut2","tc-first-table","tc-nut3","tc-nut3-n"].forEach(LSD)}
/* a book, a film and a photo each give TimeCoins to use, once */
function pay(){for(const k in PAY)if(S[k]&&!OB.paid[k]){OB.paid[k]=1;const n=LSG("tc-coins");LSS("tc-coins",String((n===null?42:+n||0)+PAY[k]))}}

/* ---------- screens ---------- */
prog=n=>n>2?"":`<div class="prog"><small>Step ${n} of 2</small><div class="bars">${[1,2].map(i=>`<i class="${i<=n?"on":""}"></i>`).join("")}</div></div>`;
const vWelcome0=vWelcome;
vWelcome=()=>vWelcome0().replace("</section>",`<p class="fine">By continuing, you confirm you're 16 or older and accept our <a href="../legal/timecapsule-legal.html" target="_top">Terms &amp; Privacy</a>.</p></section>`);
const cityText=()=>S.city?S.city+(S.country?", "+S.country:""):"";
vName=()=>`<section class="step">${prog(1)}
 <h1>What should we call you at the table?</h1>
 <div class="who">
  <label class="ph" id="phBox" title="Add a photo">${S.photo?`<img src="${S.photo}" alt="">`:`<span id="phIni">${esc(initials())}</span>`}<span class="cam">${ICON.cam}</span><input type="file" id="photo" accept="image/*" aria-label="Add a photo"></label>
  <div class="phl"><b>${S.photo?"Looking good":"Add a photo"}</b><small>Optional. A friendly face helps people say hello.</small></div>
 </div>
 <div class="field"><label for="nm">First name</label><input class="inp" id="nm" maxlength="30" autocomplete="given-name" placeholder="e.g. Gabriele" value="${esc(S.name)}"></div>
 <p class="fine near">People see this name. A first name is enough.</p>
 <div class="field"><label for="ct">City <span class="opt">· optional</span></label><div class="city">${PIN}<input class="inp" id="ct" maxlength="60" autocomplete="off" placeholder="Type your city" value="${esc(cityText())}"><ul class="res" id="ctres"></ul></div></div>
 <p class="fine near">Puts you on the globe. We never read your device's location, and you can hide your city anytime in Settings.</p>
 ${bar(`${backBtn}<span class="spacer"></span><button class="primary" type="button" data-act="next" id="go" ${S.name.trim()?"":"disabled"}>Continue</button>`)}
</section>`;
vTopics=()=>{const full=S.topics.length>=5;
 return `<section class="step">${prog(2)}
 <h1>What do you love to talk about?</h1>
 <p class="lead">Pick up to five. We'll show you tables about them first.</p>
 <div class="tgroup"><div class="pick">${Object.keys(TOPICS).map(t=>`<button type="button" data-topic="${esc(t)}" style="--c:${TOPICS[t]}" aria-pressed="${S.topics.includes(t)}" ${full&&!S.topics.includes(t)?"disabled":""}>${esc(t)}</button>`).join("")}</div></div>
 <span class="count">${S.topics.length} of 5 picked</span>
 ${bar(`${backBtn}<span class="spacer"></span><button class="skip" type="button" data-act="skip">Skip</button><button class="primary" type="button" data-act="next" ${S.topics.length?"":"disabled"}>See my tables</button>`)}
</section>`};
vDone=()=>`<section class="step">
 <h1>Welcome, ${esc(S.name.trim()||"friend")}. ${S.topics.length?"These tables are for you.":"Here is what's coming up."}</h1>
 <ul class="tb">${forYou().map(t=>`<li><a href="${linkOf(t)}" target="_top" style="--c:${TOPICS[t.theme]}"><span class="m"><i></i>${esc(t.theme)} · ${whenOf(t)}</span><b>${esc(t.title)}</b><small>${t.seats-t.people.length} chairs left</small><span class="b${t.live?"":" q"}">${t.live?"Join table":"Save chair"}</span></a></li>`).join("")}</ul>
 <p class="gift"><b>You have 5 TimeCoins.</b> Use them to <a href="${TABLES_URL}#ideas" target="_top">back a table you'd love to see</a>.</p>
 ${bar(`<a class="primary" href="${TABLES_URL}" target="_top">See all tables</a>`)}
</section>`;
function vFill(){
 const row=(k,ic,t,sub,has)=>`<li><button type="button" class="r" data-fill="${k}">${ic}<span class="t"><b>${t}</b><small>${has||sub}</small></span>${has?'<span class="ok">Added</span>':PAY[k]?`<span class="coin" aria-label="${PAY[k]} TimeCoins">+${PAY[k]}</span>`:'<span class="go">Add</span>'}</button></li>`;
 const left=Object.keys(PAY).reduce((n,k)=>n+(OB.paid[k]?0:PAY[k]),0);
 return `<section class="step"><h1>${LSG("tc-first-table")?"That was your first table. ":""}Who else is on your wavelength?</h1>
 <p class="lead">Add what moves you. It becomes part of your universe and helps the right people find you.</p>
 <ul class="fill">
 ${row("book",ICON.book,"A book that stayed with you","Becomes a star on one of your orbits",S.book&&esc(S.book.t))}
 ${row("film",ICON.film,"A film you could watch again","Joins your book as a star",S.film&&esc(S.film.t))}
 <li><label class="r">${S.photo?`<img class="av" src="${S.photo}" alt="">`:ICON.cam}<span class="t"><b>A photo</b><small>A friendly face helps people say hello</small></span>${S.photo?'<span class="ok">Added</span>':'<span class="coin" aria-label="1 TimeCoin">+1</span>'}<input type="file" id="photo" accept="image/*" aria-label="Add a photo"></label></li>
 ${row("place",PIN,"Your city","Puts you on the globe",esc(cityText()))}</ul>
 <p class="fine">${left?`${left===5?"Complete your universe for 5 TimeCoins to use, enough to back a table you'd love to see.":`${left} more TimeCoin${left===1?"":"s"} to use when you complete your universe.`} They don't count toward your reputation.`:`Your universe has begun, and your 5 TimeCoins are ready to use. <a href="${TABLES_URL}#ideas" target="_top">Back a table you'd love to see</a>.`}</p>
 ${bar(`<a class="primary" href="${TABLES_URL}" target="_top">${left?"Back to Tables":"See all tables"}</a>`)}</section>`}

/* the book, film and city screens, opened from #fill: no step count, no Skip, and they come back to it */
const SUB=["book","film","place"],bare=h=>h.replace(/<button class="skip"[^>]*>Skip<\/button>/,"").replace(">Continue<",">Done<");
const vPick0=vPick,vPlace0=vPlace;
vPick=k=>bare(vPick0(k));
vPlace=()=>bare(vPlace0()).replace(/<div class="prog">.*?<\/div><\/div>/,"");
const at=n=>STEPS.indexOf(n),here=()=>location.hash.slice(1).split("&")[0];
go=d=>{const s=STEPS[S.i];S.i=SUB.includes(s)?at("fill"):Math.max(0,Math.min(at("done"),S.i+d));S.q="";render();window.scrollTo({top:0})};

/* topic names written along their orbits */
const draw0=drawUni;
drawUni=()=>{draw0();
 const names=S.topics.slice(0,5),K=.38;[S.book,S.film].forEach(b=>{if(b&&b.tp&&b.tp.length&&!names.some(t=>b.tp.includes(t)))names.push(b.tp[0])});
 const stp=names.length>4?Math.floor(100/(names.length-1)):28,spot=[[1,.56],[0,.33],[1,.70],[0,.42],[1,.34],[0,.6],[1,.5]],fs=innerWidth<901?12.5:11.5;
 $("#u").insertAdjacentHTML("beforeend",names.map((t,i)=>{const rx=70+i*stp,ry=rx*K,[bot,o]=spot[i%7];
  const tx=(fill,extra)=>`<text dy="3.8" font-size="${fs}" font-weight="500" letter-spacing=".5" text-anchor="middle" fill="${fill}" ${extra}><textPath href="#ob${i}" startOffset="${o*100}%">${esc(t)}</textPath></text>`;
  return `<g transform="rotate(-14 200 200)" aria-hidden="true"><path id="ob${i}" d="M${200-rx} 200 A${rx} ${ry} 0 0 ${bot?0:1} ${200+rx} 200" fill="none"/>${tx("#222856",`stroke="#222856" stroke-width="${i?7:3}" stroke-linejoin="round"`)}${tx(TOPICS[t],"")}</g>`}).join(""));
 const nm=S.name.trim(),cap={welcome:["Everyone here carries a small universe","The topics you love become orbits around your name. Yours starts in a minute."],
  name:["This is you",S.city&&(S.country||(document.activeElement||{}).id!=="ct")?`${S.city} is now your dot on the globe.`:"Your name sits at the centre of your universe."],
  topics:["Your orbits","Each topic is an orbit. People who share one are close to you."],
  done:[nm?nm+"'s universe":"Your universe","Where your orbits cross someone else's, there's a conversation waiting."],
  fill:[nm?nm+"'s universe":"Your universe","Where your orbits cross someone else's, there's a conversation waiting."]}[STEPS[S.i]];
 if(cap){$("#ucapB").textContent=cap[0];$("#ucapS").textContent=cap[1]}};

const render0=render;
render=(focus=true)=>{const s=STEPS[S.i];if(s==="done")welcome();if(s==="fill"){pay();shrink()}else if(s==="name")shrink();
 render0(focus);if(S.i>0)save()};

/* city field on step 1: type freely, or pick from the list */
function cityRes(){const q=$("#ct").value.trim().toLowerCase(),m=q?CITIES.map((c,i)=>[c,i]).filter(([c])=>c[0].toLowerCase().startsWith(q)&&c[0].toLowerCase()!==q).slice(0,4):[];
 $("#ctres").innerHTML=m.map(([c,i])=>`<li><button type="button" data-ct="${i}"><span class="add pinb">${PIN}</span><span class="t"><b>${esc(c[0])}</b><small>${esc(c[1])}</small></span></button></li>`).join("")}
function setCity(c){S.city=c[0];S.country=c[1];$("#ct").value=cityText();$("#ctres").innerHTML="";drawUni();save()}
document.addEventListener("input",e=>{const t=e.target;
 if(t.id==="ct"){const v=t.value.trim(),c=CITIES.find(c=>c[0].toLowerCase()===v.toLowerCase());S.city=c?c[0]:v;S.country=c?c[1]:"";cityRes();drawUni()}
 if(t.id==="ct"||t.id==="nm")save()});
document.addEventListener("keydown",e=>{if(e.key!=="Enter"||e.target.id!=="ct")return;const f=$("#ctres [data-ct]");if(f)f.click();else if(S.name.trim())go(1)});
document.addEventListener("click",e=>{const c=e.target.closest("[data-ct]"),f=e.target.closest("[data-fill]");
 if(c)setCity(CITIES[+c.dataset.ct]);
 if(f){S.i=at(f.dataset.fill);S.q="";render();window.scrollTo({top:0})}});
$("#restart").addEventListener("click",fresh);

/* a reload or a link to a later screen keeps the answers; opening the page without one starts again */
function load(){const i=at(here());
 if(i>0){try{const o=JSON.parse(LSG("tc-ob"));if(o)OB=Object.assign({paid:{}},o)}catch(e){}
  KEEP.forEach(k=>{if(OB[k])S[k]=OB[k]});
  if(!S.name){S.name="Gabriele";if(i>=at("done"))S.topics=["Philosophy","History","Home"]}
  S.i=i}else fresh();
 render(false)}
window.addEventListener("hashchange",()=>{const i=at(here());if(i>=0&&i!==S.i){S.i=i;render()}});
load();
