/* The members' page: "How was it?" for tables that are over, and for a host what guests said.
 * Its own file next to app.js: it waits for the home screen and adds one section under the greeting.
 * The service is functions/api/app/rate.js. */
(function () {
  "use strict";
  var WORDS = [["mind", "Mind-blowing"], ["pleasant", "Pleasant"], ["not", "Not so inspiring"]];
  var esc = function (s) { return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
  var view = document.getElementById("view"), data = null, asked = false;
  if (!view) return;

  function html() {
    var out = "";
    if (data.torate.length) out += "<h2>How was it?</h2><ul class=\"rt\">" + data.torate.map(function (t) {
      return '<li data-rate="' + esc(t.id) + '"><b>' + esc(t.title) + "</b>" + (t.host ? "<small>Hosted by " + esc(t.host) + "</small>" : "") +
        '<span class="rw">' + WORDS.map(function (w) { return '<button type="button" data-word="' + w[0] + '" aria-pressed="false">' + w[1] + "</button>"; }).join("") +
        '</span><small class="rs" role="status">Only the host sees the answers, without names.</small></li>';
    }).join("") + "</ul>";
    if (data.hosted.length) out += "<h2>What guests said</h2><ul class=\"rt\">" + data.hosted.map(function (t) {
      var said = WORDS.filter(function (w) { return t.words[w[0]]; }).map(function (w) { return t.words[w[0]] + " " + w[1]; }).join(" · ");
      return "<li><b>" + esc(t.title) + "</b><small>" + esc(said) + "</small></li>";
    }).join("") + "</ul>";
    return out;
  }
  function place() {
    var intro = view.querySelector("section.intro");
    if (!intro || !data || view.querySelector("#rate")) return;
    var h = html(); if (!h) return;
    intro.insertAdjacentHTML("afterend", '<section id="rate">' + h + "</section>");
  }
  function load() {
    if (asked) { place(); return; }
    asked = true;
    fetch("/api/app/rate", { credentials: "same-origin" }).then(function (r) { return r.ok ? r.json() : null; })
      .then(function (j) { if (j && j.ok) { data = j; place(); } else asked = false; }).catch(function () { asked = false; });
  }
  new MutationObserver(function () { if (view.querySelector("section.intro")) load(); }).observe(view, { childList: true });
  if (view.querySelector("section.intro")) load();

  view.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest("#rate [data-word]"); if (!b) return;
    var li = b.closest("li"), st = li.querySelector(".rs");
    li.querySelectorAll("[data-word]").forEach(function (x) { x.setAttribute("aria-pressed", x === b); });
    fetch("/api/app/rate", { method: "POST", credentials: "same-origin", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ table: li.dataset.rate, word: b.dataset.word }) })
      .then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { return r.ok && j.ok; }); }).catch(function () { return false; })
      .then(function (ok) {
        st.textContent = ok ? "Saved. Thank you." : "That didn't save. Try again in a moment.";
        if (!ok) b.setAttribute("aria-pressed", "false");
        else if (data) data.torate = data.torate.filter(function (t) { return t.id !== li.dataset.rate; });
      });
  });
})();
