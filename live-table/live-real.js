/* Real video for the Live Table (test copy: timecapsule-live-table-real.html).
 *
 * The Live Table page was built as a prototype with sample people and a
 * scripted transcript. This file switches the copy to a real table:
 *   - a "Ready to join?" sheet asks for a name and a seat (Host, Take a chair,
 *     Listen in), then gets a pass from /api/video-token and joins LiveKit;
 *   - the chairs show real camera and sound; Mute, Stop video, Raise hand and
 *     Leave table control the real call;
 *   - Chat goes to the whole table or to one person; the host's "On screen"
 *     message shows over the video for everyone;
 *   - listeners hear and see the table and can send the host a message;
 *   - the host can mute someone, turn a camera off, remove someone and end
 *     the table (/api/video-host);
 *   - every table has its own room: ?table=<name>&title=<title> in the link.
 * Not real yet: accounts (people type a name), recording, the vote after the
 * table, Report and Block (they only show their screens).
 *
 * How it sits on the page. The page's own patches (People tab, private chat,
 * hands in order, hide a picture, tile sizes, "are you sure" questions...) read
 * the prototype's state: S.people, S.speaking, S.to, S.msgs, ME. They expect a
 * person to be known by the name on screen. So each person in the call gets a
 * label (their name, made unique) and that label is what goes into S and into
 * the tiles; LiveKit identities stay inside this file and on the wire.
 */
(function () {
  "use strict";
  var LK = window.LivekitClient;
  var qs = new URLSearchParams(location.search);
  var TABLE = (qs.get("table") || "free-will").toLowerCase().replace(/[^a-z0-9-]/g, "-").replace(/^-+/, "").slice(0, 48) || "free-will";
  var TITLE = qs.get("title") || (TABLE === "free-will" ? "Is free will an illusion?" : TABLE.replace(/-/g, " ").replace(/^./, function (c) { return c.toUpperCase(); }));
  var SEATS = 8;
  var LAB = {};          // identity -> label (the name shown, unique at this table)
  var IDS = {};          // label -> identity
  var ROLES = {};        // identity -> host | chair | listen
  var HANDS = {};        // identity -> true when the hand is up
  var ROWS = {};         // identity -> the person's row in S.people, kept between renders
  var VIDEOS = {};       // identity -> <video> element, reused between renders
  var room = null, live = false /* true once the connection is complete and everyone has a name */, pass = null, myName = "", myRole = "chair", joinedAt = 0, ending = 0, leaving = false;
  var allMuted = false, allSeen = false, unread = 0;
  var PHOTO = {};        /* identity -> a member's photo address */
  var member = null;     /* the signed-in account, when there is one: {name} */
  var satAsMember = false;
  var want = { cam: null, mic: null }, busy = { cam: false, mic: false };
  var pre = { mic: true, cam: true };   // the choice made on the join sheet
  var enc = new TextEncoder(), dec = new TextDecoder();
  var $ = function (id) { return document.getElementById(id); };
  var esc = function (s) { return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
  var T = function (x) { return window.TCI18N && TCI18N.t ? TCI18N.t(x) : x; };
  var F = function (x, n) { return T(x).split("{n}").join(n); };
  var nm = function (l) { return l === ME ? T("You") : l; };
  var roleOf = function (l) { return ROLES[IDS[l]]; };
  var origAv = window.av, origMind = window.mindBlown;
  var WALLS = [["#5b4632", "#e9b46a"], ["#5a3a55", "#f2a6c8"], ["#2f4f5a", "#7fd3e0"], ["#3d3a6e", "#c9a7ff"], ["#33515a", "#9fe3c8"], ["#4b4038", "#f2c14e"], ["#2f5140", "#b8e986"], ["#56403f", "#ff9e8a"]];
  function wall(id) { var h = 0; for (var i = 0; i < id.length; i++) h = (h * 31 + id.charCodeAt(i)) >>> 0; return WALLS[h % WALLS.length]; }
  /* names the prototype's own code treats specially: a real person with one of
     them gets an invisible mark so the page never mistakes them for the sample */
  var RESERVED = { Gabriele: 1, Gregory: 1, You: 1, all: 1, __screen: 1 };

  (function (D, N) { if (D) for (var k in N) if (!(k in D)) D[k] = N[k]; })(window.TCI18N_DICT, {
    "{n} sent you a message": ["{n} ti ha scritto", "{n} te ha escrito"],
    "Only {n} can unmute.": ["Solo {n} può riattivare il microfono.", "Solo {n} puede activar su micrófono."],
    "Only {n} can turn their camera back on": ["Solo {n} può riaccendere la sua videocamera", "Solo {n} puede volver a encender su cámara"],
    "You turned off {n}'s camera": ["Hai spento la videocamera di {n}", "Has apagado la cámara de {n}"],
    "The host turned your camera off. Only you can turn it back on.": ["Chi ospita ha spento la tua videocamera. Solo tu puoi riaccenderla.", "Quien organiza ha apagado tu cámara. Solo tú puedes volver a encenderla."],
    "Microphone": ["Microfono", "Micrófono"],
    "Camera": ["Videocamera", "Cámara"],
  });

  document.documentElement.classList.add("real");
  document.title = "SitDownSociety Live Table";

  /* ---------- 1. stop the prototype: sample people, scripted lines, timers ----------
     This runs while the page is still loading, right after the prototype's own
     script, so only ITS timers are cleared. The patches further down the page
     start theirs afterwards and keep running (hands in order, the welcome line,
     the host's "hasn't spoken yet" line, the one-time tips). */
  function stopPrototype() {
    var top = setTimeout(function () {}, 0);
    for (var i = 1; i <= top; i++) { clearTimeout(i); clearInterval(i); }
    S.people = []; S.questions = []; S.later = []; S.msgs = []; S.speaking = null; S.role = "guest"; S.to = "all";
    var tr = $("tr"); if (tr) tr.innerHTML = "";
    var h = document.querySelector(".ttl h1"); if (h) h.textContent = TITLE;
    var m = $("msgs"); if (m) m.innerHTML = '<div class="empty">' + esc(T("Send a note to the whole table or to one person. It appears on their screen without interrupting the call.")) + "</div>";
    setInterval(clock, 1000); clock();
    $("modtag").textContent = ""; $("endbtn").hidden = true;
    window.renderStage();
  }
  function elapsed() { return joinedAt ? Math.floor((Date.now() - joinedAt) / 1000) : 0; }
  function mmss(s) { return Math.floor(s / 60) + ":" + String(s % 60).padStart(2, "0"); }
  function clock() { var c = $("clock"); if (c) c.textContent = mmss(elapsed()); }
  var stampNow = function () { return mmss(elapsed()); };

  /* ---------- avatars: initials for real people ---------- */
  window.av = function (l) {
    if (!(l in IDS)) return origAv ? origAv(l) : "";
    var n = l.trim(), w = wall(IDS[l]);
    return '<svg viewBox="0 0 64 64" role="img" aria-label="' + esc(n) + '"><rect width="64" height="64" fill="' + w[0] + '"/><text x="32" y="41" text-anchor="middle" font-size="26" font-family="Sora,sans-serif" fill="' + w[1] + '">' + esc(n.charAt(0).toUpperCase()) + "</text>" +
      (PHOTO[IDS[l]] ? '<image href="' + esc(PHOTO[IDS[l]]) + '" width="64" height="64" preserveAspectRatio="xMidYMid slice"/>' : "") + "</svg>";
  };

  /* ---------- the people at the table ---------- */
  function people() {
    if (!room) return [];
    return [room.localParticipant].concat(Array.from(room.remoteParticipants.values()));
  }
  function seated() { return people().filter(function (p) { return ROLES[p.identity] !== "listen"; }); }
  function byLabel(l) {
    var id = IDS[l]; if (!room || !id) return null;
    return id === room.localParticipant.identity ? room.localParticipant : room.remoteParticipants.get(id) || null;
  }
  function learn(p) {
    var id = p.identity;
    var md = {}; try { md = JSON.parse(p.metadata || "{}") || {}; } catch (e) {}
    ROLES[id] = md.role || "chair";
    /* a member's photo: only an address of this site's own photo service is shown */
    if (/^\/api\/app\/photo\/[a-f0-9]+(\?v=\d+)?$/.test(md.photo || "")) PHOTO[id] = md.photo; else delete PHOTO[id];
    if (LAB[id]) return;
    var base = (p.name || "").trim() || T("Guest");
    if (RESERVED[base]) base += "\u200B";
    var l = base, k = 2;
    while (IDS[l]) l = base + " " + (k++);
    LAB[id] = l; IDS[l] = id;
  }
  function forget(id) {
    delete HANDS[id]; delete ROWS[id]; delete ROLES[id]; delete PHOTO[id];
    var v = VIDEOS[id]; if (v) { v.remove(); delete VIDEOS[id]; }
    if (LAB[id]) { delete IDS[LAB[id]]; delete LAB[id]; }
  }
  function syncPeople() {
    var lp = room.localParticipant;
    S.myMic = want.mic !== null ? want.mic : lp.isMicrophoneEnabled;
    S.myCam = want.cam !== null ? want.cam : lp.isCameraEnabled;
    /* tile rules: host first, then guests in the order they sat down; a guest sees their own picture last.
       Nobody moves when someone speaks. Same order on every screen apart from your own picture. */
    var list = seated();
    var rank = function (p) { return ROLES[p.identity] === "host" ? 0 : p === lp ? 2 : 1; };
    list.sort(function (a, b) { return rank(a) - rank(b) || (a.joinedAt || 0) - (b.joinedAt || 0) || (a.identity < b.identity ? -1 : a.identity > b.identity ? 1 : 0); });
    S.people = list.map(function (p) {
      var id = p.identity, me = p === lp, row = ROWS[id];
      if (!LAB[id]) learn(p);
      if (!row) row = ROWS[id] = { n: LAB[id], muted: false, hand: false, out: false };
      row.n = LAB[id];
      /* the page lowers a hand by itself once that person starts speaking: keep that, and tell the others when it's mine */
      if (row._h === true && row.hand === false && HANDS[id]) { delete HANDS[id]; if (me) data({ type: "hand", up: false }); }
      var mic = p.getTrackPublication(LK.Track.Source.Microphone), cam = p.getTrackPublication(LK.Track.Source.Camera);
      row.muted = me ? !S.myMic : (!mic || mic.isMuted);
      row.cam = me ? S.myCam : !!(cam && cam.track && !cam.isMuted);
      row.hand = row._h = !!HANDS[id];
      return row;
    });
  }
  /* iPhone Safari can draw a camera picture at its own size in the middle of the
     frame when the picture's shape arrives (or turns with the phone) after the
     element is placed. Laying the element out again makes it fill the frame. */
  function fillFix(v) {
    var again = function () {
      if (!v.isConnected) return;
      v.style.objectFit = "contain"; void v.offsetWidth; v.style.objectFit = "";
    };
    ["loadedmetadata", "resize", "playing"].forEach(function (n) { v.addEventListener(n, again); });
    [300, 1200, 3000].forEach(function (ms) { setTimeout(again, ms); });
  }
  /* ---------- pictures and sound that stop come back by themselves ----------
     A phone pauses pictures and sound when the browser is left, the screen locks or a permission question
     shows, and does not always start them again. Nobody should have to leave and come back for that. */
  function play(el) {
    try {
      var r = el.play();
      if (r && r.then) r.then(function () { if (el.tagName === "AUDIO") soundAsk(); }, function () { if (el.tagName === "AUDIO") soundAsk(); });
    } catch (e) {}
  }
  /* a phone can refuse to start sound again without a tap: then the "Tap to hear the table" button shows,
     and any tap on the page starts it too */
  function silent() { var a = $("raudio").querySelectorAll("audio"), n = 0; for (var i = 0; i < a.length; i++) if (a[i].paused) n++; return n; }
  function soundAsk() { var b = $("raudioon"); if (b && room && live) b.hidden = !silent() && room.canPlaybackAudio !== false; }
  function hearAgain() {
    if (!room || !live) return;
    Array.prototype.forEach.call($("raudio").querySelectorAll("audio"), function (a) { if (a.paused) play(a); });
    try { room.startAudio().catch(function () {}); } catch (e) {}
  }
  ["pointerdown", "touchend", "keydown"].forEach(function (n) { document.addEventListener(n, function () { if (room && live && silent()) hearAgain(); }, { capture: true, passive: true }); });
  function keepPlaying(v) {
    v.addEventListener("pause", function () { if (v.isConnected && !document.hidden) setTimeout(function () { if (v.isConnected && v.paused) play(v); }, 150); });
  }
  /* the screen stays awake during a table, where the browser allows it: a locked phone drops the pictures */
  var awake = null;
  function stayAwake() {
    try {
      if (!room || !live || document.hidden || awake || !navigator.wakeLock) return;
      navigator.wakeLock.request("screen").then(function (w) { awake = w; w.addEventListener("release", function () { if (awake === w) awake = null; }); }).catch(function () {});
    } catch (e) {}
  }
  function sleepOk() { try { if (awake) awake.release().catch(function () {}); } catch (e) {} awake = null; }
  /* back from a locked screen or another app: my own camera or microphone may have been ended by the phone */
  var reviving = false;
  function reviveMine() {
    if (!room || !live || reviving || myRole === "listen") return;
    var lp = room.localParticipant, jobs = [];
    [LK.Track.Source.Camera, LK.Track.Source.Microphone].forEach(function (src) {
      var pub = lp.getTrackPublication(src), t = pub && pub.track, m = t && t.mediaStreamTrack;
      if (t && !pub.isMuted && m && m.readyState === "ended" && t.restartTrack) jobs.push(t.restartTrack());
    });
    if (!jobs.length) return;
    reviving = true;
    Promise.all(jobs).catch(function () { toast(T("Your camera or microphone stopped. Tap its button below to switch it on again.")); }).then(function () { reviving = false; rerender(); });
  }
  function wakeMedia() {
    if (!room || !live || document.hidden) return;
    stayAwake(); reviveMine();
    Object.keys(VIDEOS).forEach(function (k) { var v = VIDEOS[k]; if (v.isConnected && v.paused) play(v); });
    hearAgain();
  }
  /* a picture of someone else that stands still for a while is attached afresh; if that does not help, it is asked for again */
  var STUCK = {};
  function watchPictures() {
    if (!room || !live || document.hidden) { STUCK = {}; return; }
    wakeMedia();
    var mine = room.localParticipant.identity, redo = false;
    Object.keys(VIDEOS).forEach(function (id) {
      var v = VIDEOS[id], q = room.remoteParticipants.get(id);
      if (id === mine || !q || !v.isConnected || !v.offsetWidth) { delete STUCK[id]; return; }   /* a hidden picture is paused on purpose */
      var pub = q.getTrackPublication(LK.Track.Source.Camera);
      if (!pub || !pub.track || pub.isMuted) { delete STUCK[id]; return; }
      var st = STUCK[id] || (STUCK[id] = { t: -1, n: 0, tries: 0 });
      if (v.currentTime !== st.t) { st.t = v.currentTime; st.n = 0; if (v.currentTime > 0) st.tries = 0; return; }
      if (++st.n < 3) return;           /* about nine seconds without a new frame */
      st.n = 0; st.tries++;
      if (st.tries === 1) { try { pub.track.detach(v); } catch (e) {} v.remove(); delete VIDEOS[id]; redo = true; }
      else if (st.tries === 2 && pub.setSubscribed) { try { pub.setSubscribed(false); setTimeout(function () { try { pub.setSubscribed(true); } catch (e) {} }, 400); } catch (e) {} }
    });
    if (redo) rerender();
  }
  var watchT = 0; /* started on entering: timers set while this file loads are cleared with the sample table's */
  ["visibilitychange", "pageshow", "focus", "online"].forEach(function (n) { (n === "visibilitychange" ? document : window).addEventListener(n, function () { setTimeout(wakeMedia, 200); setTimeout(wakeMedia, 1500); }); });

  function videoFor(p) {
    var pub = p.getTrackPublication(LK.Track.Source.Camera);
    var me = p === room.localParticipant;
    if (me && want.cam === false) return null;
    if (!pub || !pub.track || pub.isMuted) return null;
    var v = VIDEOS[p.identity];
    if (!v || v._track !== pub.track) {
      if (v && v._track) v._track.detach(v);
      v = pub.track.attach(); v._track = pub.track; v.className = "rvid" + (me ? " mine" : "");
      v.setAttribute("playsinline", ""); v.muted = true;
      fillFix(v); keepPlaying(v);
      VIDEOS[p.identity] = v;
    }
    return v;
  }

  /* ---------- the stage: real tiles, video elements kept between renders ---------- */
  window.renderStage = function () {
    var stage = $("stage"); if (!stage) return;
    if (room && live) syncPeople();
    var seen = {};
    var lis = myRole === "listen";
    S.people.forEach(function (row, i) {
      var l = row.n, me = l === ME, p = byLabel(l);
      if (!p) return;
      seen[l] = 1;
      try {
      var t = null;
      stage.querySelectorAll(".tile").forEach(function (x) { if (x.dataset.n === l) t = x; });
      if (!t) {
        t = document.createElement("div"); t.className = "tile"; t.dataset.n = l; t.tabIndex = 0;
        t.innerHTML = '<div class="face"></div><div class="ov"></div>';
        var w = wall(p.identity); t.style.setProperty("--wall", w[0]); t.style.setProperty("--lamp2", w[1]); t.style.setProperty("--d", (i * 0.7 % 4) + "s");
      }
      if (stage.children[i] !== t) stage.insertBefore(t, stage.children[i] || null);
      var host = ROLES[p.identity] === "host", muted = row.muted;
      t.classList.toggle("mod", host);
      t.classList.toggle("speaking", S.speaking === l && !muted);
      t.classList.toggle("muted", muted);
      var face = t.querySelector(".face"), v = videoFor(p);
      if (v) { if (face.firstChild !== v) { face.innerHTML = ""; face.appendChild(v); } face.classList.remove("camoff"); }
      else { if (!face.querySelector(".offav")) face.innerHTML = '<div class="offav">' + window.av(l) + "</div>"; face.classList.add("camoff"); }
      var canHost = myRole === "host" && !me, who = esc(nm(l)), dn = esc(l);
      var ov = '' +
        (row.hand ? '<span class="hand" title="' + esc(T("Wants to speak")) + '" aria-label="' + esc(T("Wants to speak")) + '">✋</span>' : "") +
        '<div class="nm">' + (muted ? I.micOff : I.mic) + "<span>" + who + "</span>" + (host ? "<small>" + esc(T("Host")) + "</small>" : "") + '<span class="bars"><i></i><i></i><i></i></span></div>' +
        (me || lis ? "" : '<button class="mbb" type="button" data-mb="' + dn + '" title="Mind-blown" aria-label="Mind-blown: ' + who + '">' + MB_SVG + "</button>") +
        (canHost ? '<div class="acts"><button class="act' + (muted ? " on" : "") + '" data-a="mute" data-n="' + dn + '" title="' + esc(T("Mute")) + " " + who + '" aria-label="' + esc(T("Mute")) + " " + who + '">' + (muted ? I.micOff : I.mic) + '</button><button class="act" data-a="msg" data-n="' + dn + '" title="' + esc(T("Chat with")) + " " + who + '" aria-label="' + esc(T("Chat with")) + " " + who + '">' + I.msg + '</button><button class="act danger" data-a="out" data-n="' + dn + '" title="' + esc(T("Remove")) + " " + who + '" aria-label="' + esc(T("Remove")) + " " + who + '">' + I.out + "</button></div>" : "");
      var o = t.querySelector(".ov"); if (o._h !== ov) { o.innerHTML = ov; o._h = ov; }
      } catch (e) {} /* one picture that fails never empties the table */
    });
    Array.from(stage.querySelectorAll(".tile")).forEach(function (t) { if (!seen[t.dataset.n]) t.remove(); });
    var empty = stage.querySelector(".rempty");
    if (!S.people.length) { if (!empty) stage.insertAdjacentHTML("beforeend", '<p class="rempty">' + esc(T("Nobody is at the table yet.")) + "</p>"); }
    else if (empty) empty.remove();
    stage.dataset.count = S.people.length;
    var ppn = $("ppn"); if (ppn) ppn.textContent = S.people.length;
    controls();
    if (lis) document.body.classList.toggle("rt"); /* lets the listener bar recount free chairs */
  };

  function controls() {
    var mm = $("mymic"), mc = $("mycam"), mh = $("myhand"), ma = $("muteall");
    if (mm) { mm.className = "cb" + (S.myMic ? "" : " off"); mm.innerHTML = (S.myMic ? I.mic : I.micOff).replace('class="mic"', "") + "<span>" + esc(T(S.myMic ? "Mute" : "Unmute")) + "</span>"; }
    if (mc) { mc.className = "cb" + (S.myCam ? "" : " off"); mc.innerHTML = (S.myCam ? I.cam : I.camOff) + "<span>" + esc(T(S.myCam ? "Stop video" : "Start video")) + "</span>"; }
    if (mh) { var up = !!(room && HANDS[room.localParticipant.identity]); mh.className = "cb" + (up ? " up" : ""); mh.innerHTML = '<b class="hico" aria-hidden="true">✋</b><span>' + esc(T(up ? "Lower hand" : "Raise hand")) + "</span>"; }
    /* "Mute everyone" stays pressed only while everyone is in fact muted */
    if (allMuted) {
      var oth = S.people.filter(function (p) { return p.n !== ME && roleOf(p.n) !== "listen"; });
      if (oth.every(function (p) { return p.muted; })) allSeen = true; else if (allSeen) allMuted = false;
    }
    if (ma) { ma.hidden = myRole !== "host"; ma.className = "cb" + (allMuted ? " off" : ""); ma.innerHTML = (allMuted ? I.mic : I.micOff).replace('class="mic"', "") + "<span>" + esc(T(allMuted ? "Let everyone speak" : "Mute everyone")) + "</span>"; }
  }

  /* ---------- people panel ----------
     Same rows as the prototype. The host sees a mute button and a camera button
     for each guest (a camera can be turned off, never on), then Chat and Remove;
     a guest sees one Chat button per person. */
  window.renderPeople = function () {
    if (room) syncPeople();
    var h = S.people, lis = people().filter(function (p) { return ROLES[p.identity] === "listen"; }).length;
    var iHost = myRole === "host", iListen = myRole === "listen";
    var ppn = $("ppn"); if (ppn) ppn.textContent = h.length;
    var head = $("pphead"); if (head) head.textContent = h.length + " " + T("at the table") + " · " + (SEATS - h.length > 0 ? (SEATS - h.length) + " " + T("chairs free") : T("table full")) + (lis ? " · " + lis + " " + T("listening") : "");
    var box = $("pp"); if (!box) return;
    var mark = function (off, on, lab) { return '<span class="ppm' + (off ? " off" : "") + '" role="img" title="' + esc(T(lab)) + '" aria-label="' + esc(T(lab)) + '">' + (off ? on[1] : on[0]) + "</span>"; };
    box.innerHTML = h.map(function (p) {
      var me = p.n === ME, host = roleOf(p.n) === "host", who = esc(nm(p.n)), dn = esc(p.n), camOff = p.cam === false;
      var st = host ? "<small>" + esc(T("Host")) + "</small>" : p.hand ? '<small style="color:#2CC5C9">' + esc(T("Wants to speak")) + "</small>" : p.muted ? '<small class="mu">' + esc(T("Muted")) + "</small>" : S.speaking === p.n ? '<small class="sp">' + esc(T("Speaking")) + "</small>" : ""; /* no "Listening" for people at the table: that word is for listeners */
      var chat = '<button class="act" data-a="msg" data-n="' + dn + '" aria-label="' + esc(T("Chat with")) + " " + who + '">' + I.msg + "</button>";
      var mc = "";
      if (iHost) {
        /* a muted microphone is shown, not offered: only that person can unmute */
        var mic = me || p.muted ? mark(p.muted, [I.mic, I.micOff], p.muted ? "Microphone off" : "Microphone on") : '<button class="act" data-a="mute" data-n="' + dn + '" aria-label="' + esc(T("Mute")) + " " + who + '">' + I.mic + "</button>";
        var cam = me ? mark(camOff, [I.cam, I.camOff], camOff ? "Camera off" : "Camera on") : '<button class="act camb' + (camOff ? " off" : "") + '" data-a="cam" data-n="' + dn + '" aria-label="' + (camOff ? who + "'s camera is off" : "Turn off " + who + "'s camera") + '">' + (camOff ? I.camOff : I.cam) + "</button>";
        mc = '<span class="ppmc">' + mic + cam + "</span>";
      }
      return '<div class="pp"><div class="a">' + window.av(p.n) + '</div><div class="i"><div>' + who + " </div>" + st + "</div>" + mc +
        (me || iListen ? "" : chat) +
        (me || !iHost ? "" : '<button class="act danger" data-a="out" data-n="' + dn + '" aria-label="' + esc(T("Remove")) + " " + who + '">' + I.out + "</button>") + "</div>";
    }).join("");
  };

  /* ---------- chat: real messages to everyone or to one person ----------
     A message keeps `to`: "all", or the label of the other person in a private
     chat (whoever wrote it), so the page's private-chat view shows both sides. */
  window.renderTo = function () {
    var sel = $("to"); if (!sel) return;
    var others = S.people.filter(function (p) { return p.n !== ME; }).sort(function (a, b) { return (roleOf(b.n) === "host") - (roleOf(a.n) === "host"); });
    var keep = S.to;
    sel.innerHTML = '<option value="all">' + esc(T("Everyone at the table")) + "</option>" + others.map(function (p) { return '<option value="' + esc(p.n) + '">' + esc(p.n) + (roleOf(p.n) === "host" ? " (" + esc(T("host")) + ")" : "") + " " + esc(T("only")) + "</option>"; }).join("");
    if (keep !== "__screen") sel.value = others.some(function (p) { return p.n === keep; }) ? keep : "all";
    if (sel.value !== keep && keep !== "__screen") S.to = "all";
    var q = $("quick"); if (q) q.innerHTML = "";
  };
  window.renderMsgs = function () {
    var box = $("msgs"); if (!box || !S.msgs.length) return;
    box.innerHTML = S.msgs.map(function (m) {
      var mine = m.from === ME, all = m.to === "all";
      var head = mine ? (all ? T("To everyone") : T("Only to") + " " + m.to) : m.from + (all ? "" : " · " + T("only to you"));
      return '<div class="bub' + (all ? "" : " priv") + (mine ? "" : " in") + '"><small>' + esc(head) + " · " + esc(m.at) + "</small>" + esc(m.t) +
        (!mine && !all && IDS[m.from] ? '<button type="button" class="rpl" data-rp="' + esc(m.from) + '">' + esc(T("Reply privately")) + "</button>" : "") + "</div>";
    }).join("");
    box.parentElement.scrollTop = box.parentElement.scrollHeight;
  };
  function say(t) {
    t = String(t || "").trim(); if (!t || !room) return;
    var sel = $("to"), to = sel ? sel.value : "all";
    if (to === "__screen") {
      if (myRole !== "host") return;
      S.msgs.push({ from: ME, to: "all", t: t, at: stampNow(), os: true }); window.renderMsgs();
      onScreen(ME, t); data({ type: "screen", t: t });
      toast(T("Shown on screen")); return;
    }
    if (to !== "all" && !IDS[to]) { S.to = "all"; window.renderTo(); return; }
    S.msgs.push({ from: ME, to: to, t: t, at: stampNow() }); window.renderMsgs();
    /* table chat goes to the people at the table, not to listeners */
    data({ type: "chat", all: to === "all", t: t }, to === "all" ? seated().filter(function (p) { return p !== room.localParticipant; }).map(function (p) { return p.identity; }) : [IDS[to]]);
  }
  window.send = say;

  /* ---------- the host's message over the video ---------- */
  function onScreen(from, t) {
    var b = $("qban"); if (!b) return;
    b.classList.remove("tc-fr");
    b.innerHTML = "<small data-noi18n>" + esc(nm(from)) + " · " + esc(T("Host")) + "</small><p>" + esc(t) + "</p>";
    b.hidden = false; clearTimeout(showBanner.t); showBanner.t = setTimeout(function () { b.hidden = true; }, 9000);
  }
  function offScreen() {
    var b = $("qban"); if (b && !b.classList.contains("tc-fr")) { b.hidden = true; clearTimeout(showBanner.t); }
  }

  /* ---------- mind-blown goes to everyone ---------- */
  window.mindBlown = function (to, from, remote) {
    if (origMind) origMind(to, from);
    if (!remote && from === ME && IDS[to]) data({ type: "mb", to: IDS[to] });
  };

  /* ---------- host actions ---------- */
  function openChat(n) {
    if (document.body.classList.contains("pnl-off")) { var b = $("pnlbtn"); if (b) b.click(); }
    S.to = n; window.setTab("msg"); window.renderTo();
    var x = $("txt"); if (x && !small.matches) x.focus();
  }
  window.act = function (a, n) {
    if (a === "msg") { openChat(n); return; }
    if (myRole !== "host" || !IDS[n]) return;
    var row = ROWS[IDS[n]];
    if (a === "mute") {
      if (row && row.muted) { toast(F("Only {n} can unmute.", n)); return; }
      hostCall("mute", IDS[n]).then(function (ok) { if (ok) { toast(T("You muted") + " " + n + ". " + T("They can unmute when you ask them to.")); data({ type: "muted" }, [IDS[n]]); } });
      return;
    }
    if (a === "cam") {
      if (row && row.cam === false) { toast(F("Only {n} can turn their camera back on", n)); return; }
      hostCall("camoff", IDS[n]).then(function (ok) { if (ok) { toast(F("You turned off {n}'s camera", n)); data({ type: "camoff" }, [IDS[n]]); } });
      return;
    }
    if (a === "out") {
      pending = n; $("dlga").innerHTML = window.av(n); $("dlgt").textContent = T("Remove") + " " + n + " " + T("from the table?");
      var w = $("why"); if (w) w.value = ""; $("scrim").hidden = false;
    }
  };
  function hostCall(action, identity) {
    return fetch("../api/video-host", { method: "POST", headers: { "Content-Type": "application/json", "X-Video-Pass": pass.token }, body: JSON.stringify({ action: action, identity: identity || "" }) })
      .then(function (r) { if (!r.ok) throw new Error(r.status); return true; })
      .catch(function () { toast(T("That didn't work. Try again in a moment.")); return false; });
  }

  /* ---------- data messages between people ---------- */
  window.addEventListener("sds-joinsound", function (e) { if (myRole === "host") data({ type: "joinsound", on: !!(e.detail && e.detail.on) }); });
  function data(obj, to) {
    if (!room) return;
    var opts = { reliable: true, topic: obj.type };
    if (to) { if (!to.length) return; opts.destinationIdentities = to; }
    room.localParticipant.publishData(enc.encode(JSON.stringify(obj)), opts).catch(function () {});
  }
  function onData(payload, from) {
    var m; try { m = JSON.parse(dec.decode(payload)); } catch (e) { return; }
    if (!from) return;
    var id = from.identity; learn(from);
    var l = LAB[id], host = ROLES[id] === "host";
    if (m.type === "chat" && myRole !== "listen") {
      var t = String(m.t).slice(0, 500);
      S.msgs.push({ from: l, to: m.all ? "all" : l, t: t, at: stampNow() }); window.renderMsgs();
      if (!chatVisible()) { unread++; badge(); toast(l + ": " + t.slice(0, 80)); }
    }
    /* a listener's message to the host arrives as a private line at the top of the host's Chat */
    if (m.type === "question" && myRole === "host") {
      S.questions.push({ from: l, lis: ROLES[id] === "listen", at: stampNow(), t: String(m.t).slice(0, 400) }); window.renderQin();
      if (!chatVisible()) { unread++; badge(); toast(F("{n} sent you a message", l)); }
    }
    if (m.type === "screen" && host) onScreen(l, String(m.t).slice(0, 500));
    if (m.type === "screenoff" && host) offScreen();
    if (m.type === "joinsound" && host) window.SDSJoinOff = !m.on; /* the host switched the join sound for the table */
    if (m.type === "hand") { if (m.up) HANDS[id] = true; else delete HANDS[id]; rerender(); }
    if (m.type === "mb" && m.to && LAB[m.to]) window.mindBlown(LAB[m.to], l, true);
    if (m.type === "floor" && host && myRole !== "listen") { floorPrompt(); }
    if (m.type === "muted" && host) { want.mic = null; toast(T("The host muted you. Unmute when it's your turn.")); rerender(); }
    if (m.type === "camoff" && host) { want.cam = null; toast(T("The host turned your camera off. Only you can turn it back on.")); rerender(); }
  }
  function floorPrompt() {
    if (room && room.localParticipant.isMicrophoneEnabled) return;
    var b = $("rfloor");
    if (!b) { document.body.insertAdjacentHTML("beforeend", '<div id="rfloor" role="status"><span></span><button type="button" class="go"></button><button type="button" class="no"></button></div>'); b = $("rfloor"); }
    b.querySelector("span").textContent = T("The host says everyone can speak again.");
    b.querySelector(".go").textContent = T("Unmute");
    b.querySelector(".no").textContent = T("Not now");
    b.hidden = false; clearTimeout(floorPrompt.t); floorPrompt.t = setTimeout(function () { b.hidden = true; }, 15000);
  }

  /* ---------- unread chat: the teal count on the Chat tab and the dot on "Chat & notes" ---------- */
  var small = window.matchMedia("(max-width:640px)");
  var root = document.documentElement;
  function panelOpen() { return !document.body.classList.contains("pnl-off"); }
  function chatVisible() { return panelOpen() && S.tab === "msg" && !document.hidden; }
  function badge() {
    if (chatVisible()) unread = 0;
    var q = $("qn"); if (!q) return;
    if (q.textContent !== String(unread)) q.textContent = unread;
    if (q.hidden !== !unread) q.hidden = !unread;
  }

  /* ---------- phones: the panel opens as a full-screen sheet ----------
     Below 640px "Chat & notes" in the bottom bar opens the panel over the whole
     screen, with an X to close it. One scroll area at a time, and the videos
     stay clean. The sheet simply follows the panel: open panel = sheet. */
  function sheetSync() { root.classList.toggle("rsheet", small.matches && panelOpen()); badge(); }
  function closePanel() {
    var a = document.activeElement; if (a && a.blur && a.closest && a.closest(".panel")) a.blur();
    var x = document.querySelector(".tabs .pnlx"); if (x) x.click(); else document.body.classList.add("pnl-off");
  }
  function rerender() { window.renderStage(); if (S.tab === "pp") window.renderPeople(); if (S.tab === "msg") window.renderTo(); }

  /* ---------- the "Ready to join?" sheet ---------- */
  var previewTracks = [], preDenied = false;
  /* a phone sends and asks for lighter video than a computer: six people in HD is too much for an older phone
     (a guest's iPhone from 2018 froze at a table of six) */
  var PHONE = /iPhone|iPod|Android.+Mobile/.test(navigator.userAgent) || (window.matchMedia && matchMedia("(pointer:coarse)").matches && Math.min(screen.width, screen.height) <= 500);
  function sendSize() { var P = LK.VideoPresets; return PHONE ? (P.h540 || P.h360 || P.h720) : P.h720; }
  var JMIC = '<svg viewBox="0 0 24 24"><path d="M12 3a3 3 0 0 0-3 3v6a3 3 0 0 0 6 0V6a3 3 0 0 0-3-3ZM5 11a7 7 0 0 0 14 0M12 18v3"/><path class="sl" d="M4 4l16 16"/></svg>';
  var JCAM = '<svg viewBox="0 0 24 24"><path d="M3 7h12v10H3zM15 10l6-3v10l-6-3"/><path class="sl" d="M4 4l16 16"/></svg>';
  function lobby(msg) {
    var w = $("ljs");
    if (!w) { document.body.insertAdjacentHTML("beforeend", '<div id="ljs" class="rjs" role="dialog" aria-modal="true" aria-labelledby="ljsh"></div>'); w = $("ljs"); }
    w.classList.add("rjs");
    var name = myName; try { name = name || localStorage.getItem("tc-video-name") || ""; } catch (e) {}
    w.innerHTML = '<div class="lc"><div><div class="pv" id="rpv"><div class="me"></div><span class="offt"><span>' + esc(T("Camera is off")) + '</span></span></div>' +
      '<div class="ctl" id="rctl"><button type="button" class="jic" data-rc="mic" aria-label="' + esc(T("Microphone")) + '" title="' + esc(T("Microphone")) + '">' + JMIC + '</button><button type="button" class="jic" data-rc="cam" aria-label="' + esc(T("Camera")) + '" title="' + esc(T("Camera")) + '">' + JCAM + "</button></div>" +
      '<div class="rmic" id="rmic" hidden><select id="rmicsel" hidden aria-label="' + esc(T("Microphone")) + '"></select><div class="rlvl" id="rlvl" title="' + esc(T("Your microphone's sound level")) + '"><i></i></div><p class="rmich" id="rmich" hidden></p></div></div>' +
      '<div><span class="lv">LIVE</span><h2 id="ljsh">' + esc(T("Ready to join?")) + '</h2><p class="tt" data-noi18n>' + esc(TITLE) + '</p><p class="sub" id="rsub">' + esc(T("A real table with camera and sound.")) + "</p>" +
      /* iPhone browsers other than Safari ask for the camera again and again: one quiet line */
      (/CriOS|FxiOS|EdgiOS|OPiOS/.test(navigator.userAgent) ? '<p class="sub" id="rsaf">' + esc(T("On an iPhone, Safari works best here. It remembers that you allowed the camera.")) + "</p>" : "") +
      '<p class="lab">' + esc(T("Your name")) + '</p><div class="al"><input id="rname" maxlength="40" autocomplete="name" value="' + esc(name) + '" placeholder="' + esc(T("How others will see you")) + '"></div>' +
      '<p class="lab" style="margin-top:14px">' + esc(T("Where you sit")) + '</p><div class="seg" id="rseat"><button type="button" data-rs="host"><span>' + esc(T("Host")) + '</span></button><button type="button" data-rs="chair"><span>' + esc(T("Take a chair")) + '</span></button><button type="button" data-rs="listen"><span>' + esc(T("Listen in")) + "</span></button></div>" +
      '<p class="rmsg" id="rmsg" role="status">' + esc(msg || "") + "</p>" +
      '<div class="ljacts"><button type="button" id="rcopy">' + esc(T("Copy invite link")) + '</button><button type="button" class="go" id="rgo">' + esc(T("Join the table")) + "</button></div></div></div>";
    w.hidden = false;
    seat(myRole);
    var i = $("rname"); if (i && !i.value) i.focus();
    account();
  }
  /* Someone signed in to SitDownSociety sits down under their account name:
     the name can't be changed here. Everyone else types a name as before. */
  function hasAccount(token) {
    try { return !!JSON.parse(JSON.parse(atob(String(token).split(".")[1].replace(/-/g, "+").replace(/_/g, "/"))).metadata).uid; } catch (e) { return false; }
  }
  function account() {
    var lock = function () {
      var i = $("rname"); if (!i || !member) return;
      i.value = member.name; i.readOnly = true; i.classList.add("locked"); if (document.activeElement === i) i.blur();
    };
    if (member) { lock(); return; }
    if (member === false) return;
    fetch("../api/app/me", { credentials: "same-origin" }).then(function (r) { return r.ok ? r.json() : null; }).then(function (j) {
      if (j && j.ok && j.me && j.me.name) { member = { name: j.me.name }; myName = j.me.name; lock(); } else member = false;
    }).catch(function () { member = false; });
  }
  function paintPre() {
    var pv = $("rpv"), ctl = $("rctl"); if (!pv || !ctl) return;
    var lis = myRole === "listen";
    ctl.hidden = lis;
    ctl.querySelectorAll("[data-rc]").forEach(function (b) { b.setAttribute("aria-pressed", pre[b.dataset.rc] ? "true" : "false"); });
    if (lis) return;
    var has = previewTracks.some(function (t) { return t.kind === "video"; });
    pv.classList.toggle("off", !pre.cam || !has);
    if (!pre.cam) pv.querySelector(".offt span").textContent = T("Camera is off");
    /* what the preview shows is what the table will get: a switched-off camera or microphone joins switched off */
    previewTracks.forEach(function (t) {
      var on = t.kind === "video" ? pre.cam : pre.mic;
      try { if (t.mediaStreamTrack) t.mediaStreamTrack.enabled = on; } catch (e) {}
    });
  }
  function seat(r) {
    myRole = r;
    document.querySelectorAll("#rseat [data-rs]").forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.rs === r); });
    var pv = $("rpv");
    if (r === "listen") { stopPreview(); if (pv) { pv.classList.add("off"); pv.querySelector(".offt span").textContent = T("Listening: your camera and microphone stay off"); } }
    else startPreview();
    paintPre(); micList(); if (r !== "listen" && preMic() && !meter) meterOn();
  }
  function startPreview() {
    var pv = $("rpv"); if (!pv || previewTracks.length || !LK) return;
    pv.querySelector(".offt span").textContent = T("Starting your camera…");
    pv.classList.add("off");
    LK.createLocalTracks({ audio: micWish() ? { deviceId: micWish() } : true, video: { resolution: sendSize().resolution, facingMode: "user" } }).then(function (tr) {
      if (myRole === "listen" || !$("rpv")) { tr.forEach(function (t) { t.stop(); }); return; }
      previewTracks = tr; preDenied = false;
      var v = tr.find(function (t) { return t.kind === "video"; });
      if (v) { var el = v.attach(); el.setAttribute("playsinline", ""); pv.insertBefore(el, pv.firstChild); pv.classList.remove("off"); }
      paintPre(); micList(); meterOn();
    }).catch(function () { preDenied = true; var pv = $("rpv"); if (pv) pv.querySelector(".offt span").textContent = T("Camera or microphone not allowed. Check your browser settings."); });
  }
  /* ---------- which microphone, and whether it hears you (join sheet only) ----------
     A host once sat at a table on a virtual device of another app and nobody heard him. The sheet now shows
     the microphones to choose from when there is more than one, and a level that moves when you speak. */
  function micWish() { try { return localStorage.getItem("tc-video-mic") || ""; } catch (e) { return ""; } }
  function preMic() { for (var i = 0; i < previewTracks.length; i++) if (previewTracks[i].kind === "audio") return previewTracks[i]; return null; }
  function micList() {
    var box = $("rmic"), sel = $("rmicsel"), t = preMic();
    if (!box || !sel) return;
    box.hidden = !t || myRole === "listen" || !pre.mic;
    if (!t || !navigator.mediaDevices || !navigator.mediaDevices.enumerateDevices) return;
    navigator.mediaDevices.enumerateDevices().then(function (all) {
      var mics = all.filter(function (d) { return d.kind === "audioinput" && d.label; });
      var real = mics.filter(function (d) { return d.deviceId !== "default" && d.deviceId !== "communications"; });
      if (real.length) mics = real;
      var cur = ""; try { cur = (t.mediaStreamTrack.getSettings() || {}).deviceId || ""; } catch (e) {}
      if (cur === "default" || !mics.some(function (d) { return d.deviceId === cur; })) {
        var lab = ""; try { lab = t.mediaStreamTrack.label || ""; } catch (e) {}
        var m = mics.filter(function (d) { return lab && (d.label === lab || lab.indexOf(d.label) >= 0); })[0];
        if (m) cur = m.deviceId;
      }
      sel.innerHTML = mics.map(function (d) { return '<option value="' + esc(d.deviceId) + '"' + (d.deviceId === cur ? " selected" : "") + ">" + esc(d.label) + "</option>"; }).join("");
      sel.hidden = mics.length < 2;   /* one microphone: nothing to choose */
    }).catch(function () {});
  }
  function micPick(id) {
    var t = preMic(); if (!t || !id) return;
    try { localStorage.setItem("tc-video-mic", id); } catch (e) {}
    meterOff();
    var go = t.setDeviceId ? t.setDeviceId(id) : t.restartTrack ? t.restartTrack({ deviceId: id }) : Promise.resolve();
    Promise.resolve(go).catch(function () {}).then(function () { paintPre(); micList(); meterOn(); });
  }
  var meter = null;
  function meterOff() {
    if (!meter) return;
    try { cancelAnimationFrame(meter.raf); clearTimeout(meter.tm); meter.src.disconnect(); meter.ctx.close(); } catch (e) {}
    meter = null;
    var h = $("rmich"); if (h) h.hidden = true;
  }
  function meterOn() {
    meterOff();
    var t = preMic(), bar = $("rlvl"), C = window.AudioContext || window.webkitAudioContext;
    if (!t || !bar || !C || !t.mediaStreamTrack || !pre.mic || myRole === "listen") return;
    try {
      var ctx = new C(), src = ctx.createMediaStreamSource(new MediaStream([t.mediaStreamTrack])), an = ctx.createAnalyser();
      an.fftSize = 512; src.connect(an);
      var buf = new Uint8Array(an.fftSize), fill = bar.firstChild, heard = false, m = meter = { ctx: ctx, src: src, raf: 0, tm: 0 };
      var tick = function () {
        if (meter !== m) return;
        an.getByteTimeDomainData(buf);
        var pk = 0; for (var i = 0; i < buf.length; i++) { var d = Math.abs(buf[i] - 128); if (d > pk) pk = d; }
        var lv = Math.min(1, pk / 60);
        if (pk > 4) { heard = true; var h = $("rmich"); if (h && !h.hidden) h.hidden = true; }
        fill.style.width = Math.round(lv * 100) + "%";
        bar.hidden = ctx.state !== "running";   /* a phone starts this only after a tap: no bar is better than a dead one */
        m.raf = requestAnimationFrame(tick);
      };
      tick();
      /* silence for a while: say so, calmly */
      m.tm = setTimeout(function () {
        var h = $("rmich");
        if (meter === m && h && !heard && ctx.state === "running" && pre.mic) { h.textContent = T($("rmicsel") && !$("rmicsel").hidden ? "No sound from this microphone yet. Say something, or choose another one." : "No sound from your microphone yet. Say something to try it."); h.hidden = false; }
      }, 5000);
    } catch (e) { meter = null; }
  }
  window.addEventListener("change", function (e) { if (e.target && e.target.id === "rmicsel") micPick(e.target.value); }, true);
  try { navigator.mediaDevices.addEventListener("devicechange", function () { if ($("rmic")) micList(); }); } catch (e) {}

  function stopPreview() {
    meterOff();
    previewTracks.forEach(function (t) { t.detach().forEach(function (el) { el.remove(); }); t.stop(); });
    previewTracks = [];
  }
  var ERR = {
    not_configured: "Video isn't switched on yet. The video keys still need to be added to the site.",
    wrong_keys: "Video keys don't match. Copy the API key and secret again from LiveKit into the site settings.",
    wrong_url: "The video server can't be reached. Check the LiveKit URL in the site settings.",
    table_full: "All the chairs are taken. You can still listen in.",
    host_taken: "This table already has a host. Take a chair or listen in.",
    bad_name: "Write your name first.",
    not_host: "Only the host of this table can take the Host seat. Take a chair or listen in.",
    confirm_email: "Open the link in the email we sent you first, then come back.",
    no_table: "This table isn't open anymore.",
  };
  function join() {
    var i = $("rname"), name = i ? i.value.trim() : myName;
    var msg = $("rmsg");
    if (!name) { if (msg) msg.textContent = T(ERR.bad_name); if (i) i.focus(); return; }
    if (!LK) { if (msg) msg.textContent = T("The video library didn't load. Check the connection and reload."); return; }
    myName = name; try { localStorage.setItem("tc-video-name", name); } catch (e) {}
    var go = $("rgo"); if (go) go.disabled = true; if (msg) msg.textContent = T("Finding your chair…");
    connect(myRole).catch(function (e) {
      if (go) go.disabled = false;
      if (msg) msg.textContent = T(ERR[e.message] || "Couldn't connect to the video. Try again in a moment.");
    });
  }

  /* ---------- connecting ---------- */
  function connect(role) {
    return fetch("../api/video-token", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ name: myName, table: TABLE, role: role }) })
      .then(function (r) { return r.json().then(function (j) { if (!r.ok) throw new Error(j.error || "error"); return j; }); })
      .then(function (p) {
        pass = p; myRole = p.role; satAsMember = (!!member || hasAccount(p.token)) && p.role !== "listen";
        room = new LK.Room({
          /* a computer asks for pictures as sharp as its screen; a phone for at most twice its picture size */
          adaptiveStream: { pixelDensity: PHONE ? Math.min(2, window.devicePixelRatio || 2) : "screen" }, dynacast: true,
          videoCaptureDefaults: { resolution: sendSize().resolution, facingMode: "user" },
          audioCaptureDefaults: micWish() ? { deviceId: micWish() } : {},
          publishDefaults: { videoEncoding: sendSize().encoding, videoSimulcastLayers: PHONE ? [LK.VideoPresets.h180] : [LK.VideoPresets.h180, LK.VideoPresets.h360],
            /* an iPhone packs H.264 with its video chip; VP8 it has to work out in software */
            videoCodec: /iPhone|iPad|iPod/.test(navigator.userAgent) ? "h264" : "vp8" },
        });
        var E = LK.RoomEvent;
        room
          .on(E.ParticipantConnected, function (q) { learn(q); if (ROLES[q.identity] !== "listen" && window.SDSJoinSound) window.SDSJoinSound(); /* harp: someone took a chair */ if (myRole === "host" && window.SDSJoinOff) data({ type: "joinsound", on: false }, [q.identity]); var me = room && room.localParticipant.identity; if (me && HANDS[me]) data({ type: "hand", up: true }, [q.identity]); rerender(); })
          .on(E.ParticipantDisconnected, function (q) { forget(q.identity); rerender(); })
          .on(E.ParticipantMetadataChanged, function (m, q) { learn(q); rerender(); })
          .on(E.TrackSubscribed, function (track, pub, q) { if (track.kind === "audio") { var a = track.attach(); a.dataset.for = q.identity; $("raudio").appendChild(a); a.addEventListener("pause", function () { if (a.isConnected) setTimeout(function () { if (a.isConnected && a.paused) play(a); }, 150); }); } rerender(); })
          .on(E.TrackUnsubscribed, function (track) { if (track.kind === "audio") track.detach().forEach(function (a) { a.remove(); }); rerender(); })
          .on(E.TrackMuted, rerender).on(E.TrackUnmuted, rerender)
          .on(E.LocalTrackPublished, rerender).on(E.LocalTrackUnpublished, rerender)
          .on(E.ActiveSpeakersChanged, function (list) { var s = list.find(function (q) { return ROLES[q.identity] !== "listen"; }); S.speaking = s ? LAB[s.identity] || null : null; window.renderStage(); if (S.tab === "pp") window.renderPeople(); })
          .on(E.DataReceived, onData)
          .on(E.Disconnected, function (reason) { left(reason); })
          .on(E.Reconnecting, function () { toast(T("The connection dropped. Getting you back to the table…")); })
          .on(E.Reconnected, function () {
            /* back after a drop: everyone's picture and sound are attached afresh */
            Object.keys(VIDEOS).forEach(function (k) { var v = VIDEOS[k]; try { if (v._track) v._track.detach(v); } catch (e) {} v.remove(); delete VIDEOS[k]; });
            room.remoteParticipants.forEach(learn); rerender(); wakeMedia(); toast(T("You're back at the table."));
          })
          .on(E.AudioPlaybackStatusChanged, function () { var b = $("raudioon"); if (b) b.hidden = room.canPlaybackAudio; });
        return room.connect(p.url, p.token).then(function () {
          var lp = room.localParticipant;
          /* events can arrive before this point (a slow phone joining a table with people in it):
             nothing is drawn from them until everyone here has their name */
          ROWS = {}; live = true;
          learn(lp); room.remoteParticipants.forEach(learn);
          ME = LAB[lp.identity];
          joinedAt = joinedAt || Date.now();
          room.startAudio().catch(function () {});
          if (role !== "listen") {
            var pub;
            if (previewTracks.length) {
              /* a camera or microphone switched off on the join sheet is published muted, so nothing goes out first */
              meterOff();
              var tracks = previewTracks; previewTracks = [];
              pub = Promise.all(tracks.map(function (t) {
                var on = t.kind === "video" ? pre.cam : pre.mic;
                try { if (t.mediaStreamTrack) t.mediaStreamTrack.enabled = true; } catch (e) {}
                var ready = !on && t.mute ? Promise.resolve(t.mute()).catch(function () {}) : Promise.resolve();
                return ready.then(function () { return lp.publishTrack(t); });
              }));
            } else {
              /* no preview: ask at most once more, and not at all when the browser already said no */
              if (preDenied) { pub = Promise.resolve(); setTimeout(function () { toast(T("Your camera and microphone are off. Tap the buttons below to switch them on.")); }, 2500); }
              else if (pre.cam && pre.mic && lp.enableCameraAndMicrophone) pub = lp.enableCameraAndMicrophone();
              else pub = pre.cam ? lp.setCameraEnabled(true) : pre.mic ? lp.setMicrophoneEnabled(true) : Promise.resolve();
            }
            return pub.catch(function () {});
          }
          stopPreview();
        }).then(entered);
      });
  }
  function entered() {
    var w = $("ljs"); if (w) w.hidden = true;
    $("leftov").hidden = true; leaving = false;
    var lis = myRole === "listen";
    document.body.classList.toggle("lis", lis);
    S.role = myRole === "host" ? "mod" : "guest";
    /* the page's own clock and notes: times count from when you sat down, and your notebook starts empty */
    try { T0 = -Math.floor((joinedAt - START) / 1000); } catch (e) {}
    try { if (!NOTES[ME]) NOTES[ME] = []; window.renderNotes(); } catch (e) {}
    var sm = document.querySelector("#lbar .lon small");
    if (sm && sm.firstChild && sm.firstChild.nodeType === 3) sm.firstChild.nodeValue = T("live"); /* "about 15 seconds behind live" is not true of the real call */
    if (!watchT) watchT = setInterval(watchPictures, 3000);
    stayAwake();
    applyRoleReal();
    window.renderStage(); window.renderPeople(); window.renderTo(); window.renderQin(); badge();
    var b = $("raudioon"); if (b) b.hidden = room.canPlaybackAudio;
    toast(T(myRole === "host" ? "You're hosting. Share the invite link so others can sit down." : lis ? "You're listening." : "You took a chair. You're at the table now."));
  }
  function applyRoleReal() {
    var host = Array.from(room.remoteParticipants.values()).find(function (q) { return ROLES[q.identity] === "host"; });
    document.body.classList.toggle("guest", myRole !== "host");
    $("modtag").textContent = myRole === "host" ? T("★ You're hosting") : host ? T("Hosted by") + " " + (LAB[host.identity] || "") : T("Waiting for the host");
    $("endbtn").hidden = false;
    $("endbtn").textContent = T(myRole === "host" ? "End table" : myRole === "listen" ? "Stop listening" : "Leave table");
    ending = 0;
  }
  function left(reason) {
    var R = LK.DisconnectReason || {};
    Object.keys(VIDEOS).forEach(function (k) { VIDEOS[k].remove(); delete VIDEOS[k]; });
    $("raudio").innerHTML = "";
    var ov = $("leftov"), h = $("leftt"), ps = ov.querySelectorAll("p"), back = $("goback");
    var ended = reason === R.ROOM_DELETED, removed = reason === R.PARTICIPANT_REMOVED;
    if (leaving === "switch") return;
    if (panelOpen()) closePanel();
    offScreen();
    h.textContent = T(ended ? (myRole === "host" ? "You ended the table" : "The table has ended") : removed ? "The host asked you to leave" : "You left the table");
    if (ps[0]) ps[0].textContent = T(ended ? "Thank you for sitting at this table." : removed ? "You can't go back into this table." : "The table is still going. You can go back in while it's live.");
    if (ps[1]) ps[1].hidden = true;
    back.hidden = ended || removed;
    var rr = $("rrate"); if (rr) rr.remove();
    if (satAsMember) {
      if (ended) rate(ov.querySelector(".lacts"));
      else if (!removed && ps[1]) { ps[1].hidden = false; ps[1].textContent = T("Rating and tips open when the table ends. You'll have 7 days."); }
    }
    ov.hidden = false;
    reset();
  }
  /* ---------- after the table: how was it, and TimeCoins (members only, saved to their account) ----------
     The card is the members' page's own (app/rate.js), so both places look and work the same. */
  function rate(before) {
    if (!before) return;
    before.insertAdjacentHTML("beforebegin", '<div id="rrate"></div>');
    var box = $("rrate"), table = TABLE;
    var go = function () { if (window.SDSRate) window.SDSRate.one(box, table); };
    if (window.SDSRate) { go(); return; }
    var sc = document.createElement("script"); sc.src = "/app/rate.js"; sc.onload = go; document.head.appendChild(sc);
  }
  function reset() {
    sleepOk();
    room = null; live = false; S.people = []; S.speaking = null; S.to = "all"; HANDS = {}; ROWS = {}; LAB = {}; IDS = {}; ROLES = {};
    want.cam = want.mic = null; allMuted = false;
    window.renderStage();
  }

  /* ---------- buttons: intercept the prototype's handlers ---------- */
  window.addEventListener("click", function (e) {
    var t = e.target; if (!t || !t.closest) return;
    if (t.id === "ljs" && t.classList.contains("rjs")) { e.stopImmediatePropagation(); return; }
    if (t.closest("#rgo")) { e.stopImmediatePropagation(); join(); return; }
    if (t.closest("#rcopy")) { e.stopImmediatePropagation(); copyLink(); return; }
    var s = t.closest("#rseat [data-rs]"); if (s) { e.stopImmediatePropagation(); seat(s.dataset.rs); return; }
    var c = t.closest("#rctl [data-rc]"); if (c) { e.stopImmediatePropagation(); pre[c.dataset.rc] = !pre[c.dataset.rc]; paintPre(); micList(); if (pre.mic) meterOn(); else meterOff(); return; }
    if (t.closest("#rfloor .go")) { e.stopImmediatePropagation(); $("rfloor").hidden = true; if (room && !room.localParticipant.isMicrophoneEnabled) toggle("mic"); return; }
    if (t.closest("#rfloor .no")) { e.stopImmediatePropagation(); $("rfloor").hidden = true; return; }
    if (t.closest("#raudioon")) { e.stopImmediatePropagation(); hearAgain(); return; }
    if (t.closest(".tabs .rx")) { e.stopImmediatePropagation(); closePanel(); return; }
    if (!room && !t.closest("#goback")) return;
    if (t.closest("#endbtn")) {
      /* leave-sure/patch.py asks "are you sure?" first, then clicks again with tcLeaveOk set */
      if (window.tcLeaveAsk && !window.tcLeaveOk && myRole !== "listen") return;
      e.preventDefault(); e.stopImmediatePropagation();
      if (myRole === "host") {
        if (!window.tcLeaveAsk && Date.now() - ending > 5000) { ending = Date.now(); $("endbtn").textContent = T("Tap again to end for everyone"); setTimeout(function () { if (room && Date.now() - ending >= 5000) $("endbtn").textContent = T("End table"); }, 5100); return; }
        hostCall("end").then(function (ok) { if (!ok && room) room.disconnect(); });
        return;
      }
      leaving = true; room.disconnect(); return;
    }
    if (t.closest("#goback")) { e.stopImmediatePropagation(); $("leftov").hidden = true; lobby(); return; }
    if (t.closest("#mymic")) { e.stopImmediatePropagation(); toggle("mic"); return; }
    if (t.closest("#mycam")) { e.stopImmediatePropagation(); toggle("cam"); return; }
    if (t.closest("#myhand")) {
      e.stopImmediatePropagation();
      var me = room.localParticipant.identity, up = !HANDS[me];
      if (up) HANDS[me] = true; else delete HANDS[me];
      data({ type: "hand", up: up }); toast(T(up ? "Your hand is up" : "Hand lowered")); rerender(); return;
    }
    var rp = t.closest("#msgs .bub.priv.in");
    if (rp && rp.querySelector(".rpl")) { e.stopImmediatePropagation(); openChat(rp.querySelector(".rpl").getAttribute("data-rp")); return; }
    if (t.closest("#muteall")) {
      e.stopImmediatePropagation(); if (myRole !== "host") return;
      if (!allMuted) {
        S.people.filter(function (p) { return p.n !== ME && !p.muted; }).forEach(function (p) { hostCall("mute", IDS[p.n]); data({ type: "muted" }, [IDS[p.n]]); });
        allMuted = true; allSeen = false; setTimeout(function () { allSeen = true; controls(); }, 4000);
        toast(T("Everyone is muted. Tap the same button to let everyone speak again."));
      } else {
        /* LiveKit doesn't let a host switch someone's microphone on (good for privacy),
           so each person gets a calm prompt with an Unmute button instead. */
        data({ type: "floor" }); allMuted = false; toast(T("Everyone can speak again. They unmute themselves when they want to talk."));
      }
      controls(); return;
    }
    if (t.closest("#confirm")) { e.stopImmediatePropagation(); var n = pending; $("scrim").hidden = true; pending = null; if (n && IDS[n]) hostCall("remove", IDS[n]).then(function (ok) { if (ok) toast(n + " " + T("was removed from the table")); }); return; }
    if (t.closest("#ljoin")) { e.stopImmediatePropagation(); switchTo("chair"); return; }
    /* "Take it down": the page hides the host's message here; tell the others too */
    if (t.closest(".tc-ostake button") && myRole === "host") { data({ type: "screenoff" }); return; }
  }, true);
  window.addEventListener("submit", function (e) {
    if (!e.target || !room) return;
    if (e.target.id === "compose") {
      e.preventDefault(); e.stopImmediatePropagation();
      var i = $("txt"), v = i.value; i.value = ""; try { i.dispatchEvent(new Event("input", { bubbles: true })); } catch (er) {} /* the writing box goes back to one line */ say(v); return;
    }
    if (e.target.id !== "lform") return;
    e.preventDefault(); e.stopImmediatePropagation();
    var q = $("lq"), t = q.value.trim(); if (!t) { q.focus(); return; }
    var hosts = Array.from(room.remoteParticipants.values()).filter(function (p) { return ROLES[p.identity] === "host"; }).map(function (p) { return p.identity; });
    if (!hosts.length) { toast(T("There's no host at the table right now.")); return; }
    data({ type: "question", t: t }, hosts);
    q.value = ""; e.target.hidden = true;
    var b = $("lask"); if (b) { b.hidden = false; b.disabled = true; setTimeout(function () { b.disabled = false; }, 10 * 60 * 1000); }
    var s = $("lsent"); if (s) s.hidden = false;
  }, true);
  window.addEventListener("keydown", function (e) {
    var w = $("ljs");
    if (e.key === "Escape" && w && w.classList.contains("rjs") && !w.hidden) e.stopImmediatePropagation();
    if (e.key === "Enter" && e.target && e.target.id === "rname") { e.preventDefault(); join(); }
  }, true);

  // Phones: typing uses Safari's own behaviour (it moves the box above the
  // keyboard by itself). We only hide the bottom control bar while a box in
  // the panel has focus, so it can't float over the keyboard, and keep the
  // keyboard open after Send. Earlier attempts to position things by script
  // fought Safari on real iPhones.
  function inPanel(el) { return !!(el && el.closest && el.closest(".panel") && el.matches("input, textarea, select")); }
  document.addEventListener("focusin", function (e) { if (inPanel(e.target)) root.classList.add("rtyping"); });
  document.addEventListener("focusout", function () {
    setTimeout(function () { if (!inPanel(document.activeElement)) root.classList.remove("rtyping"); }, 120);
  });
  document.addEventListener("mousedown", function (e) {
    if (root.classList.contains("rtyping") && e.target.closest && e.target.closest(".panel .send, .panel .quick button")) e.preventDefault();
  }, true);

  function switchTo(role) {
    if (!room) return;
    leaving = "switch";
    var old = room; room = null; live = false;
    old.disconnect().then(function () {
      reset();
      myRole = role; leaving = false;
      return connect(role);
    }).catch(function (e) { toast(T(ERR[e.message] || "Couldn't connect to the video. Try again in a moment.")); lobby(); });
  }
  function toggle(kind) {
    if (!room || myRole === "listen") return;
    var lp = room.localParticipant;
    var now = kind === "cam" ? lp.isCameraEnabled : lp.isMicrophoneEnabled;
    want[kind] = !(want[kind] !== null ? want[kind] : now);
    rerender();
    if (busy[kind]) return;
    busy[kind] = true;
    var step = function (n) {
      var cur = kind === "cam" ? lp.isCameraEnabled : lp.isMicrophoneEnabled;
      if (n > 3 || want[kind] === null || want[kind] === cur) return Promise.resolve();
      var target = want[kind];
      return (kind === "cam" ? lp.setCameraEnabled(target) : lp.setMicrophoneEnabled(target)).then(function () { return step(n + 1); });
    };
    step(0).catch(function (e) { return e || true; }).then(function (err) {
      var asked = want[kind]; want[kind] = null; busy[kind] = false; rerender();
      var cur = kind === "cam" ? lp.isCameraEnabled : lp.isMicrophoneEnabled;
      /* switching on did not work: say why, so nobody keeps tapping a button that does nothing */
      if (asked === true && !cur) {
        var nm = err && err.name, what = T(kind === "cam" ? "camera" : "microphone");
        toast(nm === "NotAllowedError" || nm === "SecurityError" ? T("This browser is blocking your") + " " + what + ". " + T("Allow it for this site in the browser's settings, then reload the page.")
          : nm === "NotFoundError" || nm === "NotReadableError" ? T("Your") + " " + what + " " + T("can't be reached. Close other apps that use it, then reload the page.")
          : T("Your") + " " + what + " " + T("didn't switch on. Reload the page and join again."));
      }
    });
  }
  function copyLink() {
    var u = new URL(location.href); u.hash = ""; u.search = "";
    u.searchParams.set("table", TABLE); u.searchParams.set("title", TITLE);
    var link = u.toString();
    var done = function () { var m = $("rmsg"); if (m) m.textContent = T("Invite link copied. Send it to the people you want at this table."); };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(link).then(done, function () { prompt(T("Copy this link"), link); });
    else prompt(T("Copy this link"), link);
  }

  /* ---------- start ---------- */
  stopPrototype();
  function boot() {
    document.body.insertAdjacentHTML("beforeend", '<div id="raudio" hidden></div><button type="button" id="raudioon" hidden>' + esc(T("Tap to hear the table")) + "</button>");
    var tabs = document.querySelector(".tabs");
    if (tabs) tabs.insertAdjacentHTML("beforeend", '<button class="rx" type="button" aria-label="' + esc(T("Close")) + '" title="' + esc(T("Close")) + '"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg></button>');
    /* the page's patches wrapped the functions above while it loaded; these sit outside them all */
    var setTab0 = window.setTab; window.setTab = function (t) { setTab0(t); badge(); };
    var qin0 = window.renderQin; window.renderQin = function () { qin0.apply(this, arguments); badge(); };
    new MutationObserver(sheetSync).observe(document.body, { attributes: true, attributeFilter: ["class"] });
    if (small.addEventListener) small.addEventListener("change", sheetSync);
    document.addEventListener("visibilitychange", badge);
    window.addEventListener("keydown", function (e) { if (e.key === "Escape" && root.classList.contains("rsheet")) closePanel(); });
    sheetSync();
    window.renderStage();
    lobby();
  }
  if (document.readyState === "complete") setTimeout(boot, 400);
  else window.addEventListener("load", function () { setTimeout(boot, 400); });
  window.addEventListener("beforeunload", function () { if (room) room.disconnect(); });
})();
