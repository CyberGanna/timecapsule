/* Real tables as rows: used by the last sign-up screen (app/join.js) and by the members' page (app/app.js).
 * One table = one row that opens in place: who is there, what happens, and one thing to do
 * (Save a chair, Give it back, or Join table once the door is open, 10 minutes before the hour).
 * Saving a chair and joining need a confirmed email: until then a line under the button asks for the link. */
window.SDSTables = (function () {
  "use strict";
  var TOPICS = { Philosophy: "#F29BD0", Religion: "#B99BFF", Home: "#5FE0DE", Craft: "#FF9478", Energy: "#6CB8FF", Travel: "#D9E35F", Science: "#8BE38B", History: "#E8B577", Society: "#FFD166", Wellbeing: "#9BE7C4", "Books & Films": "#FFA8A8", "Work & Tech": "#A9B8D9", Languages: "#E8E4D8", Sport: "#FFA24C", Art: "#FF6F91", Music: "#9FA8FF" };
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

  /* every table has a picture: its host's own one, or one picked for its topic (/pictures/list.js) */
  function picture(t) { return t.picture || (window.SDSPics && window.SDSPics.url(t.topic, t.id)) || ""; }
  /* the host's two buttons: shuffle through our pictures, or their own */
  function pictureButtons(t, cls, attr) {
    return (window.SDSPics ? '<button type="button" class="' + cls + '" ' + attr + '="ours">Shuffle</button><button type="button" class="' + cls + '" ' + attr + '="all" aria-expanded="false">See all</button>' : "") +
      '<button type="button" class="' + cls + '" ' + attr + '="own">Use my own</button>';
  }
  /* like a slot machine: the topic's pictures run past, slow down and stop on one; done(src) gets it */
  function spin(img, topic, from, done) {
    var still = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    var reel = [], last = from;
    for (var i = 0; i < (still ? 1 : 12); i++) reel.push(last = window.SDSPics.random(topic, last));
    if (!reel[0]) return;
    var loading = reel.map(function (src) { return new Promise(function (ok) { var p = new Image(); p.onload = p.onerror = ok; p.src = src; }); });
    var started = false, start = function () {
      if (started) return; started = true;
      var k = 0;
      (function step() {
        if (img) { img.hidden = false; img.src = reel[k]; if (!still && img.animate) img.animate([{ transform: "translateY(-35%)", opacity: .4 }, { transform: "none", opacity: 1 }], { duration: 60 + k * 8, easing: "ease-out" }); }
        if (++k < reel.length) setTimeout(step, 60 + k * k * 1.6); else setTimeout(function () { done(reel[reel.length - 1]); }, 220);
      })();
    };
    Promise.all(loading).then(start); setTimeout(start, 1500); /* a slow line: don't keep the person waiting */
  }
  /* opens the person's photos, then lets them drag and zoom the one they chose, in place under "after" (as on the mock-up).
     done() gets what they see as an 800 x 420 JPEG, or "" when the file can't be read */
  function choosePicture(after, done) {
    var i = document.createElement("input"); i.type = "file"; i.accept = "image/*"; i.hidden = true;
    i.onchange = function () {
      var f = i.files && i.files[0]; i.remove(); if (!f) return;
      var url = URL.createObjectURL(f), im = new Image();
      im.onload = function () { adjust(after, im, url, done); };
      im.onerror = function () { URL.revokeObjectURL(url); done(""); };
      im.src = url;
    };
    document.body.appendChild(i); i.click();
  }
  function adjust(after, im, url, done) {
    var old = after.parentNode.querySelector(".crop"); if (old) old.remove();
    var box = document.createElement("div"); box.className = "crop";
    box.innerHTML = '<div class="cropv" tabindex="0" role="group" aria-label="Your picture. Drag it, or use the arrow keys, to choose what shows."></div><p>Drag the picture to choose what shows.</p>' +
      '<label class="cropz"><span>Zoom</span><input type="range" min="1" max="3" step="0.05" value="1"></label>' +
      '<div class="crops"><button type="button" data-crop="ok">Use this picture</button><button type="button" data-crop="no">Cancel</button></div>';
    var view = box.firstChild; im.alt = ""; im.draggable = false; view.appendChild(im);
    after.insertAdjacentElement("afterend", box);
    var zoom = 1, x = 0.5, y = 0.5, from = null; /* x, y: which part shows, 0 to 1, like object-position */
    var size = function () { var W = view.clientWidth, H = view.clientHeight, k = Math.max(W / im.naturalWidth, H / im.naturalHeight) * zoom; return { W: W, H: H, w: im.naturalWidth * k, h: im.naturalHeight * k }; };
    var draw = function () { var s = size(); im.style.width = s.w + "px"; im.style.height = s.h + "px"; im.style.left = (s.W - s.w) * x + "px"; im.style.top = (s.H - s.h) * y + "px"; };
    var move = function (dx, dy) {
      var s = size(), clamp = function (v) { return Math.min(1, Math.max(0, v)); };
      if (s.w > s.W + 0.5) x = clamp(x - dx / (s.w - s.W)); if (s.h > s.H + 0.5) y = clamp(y - dy / (s.h - s.H)); draw();
    };
    view.addEventListener("pointerdown", function (e) { e.preventDefault(); from = { x: e.clientX, y: e.clientY }; view.setPointerCapture(e.pointerId); });
    view.addEventListener("pointermove", function (e) { if (!from) return; move(e.clientX - from.x, e.clientY - from.y); from = { x: e.clientX, y: e.clientY }; });
    view.addEventListener("pointerup", function () { from = null; }); view.addEventListener("pointercancel", function () { from = null; });
    view.addEventListener("keydown", function (e) {
      var d = { ArrowLeft: [-12, 0], ArrowRight: [12, 0], ArrowUp: [0, -12], ArrowDown: [0, 12] }[e.key]; if (!d) return; e.preventDefault(); move(d[0], d[1]);
    });
    box.querySelector("input").addEventListener("input", function (e) { zoom = +e.target.value; draw(); });
    box.querySelector("input").addEventListener("change", function (e) { e.stopPropagation(); });
    var close = function () { box.remove(); URL.revokeObjectURL(url); };
    box.addEventListener("click", function (e) {
      e.stopPropagation(); var b = e.target.closest("[data-crop]"); if (!b) return; e.preventDefault();
      if (b.dataset.crop === "no") { close(); return; }
      var out = "";
      try {
        var s = size(), k = 800 / s.W, c = document.createElement("canvas"), g = c.getContext("2d");
        c.width = 800; c.height = 420; g.fillStyle = "#20264A"; g.fillRect(0, 0, 800, 420);
        g.drawImage(im, (s.W - s.w) * x * k, (s.H - s.h) * y * k, s.w * k, s.h * k);
        out = c.toDataURL("image/jpeg", 0.82);
      } catch (er) {}
      close(); done(out);
    });
    draw();
  }
  /* every picture of the topic, opened in place under "after"; a tap picks one. A second tap on "See all" closes it */
  function gallery(btn, after, topic, current, pick) {
    var old = after.nextElementSibling;
    if (old && old.classList.contains("gal")) { old.remove(); btn.setAttribute("aria-expanded", "false"); return; }
    var box = document.createElement("div"); box.className = "gal"; box.setAttribute("role", "group"); box.setAttribute("aria-label", "Pictures for " + topic);
    box.innerHTML = window.SDSPics.all(topic).map(function (src, i) {
      return '<button type="button" data-gp="' + esc(src) + '" aria-label="Picture ' + (i + 1) + '" aria-pressed="' + (src === current) + '"><img src="' + esc(src) + '" alt="" loading="lazy"></button>';
    }).join("");
    box.addEventListener("click", function (e) {
      var b = e.target.closest("[data-gp]"); if (!b) return;
      e.stopPropagation(); box.remove(); btn.setAttribute("aria-expanded", "false"); pick(b.dataset.gp);
    });
    after.insertAdjacentElement("afterend", box); btn.setAttribute("aria-expanded", "true");
  }
  /* one tap on either button. img: the picture on screen; done() once it is saved */
  function changePicture(btn, kind, t, img, api, done) {
    var word = btn.textContent, all = btn.parentNode.querySelectorAll("button");
    var busy = function (on) { all.forEach(function (b) { b.disabled = on; }); };
    var save = function (body) {
      body.id = t.id;
      api("table-photo", body).then(function (r) {
        if (!r.ok) { busy(false); btn.textContent = "Didn't save. Try again"; return; }
        return done();
      });
    };
    if (kind === "all") { gallery(btn, btn.closest(".cc-hd") || btn.parentNode, t.topic, picture(t), function (src) { busy(true); if (img) img.src = src; save({ pick: src }); }); return; }
    if (kind === "ours") { busy(true); spin(img, t.topic, picture(t), function (src) { save({ pick: src }); }); return; }
    choosePicture(btn.closest(".cc-hd") || btn.parentNode, function (data) { if (!data) { btn.textContent = "Try another picture"; return; } btn.textContent = word; busy(true); save({ photo: data }); });
  }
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
    var pic = picture(t);
    return (pic ? '<img class="tpic" src="' + esc(pic) + '" alt="" loading="lazy">' : "") +
      (t.host === me.id ? '<div class="pics">' + pictureButtons(t, "link soft", "data-rpic") + "</div>" : "") +
      '<div class="ppl"><span class="fc" aria-hidden="true">' + t.people.map(face).join("") + "</span><p>" + who + rest + "</p></div>" +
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
      var pb = e.target.closest("[data-rpic]");
      if (pb && t) {
        changePicture(pb, pb.dataset.rpic, t, li.querySelector(".tpic"), o.api, function () { return o.reload().then(function () { redraw(li, t); }); });
        return;
      }
      if (x && t && (o.owner || t.host === o.me().id)) {
        if (x.dataset.sure) { x.disabled = true; o.api("table-end", { id: t.id }).then(function () { return o.reload(); }).then(function () { if (o.gone) o.gone(); }); }
        else { x.dataset.sure = "1"; x.textContent = "Tap again to remove it for everyone"; }
      }
    });
  }
  return { TOPICS: TOPICS, esc: esc, html: html, bind: bind, linkNote: linkNote, when: when, picture: picture, pictureButtons: pictureButtons, spin: spin, gallery: gallery, changePicture: changePicture, choosePicture: choosePicture };
})();
