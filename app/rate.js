/* After a real table: "How was the conversation?" and TimeCoins for the people who made it.
 * One file for two places:
 *   - the members' page (/app/): tables that are over and still wait for an answer, what guests
 *     said about a table you hosted, and the TimeCoins you have received;
 *   - the ending screen of the real video table (live-table/live-real.js loads this file and calls
 *     SDSRate.one(box, tableId)).
 * The service and its rules are in functions/api/app/rate.js. */
window.SDSRate = (function () {
  "use strict";
  var API = "/api/app/rate";
  var WORDS = [["mind", "Mind-blowing"], ["pleasant", "Pleasant"], ["not", "Not so inspiring"]];
  var EXPIRE = "They're meant to be given away. Use them within 7 days, or they will expire.";
  var esc = function (s) { return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
  var CSS = ".sdr{display:grid;gap:10px;text-align:left}.sdr .q{margin:0;font-size:16px;font-weight:600;color:#EEF1FF}.sdr .q+.w{margin-bottom:10px}" +
    ".sdr .w{display:flex;flex-wrap:wrap;gap:8px}.sdr .w button{min-height:44px;padding:0 16px;border-radius:10px;border:1px solid rgba(255,255,255,.16);background:none;color:inherit;font:inherit;font-size:15px;cursor:pointer}" +
    ".sdr .w button[aria-pressed=true]{background:#fff;color:#0E1430;border-color:#fff;font-weight:600}" +
    ".sdr .sub{margin:0;font-size:14px;color:#C9CEEA}.sdr .sub b{color:#F0C858;font-weight:600}" +
    ".sdr ul{list-style:none;margin:0;padding:0;display:grid;gap:2px}.sdr li{display:flex;align-items:center;gap:12px;min-height:52px}" +
    ".sdr li i{flex:none;position:relative;width:36px;height:36px;border-radius:50%;overflow:hidden;background:#3A4175;color:#EEF1FF;font-style:normal;font-weight:600;font-size:15px;display:flex;align-items:center;justify-content:center}" +
    ".sdr li i img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}" +
    ".sdr li span{flex:1;min-width:0;font-size:15px;color:#EEF1FF;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.sdr li span small{display:block;font-size:12.5px;color:#A9B0D6}" +
    ".sdr .pm{flex:none;display:flex;align-items:center;gap:4px}.sdr .pm button{width:44px;height:44px;border-radius:50%;border:1px solid rgba(255,255,255,.16);background:none;color:inherit;font:inherit;font-size:20px;line-height:1;cursor:pointer}" +
    ".sdr .pm button:disabled{opacity:.3;cursor:default}.sdr .pm b{min-width:26px;text-align:center;font-size:17px;font-weight:600;color:#F0C858}" +
    ".sdr .st{margin:0;font-size:13px;color:#A9B0D6;min-height:1.4em}" +
    "@media(max-width:640px){.sdr .w{flex-direction:column}.sdr .w button{width:100%}}";
  function style() {
    if (document.getElementById("sds-rate-css")) return;
    var s = document.createElement("style"); s.id = "sds-rate-css"; s.textContent = CSS; document.head.appendChild(s);
  }
  function post(body) {
    return fetch(API, { method: "POST", credentials: "same-origin", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) })
      .then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { return r.ok && j.ok; }); }).catch(function () { return false; });
  }
  var left = function (e) { return e.coins - Object.keys(e.given).reduce(function (a, k) { return a + e.given[k]; }, 0); };
  function sub(e) { var n = left(e); return "You have <b>" + n + " TimeCoin" + (n === 1 ? "" : "s") + "</b>. Tip whoever inspired you today."; }

  /* one table: the words (not for its host) and the TimeCoins */
  function card(e) {
    var h = '<div class="sdr" data-rate="' + esc(e.id) + '">';
    if (!e.mine) h += '<p class="q">How was the conversation?</p><div class="w">' + WORDS.map(function (w) {
      return '<button type="button" data-word="' + w[0] + '" aria-pressed="' + (e.word === w[0]) + '">' + w[1] + "</button>"; }).join("") + "</div>";
    if (e.people.length) h += '<p class="q">Award your favorite panelists</p><p class="sub">' + sub(e) + "</p><ul>" + e.people.map(function (p) {
      var n = e.given[p.id] || 0;
      return '<li data-to="' + esc(p.id) + '"><i aria-hidden="true">' + esc((p.name || "?").charAt(0).toUpperCase()) + (p.photo ? '<img src="' + esc(p.photo) + '" alt="" onerror="this.remove()">' : "") + "</i><span>" + esc(p.name) +
        (p.id === e.host ? "<small>Host</small>" : "") + '</span><div class="pm"><button type="button" data-d="-1" aria-label="One TimeCoin less for ' + esc(p.name) + '"' + (n ? "" : " disabled") + '>−</button><b aria-live="polite">' + n +
        '</b><button type="button" data-d="1" aria-label="One TimeCoin more for ' + esc(p.name) + '">+</button></div></li>';
    }).join("") + "</ul>";
    return h + '<p class="st" role="status">' + (e.people.length ? EXPIRE : "") + "</p></div>";
  }
  /* makes the cards inside root work; get(id) gives the table's entry */
  function bind(root, get) {
    style();
    var timers = {};
    root.addEventListener("click", function (ev) {
      var t = ev.target; if (!t.closest) return;
      var box = t.closest(".sdr"); if (!box) return;
      var e = get(box.dataset.rate), st = box.querySelector(".st"); if (!e) return;
      var say = function (ok) { st.textContent = ok ? "Saved. Thank you." : "That didn't save. Try again in a moment."; };
      var w = t.closest("[data-word]"), pm = t.closest("[data-d]");
      if (w) {
        var before = e.word; e.word = w.dataset.word;
        box.querySelectorAll("[data-word]").forEach(function (x) { x.setAttribute("aria-pressed", x === w); });
        post({ table: e.id, word: e.word }).then(function (ok) {
          say(ok);
          if (!ok) { e.word = before; box.querySelectorAll("[data-word]").forEach(function (x) { x.setAttribute("aria-pressed", x.dataset.word === before); }); }
        });
      }
      if (pm) {
        var li = pm.closest("li"), to = li.dataset.to, d = +pm.dataset.d, n = (e.given[to] || 0) + d;
        if (n < 0 || (d > 0 && left(e) < 1)) return;
        if (n) e.given[to] = n; else delete e.given[to];
        li.querySelector("b").textContent = n;
        box.querySelector(".sub").innerHTML = sub(e);
        var none = left(e) < 1;
        box.querySelectorAll("li").forEach(function (x) {
          x.querySelector('[data-d="-1"]').disabled = !(e.given[x.dataset.to] > 0);
          x.querySelector('[data-d="1"]').disabled = none;
        });
        clearTimeout(timers[e.id]);
        timers[e.id] = setTimeout(function () { post({ table: e.id, tips: e.given }).then(say); }, 500);
      }
    });
  }
  /* the ending screen of a real table: fills box for that one table; nothing if this person can't answer */
  function one(box, id) {
    return fetch(API + "?table=" + encodeURIComponent(id), { credentials: "same-origin" }).then(function (r) { return r.ok ? r.json() : null; }).then(function (j) {
      if (!j || !j.one) return false;
      box.innerHTML = card(j.one); bind(box, function () { return j.one; }); return true;
    }).catch(function () { return false; });
  }

  /* the members' page */
  var view = document.getElementById("view"), data = null, asked = false;
  function html() {
    var out = "";
    if (data.todo.length) out += "<h2>How was it?</h2>" + data.todo.map(function (t) { return '<div class="rt"><b>' + esc(t.title) + "</b>" + card(t) + "</div>"; }).join("");
    if (data.hosted.length) out += "<h2>What guests said</h2>" + data.hosted.map(function (t) {
      var said = WORDS.filter(function (w) { return t.words[w[0]]; }).map(function (w) { return t.words[w[0]] + " " + w[1]; }).join(" · ");
      return '<div class="rt"><b>' + esc(t.title) + "</b><small>" + esc(said) + "</small></div>";
    }).join("");
    if (data.received) out += '<p class="got">You have received <b>' + data.received + " TimeCoin" + (data.received === 1 ? "" : "s") + "</b> from people you sat with.</p>";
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
    fetch(API, { credentials: "same-origin" }).then(function (r) { return r.ok ? r.json() : null; })
      .then(function (j) { if (j && j.ok) { data = j; place(); } else asked = false; }).catch(function () { asked = false; });
  }
  if (view) {
    bind(view, function (id) { return data && data.todo.filter(function (t) { return t.id === id; })[0]; });
    new MutationObserver(function () { if (view.querySelector("section.intro")) load(); }).observe(view, { childList: true });
    if (view.querySelector("section.intro")) load();
  }
  return { one: one };
})();
