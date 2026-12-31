// The sign-up and members' API of the real SitDownSociety (first slice).
// Everything under /api/app/. The shared part is in server/account.js, which
// also lists what has to be set in Cloudflare.
//
//   GET  setup                 is everything in place? (no secrets shown)
//   GET  invite?i=CODE         who invited, and is the invitation still good
//   POST start {email, invite} sign up: makes the account, sends the link
//   POST signin {email}        a link to sign in, for someone who has an account
//   POST again                 the confirmation link once more
//   POST enter {t}             the link from the email: confirms and signs in
//   GET  me / POST me          the person's own answers (name, city, topics, photo)
//   GET  photo/<id>            a member's photo
//   GET  home                  tables and people, for the members' page
//   GET  person?id=ID          one member's profile: what they said about themselves and what they did here
//   POST chair {table, on}     save a chair, or give it back
//   POST table-invite {table, people}  invite members to a table by name: a line on their bell and an email
//   GET  chats                 my chats, newest first / GET chat?with=ID&after=N  one chat (and marks it read)
//   POST chat {to, text | table}   write to a member, or pass them a table
//   POST follow {id, on}       follow a member, or stop (only the follower ever sees it)
//   GET  universe?id=ID / POST universe {shelves}   a member's books and films (anyone signed in may read them)
//   POST table {title, topic, starts_at}   host a table (any member with a confirmed email)
//   POST table-end {id}        take a table away: its host, or the owner
//   GET  rate / POST rate      what a person says about a table afterwards: in rate.js, next to this file
//   GET  tick                  sends the reminders that are due (anyone may call it; it gives nothing away)
//   POST notes-read            the bell's lines have been seen
//   POST signout / POST delete
//   admin (the owner only): GET admin, POST invite, POST invite-revoke
import { db, json, now, member, startSession, endSession, makeLink, useLink, mailReady, mayMail, sendMail, LETTERS,
  remind, goodZone, sayWhen, cleanEmail, validEmail, isAdmin, randomToken, randomCode, publicPerson, BACKDROPS, safeTopics, topicName, TOPICS } from "../../../server/account.js";

const MAX_BACKDROP = 400000; // a 1200 x 400 JPEG as text
const MAX_PHOTO = 90000; // a 256 x 256 JPEG as text is about 20,000 characters

export async function onRequest(context) {
  const { request, env, params } = context;
  const path = (params.path || []).join("/");
  const method = request.method;
  if (!env.DB) return path === "setup" ? setup(env) : json({ error: "not_configured", missing: ["DB"] }, 503);

  // a page of another site can't make a member's browser write here
  if (method === "POST") {
    const origin = request.headers.get("Origin");
    if (origin && origin !== new URL(request.url).origin) return json({ error: "forbidden" }, 403);
  } else if (method !== "GET") return json({ error: "bad_method" }, 405);

  let body = {};
  if (method === "POST") { try { body = await request.json(); } catch (e) { body = {}; } if (!body || typeof body !== "object") body = {}; }

  try {
    const d = await db(env);
    const me = await member(request, env);
    const ctx = { request, env, d, me, body, url: new URL(request.url) };
    // every visit also looks whether a reminder is due, without making the visitor wait
    if (path !== "tick" && context.waitUntil) context.waitUntil(remind(env, ctx.url.origin).catch((e) => console.log("remind failed", String(e))));
    const key = method + " " + path.replace(/^(photo|backdrop)\/.+$/, "$1");
    const open = { "GET setup": () => setup(env), "GET invite": invite, "POST start": start, "POST signin": signin, "POST enter": enter, "POST signout": signout, "GET me": getMe, "GET tick": tick };
    const mine = { "POST again": again, "POST me": saveMe, "GET photo": photo, "GET backdrop": backdrop, "GET home": home, "GET person": person, "POST chair": chair, "POST delete": removeMe, "POST table": newTable, "POST table-end": endTable, "POST notes-read": notesRead, "POST table-invite": inviteToTable, "GET chats": chatList, "GET chat": chatWith, "POST chat": chatSend, "POST follow": follow, "GET universe": getUniverse, "POST universe": saveUniverse };
    const admin = { "GET admin": adminHome, "POST invite": newInvite, "POST invite-revoke": revokeInvite };
    if (open[key]) return await open[key](ctx);
    if (mine[key]) return me ? await mine[key](ctx, path) : json({ error: "signed_out" }, 401);
    if (admin[key]) return isAdmin(env, me) ? await admin[key](ctx) : json({ error: "forbidden" }, 403);
    return json({ error: "not_found" }, 404);
  } catch (e) {
    console.log("api error", path, String(e && e.stack || e));
    return json({ error: "server" }, 500);
  }
}

// ---- setup check ------------------------------------------------------------
async function setup(env) {
  const out = { database: !!env.DB, email: mailReady(env), owner: !!env.ADMIN_EMAIL, video: !!(env.LIVEKIT_URL && env.LIVEKIT_API_KEY && env.LIVEKIT_API_SECRET) };
  if (env.DB) { try { await db(env); } catch (e) { out.database = false; out.problem = "The database is connected but can't be written to."; } }
  out.ok = out.database && out.email && out.owner;
  return json(out, out.ok ? 200 : 503);
}

// ---- reminders: a timer calls this every few minutes ---------------------------
async function tick({ env, url }) {
  return json({ ok: true, reminded: await remind(env, url.origin, true) });
}
async function notesRead({ d, me }) {
  await d.prepare("UPDATE notes SET read_at = ? WHERE user_id = ? AND read_at IS NULL").bind(now(), me.id).run();
  return json({ ok: true });
}

// ---- invitations --------------------------------------------------------------
async function goodInvite(d, code) {
  if (!/^[a-z0-9]{6,20}$/.test(String(code || ""))) return null;
  const inv = await d.prepare("SELECT i.*, u.name AS by_name FROM invites i LEFT JOIN users u ON u.id = i.created_by WHERE i.code = ?").bind(code).first();
  if (!inv) return null;
  inv.good = !inv.revoked_at && inv.uses < inv.max_uses;
  return inv;
}
async function invite({ d, url }) {
  const inv = await goodInvite(d, url.searchParams.get("i"));
  if (!inv) return json({ error: "no_invite" }, 404);
  if (!inv.good) return json({ error: "invite_used" }, 410);
  return json({ ok: true, by: inv.by_name || "" });
}

// ---- sign up ------------------------------------------------------------------
const ipOf = (request) => request.headers.get("CF-Connecting-IP") || "";

async function start({ request, env, d, me, body, url }) {
  const email = cleanEmail(body.email);
  if (!validEmail(email)) return json({ error: "bad_email" }, 400);
  if (!mailReady(env)) return json({ error: "not_configured", missing: ["RESEND_API_KEY"] }, 503);

  const known = await d.prepare("SELECT * FROM users WHERE email = ?").bind(email).first();

  // already signed in on this device and typing the same address again
  if (me && known && known.id === me.id) {
    if (me.confirmed_at) return json({ ok: true, state: "same", confirmed: true });
    if (!(await mayMail(env, email, ipOf(request)))) return json({ error: "too_many" }, 429);
    await sendMail(env, email, LETTERS.confirm(await makeLink(env, url.origin, me.id)));
    return json({ ok: true, state: "same", confirmed: false });
  }
  // the address belongs to an account: the only way in is the link sent to it
  if (known) {
    if (!(await mayMail(env, email, ipOf(request)))) return json({ error: "too_many" }, 429);
    await sendMail(env, email, (known.onboarded_at ? LETTERS.signin : LETTERS.resume)(await makeLink(env, url.origin, known.id)));
    return json({ ok: true, state: "member" });
  }
  // "Wrong address?" before the first one was confirmed: the same account gets the new address
  if (me && !me.confirmed_at) {
    if (!(await mayMail(env, email, ipOf(request)))) return json({ error: "too_many" }, 429);
    await d.batch([d.prepare("UPDATE users SET email = ? WHERE id = ?").bind(email, me.id), d.prepare("DELETE FROM links WHERE user_id = ?").bind(me.id)]);
    const sent = await sendMail(env, email, LETTERS.confirm(await makeLink(env, url.origin, me.id)));
    return json({ ok: true, state: "changed", sent });
  }
  if (me) return json({ error: "signed_in" }, 409);

  // a new person: needs an invitation, except the owner
  const owner = !!env.ADMIN_EMAIL && email === cleanEmail(env.ADMIN_EMAIL);
  let inv = null;
  if (!owner) {
    inv = await goodInvite(d, body.invite);
    if (!inv) return json({ error: "no_invite" }, 403);
    if (!inv.good) return json({ error: "invite_used" }, 410);
  }
  if (!(await mayMail(env, email, ipOf(request)))) return json({ error: "too_many" }, 429);
  if (inv) {
    // the chair of the invitation is taken first, so that two people can't share one
    const took = await d.prepare("UPDATE invites SET uses = uses + 1 WHERE code = ? AND uses < max_uses AND revoked_at IS NULL").bind(inv.code).run();
    if (!took.meta.changes) return json({ error: "invite_used" }, 410);
  }
  const id = randomToken(8);
  await d.prepare("INSERT INTO users (id, email, invite, created_at) VALUES (?, ?, ?, ?)").bind(id, email, inv ? inv.code : null, now()).run();
  const sent = await sendMail(env, email, LETTERS.confirm(await makeLink(env, url.origin, id)));
  return json({ ok: true, state: "new", sent }, 200, { "Set-Cookie": await startSession(env, id) });
}

async function signin({ request, env, d, body, url }) {
  const email = cleanEmail(body.email);
  if (!validEmail(email)) return json({ error: "bad_email" }, 400);
  if (!mailReady(env)) return json({ error: "not_configured", missing: ["RESEND_API_KEY"] }, 503);
  let known = await d.prepare("SELECT id FROM users WHERE email = ?").bind(email).first();
  // the owner's first visit: their account is made here, no invitation needed
  if (!known && env.ADMIN_EMAIL && email === cleanEmail(env.ADMIN_EMAIL)) {
    known = { id: randomToken(8) };
    await d.prepare("INSERT INTO users (id, email, created_at) VALUES (?, ?, ?)").bind(known.id, email, now()).run();
  }
  // the same answer whether the address is known or not
  if (known && (await mayMail(env, email, ipOf(request)))) await sendMail(env, email, (known.onboarded_at ? LETTERS.signin : LETTERS.resume)(await makeLink(env, url.origin, known.id)));
  return json({ ok: true });
}

async function again({ request, env, me, url }) {
  if (me.confirmed_at) return json({ ok: true, confirmed: true });
  if (!mailReady(env)) return json({ error: "not_configured" }, 503);
  if (!(await mayMail(env, me.email, ipOf(request)))) return json({ error: "too_many" }, 429);
  const sent = await sendMail(env, me.email, LETTERS.confirm(await makeLink(env, url.origin, me.id)));
  return json({ ok: true, sent });
}

async function enter({ env, d, body }) {
  const id = await useLink(env, body.t);
  if (!id) return json({ error: "bad_link" }, 410);
  await d.prepare("UPDATE users SET confirmed_at = COALESCE(confirmed_at, ?) WHERE id = ?").bind(now(), id).run();
  const u = await d.prepare("SELECT * FROM users WHERE id = ?").bind(id).first();
  if (!u) return json({ error: "bad_link" }, 410);
  return json({ ok: true, onboarded: !!u.onboarded_at }, 200, { "Set-Cookie": await startSession(env, id) });
}

async function signout({ request, env }) {
  return json({ ok: true }, 200, { "Set-Cookie": await endSession(request, env) });
}

// ---- the person's own answers ---------------------------------------------------
function own(env, u) {
  return { ...publicPerson(u), email: u.email, lat: u.lat, lng: u.lng, confirmed: !!u.confirmed_at, onboarded: !!u.onboarded_at, admin: isAdmin(env, u) };
}
async function getMe({ env, me }) {
  return me ? json({ ok: true, me: own(env, me) }) : json({ error: "signed_out" }, 401);
}
const line = (v, n) => String(v == null ? "" : v).replace(/[\u0000-\u001f\u007f<>]/g, " ").replace(/\s+/g, " ").trim().slice(0, n);

async function saveMe({ env, d, me, body }) {
  const set = [], val = [];
  if ("name" in body) { set.push("name = ?"); val.push(line(body.name, 30)); }
  if ("city" in body) {
    // a city is kept only with its place on the map (it was picked from the list)
    const lat = Number(body.lat), lng = Number(body.lng), city = line(body.city, 60);
    const ok = city && Number.isFinite(lat) && Number.isFinite(lng) && Math.abs(lat) <= 90 && Math.abs(lng) <= 180;
    set.push("city = ?", "country = ?", "lat = ?", "lng = ?");
    val.push(ok ? city : "", ok ? line(body.country, 60) : "", ok ? lat : null, ok ? lng : null);
  }
  if ("bio" in body) { set.push("bio = ?"); val.push(line(body.bio, 200)); }
  if ("topics" in body) { set.push("topics = ?"); val.push(JSON.stringify(safeTopics(body.topics))); }
  if ("photo" in body) {
    const p = String(body.photo || "");
    if (!p) { await d.prepare("DELETE FROM photos WHERE user_id = ?").bind(me.id).run(); set.push("photo_v = 0"); }
    else if (/^data:image\/jpeg;base64,[A-Za-z0-9+/=]+$/.test(p) && p.length <= MAX_PHOTO) {
      await d.prepare("INSERT INTO photos (user_id, data) VALUES (?, ?) ON CONFLICT (user_id) DO UPDATE SET data = excluded.data").bind(me.id, p.slice(23)).run();
      set.push("photo_v = ?"); val.push(Math.floor(now() / 1000));
    } else return json({ error: "bad_photo" }, 400);
  }
  if ("backdrop" in body) {
    // a ready-made picture by its name, or the member's own as a JPEG
    const b = String(body.backdrop || "");
    if (BACKDROPS.includes(b)) { await d.prepare("DELETE FROM backdrops WHERE user_id = ?").bind(me.id).run(); set.push("backdrop = ?"); val.push(b); }
    else if (/^data:image\/jpeg;base64,[A-Za-z0-9+/=]+$/.test(b) && b.length <= MAX_BACKDROP) {
      await d.prepare("INSERT INTO backdrops (user_id, data) VALUES (?, ?) ON CONFLICT (user_id) DO UPDATE SET data = excluded.data").bind(me.id, b.slice(23)).run();
      set.push("backdrop = ?"); val.push("own:" + Math.floor(now() / 1000));
    } else return json({ error: "bad_photo" }, 400);
  }
  if (body.done) {
    const name = "name" in body ? line(body.name, 30) : me.name;
    if (!name) return json({ error: "no_name" }, 400);
    set.push("onboarded_at = COALESCE(onboarded_at, ?)"); val.push(now());
  }
  if (set.length) await d.prepare("UPDATE users SET " + set.join(", ") + " WHERE id = ?").bind(...val, me.id).run();
  const u = await d.prepare("SELECT * FROM users WHERE id = ?").bind(me.id).first();
  return json({ ok: true, me: own(env, u) });
}

async function photo({ d }, path) {
  const id = path.slice(6);
  const row = /^[a-f0-9]{16}$/.test(id) ? await d.prepare("SELECT data FROM photos WHERE user_id = ?").bind(id).first() : null;
  if (!row) return new Response("Not found", { status: 404 });
  const bin = atob(row.data), bytes = new Uint8Array(bin.length);
  for (let i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
  return new Response(bytes, { headers: { "Content-Type": "image/jpeg", "Cache-Control": "private, max-age=31536000, immutable" } });
}

async function backdrop({ d }, path) {
  const id = path.slice(9);
  const row = /^[a-f0-9]{16}$/.test(id) ? await d.prepare("SELECT data FROM backdrops WHERE user_id = ?").bind(id).first() : null;
  if (!row) return new Response("Not found", { status: 404 });
  const bin = atob(row.data), bytes = new Uint8Array(bin.length);
  for (let i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
  return new Response(bytes, { headers: { "Content-Type": "image/jpeg", "Cache-Control": "private, max-age=31536000, immutable" } });
}

async function removeMe({ request, env, d, me }) {
  await d.batch([
    d.prepare("DELETE FROM chairs WHERE user_id = ?").bind(me.id),
    d.prepare("DELETE FROM ratings WHERE user_id = ?").bind(me.id),
    d.prepare("DELETE FROM ratings WHERE table_id IN (SELECT id FROM tbls WHERE host_id = ?)").bind(me.id),
    d.prepare("DELETE FROM sat WHERE user_id = ?").bind(me.id),
    d.prepare("DELETE FROM tips WHERE from_id = ?1 OR to_id = ?1").bind(me.id),
    d.prepare("DELETE FROM tips WHERE table_id IN (SELECT id FROM tbls WHERE host_id = ?)").bind(me.id),
    d.prepare("DELETE FROM sat WHERE table_id IN (SELECT id FROM tbls WHERE host_id = ?)").bind(me.id),
    d.prepare("DELETE FROM chairs WHERE table_id IN (SELECT id FROM tbls WHERE host_id = ?)").bind(me.id),
    d.prepare("DELETE FROM tbls WHERE host_id = ?").bind(me.id),
    d.prepare("DELETE FROM notes WHERE user_id = ?1 OR from_id = ?1").bind(me.id),
    d.prepare("DELETE FROM invited WHERE user_id = ?1 OR by_id = ?1").bind(me.id),
    d.prepare("DELETE FROM invited WHERE table_id IN (SELECT id FROM tbls WHERE host_id = ?)").bind(me.id),
    d.prepare("DELETE FROM universe WHERE user_id = ?").bind(me.id),
    d.prepare("DELETE FROM msgs WHERE from_id = ?1 OR to_id = ?1").bind(me.id),
    d.prepare("DELETE FROM seen WHERE user_id = ?1 OR other_id = ?1").bind(me.id),
    d.prepare("DELETE FROM follows WHERE user_id = ?1 OR other_id = ?1").bind(me.id),
    d.prepare("DELETE FROM notes WHERE table_id IN (SELECT id FROM tbls WHERE host_id = ?)").bind(me.id),
    d.prepare("DELETE FROM photos WHERE user_id = ?").bind(me.id),
    d.prepare("DELETE FROM backdrops WHERE user_id = ?").bind(me.id),
    d.prepare("DELETE FROM links WHERE user_id = ?").bind(me.id),
    d.prepare("DELETE FROM sessions WHERE user_id = ?").bind(me.id),
    d.prepare("DELETE FROM mail_log WHERE email = ?").bind(me.email),
    d.prepare("DELETE FROM users WHERE id = ?").bind(me.id),
  ]);
  return json({ ok: true }, 200, { "Set-Cookie": await endSession(request, env) });
}

// ---- tables and people ----------------------------------------------------------
const OPEN_BEFORE = 10 * 6e4;     // the door opens 10 minutes before the hour
const LASTS = 3 * 36e5;           // a table leaves the list 3 hours after its start

async function home({ env, d, me, url }) {
  const t = now();
  const zone = goodZone(url.searchParams.get("tz"));
  if (zone && zone !== me.tz) await d.prepare("UPDATE users SET tz = ? WHERE id = ?").bind(zone, me.id).run();
  const unread = await d.prepare(UNREAD + ")").bind(me.id).first();
  const mine = (await d.prepare("SELECT other_id FROM follows WHERE user_id = ?").bind(me.id).all()).results.map((r) => r.other_id);
  const asked = (await d.prepare("SELECT table_id, user_id FROM invited WHERE by_id = ? ORDER BY at").bind(me.id).all()).results;
  const tables = (await d.prepare("SELECT * FROM tbls WHERE ended_at IS NULL AND starts_at > ? ORDER BY starts_at").bind(t - LASTS).all()).results;
  const people = (await d.prepare("SELECT * FROM users WHERE onboarded_at IS NOT NULL ORDER BY onboarded_at").all()).results;
  const cross = await crossing(d, me);   // null while I have no book or film
  const byId = Object.fromEntries(people.map((u) => [u.id, u]));
  const chairs = tables.length ? (await d.prepare("SELECT table_id, user_id FROM chairs ORDER BY created_at").all()).results : [];
  // for the People page: tables sat at, tips received, and the last table each one shared with me
  const sat = Object.fromEntries((await d.prepare("SELECT user_id, COUNT(*) AS n FROM sat GROUP BY user_id").all()).results.map((r) => [r.user_id, r.n]));
  const coins = Object.fromEntries((await d.prepare("SELECT to_id, SUM(n) AS n FROM tips GROUP BY to_id").all()).results.map((r) => [r.to_id, r.n]));
  const met = Object.fromEntries((await d.prepare("SELECT s.user_id, t.title FROM sat s JOIN sat m ON m.table_id = s.table_id AND m.user_id = ?1 JOIN tbls t ON t.id = s.table_id WHERE s.user_id != ?1 ORDER BY t.starts_at").bind(me.id).all()).results.map((r) => [r.user_id, r.title]));
  // the bell: the last lines for this person, newest first; a month is kept
  await d.prepare("DELETE FROM notes WHERE at < ?").bind(t - 30 * 864e5).run();
  const notes = (await d.prepare("SELECT n.id, n.kind, n.table_id, n.title, n.starts_at, n.at, n.read_at, f.name AS from_name FROM notes n LEFT JOIN users f ON f.id = n.from_id WHERE n.user_id = ? ORDER BY n.at DESC LIMIT 30").bind(me.id).all()).results;
  return json({
    ok: true,
    me: own(env, me),
    now: t,
    notes: notes.map((n) => ({ id: n.id, kind: n.kind, table: n.table_id, title: n.title, starts_at: n.starts_at, at: n.at, from: n.from_name || "", unread: !n.read_at })),
    tables: tables.map((x) => {
      const ids = [x.host_id, ...chairs.filter((c) => c.table_id === x.id && c.user_id !== x.host_id).map((c) => c.user_id)].filter((id) => byId[id]);
      return { id: x.id, title: x.title, topic: topicName(x.topic), starts_at: x.starts_at, seats: x.seats, host: x.host_id,
        people: ids.map((id) => publicPerson(byId[id])), mine: ids.includes(me.id), open: t >= x.starts_at - OPEN_BEFORE, live: t >= x.starts_at,
        invited: asked.filter((a) => a.table_id === x.id && byId[a.user_id]).map((a) => a.user_id) };
    }),
    chats: unread.n,
    people: people.map((u) => ({ ...publicPerson(u), tables: sat[u.id] || 0, coins: coins[u.id] || 0, met: met[u.id] || "", follow: mine.includes(u.id), cross: (cross && cross[u.id]) || null })),
  });
}

// One member as the others see them. Numbers only count what happened at real tables.
async function person({ d, me, url }) {
  const id = url.searchParams.get("id") || me.id;
  const u = /^[a-f0-9]{16}$/.test(id) ? await d.prepare("SELECT * FROM users WHERE id = ? AND onboarded_at IS NOT NULL").bind(id).first() : null;
  if (!u) return json({ error: "no_person" }, 404);
  const sat = await d.prepare("SELECT COUNT(*) AS n FROM sat WHERE user_id = ?").bind(u.id).first();
  const hosted = await d.prepare("SELECT COUNT(*) AS n FROM sat s JOIN tbls t ON t.id = s.table_id WHERE s.user_id = ?1 AND t.host_id = ?1").bind(u.id).first();
  const coins = await d.prepare("SELECT COALESCE(SUM(n), 0) AS n FROM tips WHERE to_id = ?").bind(u.id).first();
  // what guests said about the tables this person hosted: how many chose each word, never who
  const said = (await d.prepare("SELECT r.word, COUNT(*) AS n FROM ratings r JOIN tbls t ON t.id = r.table_id WHERE t.host_id = ? GROUP BY r.word").bind(u.id).all()).results;
  // the tables this person sat at that are over, newest first
  const past = (await d.prepare("SELECT t.id, t.title, t.topic, t.starts_at, (SELECT COUNT(*) FROM sat x WHERE x.table_id = t.id) AS n FROM sat s JOIN tbls t ON t.id = s.table_id " +
    "WHERE s.user_id = ?1 AND (t.ended_at IS NOT NULL OR t.starts_at < ?2) ORDER BY t.starts_at DESC LIMIT 20").bind(u.id, now() - LASTS).all()).results;
  // the same, table by table, for the person's own eyes only
  const rows = u.id === me.id ? (await d.prepare("SELECT t.id, t.title, t.starts_at, r.word, COUNT(*) AS n FROM ratings r JOIN tbls t ON t.id = r.table_id WHERE t.host_id = ? GROUP BY t.id, r.word ORDER BY t.starts_at DESC").bind(u.id).all()).results : [];
  const byTable = [];
  for (const r of rows) { let x = byTable.find((b) => b.id === r.id); if (!x) byTable.push(x = { id: r.id, title: r.title, starts_at: r.starts_at, words: {} }); x.words[r.word] = r.n; }
  return json({ ok: true, person: { ...publicPerson(u), since: u.onboarded_at, tables: sat.n, hosted: hosted.n, coins: coins.n, past: past.map((t) => ({ ...t, topic: topicName(t.topic) })), said: byTable.slice(0, 20),
    words: Object.fromEntries(said.map((r) => [r.word, r.n])), me: u.id === me.id,
    follow: !!(await d.prepare("SELECT 1 FROM follows WHERE user_id = ? AND other_id = ?").bind(me.id, u.id).first()) } });
}

async function chair({ d, me, body }) {
  if (!me.confirmed_at) return json({ error: "confirm_email" }, 403);
  const t = await d.prepare("SELECT * FROM tbls WHERE id = ? AND ended_at IS NULL").bind(String(body.table || "")).first();
  if (!t) return json({ error: "no_table" }, 404);
  if (body.on) {
    const n = await d.prepare("SELECT COUNT(*) AS n FROM chairs WHERE table_id = ? AND user_id != ?").bind(t.id, t.host_id).first();
    if (me.id !== t.host_id && n.n + 1 >= t.seats) return json({ error: "table_full" }, 409);
    await d.prepare("INSERT OR IGNORE INTO chairs (table_id, user_id, created_at) VALUES (?, ?, ?)").bind(t.id, me.id, now()).run();
  } else await d.prepare("DELETE FROM chairs WHERE table_id = ? AND user_id = ?").bind(t.id, me.id).run();
  return json({ ok: true });
}

// ---- invite a member to a table by name ---------------------------------------
const INVITES_A_DAY = 40;
async function inviteToTable({ env, d, me, body, url }) {
  if (!me.confirmed_at) return json({ error: "confirm_email" }, 403);
  if (!me.onboarded_at) return json({ error: "no_name" }, 403);
  const t = await d.prepare("SELECT * FROM tbls WHERE id = ? AND ended_at IS NULL AND starts_at > ?").bind(String(body.table || ""), now() - LASTS).first();
  if (!t) return json({ error: "no_table" }, 404);
  const ids = [...new Set(Array.isArray(body.people) ? body.people.map(String) : [])].filter((id) => /^[a-f0-9]{16}$/.test(id) && id !== me.id).slice(0, 8);
  const sent = await d.prepare("SELECT COUNT(*) AS n FROM invited WHERE by_id = ? AND at > ?").bind(me.id, now() - 864e5).first();
  if (sent.n + ids.length > INVITES_A_DAY) return json({ error: "too_many" }, 429);
  const host = await d.prepare("SELECT name FROM users WHERE id = ?").bind(t.host_id).first();
  const done = [];
  for (const id of ids) {
    // only members, and nobody who already has a chair
    const u = await d.prepare("SELECT u.* FROM users u WHERE u.id = ?1 AND u.onboarded_at IS NOT NULL AND u.id != ?2 AND NOT EXISTS (SELECT 1 FROM chairs c WHERE c.table_id = ?3 AND c.user_id = u.id)").bind(id, t.host_id, t.id).first();
    if (!u) continue;
    // once per person and table, whoever asks
    const put = await d.prepare("INSERT OR IGNORE INTO invited (table_id, user_id, by_id, at) VALUES (?, ?, ?, ?)").bind(t.id, u.id, me.id, now()).run();
    done.push(u.id);
    if (!put.meta.changes) continue;
    await d.prepare("INSERT INTO notes (user_id, kind, table_id, title, starts_at, at, from_id) VALUES (?, 'invite', ?, ?, ?, ?, ?)").bind(u.id, t.id, t.title, t.starts_at, now(), me.id).run();
    if (u.confirmed_at && mailReady(env) && (await mayMail(env, u.email, "")))
      await sendMail(env, u.email, LETTERS.table(url.origin + "/app/#t=" + t.id, { from: me.name, title: t.title, host: t.host_id === me.id ? "" : (host && host.name) || "", when: sayWhen(t.starts_at, u.tz || me.tz) }));
  }
  return json({ ok: true, invited: done });
}

// ---- chats between two members ----------------------------------------------------
const UNREAD = "SELECT COUNT(*) AS n FROM msgs m WHERE m.to_id = ?1 AND m.id > COALESCE((SELECT s.last FROM seen s WHERE s.user_id = ?1 AND s.other_id = m.from_id), 0";
const pairOf = (a, b) => (a < b ? a + b : b + a);
const otherMember = async (d, me, id) => (/^[a-f0-9]{16}$/.test(String(id || "")) && id !== me.id ? d.prepare("SELECT * FROM users WHERE id = ? AND onboarded_at IS NOT NULL").bind(id).first() : null);
// a table passed along in a chat is shown as a card, with what it is now
async function withTables(d, rows) {
  const ids = [...new Set(rows.map((m) => m.table_id).filter(Boolean))], by = {};
  for (const id of ids.slice(0, 50)) {
    const t = await d.prepare("SELECT t.id, t.title, t.topic, t.starts_at, t.ended_at, u.name AS host FROM tbls t LEFT JOIN users u ON u.id = t.host_id WHERE t.id = ?").bind(id).first();
    if (t) by[id] = { id: t.id, title: t.title, topic: topicName(t.topic), starts_at: t.starts_at, host: t.host || "", over: !!t.ended_at || t.starts_at < now() - LASTS };
  }
  return rows.map((m) => ({ id: m.id, from: m.from_id, text: m.body, at: m.at, table: m.table_id ? by[m.table_id] || { id: "", title: "", over: true } : null }));
}
async function chatList({ d, me }) {
  const last = (await d.prepare("SELECT * FROM msgs WHERE id IN (SELECT MAX(id) FROM msgs WHERE from_id = ?1 OR to_id = ?1 GROUP BY pair) ORDER BY id DESC LIMIT 100").bind(me.id).all()).results;
  const news = Object.fromEntries((await d.prepare("SELECT m.from_id, COUNT(*) AS n FROM msgs m WHERE m.to_id = ?1 AND m.id > COALESCE((SELECT s.last FROM seen s WHERE s.user_id = ?1 AND s.other_id = m.from_id), 0) GROUP BY m.from_id").bind(me.id).all()).results.map((r) => [r.from_id, r.n]));
  const out = [];
  for (const m of await withTables(d, last)) {
    const row = last.find((x) => x.id === m.id), id = row.from_id === me.id ? row.to_id : row.from_id;
    const u = await d.prepare("SELECT * FROM users WHERE id = ? AND onboarded_at IS NOT NULL").bind(id).first();
    if (u) out.push({ with: publicPerson(u), last: m, unread: news[id] || 0 });
  }
  return json({ ok: true, chats: out, unread: Object.values(news).reduce((a, b) => a + b, 0) });
}
async function chatWith({ d, me, url }) {
  const u = await otherMember(d, me, url.searchParams.get("with"));
  if (!u) return json({ error: "no_person" }, 404);
  const after = Math.max(0, parseInt(url.searchParams.get("after"), 10) || 0);
  const rows = after
    ? (await d.prepare("SELECT * FROM msgs WHERE pair = ? AND id > ? ORDER BY id LIMIT 200").bind(pairOf(me.id, u.id), after).all()).results
    : (await d.prepare("SELECT * FROM msgs WHERE pair = ? ORDER BY id DESC LIMIT 200").bind(pairOf(me.id, u.id)).all()).results.reverse();
  const top = rows.length ? rows[rows.length - 1].id : 0;
  if (top) await d.prepare("INSERT INTO seen (user_id, other_id, last) VALUES (?, ?, ?) ON CONFLICT (user_id, other_id) DO UPDATE SET last = MAX(last, excluded.last)").bind(me.id, u.id, top).run();
  const met = await d.prepare("SELECT t.title FROM sat s JOIN sat m ON m.table_id = s.table_id AND m.user_id = ?1 JOIN tbls t ON t.id = s.table_id WHERE s.user_id = ?2 ORDER BY t.starts_at DESC LIMIT 1").bind(me.id, u.id).first();
  return json({ ok: true, with: publicPerson(u), met: met ? met.title : "", messages: await withTables(d, rows) });
}
const CHAT_A_MINUTE = 30, CHAT_A_DAY = 600;
async function chatSend({ d, me, body }) {
  if (!me.confirmed_at) return json({ error: "confirm_email" }, 403);
  if (!me.onboarded_at) return json({ error: "no_name" }, 403);
  const u = await otherMember(d, me, body.to);
  if (!u) return json({ error: "no_person" }, 404);
  // the words keep their line breaks; nothing else is special
  const text = String(body.text || "").replace(/[\u0000-\u0009\u000B-\u001F\u007F]/g, "").replace(/\n{3,}/g, "\n\n").trim().slice(0, 2000);
  let table = "";
  if (body.table) {
    const t = await d.prepare("SELECT id FROM tbls WHERE id = ? AND ended_at IS NULL AND starts_at > ?").bind(String(body.table), now() - LASTS).first();
    if (!t) return json({ error: "no_table" }, 404);
    table = t.id;
  }
  if (!text && !table) return json({ error: "no_words" }, 400);
  const sent = await d.prepare("SELECT SUM(at > ?2) AS minute, COUNT(*) AS day FROM msgs WHERE from_id = ?1 AND at > ?3").bind(me.id, now() - 6e4, now() - 864e5).first();
  if (sent.minute >= CHAT_A_MINUTE || sent.day >= CHAT_A_DAY) return json({ error: "too_many" }, 429);
  const put = await d.prepare("INSERT INTO msgs (pair, from_id, to_id, body, table_id, at) VALUES (?, ?, ?, ?, ?, ?)").bind(pairOf(me.id, u.id), me.id, u.id, table ? "" : text, table, now()).run();
  return json({ ok: true, id: put.meta.last_row_id });
}

// ---- following: private to the one who follows ---------------------------------
async function follow({ d, me, body }) {
  const u = await otherMember(d, me, body.id);
  if (!u) return json({ error: "no_person" }, 404);
  if (body.on) await d.prepare("INSERT OR IGNORE INTO follows (user_id, other_id, at) VALUES (?, ?, ?)").bind(me.id, u.id, now()).run();
  else await d.prepare("DELETE FROM follows WHERE user_id = ? AND other_id = ?").bind(me.id, u.id).run();
  return json({ ok: true, on: !!body.on });
}

// ---- a member's books and films ------------------------------------------------
// The shape the My universe page works with: shelves (books) and genres (films, g), each with its titles.
function safeShelves(a) {
  if (!Array.isArray(a)) return null;
  let room = 600;
  return a.slice(0, 60).map((s) => {
    if (!s || !Array.isArray(s.b)) return null;
    const out = { n: line(s.n, 40), c: /^#[0-9a-fA-F]{6}$/.test(s.c) ? s.c : "#A9B0D6", b: [] };
    if (s.g) out.g = 1;
    for (const x of s.b) {
      if (!x || !line(x.t, 120) || room <= 0) continue;
      room--;
      const y = { t: line(x.t, 120), a: line(x.a, 80), k: x.k === "film" ? "film" : "book", imp: ["yes", "maybe", "no"].includes(x.imp) ? x.imp : "maybe" };
      if (Array.isArray(x.tp)) y.tp = x.tp.map(topicName).filter((v) => TOPICS.includes(v)).slice(0, 3);
      out.b.push(y);
    }
    return out.n ? out : null;
  }).filter(Boolean);
}
// Crossing universes: what each other member's books and films have in common with mine. The rules of the
// mock-up's People page (book-shelves/patch_people.py): the same book or film counts 10, the same author with
// another title 3, each times how much I liked mine (Mind-blowing 3, Pleasant 2, Not so inspiring 1); a book
// on one of the three topics I read most counts 1. The reason is always given: titles, authors, or topics.
async function crossing(d, me) {
  const rows = (await d.prepare("SELECT user_id, data FROM universe").all()).results;
  const flat = {}, key = (v) => String(v || "").trim().toLowerCase(), W = { yes: 3, maybe: 2, no: 1 };
  for (const r of rows) {
    try { flat[r.user_id] = (safeShelves(JSON.parse(r.data)) || []).flatMap((s) => s.b); } catch (e) {}
  }
  const my = flat[me.id] || [], out = {};
  if (!my.length) return null;
  const liked = {}, said = {}, authors = [], weight = {};
  for (const x of my) {
    const w = W[x.imp] || 2;
    liked[x.k + key(x.t)] = Math.max(liked[x.k + key(x.t)] || 0, w); said[x.k + key(x.t)] = x.t;   // the title as I wrote it
    if (key(x.a)) authors.push([key(x.a), w]);
    for (const tp of x.tp || []) weight[tp] = (weight[tp] || 0) + w;
  }
  const top = Object.keys(weight).sort((x, y) => weight[y] - weight[x]).slice(0, 3);
  const same = (x, y) => x === y || x.endsWith(" " + y) || y.endsWith(" " + x);
  for (const id in flat) {
    if (id === me.id) continue;
    const t = [], a = [], tp = [];
    let score = 0;
    for (const x of flat[id]) {
      const w = liked[x.k + key(x.t)];
      if (w) { if (!t.some((y) => y[0] === x.k[0] && key(y[1]) === key(x.t))) { t.push([x.k[0], said[x.k + key(x.t)]]); score += 10 * w; } continue; }
      const mine = key(x.a) ? authors.filter((m) => same(m[0], key(x.a))) : [];
      if (mine.length && !a.some((n) => key(n) === key(x.a))) { a.push(x.a); score += 3 * Math.max(...mine.map((m) => m[1])); }
    }
    for (const n of top) if (flat[id].some((x) => (x.tp || []).includes(n))) tp.push(n);
    if (t.length || a.length || tp.length) out[id] = { t: t.slice(0, 6), a: a.slice(0, 4), tp, score: score + tp.length };
  }
  return out;
}
async function getUniverse({ d, me, url }) {
  const id = url.searchParams.get("id") || me.id;
  const u = /^[a-f0-9]{16}$/.test(id) ? await d.prepare("SELECT id, name FROM users WHERE id = ?").bind(id).first() : null;
  if (!u) return json({ error: "no_person" }, 404);
  const row = await d.prepare("SELECT data FROM universe WHERE user_id = ?").bind(u.id).first();
  let shelves = [];
  try { shelves = safeShelves(JSON.parse(row.data)) || []; } catch (e) {}
  return json({ ok: true, shelves, me: u.id === me.id, id: u.id, name: u.name });
}
async function saveUniverse({ d, me, body }) {
  const shelves = safeShelves(body.shelves);
  if (!shelves) return json({ error: "bad_universe" }, 400);
  await d.prepare("INSERT INTO universe (user_id, data, at) VALUES (?, ?, ?) ON CONFLICT (user_id) DO UPDATE SET data = excluded.data, at = excluded.at").bind(me.id, JSON.stringify(shelves), now()).run();
  return json({ ok: true });
}

// ---- the owner's tools ------------------------------------------------------------
async function adminHome({ d, url }) {
  const invites = (await d.prepare("SELECT * FROM invites ORDER BY created_at DESC").all()).results;
  const users = (await d.prepare("SELECT id, email, name, city, country, invite, created_at, confirmed_at, onboarded_at, photo_v FROM users ORDER BY created_at DESC").all()).results;
  return json({
    ok: true,
    invites: invites.map((i) => ({ code: i.code, note: i.note, email: i.email, max: i.max_uses, uses: i.uses, revoked: !!i.revoked_at, at: i.created_at,
      link: url.origin + "/app/join?i=" + i.code, joined: users.filter((u) => u.invite === i.code).map((u) => u.name || u.email) })),
    members: users.map((u) => ({ id: u.id, email: u.email, name: u.name, city: u.city, country: u.country, at: u.created_at, confirmed: !!u.confirmed_at, onboarded: !!u.onboarded_at })),
  });
}

async function newInvite({ request, env, d, me, body, url }) {
  const email = cleanEmail(body.email);
  if (email && !validEmail(email)) return json({ error: "bad_email" }, 400);
  const max = Math.max(1, Math.min(50, parseInt(body.uses, 10) || 1));
  const code = randomCode();
  await d.prepare("INSERT INTO invites (code, note, email, max_uses, created_by, created_at) VALUES (?, ?, ?, ?, ?, ?)")
    .bind(code, line(body.note, 60), email, email ? 1 : max, me.id, now()).run();
  const link = url.origin + "/app/join?i=" + code;
  let sent = null;
  if (email) sent = mailReady(env) && (await mayMail(env, email, "")) ? await sendMail(env, email, LETTERS.invite(link, me.name)) : false;
  return json({ ok: true, code, link, sent });
}
async function revokeInvite({ d, body }) {
  await d.prepare("UPDATE invites SET revoked_at = ? WHERE code = ? AND revoked_at IS NULL").bind(now(), String(body.code || "")).run();
  return json({ ok: true });
}

const MAX_AHEAD = 3; // tables a member can have waiting at one time

async function newTable({ env, d, me, body }) {
  if (!me.confirmed_at) return json({ error: "confirm_email" }, 403);
  if (!me.onboarded_at) return json({ error: "no_name" }, 403);
  const title = line(body.title, 140), named = topicName(body.topic), topic = TOPICS.includes(named) ? named : "", at = Number(body.starts_at);
  if (!title || !topic || !Number.isFinite(at) || at < now() - 5 * 6e4 || at > now() + 60 * 864e5) return json({ error: "bad_table" }, 400);
  const seats = Math.max(2, Math.min(8, parseInt(body.seats, 10) || 8));
  const slug = title.toLowerCase().normalize("NFD").replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "").slice(0, 32).replace(/-+$/, "") || "table";
  const id = slug + "-" + randomCode(5);
  // a member hosts their own table; the owner can name another member as the host
  const owner = isAdmin(env, me);
  const host = owner && body.host ? await d.prepare("SELECT id FROM users WHERE id = ? AND onboarded_at IS NOT NULL").bind(String(body.host)).first() : me;
  if (!host) return json({ error: "bad_host" }, 400);
  if (!owner) {
    const n = await d.prepare("SELECT COUNT(*) AS n FROM tbls WHERE host_id = ? AND ended_at IS NULL AND starts_at > ?").bind(me.id, now() - LASTS).first();
    if (n.n >= MAX_AHEAD) return json({ error: "too_many_tables", max: MAX_AHEAD }, 409);
  }
  await d.prepare("INSERT INTO tbls (id, title, topic, starts_at, seats, host_id, created_at) VALUES (?, ?, ?, ?, ?, ?, ?)").bind(id, title, topic, at, seats, host.id, now()).run();
  return json({ ok: true, id });
}
async function endTable({ env, d, me, body }) {
  const t = await d.prepare("SELECT host_id FROM tbls WHERE id = ? AND ended_at IS NULL").bind(String(body.id || "")).first();
  if (!t) return json({ ok: true });
  if (t.host_id !== me.id && !isAdmin(env, me)) return json({ error: "forbidden" }, 403);
  await d.prepare("UPDATE tbls SET ended_at = ? WHERE id = ?").bind(now(), String(body.id)).run();
  return json({ ok: true });
}
