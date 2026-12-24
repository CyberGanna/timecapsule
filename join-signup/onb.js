/* tc-joinsignup: someone who picked a table on the home page signs up and then arrives at that table,
   instead of at "These tables are for you". The first screen and the last button say so. */
(function(){const P=()=>window.tcPick&&tcPick.get();
 const DO={join:"Join table",save:"Save my chair",listen:"Listen in"},
  THEN={join:"then you join",save:"then your chair is saved at",listen:"then you listen in on"};
 const w0=vWelcome,t0=vTopics,r0=render;
 vWelcome=()=>{const p=P(),h=w0();return p?h.replace(/<p class="lead">[^<]*<\/p>/,`<p class="lead">Setting up takes about a minute, ${THEN[p.act]} <b style="font-weight:500;color:var(--fg,#EEF1FF)">“${esc(p.d.title)}”</b>.</p>`):h};
 vTopics=()=>{const p=P(),h=t0();return p?h.replace(">See tables for you<",">"+DO[p.act]+"<").replace(/<button class="skip enter".*?<\/button>/,'<button class="skip" type="button" data-act="skip">Skip</button>'):h};
 render=(focus=true)=>{const p=P();
  if(p&&STEPS[S.i]==="done"){welcome();save();tcPick.clear();
   /* an address still to confirm (email-link/): no chair yet, the table page asks for the link */
   const wait=window.tcMail&&tcMail.pending()&&p.act!=="listen";
   location.replace(tcPick.link(wait?{d:p.d,act:"join"}:p)+(wait?"&ask=mail":""));return}
  r0(focus)};
 if(P())render(false)})();
