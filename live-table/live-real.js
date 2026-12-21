/* Real video for the Live Table (test copy: timecapsule-live-table-real.html).
 *
 * The Live Table page was built as a prototype with sample people and a
 * scripted transcript. This file switches the copy to a real table:
 *   - a "Ready to join?" sheet asks for a name and a seat (Host, Take a chair,
 *     Listen in), then gets a pass from /api/video-token and joins LiveKit;
 *   - the chairs show real camera and sound; Mute, Stop video, Raise hand and
 *     Leave table control the real call;
 *   - listeners hear and see the table and can send the host a question; the
 *     host's "Ask the table" shows it to everyone;
 *   - the host can mute or remove someone and end the table (/api/video-host);
 *   - every table has its own room: ?table=<name>&title=<title> in the link.
 * Not real yet: accounts (people type a name), live transcript, recording.
 */
(function () {
  "use strict";
  var LK = window.LivekitClient;
  var qs = new URLSearchParams(location.search);
  var TABLE = (qs.get("table") || "free-will").toLowerCase().replace(/[^a-z0-9-]/g, "-").replace(/^-+/, "").slice(0, 48) || "free-will";
  var TITLE = qs.get("title") || (TABLE === "free-will" ? "Is free will an illusion?" : TABLE.replace(/-/g, " ").replace(/^./, function (c) { return c.toUpperCase(); }));
  var NAMES = {};        // identity -> display name
  var ROLES = {};        // identity -> host | chair | listen
  var HANDS = {};        // identity -> true when the hand is up
  var VIDEOS = {};       // identity -> <video> element, reused between renders
  var room = null, pass = null, myName = "", myRole = "chair", joinedAt = 0, ending = 0, leaving = false;
  var allMuted = false;
  var want = { cam: null, mic: null }, busy = { cam: false, mic: false };
  var enc = new TextEncoder(), dec = new TextDecoder();
  var $ = function (id) { return document.getElementById(id); };
  var esc = function (s) { return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
  var T = function (x) { return window.TCI18N && TCI18N.t ? TCI18N.t(x) : x; };
  var nm = function (id) { return id === ME ? T("You") : (NAMES[id] || T("Guest")); };
  var origAv = window.av, origMind = window.mindBlown;
  var WALLS = [["#5b4632", "#e9b46a"], ["#5a3a55", "#f2a6c8"], ["#2f4f5a", "#7fd3e0"], ["#3d3a6e", "#c9a7ff"], ["#33515a", "#9fe3c8"], ["#4b4038", "#f2c14e"], ["#2f5140", "#b8e986"], ["#56403f", "#ff9e8a"]];
  function wall(id) { var h = 0; for (var i = 0; i < id.length; i++) h = (h * 31 + id.charCodeAt(i)) >>> 0; return WALLS[h % WALLS.length]; }

  document.documentElement.classList.add("real");
  document.title = "TimeCapsule Live Table";

  /* ---------- 1. stop the prototype: sample people, scripted lines, timers ---------- */
  function stopPrototype() {
    var top = setTimeout(function () {}, 0);
    for (var i = 1; i <= top; i++) { clearTimeout(i); clearInterval(i); }
    S.people = []; S.questions = []; S.later = []; S.msgs = []; S.speaking = null; S.role = "guest";
    var tr = $("tr"); if (tr) tr.innerHTML = '<div class="sys">' + esc(T("The live transcript comes in a later step. For now this table has real video and sound.")) + "</div>";
    var ph = document.querySelector("#p-tr .phead"); if (ph) ph.innerHTML = "<span>" + esc(T("Transcript")) + "</span><span>" + esc(T("Nothing is recorded yet")) + "</span>";
    var h = document.querySelector(".ttl h1"); if (h) h.textContent = TITLE;
    var m = $("msgs"); if (m) m.innerHTML = '<div class="empty">' + esc(T("Send a note to the whole table or to one person. It appears on their screen without interrupting the call.")) + "</div>";
    setInterval(clock, 1000); clock();
    $("modtag").textContent = ""; $("endbtn").hidden = true;
    window.renderStage();
  }
  function clock() {
    var c = $("clock"); if (!c) return;
    var s = joinedAt ? Math.floor((Date.now() - joinedAt) / 1000) : 0;
    c.textContent = Math.floor(s / 60) + ":" + String(s % 60).padStart(2, "0");
  }
  window.stamp = function () { var s = joinedAt ? Math.floor((Date.now() - joinedAt) / 1000) : 0; return Math.floor(s / 60) + ":" + String(s % 60).padStart(2, "0"); };

  /* ---------- avatars: initials for real people ---------- */
  window.av = function (id) {
    if (!(id in NAMES)) return origAv ? origAv(id) : "";
    var n = (NAMES[id] || "?").trim(), w = wall(id);
    return '<svg viewBox="0 0 64 64" role="img" aria-label="' + esc(n) + '"><rect width="64" height="64" fill="' + w[0] + '"/><text x="32" y="41" text-anchor="middle" font-size="26" font-family="Sora,sans-serif" fill="' + w[1] + '">' + esc(n.charAt(0).toUpperCase()) + "</text></svg>";
  };

  /* ---------- the stage: real tiles, video elements kept between renders ---------- */
  function people() {
    if (!room) return [];
    return [room.localParticipant].concat(Array.from(room.remoteParticipants.values()));
  }
  function syncPeople() {
    var list = people().filter(function (p) { return ROLES[p.identity] !== "listen"; });
    /* tile rules: host first, then guests in the order they sat down; a guest sees their own picture last.
       Nobody moves when someone speaks. Same order on every screen apart from your own picture. */
    var rank = function (p) { return ROLES[p.identity] === "host" ? 0 : p === room.localParticipant ? 2 : 1; };
    list.sort(function (a, b) { return rank(a) - rank(b) || (a.joinedAt || 0) - (b.joinedAt || 0) || (a.identity < b.identity ? -1 : a.identity > b.identity ? 1 : 0); });
    S.people = list.map(function (p) {
      var mic = p.getTrackPublication(LK.Track.Source.Microphone);
      var me = p === room.localParticipant;
      return { n: p.identity, muted: me ? !S.myMic : (!mic || mic.isMuted), hand: !!HANDS[p.identity], out: false };
    });
    var lp = room.localParticipant;
    S.myMic = want.mic !== null ? want.mic : lp.isMicrophoneEnabled;
    S.myCam = want.cam !== null ? want.cam : lp.isCameraEnabled;
    if (S.people.length) { var meRow = S.people.find(function (x) { return x.n === ME; }); if (meRow) meRow.muted = !S.myMic; }
  }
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
      VIDEOS[p.identity] = v;
    }
    return v;
  }
  window.renderStage = function () {
    var stage = $("stage"); if (!stage) return;
    if (room) syncPeople();
    var seen = {};
    var lis = myRole === "listen";
    S.people.forEach(function (row, i) {
      var id = row.n, me = id === ME, p = me ? room.localParticipant : room.remoteParticipants.get(id);
      if (!p) return;
      seen[id] = 1;
      var t = stage.querySelector('.tile[data-n="' + CSS.escape(id) + '"]');
      if (!t) {
        t = document.createElement("div"); t.className = "tile"; t.dataset.n = id; t.tabIndex = 0;
        t.innerHTML = '<div class="face"></div><div class="ov"></div>';
        var w = wall(id); t.style.setProperty("--wall", w[0]); t.style.setProperty("--lamp2", w[1]); t.style.setProperty("--d", (i * 0.7 % 4) + "s");
      }
      if (stage.children[i] !== t) stage.insertBefore(t, stage.children[i] || null);
      var host = ROLES[id] === "host", muted = row.muted;
      t.classList.toggle("mod", host);
      t.classList.toggle("speaking", S.speaking === id && !muted);
      t.classList.toggle("muted", muted);
      var face = t.querySelector(".face"), v = videoFor(p);
      if (v) { if (face.firstChild !== v) { face.innerHTML = ""; face.appendChild(v); } face.classList.remove("camoff"); }
      else { if (!face.querySelector(".offav")) face.innerHTML = '<div class="offav">' + window.av(id) + "</div>"; face.classList.add("camoff"); }
      var canHost = myRole === "host" && !me;
      var ov = '' +
        (row.hand ? '<span class="hand" title="' + esc(T("Wants to speak")) + '" aria-label="' + esc(T("Wants to speak")) + '">✋</span>' : "") +
        '<div class="nm">' + (muted ? I.micOff : I.mic) + "<span>" + esc(me ? T("You") : nm(id)) + "</span>" + (host ? "<small>" + esc(T("Host")) + "</small>" : "") + '<span class="bars"><i></i><i></i><i></i></span></div>' +
        (me || lis ? "" : '<button class="mbb" type="button" data-mb="' + esc(id) + '" title="Mind-blown" aria-label="Mind-blown: ' + esc(nm(id)) + '">' + MB_SVG + "</button>") +
        (canHost ? '<div class="acts"><button class="act" data-a="mute" data-n="' + esc(id) + '" title="' + esc(T("Mute")) + " " + esc(nm(id)) + '">' + I.micOff + '</button><button class="act" data-a="msg" data-n="' + esc(id) + '" title="' + esc(T("Chat with")) + " " + esc(nm(id)) + '">' + I.msg + '</button><button class="act danger" data-a="out" data-n="' + esc(id) + '" title="' + esc(T("Remove")) + " " + esc(nm(id)) + '">' + I.out + "</button></div>" : "");
      var o = t.querySelector(".ov"); if (o._h !== ov) { o.innerHTML = ov; o._h = ov; }
    });
    Array.from(stage.querySelectorAll(".tile")).forEach(function (t) { if (!seen[t.dataset.n]) t.remove(); });
    var empty = stage.querySelector(".rempty");
    if (!S.people.length) { if (!empty) stage.insertAdjacentHTML("beforeend", '<p class="rempty">' + esc(T("Nobody is at the table yet.")) + "</p>"); }
    else if (empty) empty.remove();
    stage.dataset.count = S.people.length;
    var ppn = $("ppn"); if (ppn) ppn.textContent = S.people.length;
    fit();
    controls();
    if (lis) document.body.classList.toggle("rt"); /* lets the listener bar recount free chairs */
  };
  /* Size the tiles so every chair fits in the space above the buttons,
     without overlapping (desktop). On phones the page scrolls instead. */
  function fit() {
    var stage = $("stage"), wrap = stage && stage.parentElement; if (!wrap) return;
    if (matchMedia("(max-width:640px)").matches) { stage.style.gridTemplateColumns = ""; return; }
    var n = Math.max(1, S.people.length), gap = 12;
    var used = 0;
    Array.from(wrap.children).forEach(function (c) { if (c !== stage && c.offsetParent !== null) used += c.offsetHeight + 16; });
    var W = wrap.clientWidth, H = wrap.clientHeight - used;
    if (H < 160) H = 160;
    var best = { w: 0, cols: 1 };
    for (var cols = 1; cols <= n; cols++) {
      var rows = Math.ceil(n / cols);
      var w = Math.min((W - (cols - 1) * gap) / cols, ((H - (rows - 1) * gap) / rows) * 1.6);
      if (w > best.w) best = { w: w, cols: cols };
    }
    stage.style.gridTemplateColumns = "repeat(" + best.cols + "," + Math.floor(best.w) + "px)";
  }
  window.addEventListener("resize", function () { fit(); });

  function controls() {
    var mm = $("mymic"), mc = $("mycam"), mh = $("myhand"), ma = $("muteall");
    if (mm) { mm.className = "cb" + (S.myMic ? "" : " off"); mm.innerHTML = (S.myMic ? I.mic : I.micOff).replace('class="mic"', "") + "<span>" + esc(T(S.myMic ? "Mute" : "Unmute")) + "</span>"; }
    if (mc) { mc.className = "cb" + (S.myCam ? "" : " off"); mc.innerHTML = (S.myCam ? I.cam : I.camOff) + "<span>" + esc(T(S.myCam ? "Stop video" : "Start video")) + "</span>"; }
    if (mh) { var up = !!HANDS[ME]; mh.className = "cb" + (up ? " up" : ""); mh.innerHTML = '<b class="hico" aria-hidden="true">✋</b><span>' + esc(T(up ? "Lower hand" : "Raise hand")) + "</span>"; }
    if (ma) { ma.hidden = myRole !== "host"; ma.className = "cb" + (allMuted ? " off" : ""); ma.innerHTML = (allMuted ? I.mic : I.micOff).replace('class="mic"', "") + "<span>" + esc(T(allMuted ? "Let everyone speak" : "Mute everyone")) + "</span>"; }
  }

  /* ---------- people panel ---------- */
  window.renderPeople = function () {
    if (room) syncPeople();
    var h = S.people, lis = people().filter(function (p) { return ROLES[p.identity] === "listen"; }).length;
    var ppn = $("ppn"); if (ppn) ppn.textContent = h.length;
    var head = $("pphead"); if (head) head.textContent = h.length + " " + T("at the table") + " · " + (8 - h.length > 0 ? (8 - h.length) + " " + T("chairs free") : T("table full")) + (lis ? " · " + lis + " " + T("listening") : "");
    var box = $("pp"); if (!box) return;
    box.innerHTML = h.map(function (p) {
      var me = p.n === ME, host = ROLES[p.n] === "host";
      var st = host ? "<small>" + esc(T("Host")) + "</small>" : p.hand ? '<small style="color:var(--gold)">' + esc(T("Wants to speak")) + "</small>" : p.muted ? '<small class="mu">' + esc(T("Muted")) + "</small>" : S.speaking === p.n ? '<small class="sp">' + esc(T("Speaking")) + "</small>" : ""; /* no "Listening" for people at the table: that word is for listeners */
      return '<div class="pp"><div class="a">' + window.av(p.n) + '</div><div class="i"><div>' + esc(nm(p.n)) + "</div>" + st + "</div>" +
        (me || myRole !== "host" ? "" : '<button class="act" data-a="mute" data-n="' + esc(p.n) + '" aria-label="' + esc(T("Mute")) + '">' + I.micOff + '</button><button class="act" data-a="msg" data-n="' + esc(p.n) + '" aria-label="' + esc(T("Chat")) + '">' + I.msg + '</button><button class="act danger" data-a="out" data-n="' + esc(p.n) + '" aria-label="' + esc(T("Remove")) + '">' + I.out + "</button>") + "</div>";
    }).join("");
  };

  /* ---------- chat: real messages to everyone or to one person ---------- */
  window.renderTo = function () {
    var sel = $("to"); if (!sel) return;
    var others = S.people.filter(function (p) { return p.n !== ME; });
    sel.innerHTML = '<option value="all">' + esc(T("Everyone at the table")) + "</option>" + others.map(function (p) { return '<option value="' + esc(p.n) + '">' + esc(nm(p.n)) + (ROLES[p.n] === "host" ? " (" + esc(T("host")) + ")" : "") + " " + esc(T("only")) + "</option>"; }).join("");
    sel.value = others.some(function (p) { return p.n === S.to; }) ? S.to : "all";
    var q = $("quick"); if (q) { q.innerHTML = myRole === "host" ? QUICK.map(function (x) { return '<button type="button">' + esc(x) + "</button>"; }).join("") : ""; }
  };
  window.renderMsgs = function () {
    if (!S.msgs.length) return;
    var box = $("msgs");
    box.innerHTML = S.msgs.map(function (m) {
      var head = m.from === ME ? (m.to === "all" ? T("To everyone") : T("Only to") + " " + nm(m.to)) : nm(m.from) + (m.to === "all" ? "" : " · " + T("only to you"));
      return '<div class="bub' + (m.to === "all" ? "" : " priv") + '"><small>' + esc(head) + " · " + esc(m.at) + "</small>" + esc(m.t) + "</div>";
    }).join("");
    box.parentElement.scrollTop = box.parentElement.scrollHeight;
  };
  window.send = function (t) {
    t = String(t || "").trim(); if (!t || !room) return;
    var to = $("to").value;
    S.msgs.push({ from: ME, to: to, t: t, at: window.stamp() }); window.renderMsgs();
    data({ type: "chat", to: to, t: t }, to === "all" ? null : [to]);
    toast(to === "all" ? T("Sent to everyone") : T("Sent to") + " " + nm(to));
  };

  /* ---------- questions: listener -> host, host -> everyone ---------- */
  window.showBanner = function (from, t, via, remote) {
    var b = $("qban"); if (!b) return;
    var fromName = from === ME ? T("you") : (NAMES[from] || from);
    var viaName = via ? (via === ME ? T("you") : (NAMES[via] || via)) : "";
    b.innerHTML = "<small>" + esc(T("Question from")) + " " + esc(fromName) + (viaName ? " · " + esc(T("asked by")) + " " + esc(viaName) : "") + "</small><p>" + esc(t) + "</p>";
    b.hidden = false; clearTimeout(window.showBanner.t); window.showBanner.t = setTimeout(function () { b.hidden = true; }, 12000);
    if (!remote && myRole === "host") data({ type: "ask", from: NAMES[from] || from, t: t });
  };

  /* ---------- mind-blown goes to everyone ---------- */
  window.mindBlown = function (to, from, remote) {
    if (origMind) origMind(to, from === ME ? ME : (NAMES[from] || from));
    if (!remote && from === ME) data({ type: "mb", to: to });
  };

  /* ---------- host actions ---------- */
  window.act = function (a, n) {
    if (a === "msg") { S.to = n; openSheet("msg"); setTab("msg"); var x = $("txt"); if (x) x.focus(); return; }
    if (myRole !== "host") return;
    if (a === "mute") { hostCall("mute", n).then(function (ok) { if (ok) { toast(T("You muted") + " " + nm(n) + ". " + T("They can unmute when you ask them to.")); data({ type: "muted", to: n }, [n]); } }); return; }
    if (a === "out") {
      pending = n; $("dlga").innerHTML = window.av(n); $("dlgt").textContent = T("Remove") + " " + nm(n) + " " + T("from the table?");
      var w = $("why"); if (w) w.value = ""; $("scrim").hidden = false;
    }
  };
  function hostCall(action, identity) {
    return fetch("../api/video-host", { method: "POST", headers: { "Content-Type": "application/json", "X-Video-Pass": pass.token }, body: JSON.stringify({ action: action, identity: identity || "" }) })
      .then(function (r) { if (!r.ok) throw new Error(r.status); return true; })
      .catch(function () { toast(T("That didn't work. Try again in a moment.")); return false; });
  }

  /* ---------- data messages between people ---------- */
  function data(obj, to) {
    if (!room) return;
    var opts = { reliable: true, topic: obj.type };
    if (to) opts.destinationIdentities = to;
    room.localParticipant.publishData(enc.encode(JSON.stringify(obj)), opts).catch(function () {});
  }
  function onData(payload, from) {
    var m; try { m = JSON.parse(dec.decode(payload)); } catch (e) { return; }
    var id = from ? from.identity : "";
    if (from) NAMES[id] = from.name || NAMES[id];
    if (m.type === "chat") { S.msgs.push({ from: id, to: m.to, t: String(m.t).slice(0, 500), at: window.stamp() }); window.renderMsgs(); if (S.tab !== "msg" || !chatVisible()) { unread++; badge(); toast(nm(id) + ": " + String(m.t).slice(0, 80)); } }
    if (m.type === "question" && myRole === "host") { S.questions.push({ from: NAMES[id] || T("A listener"), lis: true, at: window.stamp(), t: String(m.t).slice(0, 400) }); renderQin(); toast(T("A listener sent you a question")); }
    if (m.type === "ask" && from && ROLES[id] === "host") window.showBanner(m.from, m.t, id, true);
    if (m.type === "hand") { HANDS[id] = !!m.up; rerender(); }
    if (m.type === "mb" && m.to) window.mindBlown(m.to, id, true);
    if (m.type === "floor" && ROLES[id] === "host" && myRole !== "listen") { floorPrompt(); }
    if (m.type === "muted" && ROLES[id] === "host") { want.mic = null; toast(T("The host muted you. Unmute when it's your turn.")); rerender(); }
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
  /* unread chat: a small teal count on the Chat tab until it's opened */
  var unread = 0;
  function badge() {
    var tab = document.querySelector('.tab[data-tab="msg"]'); if (!tab) return;
    var b = $("rcn"); if (!b) { tab.insertAdjacentHTML("beforeend", '<b id="rcn" hidden></b>'); b = $("rcn"); }
    b.textContent = unread; b.hidden = !unread;
  }
  var origSetTab = window.setTab;
  window.setTab = function (t) { origSetTab(t); if (t === "msg" && chatVisible()) { unread = 0; badge(); } };

  /* ---------- phones: the panel opens as a full-screen sheet ----------
     Below 640px only the tab names show under the videos. Tapping one opens
     that tab over the whole screen, like Google Meet, with an X to close it.
     One scroll area at a time, and the videos stay clean. */
  var small = window.matchMedia("(max-width:640px)");
  function sheetOpen() { return document.documentElement.classList.contains("rsheet"); }
  function chatVisible() { return !small.matches || sheetOpen(); }
  function openSheet(t) {
    if (!small.matches) return;
    document.documentElement.classList.add("rsheet");
    if (t) window.setTab(t);
    var x = document.querySelector(".tabs .rx"); if (x) x.hidden = false;
  }
  function closeSheet() {
    var a = document.activeElement; if (a && a.blur && a.closest && a.closest(".panel")) a.blur();
    document.documentElement.classList.remove("rsheet");
  }
  (function () {
    var tabs = document.querySelector(".tabs"); if (!tabs) return;
    tabs.insertAdjacentHTML("beforeend", '<button class="rx" type="button" aria-label="' + esc(T("Close")) + '" title="' + esc(T("Close")) + '"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg></button>');
    tabs.addEventListener("click", function (e) {
      if (e.target.closest(".rx")) { e.stopPropagation(); closeSheet(); return; }
      var b = e.target.closest(".tab"); if (b && small.matches && !sheetOpen()) openSheet(null);
    }, true);
    tabs.addEventListener("click", function (e) { if (e.target.closest(".tab") && S.tab === "msg" && chatVisible()) { unread = 0; badge(); } });
    window.addEventListener("keydown", function (e) { if (e.key === "Escape" && sheetOpen()) closeSheet(); });
    small.addEventListener && small.addEventListener("change", function () { if (!small.matches) closeSheet(); });
  })();
  function rerender() { window.renderStage(); if (S.tab === "pp") window.renderPeople(); if (S.tab === "msg") window.renderTo(); }

  /* ---------- the "Ready to join?" sheet ---------- */
  var previewTracks = [];
  function lobby(msg) {
    var w = $("ljs");
    if (!w) { document.body.insertAdjacentHTML("beforeend", '<div id="ljs" class="rjs" role="dialog" aria-modal="true" aria-labelledby="ljsh"></div>'); w = $("ljs"); }
    var name = myName; try { name = name || localStorage.getItem("tc-video-name") || ""; } catch (e) {}
    w.innerHTML = '<div class="lc"><div><div class="pv" id="rpv"><div class="me"></div><span class="offt"><span>' + esc(T("Camera is off")) + '</span></span></div><p class="rpvn" id="rpvn"></p></div>' +
      '<div><span class="lv">LIVE</span><h2 id="ljsh">' + esc(T("Ready to join?")) + '</h2><p class="tt" data-noi18n>' + esc(TITLE) + '</p><p class="sub" id="rsub">' + esc(T("A real table with camera and sound.")) + "</p>" +
      '<p class="lab">' + esc(T("Your name")) + '</p><div class="al"><input id="rname" maxlength="40" autocomplete="name" value="' + esc(name) + '" placeholder="' + esc(T("How others will see you")) + '"></div>' +
      '<p class="lab" style="margin-top:14px">' + esc(T("Where you sit")) + '</p><div class="seg" id="rseat"><button type="button" data-rs="host"><span>' + esc(T("Host")) + '</span></button><button type="button" data-rs="chair"><span>' + esc(T("Take a chair")) + '</span></button><button type="button" data-rs="listen"><span>' + esc(T("Listen in")) + "</span></button></div>" +
      '<p class="rmsg" id="rmsg" role="status">' + esc(msg || "") + "</p>" +
      '<div class="ljacts"><button type="button" id="rcopy">' + esc(T("Copy invite link")) + '</button><button type="button" class="go" id="rgo">' + esc(T("Join the table")) + "</button></div></div></div>";
    w.hidden = false;
    seat(myRole);
    var i = $("rname"); if (i && !i.value) i.focus();
  }
  function seat(r) {
    myRole = r;
    document.querySelectorAll("#rseat [data-rs]").forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.rs === r); });
    var pv = $("rpv");
    if (r === "listen") { stopPreview(); if (pv) { pv.classList.add("off"); pv.querySelector(".offt span").textContent = T("Listening: your camera and microphone stay off"); } }
    else startPreview();
  }
  function startPreview() {
    var pv = $("rpv"); if (!pv || previewTracks.length || !LK) return;
    pv.querySelector(".offt span").textContent = T("Starting your camera…");
    pv.classList.add("off");
    LK.createLocalTracks({ audio: true, video: { resolution: LK.VideoPresets.h720.resolution, facingMode: "user" } }).then(function (tr) {
      if (myRole === "listen" || !$("rpv")) { tr.forEach(function (t) { t.stop(); }); return; }
      previewTracks = tr;
      var v = tr.find(function (t) { return t.kind === "video"; });
      if (v) { var el = v.attach(); el.setAttribute("playsinline", ""); pv.insertBefore(el, pv.firstChild); pv.classList.remove("off"); }
    }).catch(function () { pv.querySelector(".offt span").textContent = T("Camera or microphone not allowed. Check your browser settings."); });
  }
  function stopPreview() {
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
        pass = p; myRole = p.role;
        room = new LK.Room({
          adaptiveStream: { pixelDensity: "screen" }, dynacast: true,
          videoCaptureDefaults: { resolution: LK.VideoPresets.h720.resolution, facingMode: "user" },
          publishDefaults: { videoEncoding: LK.VideoPresets.h720.encoding, videoSimulcastLayers: [LK.VideoPresets.h180, LK.VideoPresets.h360], videoCodec: "vp8" },
        });
        var E = LK.RoomEvent;
        room
          .on(E.ParticipantConnected, function (q) { learn(q); if (HANDS[ME]) data({ type: "hand", up: true }, [q.identity]); rerender(); })
          .on(E.ParticipantDisconnected, function (q) { delete HANDS[q.identity]; var v = VIDEOS[q.identity]; if (v) { v.remove(); delete VIDEOS[q.identity]; } rerender(); })
          .on(E.ParticipantMetadataChanged, function (m, q) { learn(q); rerender(); })
          .on(E.TrackSubscribed, function (track, pub, q) { if (track.kind === "audio") { var a = track.attach(); a.dataset.for = q.identity; $("raudio").appendChild(a); } rerender(); })
          .on(E.TrackUnsubscribed, function (track) { if (track.kind === "audio") track.detach().forEach(function (a) { a.remove(); }); rerender(); })
          .on(E.TrackMuted, rerender).on(E.TrackUnmuted, rerender)
          .on(E.LocalTrackPublished, rerender).on(E.LocalTrackUnpublished, rerender)
          .on(E.ActiveSpeakersChanged, function (list) { var s = list.find(function (q) { return ROLES[q.identity] !== "listen"; }); S.speaking = s ? s.identity : null; window.renderStage(); if (S.tab === "pp") window.renderPeople(); })
          .on(E.DataReceived, onData)
          .on(E.Disconnected, function (reason) { left(reason); })
          .on(E.AudioPlaybackStatusChanged, function () { var b = $("raudioon"); if (b) b.hidden = room.canPlaybackAudio; });
        return room.connect(p.url, p.token).then(function () {
          ME = room.localParticipant.identity; learn(room.localParticipant);
          room.remoteParticipants.forEach(learn);
          joinedAt = joinedAt || Date.now();
          room.startAudio().catch(function () {});
          if (role !== "listen") {
            var pub = previewTracks.length ? Promise.all(previewTracks.map(function (t) { return room.localParticipant.publishTrack(t); })) : room.localParticipant.enableCameraAndMicrophone();
            previewTracks = [];
            return pub.catch(function () {});
          }
          stopPreview();
        }).then(entered);
      });
  }
  function learn(p) {
    NAMES[p.identity] = p.name || NAMES[p.identity] || "";
    try { ROLES[p.identity] = JSON.parse(p.metadata || "{}").role || "chair"; } catch (e) { ROLES[p.identity] = "chair"; }
  }
  function entered() {
    var w = $("ljs"); if (w) w.hidden = true;
    $("leftov").hidden = true; leaving = false;
    var lis = myRole === "listen";
    document.body.classList.toggle("lis", lis);
    S.role = myRole === "host" ? "mod" : "guest";
    applyRoleReal();
    window.renderStage(); window.renderPeople(); window.renderTo(); renderQin();
    var b = $("raudioon"); if (b) b.hidden = room.canPlaybackAudio;
    toast(T(myRole === "host" ? "You're hosting. Share the invite link so others can sit down." : lis ? "You're listening." : "You took a chair. You're at the table now."));
  }
  function applyRoleReal() {
    var host = Array.from(room.remoteParticipants.values()).find(function (q) { return ROLES[q.identity] === "host"; });
    document.body.classList.toggle("guest", myRole !== "host");
    $("modtag").textContent = myRole === "host" ? T("★ You're hosting") : host ? T("Hosted by") + " " + (host.name || "") : T("Waiting for the host");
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
    h.textContent = T(ended ? (myRole === "host" ? "You ended the table" : "The table has ended") : removed ? "The host asked you to leave" : "You left the table");
    if (ps[0]) ps[0].textContent = T(ended ? "Thank you for sitting at this table." : removed ? "You can't go back into this table." : "The table is still going. You can go back in while it's live.");
    if (ps[1]) ps[1].hidden = true;
    back.hidden = ended || removed;
    ov.hidden = false;
    room = null; S.people = []; HANDS = {};
  }

  /* ---------- buttons: intercept the prototype's handlers ---------- */
  window.addEventListener("click", function (e) {
    var t = e.target; if (!t || !t.closest) return;
    if (t.id === "ljs" && t.classList.contains("rjs")) { e.stopImmediatePropagation(); return; }
    if (t.closest("#rgo")) { e.stopImmediatePropagation(); join(); return; }
    if (t.closest("#rcopy")) { e.stopImmediatePropagation(); copyLink(); return; }
    var s = t.closest("#rseat [data-rs]"); if (s) { e.stopImmediatePropagation(); seat(s.dataset.rs); return; }
    if (t.closest("#rfloor .go")) { e.stopImmediatePropagation(); $("rfloor").hidden = true; if (room && !room.localParticipant.isMicrophoneEnabled) toggle("mic"); return; }
    if (t.closest("#rfloor .no")) { e.stopImmediatePropagation(); $("rfloor").hidden = true; return; }
    if (t.closest("#raudioon")) { e.stopImmediatePropagation(); if (room) room.startAudio(); return; }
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
    if (t.closest("#myhand")) { e.stopImmediatePropagation(); HANDS[ME] = !HANDS[ME]; data({ type: "hand", up: HANDS[ME] }); toast(T(HANDS[ME] ? "Your hand is up" : "Hand lowered")); rerender(); return; }
    if (t.closest("#muteall")) {
      e.stopImmediatePropagation(); if (myRole !== "host") return;
      if (!allMuted) {
        S.people.filter(function (p) { return p.n !== ME && !p.muted; }).forEach(function (p) { hostCall("mute", p.n); data({ type: "muted", to: p.n }, [p.n]); });
        allMuted = true; toast(T("Everyone is muted. Tap the same button to let everyone speak again."));
      } else {
        /* LiveKit doesn't let a host switch someone's microphone on (good for privacy),
           so each person gets a calm prompt with an Unmute button instead. */
        data({ type: "floor" }); allMuted = false; toast(T("Everyone can speak again. They unmute themselves when they want to talk."));
      }
      controls(); return;
    }
    if (t.closest("#confirm")) { e.stopImmediatePropagation(); var n = pending; $("scrim").hidden = true; pending = null; if (n) hostCall("remove", n).then(function (ok) { if (ok) toast(nm(n) + " " + T("was removed from the table")); }); return; }
    if (t.closest("#ljoin")) { e.stopImmediatePropagation(); switchTo("chair"); return; }
  }, true);
  window.addEventListener("submit", function (e) {
    if (!e.target || e.target.id !== "lform" || !room) return;
    e.preventDefault(); e.stopImmediatePropagation();
    var q = $("lq"), t = q.value.trim(); if (!t) { q.focus(); return; }
    var hosts = Array.from(room.remoteParticipants.values()).filter(function (p) { return ROLES[p.identity] === "host"; }).map(function (p) { return p.identity; });
    if (!hosts.length) { toast(T("There's no host at the table right now.")); return; }
    data({ type: "question", t: t }, hosts);
    q.value = ""; e.target.hidden = true;
    var b = $("lask"); if (b) { b.hidden = false; b.disabled = true; setTimeout(function () { b.disabled = false; }, 10 * 60 * 1000); }
    var s = $("lsent"); if (s) s.hidden = false;
    toast(T("Question sent to the host."));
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
  var root = document.documentElement;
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
    var old = room; room = null;
    old.disconnect().then(function () {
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
    step(0).catch(function () {}).then(function () { want[kind] = null; busy[kind] = false; rerender(); });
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
  function boot() {
    document.body.insertAdjacentHTML("beforeend", '<div id="raudio" hidden></div><button type="button" id="raudioon" hidden>' + esc(T("Tap to hear the table")) + "</button>");
    stopPrototype();
    lobby();
  }
  if (document.readyState === "complete") setTimeout(boot, 400);
  else window.addEventListener("load", function () { setTimeout(boot, 400); });
  window.addEventListener("beforeunload", function () { if (room) room.disconnect(); });
})();
