const NOW=new Date();
const at=(dayOff,h,m)=>{const d=new Date(NOW);d.setDate(d.getDate()+dayOff);d.setHours(h,m,0,0);return d};
const HAIR = {
  short:c=>`<path d="M20 26C19 12 45 12 44 26C40 19 24 19 20 26Z" fill="${c}"/>`,
  long:c=>`<path d="M19 30C16 9 48 9 45 30L45 44L40 44L40 27C36 20 28 20 24 27L24 44L19 44Z" fill="${c}"/>`,
  bun:c=>`<path d="M20 26C19 12 45 12 44 26C40 19 24 19 20 26Z" fill="${c}"/><circle cx="32" cy="9" r="6" fill="${c}"/>`,
  bald:c=>`<path d="M21 22C23 15 41 15 43 22C39 19 25 19 21 22Z" fill="${c}"/>`,
  beard:c=>`<path d="M20 26C19 12 45 12 44 26C40 19 24 19 20 26Z" fill="${c}"/><path d="M22 28C22 40 42 40 42 28C40 34 24 34 22 28Z" fill="${c}"/>`
};
const P = {
  Lena:   ["#E6E0FF","#17C3C8","#F3D2B8","#D9B26A","long"],
  David:  ["#D9F8FA","#7C5CFF","#D9A47C","#4A3426","short"],
  Marco:  ["#E6E0FF","#17C3C8","#C68E6B","#1B1B1B","short"],
  Ana:    ["#D9F8FA","#7C5CFF","#E8B994","#2B1B14","long"],
  Sofia:  ["#D9F8FA","#090B16","#F1C9A5","#8A4B2A","bun"],
  Jonas:  ["#E6E0FF","#7C5CFF","#F3D2B8","#C9A15A","short"],
  Gregory:["#FFE9C7","#2E3566","#E8B994","#6B4A33","beard"],
  Mia:    ["#FFE0EC","#F4A6D7","#F1C9A5","#1B1B1B","long"],
  Omar:   ["#E6E0FF","#17C3C8","#A86F4C","#1B1B1B","beard"],
  Yuki:   ["#D9F8FA","#C9A7FF","#F3D2B8","#121212","bun"],
  Tom:    ["#FFE9C7","#7C5CFF","#F1C9A5","#B0B6C9","bald"],
  Priya:  ["#FFE0EC","#17C3C8","#B9805A","#1B1B1B","long"],
  Elif:   ["#E6E0FF","#FF9E8A","#E8B994","#3A2A20","long"],
  Kofi:   ["#D9F8FA","#E9F27A","#7A4E33","#121212","short"],
  You:    ["#E6E0FF","#7C5CFF","#E8B994","#3A2A20","short"]
};
/*tc-tblfaces*/const TBLPIC={"1": "1545987796-200677ee1011", "2": "1532601224476-15c79f2f7a51", "3": "1497435334941-8c899ee9e8e9", "16": "1554907984-15263bfd63bd", "17": "1470770841072-f978cf4d019e", "18": "1462331940025-496dfbfc7564", "19": "1452860606245-08befc0ff44b", "20": "1465146344425-f00d5f5c8f07", "21": "1446776811953-b23d57bd21aa", "22": "1524661135-423995f22d0b", "14": "1469854523086-cc02fe5d8800", "15": "1438032005730-c779502df39b", "4": "1545671913-b89ac1b4ac10", "5": "1519791883288-dc8bd696e667", "6": "1474487548417-781cb71495f3", "7": "1530124566582-a618bc2615dc", "8": "1505664194779-8beaceb93744", "9": "1519710164239-da123dc03ef4", "10": "1461360370896-922624d12aa1", "11": "1473580044384-7ba9967e16a0", "12": "1473341304170-971dccb5ac1e", "13": "1513364776144-60967b0f800f", "30": "1505142468610-359e7d316be0", "31": "1508672019048-805c876b67e2", "32": "1524995997946-a1c2e315a42f", "33": "1507413245164-6160d8298b31", "34": "1455390582262-044cdead277a", "35": "1579783902614-a3fb3927b6a5", "36": "1511379938547-c1f69419868d"},RFACE={"Gregory": "1545167622-3a6ac756afa4", "Gabriele": "1500648767791-00dcc994a43e", "You": "1500648767791-00dcc994a43e", "Lena": "1508214751196-bcfd4ca60f91", "Tom": "1506277886164-e25aa3f4ef7f", "Ana": "1531123897727-8f129e1688ce", "Sofia": "1580489944761-15a19d654956", "Marco": "1547425260-76bcadfb4f2c", "Nikos": "1568602471122-7832951cc4c5", "Lea": "1544005313-94ddf0286df2", "Ines": "1607746882042-944635dfe10e", "Jonas": "1463453091185-61582044d556", "Maya": "1548142813-c348350df52b", "Yuki": "1534528741775-53994a69daeb", "Kofi": "1566492031773-4f4e44671857", "Mia": "1520813792240-56fc4a3765a7", "Elif": "1531746020798-e6953c6e8e04", "David": "1542909168-82c3e7fdca5c", "Amara": "1614174756993-80e8a9ca854b", "Omar": "1758874574397-e56dfcfc116d", "Priya": "1767607740661-05e668190cdc", "Elena": "1758686254563-5c5ab338c8b9"},UNS='https://images.unsplash.com/photo-';function tblU(t,sm){const own=t&&!t._new&&(window.SDSPics&&SDSPics.url(t.theme,t.title));if(own)return own;return (t&&!t._new&&TBLPIC[t.id])?UNS+TBLPIC[t.id]+(sm?'?w=160&h=160':'?w=760&h=320')+'&fit=crop&q=70&auto=format':null}function tblPic(t){return tblU(t)||(t.img!=null?IMGS[t.img]:CCPOOL[(CCIMG[t.id]??t.id)%CCPOOL.length])}const avDrawn=av;av=function(n){const f=RFACE[n],s=avDrawn(n);return f?s.replace('</svg>','<image href="'+UNS+f+'?w=128&h=128&fit=crop&crop=faces&q=80&auto=format" width="64" height="64" preserveAspectRatio="xMidYMid slice"/></svg>'):s};
function av(name){
  const [bg,shirt,skin,hair,st]=P[name]||P.You;
  return `<svg viewBox="0 0 64 64" role="img" aria-label="${name}"><rect width="64" height="64" fill="${bg}"/><path d="M8 66C8 47 20 43 32 43C44 43 56 47 56 66Z" fill="${shirt}"/><rect x="27" y="34" width="10" height="11" fill="${skin}"/><circle cx="32" cy="26" r="12" fill="${skin}"/>${HAIR[st](hair)}<circle cx="28" cy="27" r="1.5" fill="#090B16"/><circle cx="36" cy="27" r="1.5" fill="#090B16"/><path d="M28.5 31.5Q32 34.5 35.5 31.5" stroke="#090B16" stroke-width="1.5" fill="none" stroke-linecap="round"/></svg>`;
}
const T=[
 {id:41,title:"Which smell takes you back to childhood?",theme:"Home",host:"Elif",country:"Turkey",lang:"English",live:2,seats:6,people:["Elif"],talk:null},
 {id:1,title:"Is free will an illusion?",theme:"Philosophy",host:"Gregory",country:"Switzerland",lang:"English",live:41,seats:8,people:["Gregory","Mia","Omar","Priya","Lena","Tom"],talk:"Omar",profile:"https://claude.ai/artifact/Byey28bvK2jfJUAisVQpGL"},
 {id:2,title:"Green technology versus nuclear: what should power our future?",theme:"Science & Tech",host:"Lena",country:"Germany",lang:"English",live:24,seats:8,people:["Lena","Kofi","David","Ana","Yuki"],talk:"Kofi",img:1},
 {id:3,title:"Home batteries: are they worth it yet?",theme:"Science & Tech",host:"Jonas",country:"United States",lang:"English",live:8,seats:6,people:["Jonas","Elif","Marco"],talk:"Elif"},
 {id:16,title:"Who owns the past? Museums and stolen objects",theme:"History",host:"Omar",country:"Egypt",lang:"English",live:33,seats:8,people:["Omar","Sofia","David","Mia","Kofi"],talk:"Sofia"},
 {id:17,title:"Do we still need to own a home?",theme:"Home",host:"Yuki",country:"Japan",lang:"English",live:17,seats:6,people:["Yuki","Tom","Ana","Jonas","Priya","Kofi"],talk:"Tom",img:2},
 {id:18,title:"What makes a good question?",theme:"Science & Tech",host:"Sofia",country:"Italy",lang:"English",live:5,seats:8,people:["Sofia","Priya","Marco"],talk:"Priya"},
 {id:19,title:"Learning a craft as an adult",theme:"Craft",host:"Ana",country:"Spain",lang:"English",at:new Date(Math.ceil((NOW.getTime()+10*60000)/3e5)*3e5),seats:6,people:["Ana","Jonas","Lena"],img:0},
 {id:20,title:"Is happiness a skill?",theme:"Philosophy",host:"Mia",country:"France",lang:"English",at:new Date(Math.ceil((NOW.getTime()+30*60000)/3e5)*3e5),seats:8,people:["Mia","Kofi","Elif","Omar","Yuki"]},
 {id:21,title:"Will we ever stop flying?",theme:"Science & Tech",host:"Kofi",country:"Ghana",lang:"English",at:new Date(Math.ceil((NOW.getTime()+35*60000)/3e5)*3e5),seats:8,people:["Kofi","Lena"],img:1},
 {id:22,title:"Old maps, new eyes",theme:"History",host:"David",country:"United Kingdom",lang:"English",at:new Date(Math.ceil((NOW.getTime()+55*60000)/3e5)*3e5),seats:6,people:["David","Sofia","Tom","Marco"]},
 {id:14,title:"Does travel still change us?",theme:"Travel",host:"Priya",country:"India",lang:"English",at:new Date(Math.ceil((NOW.getTime()+20*60000)/3e5)*3e5),seats:8,people:["Priya","Lena","Jonas","Mia"],img:4},
 {id:15,title:"Can we be good without God? A conversation for believers, doubters and everyone in between",theme:"Religion",host:"Elif",country:"Turkey",lang:"English",at:new Date(Math.ceil((NOW.getTime()+45*60000)/3e5)*3e5),seats:6,people:["Elif","Omar","Ana"]},
 {id:4,title:"How do minds make decisions?",theme:"Science & Tech",host:"David",country:"United Kingdom",lang:"English",at:new Date(NOW.getTime()+95*60000),seats:8,people:["David","Sofia","Tom","Priya","Mia","Kofi","Ana"],img:3},
 {id:5,title:"What do rituals give us, even without belief?",theme:"Religion",host:"Elif",country:"Turkey",lang:"English",at:new Date(Math.ceil((NOW.getTime()+150*60000)/9e5)*9e5),seats:8,people:["Elif","Yuki","Marco"]},
 {id:6,title:"Slow travel: is it a privilege?",theme:"Travel",host:"Sofia",country:"Italy",lang:"English",at:new Date(Math.ceil((NOW.getTime()+240*60000)/9e5)*9e5),seats:6,people:["Sofia","Lena"],img:4},
 {id:7,title:"Repair cafés and the joy of fixing things",theme:"Craft",host:"Tom",country:"Netherlands",lang:"English",at:at(1,10,0),seats:8,people:["Tom","Kofi","Ana","Omar"]},
 {id:8,title:"Stoicism for hard times",theme:"Philosophy",host:"Marco",country:"Italy",lang:"English",at:at(1,18,30),seats:10,people:["Marco","Gregory","Mia","David","Yuki","Priya","Jonas","Elif","Lena","Tom"]},
 {id:9,title:"Small homes, big lives",theme:"Home",host:"Yuki",country:"Japan",lang:"English",at:at(1,19,0),seats:8,people:["Yuki","Sofia"],img:2},
 {id:10,title:"Who writes history?",theme:"History",host:"Omar",country:"Egypt",lang:"English",at:at(2,17,0),seats:8,people:["Omar","Priya","Tom"]},
 {id:11,title:"Happiness at work, with Camus",theme:"Philosophy",host:"Priya",country:"India",lang:"English",at:at(3,19,0),seats:8,people:["Priya","Ana","Marco","Lena","Gregory"]},
 {id:12,title:"Nuclear or renewables?",theme:"Science & Tech",host:"Kofi",country:"Ghana",lang:"English",at:at(4,18,0),seats:8,people:["Kofi","David"]},
 {id:13,title:"Il bello del fare a mano",theme:"Craft",host:"Ana",country:"Italy",lang:"Italiano",at:at(2,20,0),seats:6,people:["Ana","Marco"],img:0},{id:30,title:"Can we still disagree without hating each other?",theme:"Society",host:"Lena",country:"Germany",lang:"English",at:at(1,20,0),seats:8,people:["Lena","Omar","Priya"]},{id:31,title:"Rest is not laziness",theme:"Wellbeing",host:"Yuki",country:"Japan",lang:"English",at:at(2,9,0),seats:6,people:["Yuki","Mia"]},{id:32,title:"The book that changed your mind",theme:"Books & Films",host:"Sofia",country:"Italy",lang:"English",at:at(2,19,30),seats:8,people:["Sofia","David","Elif","Tom"]},{id:33,title:"Will AI change what work means?",theme:"Work & Money",host:"Jonas",country:"United States",lang:"English",at:at(3,18,30),seats:8,people:["Jonas","Kofi"]},{id:34,title:"Slow Italian for beginners",theme:"Languages",host:"Marco",country:"Italy",lang:"English",at:at(3,10,0),seats:6,people:["Marco","Ana","Yuki"]},{id:35,title:"Why do we keep making art?",theme:"Art & Design",host:"Mia",country:"France",lang:"English",at:at(4,19,0),seats:8,people:["Mia","Gabriele"]},{id:36,title:"Songs that carry a place",theme:"Music",host:"Kofi",country:"Ghana",lang:"English",at:at(5,20,0),seats:8,people:["Kofi","Sofia","Omar"]},{id:37,title:"What does sport teach us about losing?",theme:"Sport",host:"Tom",country:"United Kingdom",lang:"English",at:at(4,18,0),seats:8,people:["Tom","Kofi","Ana"]}
];
