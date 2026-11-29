#!/usr/bin/env python3
"""Recorded conversations (Gabriele 2026-11-28: "Show me a video recording on My conversations and Conversations").

Idempotent, marker "tc-vconv". Usage: python3 video-record/patch_conv.py
- My conversations + Conversations: a quiet "Video" mark on cards (and the big featured box) of
  conversations whose table had video recording on. Samples: free-will, where-home, wind.
- Saved conversation (library page): a video player above the transcript for the latest round.
  Each tile follows that person's own choice (face and voice / voice only / not in the video);
  visitors see only the parts people agreed to show outside the table; a guest can change
  their own part here. Play runs a simulated clock: the speaking tile gets the teal ring and
  captions follow the transcript.
Then run appear/patch.py (2026-11-29: As myself / Anonymous replaces these video choices).
Re-run after rebuilding any of these pages (after patch.py). Strings carry IT/ES/EL inline.
"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MARK = 'tc-vconv'
VIDS = ["free-will", "where-home", "wind"]

T = [
 ("Video", "Video", "Vídeo", "Βίντεο"),
 ("Video recording", "Registrazione video", "Grabación de vídeo", "Βιντεοσκόπηση"),
 ("Play", "Riproduci", "Reproducir", "Αναπαραγωγή"),
 ("Pause", "Pausa", "Pausa", "Παύση"),
 ("Captions", "Sottotitoli", "Subtítulos", "Υπότιτλοι"),
 ("Face and voice", "Volto e voce", "Cara y voz", "Πρόσωπο και φωνή"),
 ("Voice only", "Solo voce", "Solo voz", "Μόνο φωνή"),
 ("Not in the video", "Non nel video", "Fuera del vídeo", "Εκτός βίντεο"),
 ("A participant", "Un partecipante", "Un participante", "Ένας συμμετέχων"),
 ("Shown only to the table", "Visibile solo al tavolo", "Solo visible para la mesa", "Ορατό μόνο στο τραπέζι"),
 ("Each person chose how they appear in the video.", "Ognuno ha scelto come appare nel video.",
  "Cada persona eligió cómo aparece en el vídeo.", "Ο καθένας επέλεξε πώς εμφανίζεται στο βίντεο."),
 ("You see only the parts people agreed to show outside the table.",
  "Vedi solo le parti che le persone hanno accettato di mostrare fuori dal tavolo.",
  "Solo ves las partes que las personas aceptaron mostrar fuera de la mesa.",
  "Βλέπεις μόνο τα κομμάτια που οι άνθρωποι δέχτηκαν να φανούν έξω από το τραπέζι."),
 ("Your part in the video", "La tua parte nel video", "Tu parte en el vídeo", "Το κομμάτι σου στο βίντεο"),
 ("You can change it any time. Nobody is told.", "Puoi cambiarla quando vuoi. Nessuno viene avvisato.",
  "Puedes cambiarla cuando quieras. No se avisa a nadie.", "Μπορείς να το αλλάξεις όποτε θέλεις. Κανείς δεν ειδοποιείται."),
 ("Video of round", "Video del round", "Vídeo de la ronda", "Βίντεο του γύρου"),
 ("There is no video of this round.", "Non c'è un video di questo round.", "No hay vídeo de esta ronda.",
  "Δεν υπάρχει βίντεο αυτού του γύρου."),
 ("A participant's words are left out", "Le parole di un partecipante sono escluse", "Las palabras de un participante se han omitido",
  "Τα λόγια ενός συμμετέχοντα έχουν αφαιρεθεί"),
]

def add_dict(h):
    i = h.find('window.TCI18N_DICT={')
    if i < 0: sys.exit('no TCI18N_DICT')
    j = i + len('window.TCI18N_DICT={')
    end = h.find('</script>', j)
    add = ''
    for en, it, es, el in T:
        k = json.dumps(en, ensure_ascii=False) + ':'
        if k in h[j:end]: continue
        add += k + json.dumps([it, es, el], ensure_ascii=False) + ','
    return h[:j] + add + h[j:]

def rep(h, old, new, f):
    if h.count(old) != 1: sys.exit('anchor %d times in %s: %r' % (h.count(old), f, old[:90]))
    return h.replace(old, new, 1)

PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l11-6.5z" fill="currentColor"/></svg>'
CHIP_CSS = ('<style id="tc-vconv-css">.ct .vid,.vidm{display:inline-flex;align-items:center;gap:4px;flex:none;color:var(--soft);font-size:12px;'
            'padding:2px 8px 2px 6px;border-radius:99px;border:1px solid var(--line)}.ct .vid{margin-left:auto}.ct .vid+.rn{margin-left:8px}'
            '.ct .vid svg,.vidm svg{width:11px;height:11px}</style>')
CHIP_JS = 'const VIDCHIP=\'<span class="vid">' + PLAY + '<span>Video</span></span>\';/*tc-vconv*/'

def lists():
    # My conversations
    f = os.path.join(ROOT, 'help/live-pages/myconversations.html'); h = open(f, encoding='utf8').read()
    if MARK not in h:
        h = rep(h, '/* ---------- Conversations ---------- */',
                '/* ---------- Conversations ---------- */\n' + CHIP_JS + 'D.forEach(r=>{if(' + json.dumps(VIDS) + '.includes(r.id))r.video=1});', f)
        h = rep(h, '<span class="rn">${r.rounds>1?`<span>Round</span> ${r.rounds}`:""}</span>',
                '${r.video?VIDCHIP:""}<span class="rn">${r.rounds>1?`<span>Round</span> ${r.rounds}`:""}</span>', f)
        k = h.rfind('</body>'); h = h[:k] + CHIP_CSS + h[k:]
        h = add_dict(h); open(f, 'w', encoding='utf8').write(h); print('patched', f)
    else: print('already patched', f)
    # Conversations
    f = os.path.join(ROOT, 'help/live-pages/discussions.html'); h = open(f, encoding='utf8').read()
    if MARK not in h:
        h = rep(h, 'D.forEach(d=>d.score=d.rounds*40+d.key/10);',
                'D.forEach(d=>d.score=d.rounds*40+d.key/10);' + CHIP_JS + 'D.forEach(d=>{if(' + json.dumps(VIDS) + '.includes(d.id))d.video=1});', f)
        h = rep(h, "'</span></span><span class=\"rn\">'+(d.rounds>1?", "'</span></span>'+(d.video?VIDCHIP:\"\")+'<span class=\"rn\">'+(d.rounds>1?", f)
        h = rep(h, "'</span></span></div><h2 data-noi18n>'+esc(d.title)",
                "'</span></span>'+(d.video?VIDCHIP:\"\")+'</div><h2 data-noi18n>'+esc(d.title)", f)
        k = h.rfind('</body>'); h = h[:k] + CHIP_CSS + h[k:]
        h = add_dict(h); open(f, 'w', encoding='utf8').write(h); print('patched', f)
    else: print('already patched', f)

PLAYER_HTML = '''<!--tc-vconv--><section class="vplay" id="vidBox" hidden aria-label="Video recording">
    <div class="vhd"><span class="vidm">''' + PLAY + '''<span>Video recording</span></span><span class="vrd" id="vRd"></span></div>
    <div class="vstage" id="vStage"><div class="vgrid" id="vGrid"></div><p class="vcap" id="vCap" aria-live="polite"></p>
      <button type="button" class="vbig" id="vBig" aria-label="Play">''' + PLAY + '''</button></div>
    <div class="vbar"><button type="button" class="vpb" id="vPlay" aria-label="Play">''' + PLAY + '''</button><span class="vtm" id="vTime">0:00 / 58:12</span>
      <div class="vprog" id="vProg" role="slider" aria-label="Position" tabindex="0"><i id="vFill"></i></div>
      <button type="button" class="vcc" id="vCC" aria-pressed="true" title="Captions">CC</button></div>
    <p class="vnote" id="vNote"></p>
    <div class="mine" id="vMine"><p>Your part in the video<small>You can change it any time. Nobody is told.</small></p>
      <span class="seg2" role="group" aria-label="Your part in the video"><button type="button" data-vme="face" aria-pressed="true">Face and voice</button><button type="button" data-vme="voice" aria-pressed="false">Voice only</button><button type="button" data-vme="out" aria-pressed="false">Not in the video</button></span></div>
  </section>
  <p class="vnone" id="vNone" hidden><span class="vidm">''' + PLAY + '''<span>Video</span></span> <span>There is no video of this round.</span></p>
  '''

PLAYER_CSS = '''<style id="tc-vconv-pcss">
.vplay{margin:6px 0 26px}
.vhd{display:flex;align-items:center;gap:10px;margin:0 0 10px;font-size:12.5px;color:var(--mute)}
.vidm{display:inline-flex;align-items:center;gap:5px;color:var(--soft);font-size:12.5px;padding:3px 10px 3px 8px;border-radius:99px;border:1px solid var(--line)}
.vidm svg{width:12px;height:12px}
.vstage{position:relative;aspect-ratio:16/9;border-radius:16px;overflow:hidden;background:#0B1028;border:1px solid var(--line)}
.vgrid{position:absolute;inset:8px 8px 8px;display:grid;grid-template-columns:repeat(3,1fr);grid-auto-rows:1fr;gap:6px}
.vtile{position:relative;border-radius:10px;overflow:hidden;background:#151B3D;display:grid;place-items:center;transition:box-shadow .25s}
.vtile.spk{box-shadow:0 0 0 2px #17C3C8}
.vtile.face{background:radial-gradient(120% 90% at 50% 20%,color-mix(in srgb,var(--a) 38%,#1B2350),#11163A 75%)}
.vtile.face svg{width:62%;height:auto;max-height:88%;align-self:end;color:var(--a);opacity:.95}
.vtile .vi{width:clamp(28px,22%,46px);aspect-ratio:1;border-radius:50%;display:grid;place-items:center;background:var(--a);color:#fff;font-weight:600;font-size:clamp(12px,2.2vw,17px)}
.vtile .vn{position:absolute;left:6px;bottom:6px;max-width:calc(100% - 12px);font-size:11px;line-height:1;padding:4px 7px;border-radius:6px;background:rgba(6,9,26,.65);color:#EEF1FF;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vtile .vn svg{width:10px;height:10px;vertical-align:-1px;margin-right:3px}
.vtile.out,.vtile.hid{background:transparent;border:1px dashed rgba(169,176,214,.28)}
.vtile.out .vx,.vtile.hid .vx{font-size:11.5px;color:var(--mute);text-align:center;padding:0 8px;line-height:1.35}
.vcap{position:absolute;left:50%;bottom:14px;transform:translateX(-50%);max-width:86%;margin:0;padding:6px 12px;border-radius:8px;background:rgba(6,9,26,.78);color:#fff;font-size:13.5px;line-height:1.4;text-align:center}
.vcap:empty,.vplay.nocc .vcap{display:none}
.vcap b{font-weight:600;color:#9EE7E9;margin-right:4px}
.vbig{position:absolute;inset:0;margin:auto;width:64px;height:64px;border-radius:50%;border:0;background:rgba(238,241,255,.92);color:#11163A;display:grid;place-items:center;cursor:pointer;box-shadow:0 8px 24px rgba(0,0,0,.35)}
.vbig svg{width:26px;height:26px;margin-left:3px}
.vplay.on .vbig{display:none}
.vbar{display:flex;align-items:center;gap:12px;margin-top:10px}
.vpb,.vcc{flex:none;border:1px solid var(--line);background:var(--surface);color:var(--fg);border-radius:9px;height:34px;min-width:34px;display:grid;place-items:center;cursor:pointer;font:inherit;font-size:12px;font-weight:600}
.vpb svg{width:15px;height:15px}
.vcc[aria-pressed=false]{color:var(--mute)}
.vtm{flex:none;font-size:12.5px;color:var(--soft);font-variant-numeric:tabular-nums}
.vprog{flex:1;height:6px;border-radius:3px;background:var(--line);cursor:pointer;position:relative}
.vprog i{position:absolute;left:0;top:0;bottom:0;border-radius:3px;background:#17C3C8;width:0}
.vnote{margin:10px 0 0;font-size:12.5px;color:var(--mute);line-height:1.5}
.vplay .mine{margin:14px 0 0}
.vnone{display:flex;align-items:center;gap:10px;margin:4px 0 22px;font-size:13px;color:var(--mute)}
@media (max-width:640px){.vgrid{grid-template-columns:repeat(3,1fr);inset:5px;gap:4px}.vtile .vn{font-size:10px;padding:3px 5px;left:4px;bottom:4px}.vtile.out .vx,.vtile.hid .vx{font-size:10px}.vcap{font-size:11px;line-height:1.3;bottom:6px;max-width:94%;padding:4px 8px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}.vbig{width:52px;height:52px}.vplay .seg2{flex-wrap:wrap}}
</style>'''

PLAYER_JS = r'''/* tc-vconv: video recording player on the saved conversation */
(function(){
var VID=__VID__;
var PLAY='__PLAY__',PAUSE='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 5h3.5v14H7zM13.5 5H17v14h-3.5z" fill="currentColor"/></svg>';
var MIC='<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 15a3 3 0 003-3V6a3 3 0 00-6 0v6a3 3 0 003 3zm5-3a5 5 0 01-10 0H5a7 7 0 006 6.9V21h2v-2.1A7 7 0 0019 12z"/></svg>';
var BODY='<svg viewBox="0 0 100 90" aria-hidden="true"><circle cx="50" cy="34" r="19" fill="currentColor"/><path d="M12 90c3-22 19-34 38-34s35 12 38 34z" fill="currentColor"/></svg>';
var DUR=58.2,t=0,play=false,tm=null,ME={};
function mins(s){var p=String(s).split(":");return (+p[0])*60+(+p[1])}
function fmt(m){var s=Math.round(m*60);return Math.floor(s/60)+":"+String(s%60).padStart(2,"0")}
function cur(){try{return rec()}catch(e){return null}}
function parts(r){var v=VID[r.id];var rd=r.rounds[r.rounds.length-1];var P={};rd.names.forEach(function(n,i){P[n]=(v.parts&&v.parts[n])||[i==rd.names.length-1&&!v.parts?"voice":"face",1]});
 if(rd.tx.some(function(l){return l[1]=="Gabriele"})&&!P.Gabriele)P.Gabriele=["face",0];
 if(S.role=="guest"&&P.Gabriele&&ME[r.id])P.Gabriele=[ME[r.id],P.Gabriele[1]];return P}
function tiles(){var r=cur();if(!r||!VID[r.id])return;var rd=r.rounds[r.rounds.length-1],P=parts(r),L=lineAt(),sp=L&&L[1];
 var ns=Object.keys(P),extra=(rd.people||ns.length)-ns.length,h="";
 ns.forEach(function(n){var m=P[n][0],wide=P[n][1],nm=who(n),a=AC[nm]||AC[n]||"#7C5CFF";
  if(S.role=="visitor"&&!wide&&m!="out")m="hid";
  var k=(n==sp&&m!="out"&&m!="hid")?" spk":"";
  if(m=="face")h+='<div class="vtile face'+k+'" style="--a:'+a+'">'+BODY+'<span class="vn" data-noi18n>'+esc(nm)+'</span></div>';
  else if(m=="voice")h+='<div class="vtile voice'+k+'" style="--a:'+a+'"><span class="vi">'+esc(nm[0])+'</span><span class="vn"><span data-noi18n>'+esc(nm)+'</span> · '+MIC+'<span>Voice only</span></span></div>';
  else h+='<div class="vtile '+(m=="hid"?"hid":"out")+'"><span class="vx">'+(m=="hid"?'<span>Shown only to the table</span>':'<span>Not in the video</span>')+'</span></div>'});
 for(var i=0;i<extra;i++)h+='<div class="vtile out"><span class="vx"><span>Not in the video</span></span></div>';
 $("vGrid").innerHTML=h;
 var c="";if(L){c=L[1]?'<b data-noi18n>'+esc(who(L[1]))+'</b><span data-noi18n>'+esc(L[2])+'</span>':'<span>A participant\'s words are left out</span>';
  if(L[1]=="Gabriele"&&S.role=="guest"&&S.mine=="out")c='<span>A participant\'s words are left out</span>'}
 $("vCap").innerHTML=play||t>0?c:"";
 $("vFill").style.width=(t/DUR*100)+"%";$("vTime").textContent=fmt(t)+" / "+fmt(DUR);
 var nv=0,no=extra;ns.forEach(function(n){if(P[n][0]=="voice")nv++;if(P[n][0]=="out")no++});
 $("vNote").innerHTML=S.role=="visitor"?'<span>You see only the parts people agreed to show outside the table.</span>':'<span>Each person chose how they appear in the video.</span>'+(nv?' · <span>Voice only</span>: '+nv:'')+(no?' · <span>Not in the video</span>: '+no:'');
 if(window.TCI18N&&TCI18N.refresh)try{TCI18N.refresh()}catch(e){}}
function lineAt(){var r=cur();if(!r)return null;var tx=r.rounds[r.rounds.length-1].tx,L=null;if(!(play||t>0))return null;tx.forEach(function(l){if(mins(l[0])<=t)L=l});return L}
function setPlay(on){play=on;$("vidBox").classList.toggle("on",on||t>0);var b=$("vPlay");b.innerHTML=on?PAUSE:PLAY;b.setAttribute("aria-label",on?"Pause":"Play");
 clearInterval(tm);if(on)tm=setInterval(function(){t=Math.min(DUR,t+0.25);if(t>=DUR)setPlay(false);tiles()},250);tiles()}
function vidRender(){var r=cur();if(!r)return;var has=!!VID[r.id],last=S.round==r.rounds.length-1;
 $("vidBox").hidden=!(has&&last);$("vNone").hidden=!(has&&!last);
 if(!(has&&last)){setPlay(false);return}
 $("vRd").innerHTML=r.rounds.length>1?'<span>Round</span> '+r.rounds.length:'';
 $("vMine").hidden=S.role!="guest"||!parts(r).Gabriele;
 var me=(parts(r).Gabriele||["face"])[0];document.querySelectorAll("[data-vme]").forEach(function(x){x.setAttribute("aria-pressed",x.dataset.vme==me)});
 tiles()}
$("vBig").onclick=function(){setPlay(true)};
$("vPlay").onclick=function(){setPlay(!play)};
$("vCC").onclick=function(){var on=this.getAttribute("aria-pressed")!="true";this.setAttribute("aria-pressed",on);$("vidBox").classList.toggle("nocc",!on)};
$("vProg").onclick=function(e){var b=this.getBoundingClientRect();t=Math.max(0,Math.min(DUR,(e.clientX-b.left)/b.width*DUR));$("vidBox").classList.add("on");tiles()};
$("vProg").onkeydown=function(e){if(e.key=="ArrowRight"||e.key=="ArrowLeft"){t=Math.max(0,Math.min(DUR,t+(e.key=="ArrowRight"?1:-1)));tiles();e.preventDefault()}};
document.querySelectorAll("[data-vme]").forEach(function(b){b.onclick=function(){var r=cur();ME[r.id]=b.dataset.vme;vidRender()}});
var _r=render;render=function(){_r.apply(this,arguments);try{vidRender()}catch(e){}};
try{vidRender()}catch(e){}
})();
'''

VIDDATA = {
 "free-will": {"parts": {"Gregory": ["face", 1], "Gabriele": ["face", 0], "Lena": ["face", 1], "Tom": ["voice", 1], "Ana": ["face", 0]}},
 "where-home": {}, "wind": {},
}

def library():
    f = os.path.join(ROOT, 'library/timecapsule-library.html'); h = open(f, encoding='utf8').read()
    if MARK in h: return print('already patched', f)
    h = rep(h, '<div class="people"><span class="stack" id="rStack"></span><span id="rPeople"></span></div>\n\n  <div class="grid">',
            '<div class="people"><span class="stack" id="rStack"></span><span id="rPeople"></span></div>\n\n  ' + PLAYER_HTML + '<div class="grid">', f)
    js = PLAYER_JS.replace('__VID__', json.dumps(VIDDATA)).replace("'__PLAY__'", json.dumps(PLAY))
    k = h.rfind('</body>'); h = h[:k] + PLAYER_CSS + h[k:]
    # the page's own script is one closure: put the player inside it, before its last "})();"
    i = h.find('function render(){'); j = h.find('</script>', i); e = h.rfind('})();', i, j)
    h = h[:e] + js + h[e:]
    h = add_dict(h); open(f, 'w', encoding='utf8').write(h); print('patched', f)

lists(); library()
