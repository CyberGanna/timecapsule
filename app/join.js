/* The REAL sign-up (app/join.html, built by app/build.py from the mock-up's sign-up page).
 *
 * The page above this script is the sign-up page of the mock-up, unchanged: its screens, wording and look
 * are decided there. This script makes it real:
 *   - only someone with an invitation (?i=CODE) can sign up, with their email;
 *   - the address gets a real email with a link; sign-up goes on right away, and the link has to be
 *     opened before the first chair is saved or the first table joined;
 *   - name, photo, city and topics are kept in the account (/api/app/me), not in the browser;
 *   - the last screen shows real tables, and "Just enter" opens the members' page (/app/).
 * Left out on purpose: Apple and Google (email only for now), books and films, TimeCoins on screen.
 */
(function () {
  "use strict";
  var API = "/api/app/";
  var ME = null;          // the account, once there is one
  var INV = { code: "", by: "", state: "none" };   // none | good | used
  var TABLES = null;      // real tables for the last screen
  var HOME = "/app/";
  var root = document.documentElement;

  function api(path, body) {
    return fetch(API + path, {
      method: body ? "POST" : "GET", credentials: "same-origin", keepalive: !!body,
      headers: body ? { "Content-Type": "application/json" } : {},
      body: body ? JSON.stringify(body) : undefined,
    }).then(function (r) { return r.json().catch(function () { return { error: "server" }; }); }, function () { return { error: "offline" }; });
  }
  var SAY = {
    no_invite: "You need an invitation to join for now.",
    invite_used: "This invitation has already been used. Ask your friend for a new one.",
    too_many: "Too many tries. Wait an hour and try again.",
    not_configured: "Sign-up isn't open yet. Try again soon.",
    bad_email: "This doesn't look like an email address.",
  };
  var say = function (r) { return SAY[r.error] || "That didn't work. Check your connection and try again."; };

  /* ---------- the answers live in the account ---------- */
  var timer = 0, sentPhoto = "", doneSent = false;
  function answers() {
    var p = { name: S.name.trim(), city: S.city || "", country: S.country || "", lat: S.lat, lng: S.lng, topics: S.topics };
    if (S.photo !== sentPhoto && /^data:image\/jpeg;base64,/.test(S.photo)) p.photo = S.photo;
    return p;
  }
  function push(extra) {
    clearTimeout(timer); timer = 0;
    if (!ME) return Promise.resolve({});
    var p = Object.assign(answers(), extra || {}), ph = p.photo;
    return api("me", p).then(function (r) { if (r.ok) { ME = r.me; if (ph) sentPhoto = ph; } return r; });
  }
  save = function () { if (ME && S.i > 0) { clearTimeout(timer); timer = setTimeout(push, 700); } };
  fresh = function () {};
  welcome = function () { if (!doneSent && ME && S.name.trim()) { doneSent = true; push({ done: true }); } };
  addEventListener("pagehide", function () { if (timer) push(); });

  function mailState() { if (ME && !ME.confirmed) { if (tcMail.pending() !== ME.email) tcMail.send(ME.email); } else tcMail.clear(); }
  function refreshMe() {
    return api("me").then(function (r) {
      if (!r.ok) return;
      var was = ME && ME.confirmed; ME = r.me; mailState();
      if (!was && ME.confirmed) document.querySelectorAll(".tcmail,.fine.sent").forEach(function (e) { e.remove(); });
    });
  }
  document.addEventListener("visibilitychange", function () { if (!document.hidden && ME && !ME.confirmed) refreshMe(); });

  /* ---------- first screen: the invitation and the email ---------- */
  var w0 = vWelcome;
  vWelcome = function () {
    var form = INV.state === "good" || (ME && !ME.confirmed);
    mailOpen = true;
    var h = w0()
      .replace(/<button class="a1"[\s\S]*?<\/button>/, "")
      .replace(/<button class="a2"[^>]*>(?:(?!<\/button>)[\s\S])*Continue with Google<\/button>/, "")
      .replace('<div class="or">or</div>', "")
      .replace("../legal/timecapsule-legal.html", "/app/terms")
      .replace("../auth/timecapsule-signin.html", "/app/#signin");
    var lead = ME ? "Type your address again and we'll send a new link."
      : INV.state === "good" ? (INV.by ? esc(INV.by) + " invited you. " : "") + "Setting up takes about a minute."
      : INV.state === "used" ? "This invitation has already been used. Ask your friend for a new one."
      : "SitDownSociety is opening to a few friends first. To join, you need an invitation from a member.";
    h = h.replace(/<p class="lead">[\s\S]*?<\/p>/, '<p class="lead">' + lead + "</p>");
    if (!form) h = h.replace(/<div class="auth">[\s\S]*?<\/form>\s*<\/div>/, "").replace(/<p class="fine">By continuing[\s\S]*?<\/p>/, "");
    return h;
  };
  var n0 = vName;
  vName = function () { var h = n0(); return ME && ME.confirmed ? h.replace(backBtn, "") : h; };

  var sending = false;
  addEventListener("submit", function (e) {
    if (e.target.id !== "mailf") return;
    e.preventDefault(); e.stopImmediatePropagation();
    var f = $("#em"), msg = $("#emh"), v = f.value.trim();
    if (!tcMail.valid(v)) { msg.textContent = SAY.bad_email; f.setAttribute("aria-invalid", "true"); f.focus(); return; }
    f.removeAttribute("aria-invalid");
    var send = function (a) {
      if (sending) return; sending = true;
      var b = document.querySelector("#mailf .primary"); if (b) b.disabled = true;
      msg.textContent = "";
      api("start", { email: a, invite: INV.code }).then(function (r) {
        sending = false;
        if (r.ok && r.state !== "member") {
          return api("me").then(function (m) {
            if (!m.ok) { show(say(m)); return; }
            ME = m.me; mailState(); S.i = at("name"); render(); window.scrollTo({ top: 0 });
          });
        }
        if (r.ok) show("You already have an account. We sent a link to sign in to <b>" + esc(a) + "</b>.", true);
        else show(say(r));
      });
      function show(t, html) {
        var b = document.querySelector("#mailf .primary"), m = $("#emh"), i = $("#em");
        if (b) b.disabled = false; if (i && i.value.trim() !== a) i.value = a;
        if (m) { if (html) m.innerHTML = t; else m.textContent = t; }
      }
    };
    if (ME && ME.email === v.toLowerCase() || !tcMail.ask(msg, v, send)) send(v);
  }, true);

  /* ---------- last screen: real tables ---------- */
  function loadTables() {
    return api("home").then(function (r) { TABLES = r.ok ? r.tables : []; if (r.ok) { ME = r.me; mailState(); } });
  }
  var r0 = render;
  render = function (focus) {
    if (focus === undefined) focus = true;
    if (STEPS[S.i] === "done" && ME) { welcome(); if (!TABLES) { loadTables().then(function () { r0(focus); }); return; } }
    if (S.i > at("done")) S.i = at("done");
    r0(focus);
  };
  function forMe() {
    var all = TABLES || [], mine = all.filter(function (t) { return S.topics.indexOf(t.topic) >= 0; });
    return { rows: mine.concat(all.filter(function (t) { return mine.indexOf(t) < 0; })).slice(0, 3), match: mine.length > 0 };
  }
  vDone = function () {
    var f = forMe(), name = esc(S.name.trim() || "friend");
    return '<section class="step"><h1>Welcome, ' + name + "." + (f.rows.length ? f.match ? " These tables are for you." : " Here is what's coming up." : "") + "</h1>" +
      (f.rows.length ? SDSTables.html(f.rows, ME) : '<p class="rnone">The first table will appear here soon.</p>') +
      bar('<a class="primary" href="' + HOME + '" target="_top">Just enter</a>') + "</section>";
  };
  /* chairs, the door and the line that asks for the link in the email: app/tables.js */
  SDSTables.bind(document, {
    me: function () { return ME; }, tables: function () { return TABLES || []; }, api: api, reload: loadTables,
    confirmed: function () { return ME.confirmed ? Promise.resolve(true) : refreshMe().then(function () { return ME.confirmed; }); },
    wrong: function () { S.i = at("welcome"); render(false); window.scrollTo({ top: 0 }); var f = $("#em"); if (f) { f.focus(); f.select(); } },
    gone: function () { render(false); },
  });
  /* "Just enter" on the topics screen: the answers are kept, then the members' page */
  addEventListener("click", function (e) {
    if (!e.target.closest || !e.target.closest("[data-act=enter]")) return;
    e.preventDefault(); e.stopImmediatePropagation();
    doneSent = true;
    var t = Date.now();
    (function leave() { if (shrinking && Date.now() - t < 3000) return setTimeout(leave, 50); push({ done: true }).then(function () { location.href = HOME; }); })();
  }, true);

  /* ---------- start ---------- */
  var code = new URLSearchParams(location.search).get("i") || "";
  try { if (code) sessionStorage.setItem("sds-invite", code); else code = sessionStorage.getItem("sds-invite") || ""; } catch (e) {}
  code = code.toLowerCase().replace(/[^a-z0-9]/g, "").slice(0, 20);
  try { if (window.tcPick) tcPick.clear(); } catch (e) {}
  Promise.all([api("me"), code ? api("invite?i=" + code) : Promise.resolve({ error: "none" })]).then(function (r) {
    Object.assign(S, { name: "", photo: "", city: "", country: "", lat: "", lng: "", topics: [], book: null, film: null, q: "" });
    INV = { code: code, by: r[1].by || "", state: r[1].ok ? "good" : r[1].error === "invite_used" ? "used" : "none" };
    if (r[0].ok) {
      ME = r[0].me;
      if (ME.onboarded) window.SDS_TOPICS_MAX = 8; /* editing a profile: up to eight topics; sign-up stays at five */
      Object.assign(S, { name: ME.name || "", city: ME.city || "", country: ME.country || "", lat: ME.city ? ME.lat : "", lng: ME.city ? ME.lng : "", topics: (ME.topics || []).slice(), photo: ME.photo || "" });
      sentPhoto = S.photo; doneSent = false;
      var want = at(here());
      S.i = want >= at("name") && want <= at("done") && (want === at("name") || S.name) ? want : at("name");
    } else S.i = at("welcome");
    mailState();
    root.classList.remove("real-wait");
    render(false);
  });
})();
