/* app/universe.html = the mock-up's My universe page (built by app/build.py), filled with the member's own
   books and films and saved to the real service. Loaded in the page's head, before the page draws. */
(function () {
  "use strict";
  var me = null, shelves = null;
  // the page's own script reads its list the moment it runs, so this one read is made while we wait
  try {
    var x = new XMLHttpRequest(); x.open("GET", "/api/app/universe", false); x.send();
    var r = JSON.parse(x.responseText);
    if (r.ok) { shelves = r.shelves; me = r.id; }
  } catch (e) {}
  if (!shelves) { location.replace("/app/"); window.stop(); return; }   // never save over a list we could not read
  window.SDS_UNI = shelves;

  var waiting = null, busy = false;
  function say(text) {
    var p = document.getElementById("sds-unsaved");
    if (!text) { if (p) p.remove(); return; }
    if (!p) { p = document.createElement("p"); p.id = "sds-unsaved"; p.setAttribute("role", "alert"); document.body.appendChild(p); }
    p.textContent = text;
  }
  function send() {
    if (busy || waiting === null) return;
    var body = waiting; waiting = null; busy = true;
    fetch("/api/app/universe", { method: "POST", credentials: "same-origin", keepalive: body.length < 60000, headers: { "Content-Type": "application/json" }, body: body })
      .then(function (r) { if (!r.ok) throw 0; say(""); busy = false; send(); },
        function () { throw 0; })
      .catch(function () { busy = false; if (waiting === null) waiting = body; say("Not saved. Check your connection; we will try again."); setTimeout(send, 5000); });
  }
  window.SDS_SAVE = function (list) { waiting = JSON.stringify({ shelves: list }); send(); };

  // the mock-up's links lead to its other pages: here they lead to the members' side
  var TO = [[/create\.html/, "/app/#host"], [/people\.html/, "/app/#people"], [/(my)?conversations\.html|discussions\.html|library/, "/app/#conversations"],
    [/chats\.html/, "/app/#chats"], [/notifications/, "/app/#notifications"], [/profile/, "/app/#p=" + me], [/legal/, "/app/terms"], [/\.html/, "/app/"]];
  var real = function (href) { for (var i = 0; i < TO.length; i++) if (TO[i][0].test(href)) return TO[i][1]; return null; };
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a[href]"), to = a && !/^\/app/.test(a.getAttribute("href")) && real(a.getAttribute("href"));
    if (to) { e.preventDefault(); location.href = to; }
  }, true);

  document.addEventListener("DOMContentLoaded", function () {
    document.querySelectorAll("a[href]").forEach(function (a) { var h = a.getAttribute("href"), to = !/^\/app/.test(h) && real(h); if (to) { a.setAttribute("href", to); a.removeAttribute("target"); } });
    var plus = document.querySelector("#tcbn [data-tcbn-new]");
    if (plus) { plus.setAttribute("data-href", "/app/#host"); plus.addEventListener("click", function (e) { e.stopPropagation(); location.href = "/app/#host"; }, true); }
    var pic = document.getElementById("me");
    if (pic) fetch("/api/app/me", { credentials: "same-origin" }).then(function (r) { return r.json(); }).then(function (r) {
      var u = r && r.me; if (!u) return;
      if (u.photo) { var i = document.createElement("img"); i.src = u.photo; i.alt = ""; pic.replaceChildren(i); }
      else pic.textContent = (u.name || "?").charAt(0).toUpperCase();
    });
  });
})();
