/* Real tables as rows: used by the last sign-up screen (app/join.js) and by the members' page (app/app.js).
 * One table = one row that opens in place: who is there, what happens, and one thing to do
 * (Save a chair, Give it back, or Join table once the door is open, 10 minutes before the hour).
 * Saving a chair and joining need a confirmed email: until then a line under the button asks for the link. */
window.SDSTables = (function () {
  "use strict";
  var TOPICS = { Philosophy: "#F29BD0", Religion: "#B99BFF", Home: "#5FE0DE", Craft: "#FF9478", Energy: "#6CB8FF", Travel: "#D9E35F", "Science & Tech": "#8BE38B", History: "#E8B577", Society: "#FFD166", Wellbeing: "#9BE7C4", "Books & Films": "#FFA8A8", "Work & Money": "#A9B8D9", Languages: "#E8E4D8", Sport: "#FFA24C", "Art & Design": "#FF6F91", Music: "#9FA8FF" };
  var esc = function (s) { return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };

  function when(t) {
    var d = new Date(t.starts_at), n = new Date(), min = Math.round((d - n) / 6e4);
    var hm = d.toLocaleTimeString("en-US", { hour: "numeric", minute: "2-digit" });
    var day = function (x) { return new Date(x.getFullYear(), x.getMonth(), x.getDate()).getTime(); };
    var days = Math.round((day(d) - day(n)) / 864e5);
    if (min > 0 && min <= 60) return "In " + min + " min";
    if (days === 0) return "Today · " + hm;
    if (days === 1) return "Tomorrow · " + hm;
    if (days > 1 && days < 7) return d.toLocaleDateString("en-US", { weekday: "long" }) + " · " + hm;
    return d.toLocaleDateString("en-US", { month: "short", day: "numeric" }) + " · " + hm;
  }
  function names(a) { return a.length > 1 ? a.slice(0, -1).join(", ") + " and " + a[a.length - 1] : a[0]; }
  function left(t) { var n = Math.max(0, t.seats - t.people.length); return n === 1 ? "1 chair left" : n + " chairs left"; }
  function face(p) { return "<i>" + esc((p.name || "?").charAt(0).toUpperCase()) + (p.photo ? '<img src="' + esc(p.photo) + '" alt="" loading="lazy" onerror="this.remove()">' : "") + "</i>"; }
  function door(t) { return "/live-table/timecapsule-live-table-real?table=" + encodeURIComponent(t.id) + "&title=" + encodeURIComponent(t.title); }

  function act(t, me) {
    if (t.open) return '<a class="b" data-rjoin href="' + door(t) + '" target="_top">Join table</a>';
    if (t.host === me.id) return '<span class="s">You host this table. The door opens 10 minutes before.</span>';
    if (t.mine) return '<span class="done" role="status"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>Chair saved</span><button type="button" class="undo" data-rchair="0">Give it back</button>';
    if (t.people.length >= t.seats) return '<span class="s">Every chair is taken.</span>';
    return '<button type="button" class="b" data-rchair="1">Save a chair</button><span class="s">You can give it back anytime.</span>';
  }
  function more(t, me, owner) {
    var host = t.people.filter(function (p) { return p.id === t.host; })[0] || { name: "The host" };
    var others = t.people.filter(function (p) { return p.id !== t.host && p.id !== me.id; }).map(function (p) { return esc(p.name); });
    var shown = others.length > 3 ? others.slice(0, 2).concat((others.length - 2) + " others") : others;
    var who = host.id === me.id ? "You host this table." : "<strong>" + esc(host.name) + "</strong> hosts" + (host.country ? " from " + esc(host.country.replace(/^United/, "the United")) : "") + ".";
    var rest = shown.length ? " " + names(shown) + " " + (others.length === 1 ? "is" : "are") + (t.live ? " there." : " coming.") : "";
    return '<div class="ppl"><span class="fc" aria-hidden="true">' + t.people.map(face).join("") + "</span><p>" + who + rest + "</p></div>" +
      "<p>" + (t.live ? "The table has started. Come in when you are ready." : "You meet on video and talk for about an hour.") + "</p>" +
      '<div class="do">' + act(t, me) + "</div>" +
      (owner || t.host === me.id ? '<button type="button" class="link soft" data-rend>Remove this table</button>' : "");
  }
  function html(tables, me, owner) {
    return '<ul class="tb">' + tables.map(function (t, i) {
      return '<li data-rid="' + esc(t.id) + '" style="--c:' + (TOPICS[t.topic] || "#A9B0D6") + '"><button type="button" class="h" aria-expanded="false" aria-controls="rt' + i + '"><span class="m"><i></i>' + esc(t.topic) + " · " +
        (t.live ? '<span class="live">LIVE</span>' : '<em class="when">' + when(t) + "</em>") + "</span><b>" + esc(t.title) + "</b><small>" + left(t) + '</small><span class="b q">View</span></button><div class="more" id="rt' + i + '" hidden>' + more(t, me, owner) + "</div></li>";
    }).join("") + "</ul>";
  }
  /* the line that asks for the link in the email */
  function linkNote(email, why) {
    return '<div class="tcmail note" role="status"><p>Open the link we sent to <b>' + esc(email) + "</b>" + (why ? " " + esc(why) : "") + '.</p><span class="lk"><button type="button" data-rm="again">Send it again</button><button type="button" data-rm="edit">Wrong address?</button></span></div>';
  }

  /* o: me() the account; tables() the list; api(path, body); reload() gets the list again (a promise);
        confirmed() a promise of true once the email is confirmed; wrong(note) "Wrong address?" was tapped;
        toggle: this file opens and closes the rows (the sign-up page does that itself); owner: may remove any table (a host can always remove their own) */
  function bind(root, o) {
    var find = function (li) { return li && o.tables().filter(function (x) { return x.id === li.dataset.rid; })[0]; };
    function ask(li) {
      root.querySelectorAll(".tb .tcmail").forEach(function (e) { e.remove(); });
      li.querySelector(".do").insertAdjacentHTML("afterend", linkNote(o.me().email));
      /* on phones the buttons at the bottom of the screen must not cover it */
      var r = li.querySelector(".tcmail").getBoundingClientRect(), low = innerHeight - (innerWidth < 901 ? 110 : 20);
      if (r.bottom > low) window.scrollBy({ top: r.bottom - low, behavior: "smooth" });
    }
    function redraw(li, t) {
      var now = o.tables().filter(function (x) { return x.id === t.id; })[0];
      if (!now) { if (o.gone) o.gone(); return; }
      li.querySelector(".more").innerHTML = more(now, o.me(), o.owner);
      li.querySelector(".h small").textContent = left(now);
      var b = li.querySelector(".do button"); if (b) b.focus({ preventScroll: true });
    }
    var name = function () { try { localStorage.setItem("tc-video-name", o.me().name); } catch (x) {} };
    root.addEventListener("click", function (e) {
      if (!e.target.closest) return;
      var h = e.target.closest(".tb .h"), c = e.target.closest("[data-rchair]"), j = e.target.closest("[data-rjoin]"), m = e.target.closest("[data-rm]"), x = e.target.closest("[data-rend]");
      var li = e.target.closest("li[data-rid]"), t = find(li);
      if (h && o.toggle) {
        var on = h.getAttribute("aria-expanded") !== "true";
        root.querySelectorAll(".tb .h").forEach(function (b) { var open = on && b === h; b.setAttribute("aria-expanded", open); b.nextElementSibling.hidden = !open; b.querySelector(".b").textContent = open ? "Close" : "View"; });
        return;
      }
      if (m) {
        if (m.dataset.rm === "again") o.api("again", {}).then(function (r) { m.outerHTML = '<span class="sent">' + (r.ok ? "Sent. Look in your spam folder too." : "That didn't work. Try again in a while.") + "</span>"; });
        else o.wrong(m.closest(".tcmail"));
        return;
      }
      if (c && t) {
        o.confirmed().then(function (ok) {
          if (!ok) { ask(li); return; }
          c.disabled = true;
          o.api("chair", { table: t.id, on: c.dataset.rchair === "1" }).then(function () { return o.reload(); }).then(function () { redraw(li, t); });
        });
        return;
      }
      if (j && t) {
        if (o.me().confirmed) { name(); return; }
        e.preventDefault();
        o.confirmed().then(function (ok) { if (ok) { name(); location.href = j.href; } else ask(li); });
        return;
      }
      if (x && t && (o.owner || t.host === o.me().id)) {
        if (x.dataset.sure) { x.disabled = true; o.api("table-end", { id: t.id }).then(function () { return o.reload(); }).then(function () { if (o.gone) o.gone(); }); }
        else { x.dataset.sure = "1"; x.textContent = "Tap again to remove it for everyone"; }
      }
    });
  }
  return { TOPICS: TOPICS, esc: esc, html: html, bind: bind, linkNote: linkNote, when: when };
})();
