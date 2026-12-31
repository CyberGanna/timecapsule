/* The members' page of the real SitDownSociety (app/index.html), first slice.
 *   signed out            a field for the email; a link to sign in is sent
 *   #enter=...            the link from the email: confirms the address and signs in
 *   signed in             the Tables page: real tables (save a chair, join); the bars of the mock-up
 *   #people               the members, in the look of the People page
 *   #chats  #chat=<member> chats between two members, after the mock-up's Chats page
 *   #conversations #notifications   Conversations is there, and empty until it is real
 *   #q=<words>            search in the real tables and members
 *   #t=<table>            one table, after the mock-up's table page: a chair, who is coming, invite a member by name
 *   /app/universe         books and films (app/universe.html); the profile shows them as the mock-up's map (app/map.html)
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
  var app = document.querySelector(".app"), topBar = document.getElementById("top"), bnav = document.getElementById("bnav");
  /* narrow: true = a small column (signed out), "wide" = the width of the mock-up's pages */
  function show(html, narrow) { var k = KEEP; KEEP = null; view.className = narrow === "wide" ? "wide" : narrow ? "narrow" : ""; view.innerHTML = html; window.scrollTo({ top: k || 0 }); }
  function bars(on) { app.classList.toggle("in", on); bnav.hidden = !on; if (!on) meBox.hidden = true; }

  /* ---------- signed out ---------- */
  function signin(title, lead) {
    bars(false);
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
  var TZ = ""; try { TZ = Intl.DateTimeFormat().resolvedOptions().timeZone || ""; } catch (e) {}
  var homeUrl = "home?tz=" + encodeURIComponent(TZ);
  function load() {
    return api(homeUrl).then(function (r) {
      if (r.ok) {
        if (!r.me.onboarded) { location.replace("/app/join#name"); return; }
        DATA = r; ME = r.me;
        try { var nx = localStorage.getItem("sds-next"); if (nx) { localStorage.removeItem("sds-next"); if (!location.hash) history.replaceState(null, "", nx); } } catch (e) {}
        return (ME.admin ? api("admin").then(function (a) { ADMIN = a.ok ? a : null; }) : Promise.resolve()).then(route);
      }
      if (r.error === "signed_out") { if (/^#t=/.test(location.hash)) try { localStorage.setItem("sds-next", location.hash); } catch (e) {} signin(); }
      else if (r.error === "not_configured") { bars(false); show('<section class="intro"><h1>Not open yet.</h1><p class="lead">SitDownSociety is being set up. Come back soon.</p></section>', true); }
      else { bars(false); show('<section class="intro"><h1>That didn\'t work.</h1><p class="lead">Check your connection and open the page again.</p></section>', true); }
    });
  }
  var reload = function () { return api(homeUrl).then(function (r) { if (r.ok) { DATA = r; ME = r.me; } }); };

  /* the TimeCoins a member has received as tips, as on their profile */
  function coinsOf() { var me = ((DATA && DATA.people) || []).filter(function (p) { return p.id === ME.id; })[0]; return me ? me.coins : 0; }
  function menu() {
    bars(true); meBox.hidden = false;
    meBox.innerHTML = '<button type="button" id="mb" aria-haspopup="true" aria-expanded="false" aria-label="Your account">' + av(ME) + '</button><div class="menu" id="mm" hidden>' +
      /* the mock-up's menu: picture, name and TimeCoins, the member's pages, a line, then the way out */
      '<div class="who">' + av(ME) + "<div><b>" + esc(ME.name) + '</b><small>● ' + coinsOf() + " TimeCoins</small></div></div>" +
      '<a href="#p=' + esc(ME.id) + '">My profile</a><a href="#conversations">My conversations</a><a href="/app/universe">My universe</a>' + (ME.admin ? '<a href="#people">Invite friends</a>' : "") +
      '<a href="/app/terms">Terms &amp; Privacy</a><hr><button type="button" data-m="out">Sign out</button><button type="button" data-m="del">Delete my account</button></div>';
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
  /* the row above the list. Phone: All | Live now and the topics as a quiet menu. Wide screen: the mock-up's pills. */
  var FILTER = { day: "all", topic: "" };
  var dayDiff = function (ms) { var day = function (x) { return new Date(x.getFullYear(), x.getMonth(), x.getDate()).getTime(); }; return Math.round((day(new Date(ms)) - day(new Date(DATA.now))) / 864e5); };
  var waiting = function (t) { return t.open && t.people.length <= 1; };
  function fits(t) {
    var d = FILTER.day;
    if (FILTER.topic && t.topic !== FILTER.topic) return false;
    return d === "all" || (d === "live" && t.open) || (d === "wait" && waiting(t)) || (d === "0" && dayDiff(t.starts_at) <= 0) || (d === "1" && dayDiff(t.starts_at) === 1) ||
      (d === "week" && dayDiff(t.starts_at) < 7) || (d === "mine" && (t.mine || t.host === ME.id));
  }
  function filterRow() {
    var n = DATA.tables.filter(function (t) { return t.open; }).length, w = DATA.tables.filter(waiting).length;
    var topics = '<select class="tfq" data-ftop aria-label="Topic"><option value="">All topics</option>' + Object.keys(T.TOPICS).map(function (t) { return "<option" + (FILTER.topic === t ? " selected" : "") + ">" + esc(t) + "</option>"; }).join("") + "</select>";
    var pill = function (k, label, extra) { return '<button type="button" class="tp" data-day="' + k + '" aria-pressed="' + (FILTER.day === k) + '">' + (extra || "") + label + "</button>"; };
    return '<div class="tfil ph"><span class="tft" role="group" aria-label="Show"><button type="button" data-day="all" aria-pressed="' + (FILTER.day !== "live") + '">All</button><button type="button" data-day="live" aria-pressed="' + (FILTER.day === "live") + '">Live now' + (n ? " <i>" + n + "</i>" : "") + "</button></span>" + topics + "</div>" +
      '<div class="frow dk"><div class="pills" role="group" aria-label="When">' + pill("all", "All") + pill("live", "Live now" + (n ? " <i>" + n + "</i>" : ""), '<span class="dot"></span>') + pill("wait", "Waiting for guests" + (w ? " <i>" + w + "</i>" : "")) +
      pill("0", "Today") + pill("1", "Tomorrow") + pill("week", "This week") + pill("mine", "My tables") + "</div>" + topics + "</div>";
  }
  var TICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4.4"/><path d="M8.34 5.11A7.8 7.8 0 0 1 15.66 5.11M18.89 8.34A7.8 7.8 0 0 1 18.89 15.66M15.66 18.89A7.8 7.8 0 0 1 8.34 18.89M5.11 15.66A7.8 7.8 0 0 1 5.11 8.34"/></svg>';
  var clock = function (ms) { return new Date(ms).toLocaleTimeString("en-US", { hour: "numeric", minute: "2-digit" }); };
  var left = function (t) { var n = Math.max(0, t.seats - t.people.length); return n ? '<span class="cc-seats">' + (n === 1 ? "1 chair left" : n + " chairs left") + "</span>" : '<span class="cc-seats none">Table full</span>'; };
  /* the one button of a table that has not opened yet */
  function act(t, long) {
    return t.host === ME.id ? '<span class="jbtn on">Hosting</span>'
      : t.mine ? '<button class="jbtn on" type="button" data-pchair="0" aria-pressed="true">Chair saved</button>'
      : t.people.length >= t.seats ? '<span class="jbtn soft">Table full</span>'
      : '<button class="jbtn soft" type="button" data-pchair="1" aria-pressed="false">' + (long ? "Save a chair" : "Save") + "</button>";
  }
  /* wide screen: a card of the mock-up's Tables page. A table has no picture yet, so the card shows the mock-up's plain top. */
  function card(t) {
    var h = hostOf(t), min = Math.round((DATA.now - t.starts_at) / 6e4), to = Math.round((t.starts_at - DATA.now) / 6e4);
    var faces = [h].concat(t.people.filter(function (p) { return p.id !== t.host; })).filter(function (p) { return p.id; });
    var empty = Math.max(0, t.seats - faces.length), ems = "";
    for (var i = 0; i < empty; i++) ems += '<em aria-hidden="true"' + (i ? "" : ' class="first"') + "></em>";
    var when = t.live ? '<span class="cc-live">LIVE<span>' + min + " of 60 min</span></span>" : t.open ? '<span class="cc-when">Door open · starts ' + clock(t.starts_at) + "</span>" : '<span class="cc-when">Starts in ' + to + " min · " + clock(t.starts_at) + "</span>";
    return '<li class="cc' + (t.open ? "" : " soon") + '" data-pid="' + esc(t.id) + '" style="--c:' + (T.TOPICS[t.topic] || "#A9B0D6") + '"><div class="cc-hd">' + TICON + '</div><div class="cc-in">' +
      (t.live ? '<div class="cc-hour"><i style="width:' + Math.min(100, min / 0.6) + '%"></i></div>' : "") +
      '<div class="cc-top"><span class="cc-topic"><i></i>' + esc(t.topic) + "</span>" + when + "</div><h3>" + esc(t.title) + '</h3><div class="cc-host">with <b>' + (h.id === ME.id ? "you" : esc(h.name)) + "</b>" + (h.country ? " · " + esc(h.country) : "") + "</div>" +
      '<div class="cc-foot"><span class="cc-faces">' + faces.map(function (p) { return av(p); }).join("") + ems + "</span>" + left(t) +
      (t.open ? '<a class="jbtn" data-pjoin href="' + door(t) + '" target="_top">Join table</a>' : act(t, true)) + endLink(t) + "</div></div></li>";
  }
  function evRow(t) {
    var hm = clock(t.starts_at).split(" "), h = hostOf(t);
    var faces = [h].concat(t.people.filter(function (p) { return p.id !== t.host; })).filter(function (p) { return p.id; });
    return '<li class="ev" data-pid="' + esc(t.id) + '" style="--c:' + (T.TOPICS[t.topic] || "#A9B0D6") + '"><div class="tm"><b>' + hm[0] + "<small>" + (hm[1] || "") + '</small></b></div><div class="ei"><div class="th">' + TICON + '</div><div class="et"><h3>' + esc(t.title) + "</h3>" + sub(t) + "</div></div>" +
      '<div class="chairs"><span class="fc">' + faces.map(function (p) { return av(p); }).join("") + '</span><span class="cfr">' + free(t) + "</span></div>" + '<span class="eva">' + act(t, true) + endLink(t) + "</span></li>";
  }
  function tablesBlock(list) {
    var all = list || DATA.tables.filter(fits);
    if (!all.length) return '<p class="pfem">' + (list ? "No table matches." : DATA.tables.length ? "No table here right now." : "No table is planned yet. Host the first one.") + "</p>";
    var now = all.filter(function (t) { return t.open; }), later = all.filter(function (t) { return !t.open; }), groups = [];
    later.forEach(function (t) { var n = dayName(t.starts_at), g = groups[groups.length - 1]; if (!g || g.n !== n) groups.push(g = { n: n, t: [] }); g.t.push(t); });
    var count = function (g) { return g.t.length + (g.t.length === 1 ? " table" : " tables"); };
    /* phone look */
    return '<div class="ph">' + (now.length ? '<ul class="lcards">' + now.map(liveCard).join("") + "</ul>" : "") +
      groups.map(function (g) {
        return '<div class="day"><h2>' + g.n + "</h2><p>" + (g.n === "Starting soon" ? "within the next hour" : count(g)) + '</p></div><ul class="drows">' + g.t.map(dayRow).join("") + "</ul>";
      }).join("") + "</div>" +
      /* wide screen: cards for what is on now or within the hour, list rows for the days after */
      '<div class="dk">' + (now.length ? '<div class="sec"><div class="sh"><h2>Happening now</h2><span class="lv"><i></i>' + now.length + (now.length === 1 ? " open table" : " open tables") + '</span></div><ul class="cgrid">' + now.map(card).join("") + "</ul></div>" : "") +
      groups.map(function (g) {
        return '<div class="sec"><div class="sh"><h2>' + g.n + "</h2><span>" + (g.n === "Starting soon" ? "within the next hour" : count(g)) + "</span></div>" +
          (g.n === "Starting soon" ? '<ul class="cgrid">' + g.t.map(card).join("") + "</ul>" : '<ul class="agenda">' + g.t.map(evRow).join("") + "</ul>") + "</div>";
      }).join("") + "</div>";
  }
  /* ---------- one table: the mock-up's table page (table-detail/), without what is not real yet ---------- */
  var TID = "", PICK = [], SAID = "";
  var UP = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 15V4M8 7.5L12 3.5l4 4M6 11.5H5.5V20h13v-8.5H18"/></svg>';
  var tableById = function (id) { return DATA.tables.filter(function (t) { return t.id === id; })[0]; };
  var tableUrl = function (t) { return location.origin + "/app/#t=" + t.id; };
  function startsIn(t) {
    var m = Math.round((t.starts_at - DATA.now) / 6e4);
    if (t.live) return '<span class="lv"><i></i>LIVE</span>';
    if (t.open) return "<span>Door open · starts " + clock(t.starts_at) + "</span>";
    if (m < 60) return "<span>Starts in <b>" + m + "</b> min</span>";
    if (m < 24 * 60) return "<span>Starts in <b>" + Math.floor(m / 60) + "</b> h <b>" + (m % 60) + "</b> min</span>";
    return "<span>" + esc(dayName(t.starts_at)) + " · " + clock(t.starts_at) + "</span>";
  }
  function invitePanel(t) {
    var inv = t.invited.map(function (id) { return DATA.people.filter(function (p) { return p.id === id; })[0]; }).filter(Boolean).map(function (p) { return p.name; });
    var link = tableUrl(t), words = encodeURIComponent("Sit with me at “" + t.title + "” on SitDownSociety: " + link);
    return '<div class="inv" id="inv" hidden><label class="ipl" for="ipq">Invite people you\'ve met</label><div class="ipb"><span class="ipc"></span><input id="ipq" autocomplete="off" placeholder="Type a name" role="combobox" aria-expanded="false" aria-controls="ipl"></div>' +
      '<ul class="ipsug" id="ipl" role="listbox" hidden></ul><button type="button" class="primary ips" disabled>Send invite</button>' +
      '<p class="ipd" role="status">' + (inv.length ? "<i>✓</i> Invited " + esc(inv.join(", ")) + ". <small>" + (SAID || "They have been notified.") + "</small>" : "") + "</p>" +
      '<p class="iporl">Or send the link</p><div class="iplink"><code>' + esc(link) + '</code></div><div class="ipways">' +
      '<a class="calm" href="https://wa.me/?text=' + words + '" target="_blank" rel="noopener">WhatsApp</a><a class="calm" href="mailto:?subject=' + encodeURIComponent(t.title) + "&body=" + words + '">Email</a><button type="button" class="calm" data-copy="' + esc(link) + '">Copy link</button></div><p class="ipm">The link opens for members.</p></div>';
  }
  function tablePage(id) {
    menu();
    var t = tableById(id), keepOpen = id === TID && !!$("#inv") && !$("#inv").hidden;
    if (id !== TID) { SAID = ""; } TID = id; PICK = [];
    if (!t) { show('<section class="intro"><a class="link" href="#">‹ Tables</a><h1>This table is over or was removed.</h1></section>', true); return; }
    var h = hostOf(t), color = T.TOPICS[t.topic] || "#A9B0D6", d = new Date(t.starts_at);
    /* the picture of the table's topic, the same one every time for this table, as on the mock-up */
    var pic = window.SDSPics && SDSPics.url(t.topic, t.title);
    var faces = [h].concat(t.people.filter(function (p) { return p.id !== t.host; })).filter(function (p) { return p.id; });
    var seats = faces.map(function (p) {
      return '<li><a href="#p=' + esc(p.id) + '">' + av(p) + "<span><b>" + esc(p.name) + "</b><small>" + (p.id === t.host ? "<em>Host</em>" + (p.country ? " · " : "") : "") + esc(p.country) + "</small></span></a></li>";
    }).join("");
    for (var i = faces.length; i < t.seats; i++) seats += '<li><i aria-hidden="true"></i><span>Free chair</span></li>';
    var main = t.open ? '<a class="primary" data-pjoin href="' + door(t) + '" target="_top">Join table</a>'
      : t.host === ME.id ? ""   /* no box that looks like a button and does nothing (Gabriele 2026-12-30 8:26 PM): the line under Invite says it */
      : t.mine ? '<button type="button" class="tdon" data-pchair="0" aria-pressed="true">Chair saved</button>'
      : t.people.length >= t.seats ? ""
      : '<button type="button" class="primary" data-pchair="1" aria-pressed="false">Save a chair</button>';
    var note = t.open ? "" : t.host === ME.id ? "You host this table. The door opens 10 minutes before the start." : !t.mine && t.people.length >= t.seats ? "Every chair is taken." : "You can give your chair back anytime before the table starts.";
    show('<section class="td" data-pid="' + esc(t.id) + '"><div class="tdcard" style="--c:' + color + '"><div class="cc-hd">' + (pic ? '<img src="' + esc(pic) + '" alt="">' : TICON) + '</div><div class="tdin">' +
      '<p class="tdtop"><span class="cc-topic"><i></i>' + esc(t.topic) + "</span>" + startsIn(t) + "</p><h1>" + esc(t.title) + '</h1><p class="tdhost">with <b>' + (h.id === ME.id ? "you" : esc(h.name)) + "</b>" + (h.country ? " · " + esc(h.country) : "") + "</p>" +
      '<div class="tdacts' + (main ? "" : " one") + '">' + main + '<button type="button" class="tdinv" aria-expanded="false" aria-controls="inv">' + UP + "Invite</button></div>" +
      (note ? '<p class="fine">' + note + "</p>" : "") + endLink(t) + invitePanel(t) + "</div></div>" +
      '<div class="tdside"><section><h2>Who\'s coming <span>' + faces.length + " / " + t.seats + '</span></h2><ul class="tdwho">' + seats + "</ul></section>" +
      "<section><h2>When</h2><p>" + d.toLocaleDateString("en-US", { weekday: "long", day: "numeric", month: "long" }) + "</p><small>" + clock(t.starts_at) + " – " + clock(t.starts_at + 36e5) + " · your time · <b>60 minutes</b></small></section></div></section>" +
      '<section class="tdgood"><h2>Good to know</h2><ul><li><b>Listen first</b>Speak in turns and leave a little silence. Anyone can raise a hand.</li><li><b>Camera on, if you can</b>Faces make it a real table.</li><li><b>One hour</b>Arrive a minute early. Late arrivals wait for a pause to be let in.</li></ul></section>', "wide");
    wirePicker(t);
    if (keepOpen) { $("#inv").hidden = false; $(".tdinv").setAttribute("aria-expanded", "true"); }
  }
  function wirePicker(t) {
    var box = $("#inv"), btn = $(".tdinv"), q = $("#ipq"), ul = $("#ipl"), send = $(".ips", box), list = [], act = 0;
    btn.addEventListener("click", function () { box.hidden = !box.hidden; btn.setAttribute("aria-expanded", !box.hidden); if (!box.hidden) q.focus(); });
    function chips() {
      $(".ipc", box).innerHTML = PICK.map(function (p) { return '<span class="chip">' + av(p) + "<span>" + esc(p.name) + '</span><button type="button" data-unpick="' + esc(p.id) + '" aria-label="Remove ' + esc(p.name) + '">×</button></span>'; }).join("");
      q.placeholder = PICK.length ? "" : "Type a name"; send.disabled = !PICK.length; send.textContent = PICK.length > 1 ? "Send invites" : "Send invite";
    }
    var close = function () { ul.hidden = true; q.setAttribute("aria-expanded", "false"); };
    function suggest() {
      var v = q.value.trim().toLowerCase(); if (!v) { close(); return; }
      var taken = t.invited.concat(t.people.map(function (p) { return p.id; }), PICK.map(function (p) { return p.id; }), [ME.id]);
      list = nameOrder(DATA.people.filter(function (p) { return taken.indexOf(p.id) < 0 && p.name.toLowerCase().indexOf(v) >= 0; }), v).slice(0, 5); act = 0;
      ul.innerHTML = list.length ? list.map(function (p, i) { return '<li role="option" data-i="' + i + '" aria-selected="' + !i + '">' + av(p) + "<span><b>" + esc(p.name) + "</b><small>" + esc(p.met ? "Met at “" + p.met + "”" : p.city) + "</small></span></li>"; }).join("")
        : '<li class="none">No member to invite by that name. Send them the link instead.</li>';
      ul.hidden = false; q.setAttribute("aria-expanded", "true");
    }
    function pick(i) { if (!list[i]) return; PICK.push(list[i]); q.value = ""; close(); chips(); q.focus(); }
    q.addEventListener("input", suggest);
    q.addEventListener("keydown", function (e) {
      if ((e.key === "ArrowDown" || e.key === "ArrowUp") && list.length) { e.preventDefault(); act = (act + (e.key === "ArrowDown" ? 1 : list.length - 1)) % list.length; ul.querySelectorAll("[data-i]").forEach(function (li) { li.setAttribute("aria-selected", +li.dataset.i === act); }); }
      else if (e.key === "Enter" && !ul.hidden) { e.preventDefault(); pick(act); }
      else if (e.key === "Backspace" && !q.value && PICK.length) { PICK.pop(); chips(); }
      else if (e.key === "Escape") close();
    });
    q.addEventListener("blur", function () { setTimeout(close, 150); });
    ul.addEventListener("mousedown", function (e) { var li = e.target.closest("[data-i]"); if (li) { e.preventDefault(); pick(+li.dataset.i); } });
    box.addEventListener("click", function (e) { var x = e.target.closest("[data-unpick]"); if (x) { PICK = PICK.filter(function (p) { return p.id !== x.dataset.unpick; }); chips(); q.focus(); } });
    send.addEventListener("click", function () {
      if (!PICK.length) return;
      var go = function () {
        send.disabled = true;
        api("table-invite", { table: t.id, people: PICK.map(function (p) { return p.id; }) }).then(function (r) {
          if (!r.ok) { send.disabled = false; $(".ipd", box).textContent = say(r); return; }
          reload().then(function () { if (location.hash === "#t=" + t.id) tablePage(t.id); });
        });
      };
      if (ME.confirmed) go(); else reload().then(function () { if (ME.confirmed) go(); else $(".ipd", box).textContent = SAY.confirm_email; });
    });
  }
  /* a tap on a table in any list opens its page; its buttons and links keep doing their own thing */
  view.addEventListener("click", function (e) {
    if (PAGE === "table" || !e.target.closest || e.target.closest("a,button,input,select,textarea,label")) return;
    var li = e.target.closest("[data-pid]"); if (li && !getSelection().toString()) location.hash = "#t=" + li.dataset.pid;
  });

  /* ---------- People, in the look of the mock-up's People page ---------- */
  var PF = { f: "all", topic: "", sort: "soon" };
  var hosting = function (p) { return DATA.tables.filter(function (t) { return t.host === p.id; })[0]; };
  // Crossing universes: why this person shows, as on the mock-up's People page (titles, then authors; topics only when nothing else)
  function crossLine(p) {
    var c = p.cross; if (!c) return "";
    var b = c.t.filter(function (x) { return x[0] === "b"; }).length, f = c.t.length - b, parts = [], only = !c.t.length && !c.a.length;
    if (b) parts.push("<b>" + b + "</b> " + (b === 1 ? "book" : "books"));
    if (f) parts.push("<b>" + f + "</b> " + (f === 1 ? "film" : "films"));
    if (c.a.length) parts.push("<b>" + c.a.length + "</b> " + (c.a.length === 1 ? "author" : "authors"));
    return '<div class="wl"><div class="wlh"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2 12c2.5-5 5-5 7.5 0s5 5 7.5 0 3.8-3.4 5-1.5"/></svg>' + (only ? "Reads about the same topics" : parts.join(" · ") + " in common") + "</div><ul>" +
      c.t.map(function (x) { return '<li class="' + x[0] + '">' + esc(x[1]) + "</li>"; }).join("") + c.a.map(function (x) { return '<li class="a">' + esc(x) + "</li>"; }).join("") +
      (only ? c.tp.map(function (x) { return '<li class="tp" style="--c:' + (T.TOPICS[x] || "#A9B0D6") + '">' + esc(x) + "</li>"; }).join("") : "") + "</ul></div>";
  }
  function personCard(p) {
    var t = hosting(p), place = [p.city, p.met ? "Met at “" + p.met + "”" : ""].filter(Boolean).map(esc).join(" · ");
    var next = !t ? '<div class="next idle">No table planned yet</div>'
      : t.open ? '<div class="next" data-pid="' + esc(t.id) + '"><div class="w"><small class="lv">Live now</small><span>' + esc(t.title) + '</span></div><a class="jb" data-pjoin href="' + door(t) + '" target="_top">Join</a></div>'
      : '<div class="next" data-pid="' + esc(t.id) + '"><div class="w"><small>Hosting ' + dayName(t.starts_at).replace("Starting soon", "soon") + " · " + clock(t.starts_at) + "</small><span>" + esc(t.title) + "</span></div>" +
        (t.mine ? '<button class="jb save" type="button" data-pchair="0" aria-pressed="true">Saved</button>' : t.people.length >= t.seats ? "" : '<button class="jb save" type="button" data-pchair="1" aria-pressed="false">Save</button>') + "</div>";
    return '<li class="pc' + (t && t.open ? " live" : "") + '"><a class="cover" href="#p=' + esc(p.id) + '" aria-label="Open ' + esc(p.name) + '\'s profile"></a><div class="bd"></div>' +
      '<button type="button" class="fol" data-follow="' + esc(p.id) + '" aria-pressed="' + !!p.follow + '"><svg class="fa" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="10" cy="8" r="3.5"/><path d="M3.5 19.5c.8-3.4 3.4-5 6.5-5s5.7 1.6 6.5 5M19 8v6M16 11h6"/></svg><svg class="fc" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12l5 5 9-10"/></svg><span>' + (p.follow ? "Following" : "Follow") + '</span></button><div class="pb">' + av(p) +
      '<div class="nm">' + esc(p.name) + "</div>" + (place ? '<div class="loc">' + place + "</div>" : "") + (p.bio ? '<p class="bio">' + esc(p.bio) + "</p>" : "") +
      (p.topics.length ? '<div class="tags">' + p.topics.map(function (x) { return '<span><i style="--c:' + T.TOPICS[x] + '"></i>' + esc(x) + "</span>"; }).join("") + "</div>" : "") +
      '<div class="stats"><span><b>' + p.tables + '</b>tables</span><span class="co"><b>' + p.coins + "</b>TimeCoins</span></div>" + next + (PF.f === "cross" ? crossLine(p) : "") + "</div></li>";
  }
  var others = function () { return DATA.people.filter(function (p) { return p.id !== ME.id; }); };
  /* a typed name: people you follow first, then people you sat with, then the others (Gabriele 2026-12-30) */
  function nameOrder(list, typed) {
    var v = String(typed || "").trim().toLowerCase();
    var k = function (p) { var n = p.name.toLowerCase(); return (p.follow ? 0 : p.met ? 1 : 2) * 3 + (!v || n.indexOf(v) === 0 ? 0 : n.split(/\s+/).some(function (w) { return w.indexOf(v) === 0; }) ? 1 : 2); };
    return list.slice().sort(function (x, y) { return k(x) - k(y) || x.name.localeCompare(y.name); });
  }
  function peopleGrid(list) {
    var all = list || others().filter(function (p) {
      var t = hosting(p), f = PF.f;
      if (PF.topic && p.topics.indexOf(PF.topic) < 0) return false;
      return f === "all" || (f === "cross" && p.cross) || (f === "follow" && p.follow) || (f === "live" && DATA.tables.some(function (x) { return x.open && x.people.some(function (y) { return y.id === p.id; }); })) || (f === "today" && t && dayDiff(t.starts_at) <= 0);
    });
    if (!list && PF.sort === "soon") all = all.slice().sort(function (a, b) { var x = hosting(a), y = hosting(b); return (x ? x.starts_at : Infinity) - (y ? y.starts_at : Infinity); });
    if (!list && PF.sort === "new") all = all.slice().reverse();
    if (!list && PF.f === "cross") all = all.slice().sort(function (a, b) { return b.cross.score - a.cross.score; });
    var none = { cross: DATA.people.some(function (p) { return p.id === ME.id && p.hasUniverse; }) ? "Nobody yet. People who love the same books and films as you will show here." : 'Nobody yet. Add the books and films you love in <a href="/app/universe" target="_top">My universe</a>, and people who love them too will show here.', trusted: "Nobody is Trusted yet.", follow: "You are not following anyone yet.", live: "Nobody is at a table right now.", today: "Nobody is hosting today." };
    return '<div class="sh"><h2>' + (list ? "People" : "Hosts and regulars") + "</h2><span>" + all.length + (all.length === 1 ? " person" : " people") + "</span></div>" +
      (all.length ? '<ul class="pgrid">' + all.map(personCard).join("") + "</ul>" : '<p class="pfem">' + (list ? "No member matches." : none[PF.f] || (others().length ? "Nobody here for this topic." : "Nobody else is here yet. Friends you invite will show here.")) + "</p>");
  }
  function people() {
    menu();
    var met = others().filter(function (p) { return p.met; });
    var pill = function (k, label, dot) { return '<button type="button" class="tp" data-pf="' + k + '" aria-pressed="' + (PF.f === k) + '">' + (dot ? '<span class="dot"></span>' : "") + label + "</button>"; };
    show('<section class="hero"><h1>Find your people</h1><p>Meet the hosts and regulars behind the tables.</p></section>' +
      '<div class="frow"><div class="pills" role="group" aria-label="Show">' + pill("all", "Everyone") + pill("cross", "Crossing universes") + pill("live", "Live now", 1) + pill("today", "Hosting today") + pill("trusted", "Trusted") + pill("follow", "Following") + "</div>" +
      '<select class="tfq" data-pftop aria-label="Topic"><option value="">All topics</option>' + Object.keys(T.TOPICS).map(function (t) { return "<option" + (PF.topic === t ? " selected" : "") + ">" + esc(t) + "</option>"; }).join("") + "</select>" +
      '<select class="tfq" data-pfsort aria-label="Order"><option value="soon"' + (PF.sort === "soon" ? " selected" : "") + '>Hosting soonest</option><option value="new"' + (PF.sort === "new" ? " selected" : "") + ">Newest members</option></select></div>" +
      '<section class="sec"><div class="sh"><h2>You\'ve sat with</h2><span>Say hello, or sit with them again</span></div>' +
      (met.length ? '<div class="met">' + met.map(function (p) { return '<a class="mc" href="#p=' + esc(p.id) + '">' + av(p) + '<span style="min-width:0"><b>' + esc(p.name) + "</b><small>Met at “" + esc(p.met) + "”</small></span></a>"; }).join("") + "</div>"
        : '<p class="pfem">After your first table, the people you sat with will show here.</p>') + "</section>" +
      '<section class="sec" id="pgrid">' + peopleGrid() + "</section>" +
      (ME.admin && ADMIN ? tools() : ""), "wide");
    if (ME.admin && ADMIN) wireTools();
  }
  view.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest("[data-pf]"); if (!b) return;
    PF.f = b.dataset.pf; view.querySelectorAll("[data-pf]").forEach(function (x) { x.setAttribute("aria-pressed", x === b); }); $("#pgrid").innerHTML = peopleGrid();
  });
  view.addEventListener("change", function (e) {
    if (e.target.matches("[data-pftop]")) PF.topic = e.target.value; else if (e.target.matches("[data-pfsort]")) PF.sort = e.target.value; else return;
    $("#pgrid").innerHTML = peopleGrid();
  });

  /* ---------- Conversations, Chats, Notifications: the mock-up's pages, with nothing in them yet ---------- */
  var GLASS = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" aria-hidden="true"><circle cx="10.75" cy="10.75" r="6.25"/><path d="M15.5 15.5l4.5 4.5"/></svg>';
  var pillRow = function (names) { return '<div class="pills" role="group" aria-label="Show">' + names.map(function (n, i) { return '<button type="button" class="tp" data-quiet aria-pressed="' + !i + '">' + n + "</button>"; }).join("") + "</div>"; };
  function conversations() {
    menu();
    show('<section class="hero"><h1>Conversations</h1><p>Conversations are what a table leaves behind. Organized by topic, they let you revisit what was said, then ask the host for a chair at the next round and help write what comes next.</p></section>' +
      '<section class="page"><label class="sfield">' + GLASS + '<input type="search" placeholder="Search conversations" aria-label="Search conversations" autocomplete="off"></label>' + pillRow(["All"]) +
      '<p class="count"><b>0</b> conversations · <b>0</b> topics</p><p class="pfem">No conversations yet. The first ones will show here after the first tables.</p></section>', "wide");
  }
  /* ---------- Chats: the mock-up's Chats page, between two members ---------- */
  var CH = { list: null, open: "", last: 0, f: "all", q: "", n: 0, tick: 0 };
  var wideScreen = function () { return matchMedia("(min-width:861px)").matches; };
  var sameDay = function (a, b) { return new Date(a).toDateString() === new Date(b).toDateString(); };
  function chatTime(ms) { var d = dayDiff(ms); return d === 0 ? clock(ms) : d > -7 ? new Date(ms).toLocaleDateString("en-US", { weekday: "short" }) : new Date(ms).toLocaleDateString("en-US", { day: "numeric", month: "short" }); }
  function dayLabel(ms) { var d = dayDiff(ms); return d === 0 ? "Today" : d === -1 ? "Yesterday" : new Date(ms).toLocaleDateString("en-US", { weekday: "long", day: "numeric", month: "long" }); }
  /* Country names come from the browser's own list (places.js), so the same list gives the two-letter code back. */
  var CCODE = null;
  function shortCountry(name) {
    if (!name) return name;
    if (!CCODE) {
      CCODE = { "United States of America": "US", "USA": "US" };
      try {
        var dn = new Intl.DisplayNames(["en"], { type: "region" }), A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ";
        for (var i = 0; i < 26; i++) for (var j = 0; j < 26; j++) { var c = A[i] + A[j], n = dn.of(c); if (n && n !== c && !CCODE[n]) CCODE[n] = c === "GB" ? "UK" : c; }
      } catch (e) {}
    }
    return CCODE[name] || name;
  }
  function chatBadge(n) {
    CH.n = n; if (DATA) DATA.chats = n; /* the page data keeps the same count, so leaving Chats cannot bring an old number back */
    document.querySelectorAll('.tchat, .bnav a[href="#chats"]').forEach(function (a) {
      var i = a.querySelector(".tn");
      if (n && !i) a.insertAdjacentHTML("beforeend", '<i class="tn" aria-hidden="true"></i>'), i = a.querySelector(".tn"); else if (!n && i) i.remove();
      if (n) i.textContent = n > 99 ? "99+" : n;
      if (a.classList.contains("tchat")) a.setAttribute("aria-label", n ? "Chats, " + n + " unread" : "Chats");
    });
  }
  function chatRows() {
    var ul = $("#chul"); if (!ul || !CH.list) return;
    var q = CH.q.trim().toLowerCase(), has = function (p) { return !q || p.name.toLowerCase().indexOf(q) >= 0; };
    var rows = CH.list.filter(function (c) { return has(c.with) && CH.f !== "tables" && (CH.f !== "unread" || c.unread); });
    var row = function (p, text, when, n) {
      return '<li><a class="chrow' + (p.id === CH.open ? " cur" : "") + '" href="#chat=' + esc(p.id) + '">' + av(p) + '<span class="chx"><b>' + esc(p.name) + "</b><span>" + text + '</span></span><span class="chr"><time>' + when + "</time>" + (n ? '<i class="chn">' + n + "</i>" : "") + "</span></a></li>";
    };
    var html = rows.map(function (c) {
      var m = c.last, mine = m.from === ME.id;
      return row(c.with, m.table ? (mine ? "You: Invited to a table" : "Invited you to a table") : (mine ? "You: " : "") + esc(m.text), esc(chatTime(m.at)), c.unread);
    }).join("");
    // typing a name also finds members you have not written to yet
    if (q && CH.f !== "tables" && CH.f !== "unread") {
      var known = CH.list.map(function (c) { return c.with.id; });
      var more = nameOrder(others().filter(function (p) { return has(p) && known.indexOf(p.id) < 0; }), q).slice(0, 8);
      if (more.length) html += '<li class="chgrp">Members</li>' + more.map(function (p) { return row(p, esc(p.met ? "Met at “" + p.met + "”" : p.city), "", 0); }).join("");
    }
    ul.innerHTML = html || '<li class="chnone">' + (CH.f === "tables" ? "<b>No table chats yet</b>" : CH.f === "unread" && CH.list.length ? "<b>Nothing unread</b>" : q ? "<b>No one by that name</b>"
      : "<b>No chats yet</b>Conversations often carry on after a table. You can message the people you sat with, or anyone from their profile.") + "</li>";
  }
  function chatList() {
    return api("chats").then(function (r) {
      if (!r.ok) return;
      CH.list = r.chats; chatBadge(r.unread); chatRows();
    });
  }
  function bubble(m, prev) {
    var mine = m.from === ME.id, h = "";
    if (!prev || !sameDay(prev.at, m.at)) h += '<div class="chday">' + esc(dayLabel(m.at)) + "</div>";
    var body;
    if (m.table) {
      var t = m.table;
      body = '<div class="chinv"><small>' + (mine ? "You invited " + esc(CH.person.name) + " to a table" : "Invited you to a table") + "</small><b>" + esc(t.title || "A table") + "</b>" +
        (t.over ? "<span>This table is over.</span>" : "<span>" + esc(dayOf(t.starts_at)) + " · " + clock(t.starts_at) + (t.host ? " · with " + esc(t.host) : "") + '</span><a href="#t=' + esc(t.id) + '">See the table</a>') + "<time>" + clock(m.at) + "</time></div>";
    } else body = '<div class="chbub">' + esc(m.text) + "<time>" + clock(m.at) + "</time></div>";
    return h + '<div class="chm' + (mine ? " me" : "") + '">' + (mine ? "" : av(CH.person)) + body + "</div>";
  }
  function chatAdd(list) {
    var box = $("#chms"); if (!box || !list.length) return;
    var near = box.scrollHeight - box.scrollTop - box.clientHeight < 80, html = "";
    list.forEach(function (m) { if (m.id <= CH.last) return; html += bubble(m, CH.prev); CH.prev = m; CH.last = m.id; });
    box.insertAdjacentHTML("beforeend", html);
    if (near) box.scrollTop = box.scrollHeight;
  }
  function chatOpen(id) {
    var pane = $("#cht"); CH.last = 0; CH.prev = null; CH.person = null;
    api("chat?with=" + encodeURIComponent(id)).then(function (r) {
      if (CH.open !== id || !pane.isConnected) return;
      if (!r.ok) { pane.innerHTML = '<p class="chnone"><b>This member isn\'t here any more.</b></p>'; return; }
      var p = CH.person = r.with;
      chatList(); /* opening a chat reads it: count again at once */
      pane.innerHTML = '<header class="chh"><a class="chback" href="#chats" aria-label="Back to chats">‹</a><a class="chwho" href="#p=' + esc(p.id) + '">' + av(p) + "<span><b>" + esc(p.name) + "</b><small>" + esc([p.city, p.country].filter(Boolean).join(", ")) + "</small></span></a>" +
        '<a class="chpf" href="#p=' + esc(p.id) + '" aria-label="Open profile"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="8.5" r="3.5"/><path d="M5.5 19.5c.6-3.4 3.1-5.5 6.5-5.5s5.9 2.1 6.5 5.5"/></svg></a></header>' +
        '<div class="chms" id="chms">' + (r.met ? '<p class="chctx">You met at <b>' + esc(r.met) + "</b></p>" : "") + (r.messages.length ? "" : '<p class="chhi">Say hello to ' + esc(p.name) + ".</p>") + "</div>" +
        '<div class="chtl" id="chtl" hidden></div><p class="cherr" id="cherr" role="alert" hidden></p>' +
        '<form class="chf" id="chf"><div class="chfield"><textarea id="chtx" rows="1" maxlength="2000" placeholder="Write a message…" aria-label="Write a message" autocomplete="off"></textarea>' +
        '<button type="button" class="chiv" id="chiv" aria-expanded="false" aria-controls="chtl">' + TICON + '<span>Invite to a table</span></button></div>' +
        '<button class="chgo" type="submit" aria-label="Send"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></button></form>';
      chatAdd(r.messages); $("#chms").scrollTop = 1e9;
      chatList();
      var tx = $("#chtx"), fit = function () { tx.style.height = "auto"; tx.style.height = Math.min(140, tx.scrollHeight) + "px"; };
      tx.addEventListener("input", fit);
      // Enter sends; Shift or Option with Enter starts a new line (on a phone Enter is a new line and the arrow sends)
      tx.addEventListener("keydown", function (e) { if (e.key === "Enter" && !e.shiftKey && !e.altKey && !e.isComposing && !matchMedia("(pointer:coarse)").matches) { e.preventDefault(); $("#chf").requestSubmit(); } });
      $("#chf").addEventListener("submit", function (e) { e.preventDefault(); var v = tx.value.trim(); if (!v) return; tx.value = ""; fit(); chatSend({ text: v }, v); });
      $("#chiv").addEventListener("click", function () {
        var box = $("#chtl"), mine = DATA.tables.filter(function (t) { return t.mine || t.host === ME.id; });
        box.hidden = !box.hidden; this.setAttribute("aria-expanded", !box.hidden);
        box.innerHTML = "<h3>Invite " + esc(p.name) + " to a table</h3>" + (mine.length ? "<ul>" + mine.map(function (t) {
          return '<li><span><b>' + esc(t.title) + "</b><small>" + esc(dayOf(t.starts_at)) + " · " + clock(t.starts_at) + '</small></span><button type="button" class="tvb" data-chtable="' + esc(t.id) + '">Invite</button></li>'; }).join("") + "</ul>"
          : '<p>You have no table coming up. <a href="#host">Host a table</a> or <a href="#">save a chair</a> first.</p>');
      });
      $("#chtl").addEventListener("click", function (e) { var b = e.target.closest("[data-chtable]"); if (!b) return; $("#chtl").hidden = true; $("#chiv").setAttribute("aria-expanded", "false"); chatSend({ table: b.dataset.chtable }); });
      if (wideScreen()) tx.focus();
    });
  }
  function chatSend(what, back) {
    var id = CH.open, err = $("#cherr"); what.to = id; err.hidden = true;
    var go = function () {
      api("chat", what).then(function (r) {
        if (CH.open !== id) return;
        if (!r.ok) { err.textContent = r.error === "too_many" ? "That is a lot of messages. Wait a minute and try again." : say(r); err.hidden = false; if (back && !$("#chtx").value) $("#chtx").value = back; return; }
        var hi = $(".chhi"); if (hi) hi.remove();
        chatPoll(true);
      });
    };
    if (ME.confirmed) go(); else reload().then(function () { if (ME.confirmed) go(); else { err.textContent = SAY.confirm_email; err.hidden = false; if (back) $("#chtx").value = back; } });
  }
  function chatPoll(now) {
    if (PAGE !== "chats" || !ME || (document.hidden && !now)) return;
    CH.tick++;
    var id = CH.open;
    if (id && CH.person) api("chat?with=" + encodeURIComponent(id) + "&after=" + CH.last).then(function (r) {
      if (r.ok && CH.open === id && r.messages.length) { $("#chms").scrollTop = now ? 1e9 : $("#chms").scrollTop; chatAdd(r.messages); if (now) $("#chms").scrollTop = 1e9; chatList(); }
    });
    if (!id || CH.tick % 3 === 0) chatList();
  }
  setInterval(chatPoll, 4000);
  function chats(id) {
    menu();
    CH.open = id || "";
    var pill = function (k, label) { return '<button type="button" class="tp" data-cf="' + k + '" aria-pressed="' + (CH.f === k) + '">' + label + "</button>"; };
    show('<div class="chw' + (id ? " open" : "") + '"><aside class="chl"><h1>Chats</h1><label class="sfield">' + GLASS + '<input id="chq" type="search" placeholder="Search people and tables" aria-label="Search chats" autocomplete="off" value="' + esc(CH.q) + '"></label>' +
      '<div class="pills" role="group" aria-label="Show">' + pill("all", "All") + pill("people", "People") + pill("tables", "Tables") + pill("unread", "Unread") + '</div><ul id="chul"></ul></aside>' +
      '<section class="cht" id="cht">' + (id ? "" : '<p class="chnone"><b>Your chats</b>Pick a chat, or find a member by name.</p>') + "</section></div>");
    view.className = "chatv"; document.body.classList.toggle("chat-open", !!id);
    chatRows();
    $("#chq").addEventListener("input", function () { CH.q = this.value; chatRows(); });
    var first = chatList();
    if (id) chatOpen(id);
    // on a wide screen the newest chat is open, like on the mock-up
    else first.then(function () { if (location.hash === "#chats" && wideScreen() && CH.list && CH.list.length) location.replace("#chat=" + CH.list[0].with.id); });
  }
  view.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest("[data-cf]"); if (!b) return;
    CH.f = b.dataset.cf; view.querySelectorAll("[data-cf]").forEach(function (x) { x.setAttribute("aria-pressed", x === b); }); chatRows();
  });
  /* following: only the one who follows ever sees it */
  view.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest("[data-follow]"); if (!b) return;
    var id = b.dataset.follow, on = b.getAttribute("aria-pressed") !== "true";
    b.disabled = true;
    api("follow", { id: id, on: on }).then(function (r) {
      b.disabled = false; if (!r.ok) return;
      DATA.people.forEach(function (p) { if (p.id === id) p.follow = on; });
      if (b.closest(".fwrow") && !on) { var ul = b.closest("ul"); b.closest(".fwrow").remove(); if (!ul.children.length) ul.outerHTML = FWNONE; return; }
      b.setAttribute("aria-pressed", on); b.querySelector("span").textContent = on ? "Following" : "Follow";
    });
  });
  var FWNONE = '<p class="pfem">Nobody yet. <a href="#people">Find your people</a>.</p>';
  function followingList() {
    var all = others().filter(function (p) { return p.follow; });
    return all.length ? '<ul class="fwlist">' + all.map(function (p) {
      var t = hosting(p);
      return '<li class="fwrow"><a href="#p=' + esc(p.id) + '">' + av(p) + "<span><b>" + esc(p.name) + "</b><small>" + esc(t ? "Hosts " + dayOf(t.starts_at) + ", " + clock(t.starts_at) + " · " + t.title : [p.city, p.country].filter(Boolean).join(", ")) + "</small></span></a>" +
        '<button type="button" class="tvb" data-follow="' + esc(p.id) + '" aria-pressed="true" aria-label="Unfollow ' + esc(p.name) + '"><span>Following</span></button></li>'; }).join("") + "</ul>" : FWNONE;
  }
  /* The bell: a teal dot while a line is unread. Today the only line is "your table starts in 30 minutes". */
  function bell() {
    var a = document.querySelector('.tic[href="#notifications"]'); if (!a) return;
    var n = ((DATA && DATA.notes) || []).filter(function (x) { return x.unread; }).length, dot = a.querySelector(".tdot");
    if (n && !dot) a.insertAdjacentHTML("beforeend", '<i class="tdot" aria-hidden="true"></i>'); else if (!n && dot) dot.remove();
    a.setAttribute("aria-label", n ? "Notifications, " + n + " new" : "Notifications");
  }
  function ago(ms) {
    var m = Math.max(0, Math.round((Date.now() - ms) / 6e4));
    return m < 1 ? "Just now" : m < 60 ? m + " min ago" : m < 1440 ? Math.round(m / 60) + " h ago" : dayOf(ms);
  }
  function noteRow(n) {
    var hm = new Date(n.starts_at).toLocaleTimeString("en-US", { hour: "numeric", minute: "2-digit" });
    var asked = n.kind === "invite", over = Date.now() > n.starts_at;
    var icon = asked ? '<circle cx="9.2" cy="8.4" r="3.3"/><path d="M3.6 19.6c.4-3.4 2.7-5.4 5.6-5.4s5.2 2 5.6 5.4M18 8v6M15 11h6"/>' : '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>';
    var head = asked ? esc(n.from || "A member") + " invited you to a table." : (over ? "Your table started at " : "Your table starts at ") + esc(hm) + ".";
    return '<a class="nrow' + (n.unread ? " new" : "") + '" href="#t=' + esc(n.table) + '"><span class="nic" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">' + icon + "</svg></span>" +
      '<span class="ntx"><b>' + head + "</b><span>" + esc(n.title) + (asked ? " · " + esc(dayOf(n.starts_at)) + ", " + esc(hm) : "") + '</span></span><span class="nwhen">' + esc(ago(n.at)) + "</span></a>";
  }
  function notifications() {
    menu();
    var notes = (DATA && DATA.notes) || [];
    show('<section class="hero"><h1>Notifications</h1><p>What happened at your tables while you were away.</p></section>' +
      '<section class="page">' + pillRow(["All", "Unread", "Tables", "Tips and feedback", "People"]) +
      (notes.length ? '<div class="nlist">' + notes.map(noteRow).join("") + "</div>" : '<p class="pfem">Nothing new.</p>') + "</section>");
    if (notes.some(function (x) { return x.unread; })) api("notes-read", {}).then(function () { notes.forEach(function (x) { x.unread = false; }); bell(); });
  }
  /* while the page is open, look once a minute: the bell fills in by itself (and the look also lets a due reminder go out) */
  setInterval(function () {
    if (!ME || document.hidden) return;
    reload().then(function () { bell(); chatBadge(DATA.chats || 0); if (PAGE === "notifications") notifications(); });
  }, 60000);
  view.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest("[data-quiet]"); if (!b) return;
    b.parentNode.querySelectorAll("[data-quiet]").forEach(function (x) { x.setAttribute("aria-pressed", x === b); });
  });

  /* ---------- search: the real tables and members ---------- */
  function search(q) {
    menu();
    var w = q.toLowerCase(), has = function (v) { return String(v || "").toLowerCase().indexOf(w) >= 0; };
    var tb = DATA.tables.filter(function (t) { return has(t.title) || has(t.topic) || has(hostOf(t).name); });
    var pp = DATA.people.filter(function (p) { return p.id !== ME.id && (has(p.name) || has(p.city) || has(p.country) || has(p.bio) || p.topics.some(has)); });
    pp = nameOrder(pp.filter(function (p) { return has(p.name); }), w).concat(pp.filter(function (p) { return !has(p.name); }));
    show('<section class="hero"><h1>“' + esc(q) + '”</h1><p>' + (tb.length + pp.length ? "What we found in the tables and among the members." : "Nothing found. Try another word.") + "</p></section>" +
      (tb.length ? '<section class="tps" id="tbs">' + tablesBlock(tb) + "</section>" : "") + (pp.length ? '<section class="sec">' + peopleGrid(pp) + "</section>" : ""), "wide");
  }
  var BACK = "";
  topBar.addEventListener("input", function (e) {
    if (!e.target.matches("[data-q]") || !ME) return;
    var v = e.target.value.trim(), was = /^#q=/.test(location.hash);
    if (!was) BACK = location.hash;
    topBar.querySelectorAll("[data-q]").forEach(function (i) { if (i !== e.target) i.value = e.target.value; });
    try { history.replaceState(null, "", v ? "#q=" + encodeURIComponent(v) : (BACK || location.pathname)); } catch (er) {}
    route();
  });
  topBar.addEventListener("click", function (e) {
    if (e.target.closest("[data-sopen]")) { topBar.classList.add("sopen"); $(".tsbar input", topBar).focus(); }
    if (e.target.closest("[data-sclose]")) {
      topBar.classList.remove("sopen");
      var i = $(".tsbar input", topBar); if (i.value) { i.value = ""; i.dispatchEvent(new Event("input", { bubbles: true })); }
    }
  });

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
      if (!r.ok) { show('<section class="intro"><a class="link" href="#people">‹ Everyone</a><h1>This member isn\'t here any more.</h1></section>', true); return; }
      var p = r.person, cc = shortCountry(p.country);
      /* the code carries the full country name as a tip: hover, keyboard focus or a tap */
      var place = [p.city ? esc(p.city) : "", cc && cc !== p.country ? '<abbr class="cc" tabindex="0" data-tip="' + esc(p.country) + '" aria-label="' + esc(p.country) + '">' + esc(cc) + "</abbr>" : esc(p.country || "")].filter(Boolean).join(", "); /* short country and month keep this line on one row */
      var theirs = DATA.tables.filter(function (t) { return t.people.some(function (x) { return x.id === p.id; }); });
      var said = WORDS.filter(function (w) { return p.words[w[0]]; });
      var since = "Member since " + new Date(p.since).toLocaleDateString("en-US", { month: "short", year: "numeric" });
      var meta = (p.tables ? [place, esc(since)] : ["New member", place]).filter(Boolean).join(" · ");
      PROFILE = p;
      show('<section class="pf"><div class="pfbk" aria-hidden="true">' + (p.backdrop ? '<i style="background-image:url(' + esc(p.backdrop) + ')"></i>' : "") + "</div>" +
        '<a class="pfback" href="#people">‹ Everyone</a>' + (p.me ? '<button type="button" class="pfedit" data-editprof>' + PENCIL + "Edit profile</button>" : "") +
        av(p, "xl") + "<h1>" + esc(p.name) + "</h1>" + (meta ? '<p class="pfmeta">' + meta + "</p>" : "") +
        (p.topics.length ? '<ul class="tops">' + p.topics.map(function (t) { return '<li><i style="--c:' + T.TOPICS[t] + '"></i>' + esc(t) + "</li>"; }).join("") + "</ul>" : "") +
        bioBlock(p) +
        (p.me ? "" : '<div class="pfacts"><button type="button" class="pfbtn" data-follow="' + esc(p.id) + '" aria-pressed="' + !!p.follow + '"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" aria-hidden="true"><circle cx="9.5" cy="8.5" r="3.5"/><path d="M3 19.5c.8-3.4 3.2-5 6.5-5s5.7 1.6 6.5 5M19 8v6M16 11h6"/></svg><span>' + (p.follow ? "Following" : "Follow") + '</span></button>' +
          '<a class="pfbtn" href="#chat=' + esc(p.id) + '"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7.5 4.5h9a4 4 0 0 1 4 4v4.5a4 4 0 0 1-4 4H12l-4.5 3.5v-3.5A4 4 0 0 1 3.5 13V8.5a4 4 0 0 1 4-4z"/></svg><span>Chat</span></a></div>') +
        '<dl class="pfstats">' + stat(p.tables, "Tables") + stat(0, "Conversations") + stat(p.coins, "Tips", true) + "</dl></section>" +
        (p.me && !p.tables ? '<p class="pffill"><span>Your profile fills in as you talk.</span><a href="#">Find your first table</a></p>' : "") +
        /* every section of the Profile page is here; what has nothing real behind it yet stays empty */
        '<section class="pfuni"><h2 class="pfh2">Universe' + (p.me ? '<a href="/app/universe">Add books and films</a>' : "") + '</h2><div id="pfmap"><p class="pfem">' + (p.me ? "Books and films you love will show here." : "Nothing here yet.") + "</p></div></section>" +
        '<section class="pfsec"><div class="pftabs" role="group" aria-label="Profile sections">' +
        [["tb", "Tables"], ["cv", "Conversations"], ["fb", "Feedbacks"]].concat(p.me ? [["fw", "Following"]] : []).map(function (x, i) { return '<button type="button" data-pt="' + x[0] + '" aria-pressed="' + !i + '">' + x[1] + "</button>"; }).join("") + "</div>" +
        '<div data-pp="tb" id="tbs">' + (theirs.length || p.past.length ? '<ul class="list">' +
          (theirs.length ? '<li class="tgrp"><h3>Current tables <span>' + theirs.length + "</span></h3></li>" + theirs.map(curRow).join("") : "") +
          (p.past.length ? '<li class="tgrp"><h3>Past tables <span>' + p.past.length + "</span></h3></li>" + p.past.map(pastRow).join("") : "") + "</ul>"
          : '<p class="pfem">' + (p.me ? 'No tables yet. <a href="#">Save your first chair</a> or <a href="#host">host one</a>.' : "No tables yet.") + "</p>") + "</div>" +
        '<div data-pp="fb" hidden>' + (said.length ? '<p class="pfem">What guests said about ' + (p.me ? "your" : esc(p.name) + "'s") + ' tables</p><ul class="pfsaid">' + said.map(function (w) { return "<li><b>" + p.words[w[0]] + "</b>" + w[1] + "</li>"; }).join("") + "</ul>" +
          /* your own tables, one by one: only you see this part */
          ((p.said || []).length ? '<div class="pfby">' + p.said.map(function (t) {
            return '<div class="rt"><b>' + esc(t.title) + "</b><small>" + esc(WORDS.filter(function (w) { return t.words[w[0]]; }).map(function (w) { return t.words[w[0]] + " " + w[1]; }).join(" · ")) + "</small></div>"; }).join("") + "</div>" : "")
          : '<p class="pfem">Kind words people leave after a table will show here.</p>') + "</div>" +
        '<div data-pp="cv" hidden><p class="pfem">' + (p.me ? "After a table, its Conversation appears here for you to revisit." : "No conversations yet.") + "</p></div>" +
        (p.me ? '<div data-pp="fw" hidden>' + followingList() + "</div>" : "") + "</section>");
      if (keep != null) window.scrollTo({ top: keep });
      universeMap(p);
    });
  }
  /* the map of the Profile page (app/map.html), filled with this member's books and films */
  function universeMap(p) {
    var id = p.id;
    api("universe?id=" + encodeURIComponent(id)).then(function (r) {
      var box = $("#pfmap");
      if (!box || location.hash !== "#p=" + id || !r.ok || !r.shelves.some(function (s) { return s.b.length; })) return;
      try { sessionStorage.setItem("sds-map", JSON.stringify({ shelves: r.shelves, photo: p.photo, name: p.name })); } catch (e) { return; }
      box.innerHTML = '<iframe class="pfmap" src="/app/map" title="Universe"></iframe>';
    });
  }
  addEventListener("message", function (e) {
    var f = $(".pfmap");
    if (f && e.origin === location.origin && e.source === f.contentWindow && e.data && e.data.sdsMap > 0) f.style.height = Math.min(3000, e.data.sdsMap) + "px";
  });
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
    var again = function () { return reload().then(redraw); };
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
    if (e.target.closest && e.target.closest("[data-editprof]")) { editProfile(); return; }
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
  var PAGE = "";
  /* after a tap changed something: the Tables page draws its list again, any other page is drawn again where it was */
  function redraw() {
    if (PAGE === "tables") { $("#tfil").innerHTML = filterRow(); $("#tbs").innerHTML = tablesBlock(); }
    else { KEEP = window.scrollY; route(); }
  }
  function route() {
    /* "Edit my profile" in the avatar menu: the panel opens over the member's own profile */
    if (location.hash === "#edit" && ME) { try { history.replaceState(null, "", "#p=" + ME.id); } catch (e) { location.hash = "#p=" + ME.id; return; } setTimeout(editProfile, 0); }
    var h = location.hash, m = h.match(/^#p=([a-f0-9]{16})$/), q = h.match(/^#q=(.+)$/), words = "";
    if (q) { try { words = decodeURIComponent(q[1]).trim(); } catch (e) {} }
    PROFILE = null;
    var tb = h.match(/^#t=([a-z0-9-]{3,60})$/), ch = h.match(/^#chat=([a-f0-9]{16})$/);
    if (ch && ME && ch[1] === ME.id) ch = null;
    document.body.classList.remove("chat-open");
    PAGE = m ? "profile" : tb ? "table" : ch ? "chats" : words ? "search" : { "#people": "people", "#conversations": "conversations", "#chats": "chats", "#notifications": "notifications" }[h] || "tables";
    document.querySelectorAll("[data-nav]").forEach(function (a) { if (a.dataset.nav === PAGE) a.setAttribute("aria-current", "page"); else a.removeAttribute("aria-current"); });
    topBar.querySelectorAll(".tic").forEach(function (a) { if (a.getAttribute("href") === "#" + PAGE) a.setAttribute("aria-current", "page"); else a.removeAttribute("aria-current"); });
    bell(); if (PAGE !== "chats") chatBadge((DATA && DATA.chats) || 0);
    if (!words) { topBar.classList.remove("sopen"); topBar.querySelectorAll("[data-q]").forEach(function (i) { i.value = ""; }); }
    if (m) profile(m[1]);
    else if (tb) tablePage(tb[1]);
    else if (words) search(words);
    else if (PAGE === "people") people();
    else if (PAGE === "conversations") conversations();
    else if (PAGE === "chats") chats(ch && ch[1]);
    else if (PAGE === "notifications") notifications();
    else {
      home();
      /* "Host a table" in the bars: the form opens in place on the Tables page */
      if (h === "#host") { try { history.replaceState(null, "", location.pathname); } catch (e) {} var b = $("[data-host]"); if (b) b.click(); }
    }
  }
  /* ---------- Edit profile: the mock-up's panel (profile page, "Edit profile"): close, title and Save on top, the backdrop with the
     photo on it, Backdrop, Bio, Interests. Name and City follow, because the test has no Settings page to change them on
     (Gabriele 2026-12-30: "This is the edit profile"). Nothing is saved before Save. ---------- */
  var BDS = {"deepfield": "Deep field", "nebula": "Nebula", "galaxy": "Milky Way", "eclipse": "Eclipse", "ringed": "Ringed planet", "blackhole": "Black hole", "alps": "Alps", "himalaya": "Alpenglow", "sunset": "Sea sunset", "none": "None"};
  var CAM = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h3l2-3h6l2 3h3v13H4z" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/><circle cx="12" cy="13" r="4" fill="none" stroke="currentColor" stroke-width="1.7"/></svg>';
  function shrink(file, w, h, q, done) {
    var im = new Image(), u = URL.createObjectURL(file);
    im.onload = function () {
      var d = "";
      try {
        var c = document.createElement("canvas"), k = Math.max(w / im.naturalWidth, h / im.naturalHeight), iw = im.naturalWidth * k, ih = im.naturalHeight * k;
        c.width = w; c.height = h; c.getContext("2d").drawImage(im, (w - iw) / 2, (h - ih) / 2, iw, ih); d = c.toDataURL("image/jpeg", q);
      } catch (e) {}
      URL.revokeObjectURL(u); done(d.length > 1000 ? d : "");
    };
    im.onerror = function () { URL.revokeObjectURL(u); done(""); };
    im.src = u;
  }
  function editProfile() {
    var old = $("#vprof"); if (old) old.remove();
    var E = { photo: null, bd: ME.bd || "deepfield", own: ME.bd === "own" ? ME.backdrop : "", newBd: null, city: ME.city || "", country: ME.country || "", lat: ME.city ? ME.lat : "", lng: ME.city ? ME.lng : "", topics: (ME.topics || []).slice() };
    var w = document.createElement("div"); w.id = "vprof"; w.className = "dlgwrap";
    w.innerHTML = '<div class="dlg" role="dialog" aria-modal="true" aria-labelledby="prof-h">' +
      '<div class="dlghead"><button type="button" class="dlgx" data-ex aria-label="Close without saving">✕</button><h1 id="prof-h" tabindex="-1">Edit profile</h1><button type="button" class="dlgsave" id="pfsave">Save</button></div>' +
      '<div class="dlgbd"><div class="bdimg" id="bdprev"></div><div class="dlgav"><span id="pfface"></span><label class="avcam" for="pfin" aria-label="Change photo">' + CAM + '</label></div><input id="pfin" type="file" accept="image/*" hidden></div>' +
      '<div class="dlgbody"><p class="msg" id="pfmsg" role="status"></p>' +
      '<section class="dlgsec" aria-labelledby="bd-h"><h2 class="elabel" id="bd-h">Backdrop</h2><div class="bdopts" id="bdopts" role="radiogroup" aria-labelledby="bd-h">' +
        Object.keys(BDS).map(function (k) { return '<button type="button" role="radio" data-bd="' + k + '" aria-label="' + (k === "none" ? "No backdrop" : BDS[k]) + '"><i' + (k === "none" ? ' class="bd-none"' : ' style="background-image:url(/app/bd/' + k + '.jpg)"') + "></i><span>" + BDS[k] + "</span></button>"; }).join("") + "</div>" +
        '<label class="bdup" for="bdin"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 16V4M7 9l5-5 5 5M4 20h16" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>Upload your own image</label><input id="bdin" type="file" accept="image/*" hidden></section>' +
      '<section class="dlgsec"><label class="elabel" for="pfbio">Bio</label><textarea id="pfbio" rows="3" maxlength="200">' + esc(ME.bio || "") + '</textarea><small class="cnt" id="pfcnt"></small></section>' +
      '<section class="dlgsec" aria-labelledby="tg-h"><h2 class="elabel" id="tg-h">Interests</h2><div class="topics pick" id="pftags" role="group" aria-labelledby="tg-h">' +
        Object.keys(T.TOPICS).map(function (t) { return '<button type="button" data-et="' + esc(t) + '" style="--c:' + T.TOPICS[t] + '" aria-pressed="' + (E.topics.indexOf(t) >= 0) + '">' + esc(t) + "</button>"; }).join("") + "</div></section>" +
      '<section class="dlgsec"><label class="elabel" for="pfname">Name</label><input id="pfname" maxlength="30" autocomplete="given-name" value="' + esc(ME.name || "") + '"></section>' +
      '<section class="dlgsec"><label class="elabel" for="pfcity">City</label><input id="pfcity" maxlength="60" autocomplete="off" placeholder="Search your city" value="' + esc([E.city, E.country].filter(Boolean).join(", ")) + '"><ul class="res" id="pfres"></ul><p class="msg" id="pfcmsg" role="status"></p></section>' +
      "</div></div>";
    document.body.appendChild(w); document.documentElement.style.overflow = "hidden";
    var q = function (x) { return w.querySelector(x); }, msg = function (t) { q("#pfmsg").textContent = t || ""; if (t) q(".dlg").scrollTop = 0; };
    var face = function () { q("#pfface").innerHTML = av({ name: ME.name, photo: E.photo === null ? ME.photo : E.photo }, "ed"); };
    var back = function () {
      var u = E.newBd || (E.bd === "own" ? E.own : E.bd === "none" ? "" : "/app/bd/" + E.bd + ".jpg");
      q("#bdprev").innerHTML = u ? '<i style="background-image:url(' + u + ')"></i>' : "";
      w.querySelectorAll("[data-bd]").forEach(function (b) { b.setAttribute("aria-checked", !E.newBd && b.dataset.bd === E.bd); });
    };
    var cnt = function () { q("#pfcnt").textContent = q("#pfbio").value.length + " / 200"; };
    var close = function () { w.remove(); document.documentElement.style.overflow = ""; document.removeEventListener("keydown", key); };
    var key = function (e) { if (e.key === "Escape") close(); };
    document.addEventListener("keydown", key);
    face(); back(); cnt(); q("#prof-h").focus();
    q("#pfbio").addEventListener("input", cnt);
    if (window.TCPlaces) TCPlaces.attach(q("#pfcity"), { list: q("#pfres"), msg: q("#pfcmsg"), picked: !!E.city,
      pick: function (p) { E.city = p.city; E.country = p.country; E.lat = p.lat; E.lng = p.lng; },
      clear: function () { E.city = E.country = ""; E.lat = E.lng = ""; } });
    w.addEventListener("click", function (e) {
      if (e.target === w || e.target.closest("[data-ex]")) { close(); return; }
      var b = e.target.closest("[data-bd]");
      if (b) { E.bd = b.dataset.bd; E.newBd = null; back(); return; }
      b = e.target.closest("[data-et]");
      if (b) {
        var t = b.dataset.et, i = E.topics.indexOf(t);
        if (i >= 0) E.topics.splice(i, 1); else if (E.topics.length < 8) E.topics.push(t); else { msg("Eight interests at most. Take one off to add another."); return; }
        msg(""); b.setAttribute("aria-pressed", i < 0);
      }
    });
    q("#pfin").addEventListener("change", function () {
      var f = this.files && this.files[0]; this.value = ""; if (!f) return;
      shrink(f, 256, 256, .85, function (d) { if (d) { E.photo = d; face(); msg(""); } else msg("That picture could not be read. Try another one."); });
    });
    q("#bdin").addEventListener("change", function () {
      var f = this.files && this.files[0]; this.value = ""; if (!f) return;
      shrink(f, 1200, 400, .8, function (d) { if (d) { E.newBd = d; back(); msg(""); } else msg("That picture could not be read. Try another one."); });
    });
    q("#pfsave").addEventListener("click", function () {
      var name = q("#pfname").value.trim(), sb = this;
      if (!name) { msg("Your name can't be empty."); return; }
      if (q("#pfcity").value.trim() && !E.city) { msg("Pick your city from the list, or leave the box empty."); return; }
      var p = { name: name, bio: q("#pfbio").value, topics: E.topics, city: E.city, country: E.country, lat: E.lat, lng: E.lng };
      if (E.photo !== null) p.photo = E.photo;
      if (E.newBd) p.backdrop = E.newBd; else if (E.bd !== "own") p.backdrop = E.bd;
      sb.disabled = true;
      api("me", p).then(function (r) {
        if (!r.ok) { sb.disabled = false; msg(say(r)); return; }
        ME = r.me; reload().then(function () { close(); menu(); if (location.hash === "#p=" + ME.id) route(); else location.hash = "#p=" + ME.id; });
      });
    });
  }
  function home() {
    menu();
    show('<section class="intro tpi"><h1>Pull up a chair</h1><p class="lead">No feeds, no algorithms. Just people, live.</p>' +
      /* no "Host your table today." link under the title (Gabriele 2026-12-30 8:32 PM); "Host a table" in the bars opens the form through this hidden button */
      '<button type="button" data-host hidden style="display:none"></button><div id="host"></div>' +
      (ME.confirmed ? "" : T.linkNote(ME.email, "to save a chair or join a table")) + "</section>" +
      '<section class="tps"><div id="tfil">' + filterRow() + '</div><div id="tbs">' + tablesBlock() + "</div></section>" +
      /* on the Tables page of the mock-up; nothing real behind it yet, so it is there and empty */
      '<section class="tasked"><div class="day"><h2>Tables people are asking for</h2><p>Not ready to host yet? Soon you can suggest a topic here.</p></div><p class="pfem">No suggestions yet.</p></section>', "wide");
  }
  /* ---------- host a table: any member, opened in place ---------- */
  function hostButton() { return ""; }
  view.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest("[data-day]"); if (!b) return;
    FILTER.day = b.dataset.day; $("#tfil").innerHTML = filterRow(); $("#tbs").innerHTML = tablesBlock();
  });
  view.addEventListener("change", function (e) {
    if (!e.target.matches("[data-ftop]")) return;
    FILTER.topic = e.target.value; $("#tfil").innerHTML = filterRow(); $("#tbs").innerHTML = tablesBlock();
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
            var li = [].filter.call(view.querySelectorAll('[data-pid="' + r.id + '"]'), function (n) { return n.offsetParent; })[0]; if (li) li.scrollIntoView({ block: "center", behavior: "smooth" });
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
    gone: function () { redraw(); },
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
