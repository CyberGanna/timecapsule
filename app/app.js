/* The members' page of the real SitDownSociety (app/index.html), first slice.
 *   signed out            a field for the email; a link to sign in is sent
 *   #enter=...            the link from the email: confirms the address and signs in
 *   signed in             real tables (save a chair, join), who is here
 *   #p=<member>           a member's profile (your own: a few words about you can be written there)
 *                         any member can host a table (three waiting at most) and remove their own
 *   the owner (ADMIN_EMAIL in Cloudflare) also gets: invite a friend, members, removing any table
 * Everything comes from /api/app/ (functions/api/app/, server/account.js). */
(function () {
  "use strict";
  var API = "/api/app/", T = window.SDSTables, esc = T.esc;
  var ME = null, DATA = null, ADMIN = null;
  var view = document.getElementById("view"), meBox = document.getElementById("me");
  var $ = function (s, r) { return (r || document).querySelector(s); };

  function api(path, body) {
    return fetch(API + path, {
      method: body ? "POST" : "GET", credentials: "same-origin",
      headers: body ? { "Content-Type": "application/json" } : {},
      body: body ? JSON.stringify(body) : undefined,
    }).then(function (r) { return r.json().catch(function () { return { error: "server" }; }); }, function () { return { error: "offline" }; });
  }
  var SAY = {
    too_many: "Too many tries. Wait an hour and try again.",
    not_configured: "SitDownSociety isn't open yet. Try again soon.",
    bad_email: "This doesn't look like an email address.",
    signed_in: "This address can't be changed here any more.",
    bad_table: "Give the table a question, a topic, a day and an hour that is still to come.",
    too_many_tables: "You have three tables waiting. Hold one of them first, or remove one.",
    confirm_email: "Open the link we sent to your email first.",
  };
  var say = function (r) { return SAY[r.error] || "That didn't work. Check your connection and try again."; };
  var validMail = function (v) { return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v); };
  function av(p, cls) { return '<span class="av ' + (cls || "") + '" aria-hidden="true">' + esc((p.name || "?").charAt(0).toUpperCase()) + (p.photo ? '<img src="' + esc(p.photo) + '" alt="" onerror="this.remove()">' : "") + "</span>"; }
  function show(html, narrow) { view.className = narrow ? "narrow" : ""; view.innerHTML = html; window.scrollTo({ top: 0 }); }

  /* ---------- signed out ---------- */
  function signin(title, lead) {
    meBox.hidden = true;
    show('<section class="intro"><h1>' + (title || "Welcome back.") + '</h1><p class="lead">' + (lead || "Type your email and we'll send you a link to sign in.") + "</p></section>" +
      '<section><form class="form" id="si" novalidate><div class="field"><label for="em">Your email</label><input class="inp" id="em" type="email" inputmode="email" autocomplete="email" autocapitalize="off" spellcheck="false" placeholder="name@example.com"></div>' +
      '<button class="primary" type="submit">Send me a link</button><p class="msg" role="status"></p></form>' +
      '<p class="fine">New here? SitDownSociety is opening to a few friends first. To join, you need an invitation from a member.</p></section>', true);
    var f = $("#si"), i = $("#em"), msg = $(".msg", f);
    f.addEventListener("submit", function (e) {
      e.preventDefault();
      var v = i.value.trim();
      if (!validMail(v)) { msg.textContent = SAY.bad_email; i.focus(); return; }
      var b = $("button", f); b.disabled = true; msg.textContent = "";
      api("signin", { email: v }).then(function (r) {
        if (!r.ok) { b.disabled = false; msg.textContent = say(r); return; }
        show('<section class="intro"><h1>Check your email.</h1><p class="lead">If <b style="font-weight:500;color:var(--text)">' + esc(v) + "</b> has an account, a link to sign in is on its way. It works once, for 24 hours. Look in your spam folder too.</p></section>", true);
      });
    });
  }

  /* ---------- the link from the email ---------- */
  function enter(t) {
    show('<section class="intro"><p class="lead">One moment…</p></section>', true);
    api("enter", { t: t }).then(function (r) {
      if (!r.ok) { signin("This link doesn't work any more.", "A link works once, for 24 hours. Type your email and we'll send you a new one."); return; }
      if (r.onboarded) { load(); return; }
      show('<section class="intro"><h1>Your email is confirmed.</h1><p class="lead">A few answers more and your chair is ready.</p><p><a class="primary" href="/app/join#name">Continue</a></p></section>', true);
    });
  }

  /* ---------- signed in ---------- */
  function load() {
    return api("home").then(function (r) {
      if (r.ok) {
        if (!r.me.onboarded) { location.replace("/app/join#name"); return; }
        DATA = r; ME = r.me;
        return (ME.admin ? api("admin").then(function (a) { ADMIN = a.ok ? a : null; }) : Promise.resolve()).then(route);
      }
      if (r.error === "signed_out") signin();
      else if (r.error === "not_configured") { meBox.hidden = true; show('<section class="intro"><h1>Not open yet.</h1><p class="lead">SitDownSociety is being set up. Come back soon.</p></section>', true); }
      else { meBox.hidden = true; show('<section class="intro"><h1>That didn\'t work.</h1><p class="lead">Check your connection and open the page again.</p></section>', true); }
    });
  }
  var reload = function () { return api("home").then(function (r) { if (r.ok) { DATA = r; ME = r.me; } }); };

  function menu() {
    meBox.hidden = false;
    meBox.innerHTML = '<button type="button" id="mb" aria-haspopup="true" aria-expanded="false" aria-label="Your account">' + av(ME) + '</button><div class="menu" id="mm" hidden>' +
      '<div class="who"><b>' + esc(ME.name) + "</b>" + esc(ME.email) + "</div>" +
      '<a href="#p=' + esc(ME.id) + '">My profile</a><a href="/app/join#name">Edit my profile</a><a href="/app/terms">Terms &amp; Privacy</a><button type="button" data-m="out">Sign out</button><button type="button" data-m="del">Delete my account</button></div>';
  }
  document.addEventListener("click", function (e) {
    var mm = $("#mm"), mb = $("#mb"); if (!mm) return;
    var k = e.target.closest && e.target.closest("[data-m]");
    if (e.target.closest && e.target.closest("#mb")) { mm.hidden = !mm.hidden; mb.setAttribute("aria-expanded", !mm.hidden); if (mm.hidden) menu(); return; }
    if (k) {
      var w = k.dataset.m;
      if (w === "out") api("signout", {}).then(function () { location.href = "/app/"; });
      if (w === "del") k.outerHTML = '<div class="sure">Delete your account and everything in it?<span><button type="button" class="del" data-m="gone">Delete</button><button type="button" data-m="keep">Keep it</button></span></div>';
      if (w === "keep") menu();
      if (w === "gone") api("delete", {}).then(function () { location.href = "/app/"; });
      return;
    }
    if (!mm.hidden && !e.target.closest("#mm")) menu(); /* a tap outside only closes it */
  });
  document.addEventListener("keydown", function (e) { var mm = $("#mm"); if (e.key === "Escape" && mm && !mm.hidden) { menu(); $("#mb").focus(); } });

  /* The list of the Tables page of the mock-up (help/live-pages/agenda.html, its phone look):
     live tables as cards, the rest as rows under a heading for each day. */
  var door = function (t) { return "/live-table/timecapsule-live-table-real?table=" + encodeURIComponent(t.id) + "&title=" + encodeURIComponent(t.title); };
  var free = function (t) { var n = Math.max(0, t.seats - t.people.length); return n === 1 ? "1 chair free" : n + " chairs free"; };
  var hostOf = function (t) { return t.people.filter(function (p) { return p.id === t.host; })[0] || { name: "", id: "" }; };
  function sub(t) {
    var h = hostOf(t);
    return '<span class="tsub"><i style="--c:' + (T.TOPICS[t.topic] || "#A9B0D6") + '"></i>' + esc(t.topic) + ' <span class="hs">· Host <b>' + (h.id === ME.id ? "You" : esc(h.name)) + "</b></span></span>";
  }
  var mayEnd = function (t) { return t.host === ME.id || ME.admin; };
  var endLink = function (t) { return mayEnd(t) ? '<button type="button" class="tend" data-pend>Remove</button>' : ""; };
  function liveCard(t) {
    var min = Math.max(0, Math.round((DATA.now - t.starts_at) / 6e4)), h = hostOf(t);
    var faces = [h].concat(t.people.filter(function (p) { return p.id !== t.host; })).filter(function (p) { return p.id; });
    return '<li class="lcard" data-pid="' + esc(t.id) + '"><div class="lt"><span class="lv"><i></i>LIVE</span>' + (t.live ? "<span>" + min + " min</span>" : "<span>Door open</span>") + '<span class="fr">' + free(t) + "</span></div>" +
      "<b>" + esc(t.title) + "</b>" + sub(t) +
      '<div class="lb"><span class="lf">' + faces.slice(0, 3).map(function (p) { return av(p); }).join("") + (faces.length > 3 ? "<em>+" + (faces.length - 3) + "</em>" : "") + "</span>" +
      '<a class="lj" data-pjoin href="' + door(t) + '" target="_top">Join</a></div>' + endLink(t) + "</li>";
  }
  function dayRow(t) {
    var d = new Date(t.starts_at), hm = d.toLocaleTimeString("en-US", { hour: "numeric", minute: "2-digit" }).split(" ");
    var min = Math.round((t.starts_at - DATA.now) / 6e4);
    var b = t.host === ME.id ? '<span class="sv on">Hosting</span>'
      : t.mine ? '<button class="sv on" type="button" data-pchair="0" aria-pressed="true">Chair saved</button>'
      : t.people.length >= t.seats ? '<span class="sv full">Table full</span>'
      : '<button class="sv" type="button" data-pchair="1" aria-pressed="false">Save</button>';
    return '<li class="drow" data-pid="' + esc(t.id) + '"><span class="tm"><b>' + hm[0] + "<small>" + (hm[1] || "") + "</small></b>" + (min > 0 && min <= 60 ? "<i>in " + min + " min</i>" : "") + "</span>" +
      '<span class="ti"><b>' + esc(t.title) + "</b>" + sub(t) + endLink(t) + '</span><span class="ta">' + b + "<small>" + free(t) + "</small></span></li>";
  }
  function dayName(ms) {
    var d = new Date(ms), n = new Date(DATA.now), day = function (x) { return new Date(x.getFullYear(), x.getMonth(), x.getDate()).getTime(); };
    var days = Math.round((day(d) - day(n)) / 864e5);
    if (days <= 0) return (ms - DATA.now) <= 36e5 ? "Starting soon" : "Today";
    if (days === 1) return "Tomorrow";
    return d.toLocaleDateString("en-US", { weekday: "short" }) + " " + d.getDate() + " " + d.toLocaleDateString("en-US", { month: "short" });
  }
  /* the row above the list: All | Live now, and the topics as a quiet menu at the right */
  var FILTER = { live: false, topic: "" };
  function filterRow() {
    var n = DATA.tables.filter(function (t) { return t.open; }).length;
    return '<div class="tfil"><span class="tft" role="group" aria-label="Show"><button type="button" data-fl="0" aria-pressed="' + !FILTER.live + '">All</button><button type="button" data-fl="1" aria-pressed="' + FILTER.live + '">Live now' + (n ? " <i>" + n + "</i>" : "") + "</button></span>" +
      '<select class="tfq" id="ftop" aria-label="Topic"><option value="">All topics</option>' + Object.keys(T.TOPICS).map(function (t) { return "<option" + (FILTER.topic === t ? " selected" : "") + ">" + esc(t) + "</option>"; }).join("") + "</select></div>";
  }
  function tablesBlock() {
    var all = DATA.tables.filter(function (t) { return (!FILTER.live || t.open) && (!FILTER.topic || t.topic === FILTER.topic); });
    if (!all.length) return '<p class="pfem">' + (DATA.tables.length ? "No table here right now." : "No table is planned yet. Host the first one.") + "</p>";
    var now = all.filter(function (t) { return t.open; }), later = all.filter(function (t) { return !t.open; }), groups = [];
    later.forEach(function (t) { var n = dayName(t.starts_at), g = groups[groups.length - 1]; if (!g || g.n !== n) groups.push(g = { n: n, t: [] }); g.t.push(t); });
    return (now.length ? '<ul class="lcards">' + now.map(liveCard).join("") + "</ul>" : "") +
      groups.map(function (g) {
        return '<div class="day"><h2>' + g.n + "</h2><p>" + (g.n === "Starting soon" ? "within the next hour" : g.t.length + (g.t.length === 1 ? " table" : " tables")) + '</p></div><ul class="drows">' + g.t.map(dayRow).join("") + "</ul>";
      }).join("");
  }
  function peopleBlock() {
    return '<ul class="people">' + DATA.people.map(function (p) {
      var place = [p.city, p.country].filter(Boolean).join(", ");
      return '<li><a href="#p=' + esc(p.id) + '">' + av(p, "big") + '<span class="t"><b>' + esc(p.name) + (p.id === ME.id ? " (you)" : "") + "</b>" + (place ? "<small>" + esc(place) + "</small>" : "") +
        (p.topics.length ? '<span class="dots" title="' + esc(p.topics.join(", ")) + '">' + p.topics.map(function (t) { return '<i style="--c:' + T.TOPICS[t] + '"></i>'; }).join("") + "</span>" : "") + "</span></a></li>";
    }).join("") + "</ul>";
  }

  /* ---------- a member's profile ---------- */
  /* The look of the Profile page of the mock-up (profile/timecapsule-profile-v2.html, new-member-profile/):
     starry backdrop, photo in the middle, name, city, topics, three numbers, then tabs. */
  var PENCIL = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M10.8 2.2a1.6 1.6 0 0 1 2.3 0l.7.7a1.6 1.6 0 0 1 0 2.3L6 13l-3.4.8.8-3.4z" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round"/></svg>';
  var WORDS = [["mind", "Mind-blowing"], ["pleasant", "Pleasant"], ["not", "Not so inspiring"]];
  var stat = function (n, label, gold) { return "<div><dd" + (gold ? ' class="gold"' : n ? ' class="on"' : "") + ">" + n + "</dd><dt>" + label + "</dt></div>"; };
  function bioBlock(p) {
    if (!p.me) return p.bio ? '<p class="bio">' + esc(p.bio) + "</p>" : "";
    return '<div id="bio">' + (p.bio ? '<p class="bio">' + esc(p.bio) + '</p><button type="button" class="link" data-bio>Change these words</button>'
      : '<button type="button" class="link" data-bio>Add a few words about you</button>') + "</div>";
  }
  function profile(id) {
    menu();
    var keep = KEEP; KEEP = null;
    if (keep == null) show('<section class="intro"><p class="lead">One moment…</p></section>', true);
    api("person?id=" + encodeURIComponent(id)).then(function (r) {
      if (location.hash !== "#p=" + id) return; /* the person went somewhere else meanwhile */
      if (!r.ok) { show('<section class="intro"><a class="link" href="#">‹ Everyone</a><h1>This member isn\'t here any more.</h1></section>', true); return; }
      var p = r.person, place = [p.city, p.country].filter(Boolean).join(", ");
      var theirs = DATA.tables.filter(function (t) { return t.people.some(function (x) { return x.id === p.id; }); });
      var said = WORDS.filter(function (w) { return p.words[w[0]]; });
      var since = "Member since " + new Date(p.since).toLocaleDateString("en-US", { month: "long", year: "numeric" });
      var meta = (p.tables ? [place, since] : ["New member", place]).filter(Boolean).map(esc).join(" · ");
      PROFILE = p;
      show('<section class="pf"><div class="pfbk" aria-hidden="true"><i></i></div>' +
        '<a class="pfback" href="#">‹ Everyone</a>' + (p.me ? '<a class="pfedit" href="/app/join#name">' + PENCIL + "Edit profile</a>" : "") +
        av(p, "xl") + "<h1>" + esc(p.name) + "</h1>" + (meta ? '<p class="pfmeta">' + meta + "</p>" : "") +
        (p.topics.length ? '<ul class="tops">' + p.topics.map(function (t) { return '<li><i style="--c:' + T.TOPICS[t] + '"></i>' + esc(t) + "</li>"; }).join("") + "</ul>" : "") +
        bioBlock(p) +
        '<dl class="pfstats">' + stat(p.tables, "Tables") + stat(0, "Conversations") + stat(p.coins, "Tips", true) + "</dl></section>" +
        (p.me && !p.tables ? '<p class="pffill"><span>Your profile fills in as you talk.</span><a href="#">Find your first table</a></p>' : "") +
        /* every section of the Profile page is here; what has nothing real behind it yet stays empty */
        '<section class="pfuni"><h2 class="pfh2">Universe</h2><p class="pfem">' + (p.me ? "Books and films you love will show here." : "Nothing here yet.") + "</p></section>" +
        '<section class="pfsec"><div class="pftabs" role="group" aria-label="Profile sections">' +
        [["tb", "Tables"], ["cv", "Conversations"], ["fb", "Feedbacks"]].concat(p.me ? [["fw", "Following"]] : []).map(function (x, i) { return '<button type="button" data-pt="' + x[0] + '" aria-pressed="' + !i + '">' + x[1] + "</button>"; }).join("") + "</div>" +
        '<div data-pp="tb" id="tbs">' + (theirs.length || p.past.length ? '<ul class="list">' +
          (theirs.length ? '<li class="tgrp"><h3>Current tables <span>' + theirs.length + "</span></h3></li>" + theirs.map(curRow).join("") : "") +
          (p.past.length ? '<li class="tgrp"><h3>Past tables <span>' + p.past.length + "</span></h3></li>" + p.past.map(pastRow).join("") : "") + "</ul>"
          : '<p class="pfem">' + (p.me ? 'No tables yet. <a href="#">Save your first chair</a> or <a href="#">host one</a>.' : "No tables yet.") + "</p>") + "</div>" +
        '<div data-pp="fb" hidden>' + (said.length ? '<p class="pfem">What guests said about ' + (p.me ? "your" : esc(p.name) + "'s") + ' tables</p><ul class="pfsaid">' + said.map(function (w) { return "<li><b>" + p.words[w[0]] + "</b>" + w[1] + "</li>"; }).join("") + "</ul>"
          : '<p class="pfem">Kind words people leave after a table will show here.</p>') + "</div>" +
        '<div data-pp="cv" hidden><p class="pfem">' + (p.me ? "After a table, its Conversation appears here for you to revisit." : "No conversations yet.") + "</p></div>" +
        (p.me ? '<div data-pp="fw" hidden><p class="pfem">Nobody yet. <a href="#">Find your people</a>.</p></div>' : "") + "</section>");
      if (keep != null) window.scrollTo({ top: keep });
    });
  }
  /* the rows of the Profile page's Tables tab: a date tile, the question, when and chairs, the topic, one button */
  var tile = function (ms, live) { var d = new Date(ms); return live ? '<span class="dtile lv" aria-hidden="true"><b>LIVE</b></span>' : '<span class="dtile" aria-hidden="true"><u>' + d.toLocaleDateString("en-US", { month: "short" }) + "</u><b>" + d.getDate() + "</b></span>"; };
  var dayOf = function (ms) { var d = new Date(ms); return d.toLocaleDateString("en-US", { weekday: "short" }) + " " + d.getDate() + " " + d.toLocaleDateString("en-US", { month: "short" }); };
  var tag = function (t) { return '<span class="ttags"><i style="--c:' + (T.TOPICS[t] || "#A9B0D6") + '">' + esc(t) + "</i></span>"; };
  function curRow(t) {
    var free = Math.max(0, t.seats - t.people.length);
    var when = t.live ? "Live now" : dayOf(t.starts_at) + " · " + new Date(t.starts_at).toLocaleTimeString("en-US", { hour: "numeric", minute: "2-digit" });
    var b = t.open ? '<a class="tvb go" data-pjoin href="/live-table/timecapsule-live-table-real?table=' + encodeURIComponent(t.id) + "&title=" + encodeURIComponent(t.title) + '" target="_top">Join</a>'
      : t.host === ME.id ? '<button class="tvb" type="button" data-pend>Remove</button>'
      : t.mine ? '<button class="tvb" type="button" data-pchair="0" aria-pressed="true">Saved</button>'
      : free ? '<button class="tvb" type="button" data-pchair="1" aria-pressed="false">Save</button>' : "";
    return '<li class="trow" data-pid="' + esc(t.id) + '">' + tile(t.starts_at, t.live) + '<div class="tinfo"><b>' + esc(t.title) + "</b><small>" + when + " · " + t.people.length + " of " + t.seats + " chairs</small>" + tag(t.topic) + "</div>" + b + "</li>";
  }
  function pastRow(t) {
    return '<li class="trow">' + tile(t.starts_at) + '<div class="tinfo"><b>' + esc(t.title) + "</b><small>" + dayOf(t.starts_at) + " · " + t.n + (t.n === 1 ? " person" : " people") + "</small>" + tag(t.topic) + "</div></li>";
  }
  view.addEventListener("click", function (e) {
    if (!e.target.closest || !ME) return;
    var li = e.target.closest("[data-pid]"), c = e.target.closest("[data-pchair]"), x = e.target.closest("[data-pend]"), j = e.target.closest("[data-pjoin]");
    if (!li) return;
    var again = function () { return reload().then(function () { if (PROFILE) { KEEP = window.scrollY; route(); } else $("#tbs").innerHTML = tablesBlock(); }); };
    var need = function () { view.querySelectorAll("ul + .tcmail").forEach(function (n) { n.remove(); }); li.closest("ul").insertAdjacentHTML("afterend", T.linkNote(ME.email, "to save a chair or join a table")); };
    var sure = function () { return ME.confirmed ? Promise.resolve(true) : reload().then(function () { return ME.confirmed; }); };
    if (c) sure().then(function (ok) { if (!ok) { need(); return; } c.disabled = true; api("chair", { table: li.dataset.pid, on: c.dataset.pchair === "1" }).then(again); });
    if (x) { if (x.dataset.sure) { x.disabled = true; api("table-end", { id: li.dataset.pid }).then(again); } else { x.dataset.sure = "1"; x.textContent = "Tap again to remove"; } }
    if (j) { try { localStorage.setItem("tc-video-name", ME.name); } catch (er) {} if (!ME.confirmed) { e.preventDefault(); sure().then(function (ok) { if (ok) location.href = j.href; else need(); }); } }
  });
  view.addEventListener("click", function (e) {
    var t = e.target.closest && e.target.closest("[data-pt]"); if (!t) return;
    view.querySelectorAll("[data-pt]").forEach(function (b) { b.setAttribute("aria-pressed", b === t); });
    view.querySelectorAll("[data-pp]").forEach(function (b) { b.hidden = b.dataset.pp !== t.dataset.pt; });
  });
  var PROFILE = null, KEEP = null; /* KEEP: where the page was scrolled, when the profile is drawn again after a tap */
  /* your own few words: written and saved in place */
  view.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest("[data-bio]"); if (!b || !PROFILE || !PROFILE.me) return;
    var box = $("#bio");
    box.innerHTML = '<form class="form" novalidate><div class="field"><label for="bt">A few words about you</label><textarea class="inp" id="bt" rows="3" maxlength="200">' + esc(PROFILE.bio) + '</textarea></div>' +
      '<span class="acts"><button class="primary" type="submit">Save</button><button class="calm" type="button" data-bio-no>Cancel</button></span><p class="msg" role="status"></p></form>';
    var f = $("form", box), ta = $("#bt"); ta.focus(); ta.setSelectionRange(ta.value.length, ta.value.length);
    $("[data-bio-no]", f).addEventListener("click", function () { box.outerHTML = bioBlock(PROFILE); });
    f.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var sb = $("button", f); sb.disabled = true;
      api("me", { bio: ta.value }).then(function (r) {
        if (!r.ok) { sb.disabled = false; $(".msg", f).textContent = say(r); return; }
        PROFILE.bio = r.me.bio; ME = r.me; box.outerHTML = bioBlock(PROFILE);
      });
    });
  });
  function route() {
    var m = location.hash.match(/^#p=([a-f0-9]{16})$/);
    PROFILE = null;
    if (m) profile(m[1]); else home();
  }
  function home() {
    menu();
    show('<section class="intro tpi"><h1>Pull up a chair</h1><p class="lead">No feeds, no algorithms. Just people, live.<br><button type="button" class="inl" data-host>Host your table today.</button></p><div id="host"></div>' +
      (ME.confirmed ? "" : T.linkNote(ME.email, "to save a chair or join a table")) + "</section>" +
      '<section class="tps"><div id="tfil">' + filterRow() + '</div><div id="tbs">' + tablesBlock() + "</div></section>" +
      /* on the Tables page of the mock-up; nothing real behind it yet, so it is there and empty */
      '<section class="tasked"><div class="day"><h2>Tables people are asking for</h2><p>Not ready to host yet? Soon you can suggest a topic here.</p></div><p class="pfem">No suggestions yet.</p></section>' +
      '<section><h2 class="cap">Who\'s here</h2>' + peopleBlock() + "</section>" +
      (ME.admin && ADMIN ? tools() : ""));
    if (ME.admin && ADMIN) wireTools();
  }
  /* ---------- host a table: any member, opened in place ---------- */
  function hostButton() { return ""; }
  view.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest("[data-fl]"); if (!b) return;
    FILTER.live = b.dataset.fl === "1"; $("#tfil").innerHTML = filterRow(); $("#tbs").innerHTML = tablesBlock();
  });
  view.addEventListener("change", function (e) {
    if (e.target.id !== "ftop") return;
    FILTER.topic = e.target.value; $("#tbs").innerHTML = tablesBlock();
  });
  function hostForm() {
    var d = new Date(Date.now() + 864e5), pad = function (n) { return String(n).padStart(2, "0"); };
    var day = d.getFullYear() + "-" + pad(d.getMonth() + 1) + "-" + pad(d.getDate());
    return '<form class="form card" id="tbl" novalidate>' +
      '<div class="field"><label for="tq">Your question</label><input class="inp" id="tq" maxlength="140" autocomplete="off" placeholder="What do you want to talk about?"></div>' +
      '<div class="field"><label for="tt">Topic</label><select class="inp" id="tt"><option value="">Choose a topic</option>' + Object.keys(T.TOPICS).map(function (t) { return "<option>" + esc(t) + "</option>"; }).join("") + "</select></div>" +
      '<div class="row2"><div class="field"><label for="td">Day</label><input class="inp" id="td" type="date" value="' + day + '"></div><div class="field"><label for="th">Hour · your time</label><input class="inp" id="th" type="time" value="19:00"></div></div>' +
      (ME.admin ? '<div class="field"><label for="tw">Host</label><select class="inp" id="tw">' + DATA.people.map(function (p) { return '<option value="' + esc(p.id) + '"' + (p.id === ME.id ? " selected" : "") + ">" + esc(p.name) + (p.id === ME.id ? " (you)" : "") + "</option>"; }).join("") + "</select></div>" : "") +
      '<p class="fine">Up to 8 people, about an hour, on video. The door opens 10 minutes before.</p>' +
      '<span class="acts"><button class="primary host" type="submit">Host this table</button><button class="calm" type="button" data-host-no>Cancel</button></span><p class="msg" role="status"></p></form>';
  }
  view.addEventListener("click", function (e) {
    if (!e.target.closest) return;
    var box = $("#host"); if (!box) return;
    if (e.target.closest("[data-host-no]")) { box.innerHTML = hostButton(); return; }
    if (!e.target.closest("[data-host]")) return;
    if ($("#tbl")) { $("#tq").focus(); return; }
    var open = function () {
      box.innerHTML = hostForm();
      var tbl = $("#tbl"); $("#tq").focus();
      tbl.addEventListener("input", function () { $(".msg", tbl).textContent = ""; });
      tbl.addEventListener("submit", function (ev) {
        ev.preventDefault();
        var msg = $(".msg", tbl), b = $("button", tbl), at = new Date($("#td").value + "T" + ($("#th").value || "00:00")).getTime();
        b.disabled = true; msg.textContent = "";
        api("table", { title: $("#tq").value, topic: $("#tt").value, starts_at: at, host: ME.admin ? $("#tw").value : undefined }).then(function (r) {
          if (!r.ok) { b.disabled = false; msg.textContent = say(r); return; }
          reload().then(function () {
            $("#tbs").innerHTML = tablesBlock();
            box.innerHTML = hostButton() + '<p class="msg" role="status">Your table is in the list. Friends can save a chair now.</p>';
            var li = view.querySelector('[data-pid="' + r.id + '"]'); if (li) li.scrollIntoView({ block: "center", behavior: "smooth" });
          });
        });
      });
    };
    /* hosting needs the confirmed email, like saving a chair */
    if (ME.confirmed) open();
    else reload().then(function () { if (ME.confirmed) open(); else box.innerHTML = hostButton() + T.linkNote(ME.email, "to host a table"); });
  });
  T.bind(view, {
    me: function () { return ME; }, tables: function () { return DATA ? DATA.tables : []; }, api: api, reload: reload, toggle: true,
    get owner() { return !!(ME && ME.admin); },
    confirmed: function () { return ME.confirmed ? Promise.resolve(true) : reload().then(function () { if (ME.confirmed) { var n = $(".intro .tcmail"); if (n) n.remove(); } return ME.confirmed; }); },
    gone: function () { if (PROFILE) route(); else $("#tbs").innerHTML = tablesBlock(); },
    /* "Wrong address?": a small field in the same line */
    wrong: function (note) {
      note.innerHTML = '<form class="fix" novalidate><input class="inp" type="email" inputmode="email" autocomplete="email" autocapitalize="off" aria-label="Your email" value="' + esc(ME.email) + '"><button class="calm" type="submit">Send the link</button><p class="msg" role="status"></p></form>';
      var f = $("form", note), i = $("input", f), msg = $(".msg", f); i.focus(); i.select();
      f.addEventListener("submit", function (e) {
        e.preventDefault();
        var v = i.value.trim();
        if (!validMail(v)) { msg.textContent = SAY.bad_email; return; }
        api("start", { email: v }).then(function (r) {
          if (r.ok && r.state === "member") { msg.textContent = "This address already has an account. Sign out and sign in with it."; return; }
          if (!r.ok) { msg.textContent = say(r); return; }
          reload().then(function () { note.outerHTML = T.linkNote(ME.email).replace('<span class="lk">', '<span class="lk"><span class="sent">Sent.</span>'); });
        });
      });
    },
  });
  /* coming back to the page after opening the link in another tab */
  document.addEventListener("visibilitychange", function () {
    if (document.hidden || !ME || ME.confirmed) return;
    reload().then(function () { if (ME.confirmed) view.querySelectorAll(".tcmail").forEach(function (e) { e.remove(); }); });
  });

  /* ---------- the owner's tools ---------- */
  function inviteRows() {
    return ADMIN.invites.length ? '<ul class="rows">' + ADMIN.invites.map(function (i) {
      var st = i.revoked ? "Removed" : i.joined.length ? "Joined: " + i.joined.join(", ") + (i.uses < i.max ? " · " + (i.max - i.uses) + " left" : "") : i.email ? "Sent, not used yet" : "Not used yet";
      return '<li data-code="' + esc(i.code) + '"><span class="t"><b>' + esc(i.note || i.email || "Invitation") + "</b><small>" + (i.email && i.note ? esc(i.email) + " · " : "") + (i.max > 1 ? "for " + i.max + " people · " : "") + "<code>" + esc(i.link) + '</code></small></span><span class="st' + (i.joined.length ? " ok" : "") + '">' + esc(st) + "</span>" +
        (i.revoked || i.uses >= i.max ? "" : '<span class="acts"><button type="button" class="link" data-copy="' + esc(i.link) + '">Copy link</button><button type="button" class="link soft" data-revoke>Remove</button></span>') + "</li>";
    }).join("") + "</ul>" : "";
  }
  function memberRows() {
    return '<ul class="rows">' + ADMIN.members.map(function (m) {
      var st = !m.confirmed ? "Link not opened" : m.onboarded ? "Member" : "Signing up";
      return '<li><span class="t"><b>' + esc(m.name || "No name yet") + "</b><small>" + esc(m.email) + (m.city ? " · " + esc(m.city) : "") + '</small></span><span class="st' + (m.confirmed && m.onboarded ? " ok" : "") + '">' + st + "</span></li>";
    }).join("") + "</ul>";
  }
  function tools() {
    return '<div class="tools">' +
      '<section><h2>Invite a friend</h2><form class="form" id="inv" novalidate>' +
      '<div class="field"><label for="in">Friend\'s name</label><input class="inp" id="in" maxlength="60" autocomplete="off"></div>' +
      '<div class="field"><label for="ie">Their email · optional</label><input class="inp" id="ie" type="email" inputmode="email" autocomplete="off" autocapitalize="off" placeholder="name@example.com"></div>' +
      '<p class="fine">With an email, the invitation is sent for you. Without one, you get a link to send yourself. Each invitation is for one person.</p>' +
      '<button class="primary" type="submit">Make the invitation</button><p class="msg" role="status"></p></form><div id="made"></div><div id="invs">' + inviteRows() + "</div></section>" +
      "<section><h2>Members · " + ADMIN.members.length + '</h2><div id="mems">' + memberRows() + "</div></section></div>";
  }
  var refreshAdmin = function () { return api("admin").then(function (a) { if (a.ok) ADMIN = a; }); };
  function wireTools() {
    var inv = $("#inv");
    inv.addEventListener("submit", function (e) {
      e.preventDefault();
      var msg = $(".msg", inv), email = $("#ie").value.trim(), b = $("button", inv);
      if (email && !validMail(email)) { msg.textContent = SAY.bad_email; return; }
      b.disabled = true; msg.textContent = "";
      api("invite", { note: $("#in").value, email: email }).then(function (r) {
        b.disabled = false;
        if (!r.ok) { msg.textContent = say(r); return; }
        $("#made").innerHTML = '<div class="made" role="status"><b style="font-weight:500">' + (email ? r.sent ? "Invitation sent to " + esc(email) + "." : "The email could not be sent. Send this link yourself:" : "Here is the link to send:") + "</b><code>" + esc(r.link) + '</code><span><button type="button" class="calm" data-copy="' + esc(r.link) + '">Copy link</button></span></div>';
        inv.reset();
        refreshAdmin().then(function () { $("#invs").innerHTML = inviteRows(); });
      });
    });
  }
  view.addEventListener("click", function (e) {
    var c = e.target.closest && e.target.closest("[data-copy]"), r = e.target.closest && e.target.closest("[data-revoke]");
    if (c) {
      var done = function () { var t = c.textContent; c.textContent = "Copied"; setTimeout(function () { c.textContent = t; }, 1600); };
      /* if the browser won't copy, the link is selected so that it can be copied by hand */
      var pick = function () { var code = (c.closest("li") || c.closest(".made")).querySelector("code"); if (code) getSelection().selectAllChildren(code); };
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(c.dataset.copy).then(done, pick);
      else pick();
    }
    if (r) {
      var li = r.closest("li");
      if (!r.dataset.sure) { r.dataset.sure = "1"; r.textContent = "Tap again to remove"; return; }
      api("invite-revoke", { code: li.dataset.code }).then(refreshAdmin).then(function () { $("#invs").innerHTML = inviteRows(); });
    }
  });

  /* ---------- start ---------- */
  function start() {
    var m = location.hash.match(/enter=([a-f0-9]{64})/);
    if (m) { try { history.replaceState(null, "", location.pathname); } catch (e) {} enter(m[1]); return true; }
  }
  /* the link pasted into a tab that already shows this page */
  addEventListener("hashchange", function () { if (!start() && ME) route(); });
  if (!start()) load();
})();
