// Real accounts for SitDownSociety (first slice, friends' test).
//
// This file is the shared part: the database, the session cookie and the
// emails. It is used by functions/api/app/[[path]].js (the sign-up and
// members' API), by functions/_middleware.js (who may open which page) and by
// functions/api/video-token.js (who sits at a real table).
//
// Nothing secret is in this repository. In Cloudflare Pages > Settings:
//   Bindings              DB              the D1 database (people, invites, tables)
//   Variables and Secrets RESEND_API_KEY  secret, from resend.com (sends the emails)
//                         ADMIN_EMAIL     the owner's address: signs up without an
//                                         invitation, makes invitations and tables
//                         MAIL_FROM       optional, default below
// The tables are made by the code itself the first time it runs.

export const COOKIE = "sds";
const SESSION_DAYS = 90;
const LINK_HOURS = 24;
const DEFAULT_FROM = "SitDownSociety <hello@sitdownsociety.com>";
const MAIL_API = "https://api.resend.com/emails";

export const TOPICS = ["Philosophy", "Religion", "Home", "Craft", "Travel", "Science & Tech", "History", "Society", "Wellbeing", "Books & Films", "Work & Money", "Languages", "Sport", "Art & Design", "Music"];

const SCHEMA = [
  `CREATE TABLE IF NOT EXISTS users (
     id TEXT PRIMARY KEY, email TEXT NOT NULL UNIQUE, name TEXT NOT NULL DEFAULT '',
     city TEXT NOT NULL DEFAULT '', country TEXT NOT NULL DEFAULT '', lat REAL, lng REAL,
     topics TEXT NOT NULL DEFAULT '[]', bio TEXT NOT NULL DEFAULT '', photo_v INTEGER NOT NULL DEFAULT 0, coins INTEGER NOT NULL DEFAULT 5,
     invite TEXT, created_at INTEGER NOT NULL, confirmed_at INTEGER, onboarded_at INTEGER)`,
  `CREATE TABLE IF NOT EXISTS photos (user_id TEXT PRIMARY KEY, data TEXT NOT NULL)`,
  // a member's own picture behind their profile (the ready-made ones are files in app/bd/)
  `CREATE TABLE IF NOT EXISTS backdrops (user_id TEXT PRIMARY KEY, data TEXT NOT NULL)`,
  `CREATE TABLE IF NOT EXISTS invites (
     code TEXT PRIMARY KEY, note TEXT NOT NULL DEFAULT '', email TEXT NOT NULL DEFAULT '',
     max_uses INTEGER NOT NULL DEFAULT 1, uses INTEGER NOT NULL DEFAULT 0,
     created_by TEXT NOT NULL, created_at INTEGER NOT NULL, revoked_at INTEGER)`,
  `CREATE TABLE IF NOT EXISTS links (hash TEXT PRIMARY KEY, user_id TEXT NOT NULL, created_at INTEGER NOT NULL, expires_at INTEGER NOT NULL, used_at INTEGER)`,
  `CREATE TABLE IF NOT EXISTS sessions (hash TEXT PRIMARY KEY, user_id TEXT NOT NULL, created_at INTEGER NOT NULL, expires_at INTEGER NOT NULL)`,
  `CREATE TABLE IF NOT EXISTS tbls (
     id TEXT PRIMARY KEY, title TEXT NOT NULL, topic TEXT NOT NULL, starts_at INTEGER NOT NULL,
     seats INTEGER NOT NULL DEFAULT 8, host_id TEXT NOT NULL, created_at INTEGER NOT NULL, ended_at INTEGER)`,
  `CREATE TABLE IF NOT EXISTS chairs (table_id TEXT NOT NULL, user_id TEXT NOT NULL, created_at INTEGER NOT NULL, PRIMARY KEY (table_id, user_id))`,
  // who sat at a table (written when their video pass is made) and what they said about it afterwards
  `CREATE TABLE IF NOT EXISTS sat (table_id TEXT NOT NULL, user_id TEXT NOT NULL, at INTEGER NOT NULL, PRIMARY KEY (table_id, user_id))`,
  `CREATE TABLE IF NOT EXISTS tips (table_id TEXT NOT NULL, from_id TEXT NOT NULL, to_id TEXT NOT NULL, n INTEGER NOT NULL, at INTEGER NOT NULL, PRIMARY KEY (table_id, from_id, to_id))`,
  `CREATE TABLE IF NOT EXISTS ratings (table_id TEXT NOT NULL, user_id TEXT NOT NULL, word TEXT NOT NULL, at INTEGER NOT NULL, PRIMARY KEY (table_id, user_id))`,
  `CREATE TABLE IF NOT EXISTS mail_log (email TEXT NOT NULL, ip TEXT NOT NULL DEFAULT '', at INTEGER NOT NULL)`,
  // what the bell shows a person: today only "your table starts in 30 minutes"
  `CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY AUTOINCREMENT, user_id TEXT NOT NULL, kind TEXT NOT NULL, table_id TEXT NOT NULL DEFAULT '', title TEXT NOT NULL DEFAULT '', starts_at INTEGER, at INTEGER NOT NULL, read_at INTEGER)`,
  `CREATE INDEX IF NOT EXISTS notes_user ON notes (user_id, at)`,
  // who was invited to a table by name, and by whom; a person's books and films
  `CREATE TABLE IF NOT EXISTS invited (table_id TEXT NOT NULL, user_id TEXT NOT NULL, by_id TEXT NOT NULL, at INTEGER NOT NULL, PRIMARY KEY (table_id, user_id))`,
  // chats between two members (pair = the two ids in order), how far each has read, and who follows whom
  `CREATE TABLE IF NOT EXISTS msgs (id INTEGER PRIMARY KEY AUTOINCREMENT, pair TEXT NOT NULL, from_id TEXT NOT NULL, to_id TEXT NOT NULL, body TEXT NOT NULL DEFAULT '', table_id TEXT NOT NULL DEFAULT '', at INTEGER NOT NULL)`,
  `CREATE INDEX IF NOT EXISTS msgs_pair ON msgs (pair, id)`,
  `CREATE INDEX IF NOT EXISTS msgs_to ON msgs (to_id, id)`,
  `CREATE TABLE IF NOT EXISTS seen (user_id TEXT NOT NULL, other_id TEXT NOT NULL, last INTEGER NOT NULL, PRIMARY KEY (user_id, other_id))`,
  `CREATE TABLE IF NOT EXISTS follows (user_id TEXT NOT NULL, other_id TEXT NOT NULL, at INTEGER NOT NULL, PRIMARY KEY (user_id, other_id))`,
  `CREATE TABLE IF NOT EXISTS universe (user_id TEXT PRIMARY KEY, data TEXT NOT NULL, at INTEGER NOT NULL)`,
  `CREATE INDEX IF NOT EXISTS mail_log_at ON mail_log (at)`,
  `CREATE INDEX IF NOT EXISTS sessions_user ON sessions (user_id)`,
];

// Columns added after the first people signed up: a database made earlier gets them here.
const LATER = { users: { bio: "TEXT NOT NULL DEFAULT ''", tz: "TEXT NOT NULL DEFAULT ''", backdrop: "TEXT NOT NULL DEFAULT ''" }, tbls: { reminded_at: "INTEGER" }, notes: { from_id: "TEXT NOT NULL DEFAULT ''" } };
async function grow(d) {
  for (const [table, cols] of Object.entries(LATER)) {
    const have = (await d.prepare(`PRAGMA table_info(${table})`).all()).results.map((c) => c.name);
    for (const [name, type] of Object.entries(cols)) {
      if (have.includes(name)) continue;
      // two copies of the code can get here at once: the second one finds the column already there
      try { await d.prepare(`ALTER TABLE ${table} ADD COLUMN ${name} ${type}`).run(); } catch (e) { if (!/duplicate/i.test(String(e))) throw e; }
    }
  }
}

let ready = null; // one check per running copy of the code
export function db(env) {
  if (!env.DB) return null;
  if (!ready) ready = env.DB.batch(SCHEMA.map((s) => env.DB.prepare(s))).then(() => grow(env.DB)).catch((e) => { ready = null; throw e; });
  return ready.then(() => env.DB);
}

export const now = () => Date.now();
export const json = (obj, status = 200, headers = {}) =>
  new Response(JSON.stringify(obj), { status, headers: { "Content-Type": "application/json", "Cache-Control": "no-store", ...headers } });

export function randomToken(bytes = 32) {
  const a = crypto.getRandomValues(new Uint8Array(bytes));
  return Array.from(a).map((b) => b.toString(16).padStart(2, "0")).join("");
}
// short codes people can read out: no 0/o, 1/l/i
export function randomCode(n = 10) {
  const abc = "abcdefghjkmnpqrstuvwxyz23456789";
  return Array.from(crypto.getRandomValues(new Uint8Array(n))).map((b) => abc[b % abc.length]).join("");
}
export async function sha(text) {
  const d = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(text));
  return Array.from(new Uint8Array(d)).map((b) => b.toString(16).padStart(2, "0")).join("");
}

export const cleanEmail = (v) => String(v || "").trim().toLowerCase().slice(0, 200);
export const validEmail = (v) => /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v);
export const isAdmin = (env, user) => !!user && !!env.ADMIN_EMAIL && user.email === cleanEmail(env.ADMIN_EMAIL);

// ---- session ---------------------------------------------------------------
function cookieOf(request) {
  const m = (request.headers.get("Cookie") || "").match(/(?:^|;\s*)sds=([a-f0-9]{64})(?:;|$)/);
  return m ? m[1] : "";
}
/** The signed-in person, or null. */
export async function member(request, env) {
  const tok = cookieOf(request);
  if (!tok || !env.DB) return null;
  const d = await db(env);
  const row = await d.prepare(
    "SELECT u.* FROM sessions s JOIN users u ON u.id = s.user_id WHERE s.hash = ? AND s.expires_at > ?").bind(await sha(tok), now()).first();
  return row || null;
}
export async function startSession(env, userId) {
  const tok = randomToken();
  const d = await db(env);
  await d.prepare("INSERT INTO sessions (hash, user_id, created_at, expires_at) VALUES (?, ?, ?, ?)")
    .bind(await sha(tok), userId, now(), now() + SESSION_DAYS * 864e5).run();
  return `${COOKIE}=${tok}; Path=/; Max-Age=${SESSION_DAYS * 86400}; HttpOnly; Secure; SameSite=Lax`;
}
export async function endSession(request, env) {
  const tok = cookieOf(request);
  if (tok && env.DB) { const d = await db(env); await d.prepare("DELETE FROM sessions WHERE hash = ?").bind(await sha(tok)).run(); }
  return `${COOKIE}=; Path=/; Max-Age=0; HttpOnly; Secure; SameSite=Lax`;
}

// ---- the link in the email -------------------------------------------------
export async function makeLink(env, origin, userId) {
  const tok = randomToken();
  const d = await db(env);
  await d.prepare("INSERT INTO links (hash, user_id, created_at, expires_at) VALUES (?, ?, ?, ?)")
    .bind(await sha(tok), userId, now(), now() + LINK_HOURS * 36e5).run();
  // after the #, so that a mail program that looks at links ahead of the person can't use it up
  return origin + "/app/#enter=" + tok;
}
/** The person a link belongs to; a link works once. */
export async function useLink(env, tok) {
  if (!/^[a-f0-9]{64}$/.test(String(tok || ""))) return null;
  const d = await db(env), hash = await sha(tok);
  const res = await d.prepare("UPDATE links SET used_at = ? WHERE hash = ? AND used_at IS NULL AND expires_at > ?").bind(now(), hash, now()).run();
  if (!res.meta.changes) return null;
  const row = await d.prepare("SELECT user_id FROM links WHERE hash = ?").bind(hash).first();
  return row ? row.user_id : null;
}

// ---- email -----------------------------------------------------------------
export const mailReady = (env) => !!env.RESEND_API_KEY;

/** At most 5 emails an hour to one address and 20 an hour from one connection. */
export async function mayMail(env, email, ip) {
  const d = await db(env), since = now() - 36e5;
  await d.prepare("DELETE FROM mail_log WHERE at < ?").bind(now() - 864e5).run();
  const a = await d.prepare("SELECT COUNT(*) AS n FROM mail_log WHERE email = ? AND at > ?").bind(email, since).first();
  const b = ip ? await d.prepare("SELECT COUNT(*) AS n FROM mail_log WHERE ip = ? AND at > ?").bind(ip, since).first() : { n: 0 };
  if (a.n >= 5 || b.n >= 20) return false;
  await d.prepare("INSERT INTO mail_log (email, ip, at) VALUES (?, ?, ?)").bind(email, ip || "", now()).run();
  return true;
}

const esc = (s) => String(s == null ? "" : s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));

/* The letters use the design of the sample emails (emails/templates/): a navy band with the logo,
   a white card, Sora, a violet button, a small grey line under it. */
const F = "font-family:'Sora','Helvetica Neue',Helvetica,Arial,sans-serif;";
function letter({ title, lines, button, url, foot, peek }) {
  // a line may be { b, rest }: b is shown bold and dark (a table's title), rest follows in the usual grey.
  // in a plain line, words between ** and ** are shown bold and dark too
  const B = (x) => `<strong style="font-weight:600;color:#1B2144">${x}</strong>`;
  const plain = (l) => typeof l === "string" ? l.replace(/\*\*/g, "") : "“" + l.b + "”" + (l.rest || "");
  // a line break inside a line starts a new line without the space between paragraphs
  const rich = (l) => typeof l === "string" ? esc(l).replace(/\*\*(.+?)\*\*/g, (m, x) => B(x)).replace(/\n/g, "<br>") : B(esc(l.b)) + esc(l.rest || "");
  const text = [title, "", ...lines.map(plain), "", button + ": " + url, "", foot, "", "SitDownSociety · Small tables, real people."].join("\n");
  let home = "", logo = "";
  try { const o = new URL(url).origin; home = o + "/app/"; logo = o + "/app/logo-email.png"; } catch (e) {}
  const html = `<!doctype html>
<html lang="en" xmlns="http://www.w3.org/1999/xhtml" xmlns:v="urn:schemas-microsoft-com:vml" xmlns:o="urn:schemas-microsoft-com:office:office">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="X-UA-Compatible" content="IE=edge">
<meta name="color-scheme" content="light only"><meta name="supported-color-schemes" content="light only">
<title>${esc(title)}</title>
<!--[if mso]><noscript><xml><o:OfficeDocumentSettings><o:PixelsPerInch>96</o:PixelsPerInch></o:OfficeDocumentSettings></xml></noscript><![endif]-->
<link href="https://fonts.googleapis.com/css2?family=Sora:wght@300;400;500;600&display=swap" rel="stylesheet">
<style>
body{margin:0;padding:0;width:100%!important;-webkit-text-size-adjust:100%;-ms-text-size-adjust:100%}
table{border-collapse:collapse;mso-table-lspace:0;mso-table-rspace:0} img{border:0;outline:none;text-decoration:none;-ms-interpolation-mode:bicubic}
a.btn:hover{background:#6A4BEB!important}
@media only screen and (max-width:620px){
 .wrap{width:100%!important} .pad{padding-left:22px!important;padding-right:22px!important} .hpad{padding:20px 22px!important}
 .card{border-radius:0!important} h1{font-size:23px!important}
}
</style></head>
<body style="margin:0;padding:0;background:#F4F5FC">
<div style="display:none;max-height:0;overflow:hidden;mso-hide:all;font-size:1px;line-height:1px;color:#F4F5FC">${esc(peek || plain(lines[0] || ""))}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#F4F5FC" style="background:#F4F5FC"><tr><td align="center" style="padding:24px 0">
<!--[if mso]><table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0"><tr><td><![endif]-->
<table role="presentation" class="wrap" width="600" cellpadding="0" cellspacing="0" border="0" style="width:600px;max-width:600px">
<tr><td class="hpad card" bgcolor="#1B2144" style="background:#1B2144;padding:18px 40px;border-radius:16px 16px 0 0"><a href="${esc(home)}" style="text-decoration:none"><img src="${esc(logo)}" width="169" height="38" alt="SitDownSociety" style="display:block;border:0;color:#EEF1FF;${F}font-size:20px"></a></td></tr>
<tr><td class="pad card" bgcolor="#FFFFFF" style="background:#FFFFFF;padding:36px 40px 28px;border-radius:0 0 16px 16px">
<h1 style="margin:0 0 16px;${F}font-size:26px;line-height:1.3;font-weight:400;letter-spacing:-.02em;color:#1B2144">${esc(title)}</h1>
${lines.map((l) => `<p style="margin:0 0 16px;${F}font-size:16px;line-height:1.6;font-weight:300;color:#555D86;">${rich(l)}</p>`).join("")}
<table role="presentation" cellpadding="0" cellspacing="0" border="0" style="margin:28px 0 8px"><tr><td align="center" bgcolor="#7C5CFF" style="border-radius:10px;background:#7C5CFF">
<!--[if mso]><v:roundrect xmlns:v="urn:schemas-microsoft-com:vml" href="${esc(url)}" style="height:48px;v-text-anchor:middle;width:240px" arcsize="20%" stroke="f" fillcolor="#7C5CFF"><center style="color:#ffffff;font-family:Arial,sans-serif;font-size:16px">${esc(button)}</center></v:roundrect><![endif]-->
<!--[if !mso]><!--><a href="${esc(url)}" class="btn" style="display:inline-block;padding:14px 28px;${F}font-size:16px;font-weight:500;line-height:20px;color:#ffffff;text-decoration:none;border-radius:10px;mso-hide:all">${esc(button)}</a><!--<![endif]-->
</td></tr></table>
</td></tr>
<tr><td class="pad" style="padding:22px 40px 8px;${F}font-size:12px;line-height:1.6;font-weight:300;color:#8A91B8;text-align:center">
${esc(foot)}<br><span style="color:#A3A9C8">SitDownSociety · Small tables, real people.</span></td></tr>
</table>
<!--[if mso]></td></tr></table><![endif]-->
</td></tr></table>
</body></html>`;
  return { text, html };
}

export const LETTERS = {
  confirm: (url) => ({ subject: "Confirm your email", ...letter({
    title: "Confirm your email.",
    lines: ["One tap and your chair is ready."],
    button: "Confirm my email", url,
    foot: "The link works once and expires after 24 hours. If you didn't sign up for SitDownSociety, simply ignore this email." }) }),
  signin: (url) => ({ subject: "Your link to sign in", ...letter({
    title: "Welcome back.",
    lines: ["Open the link to sign in."],
    button: "Sign in", url,
    foot: "The link works once and expires after 24 hours. If you didn't request it, simply ignore this email." }) }),
  /* someone who started signing up and never finished: "Welcome back" would be wrong for them (Gabriele 2026-12-27) */
  resume: (url) => ({ subject: "Your link to SitDownSociety", ...letter({
    title: "Your chair is waiting.",
    lines: ["Open the link to finish setting up your account.\nIt takes about a minute."],
    button: "Carry on", url,
    foot: "The link works once and expires after 24 hours. If you didn't request it, simply ignore this email." }) }),
  /* the words of the sample invitation (emails/templates/invite-join.en.html), without its TimeCoins box: no coins are given in the test */
  invite: (url, from) => ({ subject: (from || "A friend") + " invited you to SitDownSociety", ...letter({
    title: (from || "A friend") + " invited you to SitDownSociety.",
    lines: ["Conversations are better with people you know.", "SitDownSociety is a place to **share ideas, brainstorm and learn**.", "Join **live video conversations in small groups**. Host your own or join others.", "We're opening to a small circle of friends first. Setting up takes **about a minute**."],
    button: "Join SitDownSociety", url,
    foot: (from || "A friend") + " entered your email address to invite you. We won't write to you again unless you join." }) }),
  /* a member invites a member to a table, by name (Gabriele 2026-12-29): after the sample "join a table" email,
     without its personal note, coins line and non-member footer */
  table: (url, t) => ({ subject: t.from + " invited you: " + t.title, ...letter({
    title: t.from + " invited you to a table.",
    lines: [{ b: t.title, rest: t.host ? ", hosted by " + t.host + "." : "" }, t.when, "A live video conversation in a small group, about an hour."],
    button: "Take a chair", url, peek: t.title,
    foot: "You're getting this email because " + t.from + ", a member, invited you to this table." }) }),
  /* the words of the sample reminder (emails/templates/reminder.en.html), 30 minutes before (Gabriele 2026-12-27: "just one 30min before") */
  reminder: (url, t) => ({ subject: "Starts in " + t.mins + " minutes: " + t.title, ...letter({
    title: "Your table starts in " + t.mins + " minutes.",
    lines: [{ b: t.title, rest: t.host ? ", hosted by " + t.host + "." : "" }, "Find a quiet spot, and check your camera and microphone a minute before you join.", "The door opens 10 minutes before the start."],
    button: "Open the table", url, peek: t.title,
    foot: "You're getting this email because you " + (t.mine ? "are hosting this table" : "saved a chair at this table") + ". Can't make it? Give your chair back on the Tables page so someone else can sit." }) }),
};

// "Wednesday, December 30, 7:00 PM EST", in the reader's time zone when we know it
export function goodZone(z) { try { if (!z || String(z).length > 60) return ""; new Intl.DateTimeFormat("en-US", { timeZone: z }); return String(z); } catch (e) { return ""; } }
export const sayWhen = (ms, zone) => new Intl.DateTimeFormat("en-US", { timeZone: goodZone(zone) || "UTC", weekday: "long", month: "long", day: "numeric", hour: "numeric", minute: "2-digit", timeZoneName: "short" }).format(new Date(ms));

// ---- reminders ---------------------------------------------------------------
export const REMIND_BEFORE = 30 * 6e4;   // one reminder, 30 minutes before the table
let lastRemind = 0;
/** For every table that starts within 30 minutes and has not been reminded: one line on the bell and one
    email to the host and to everyone with a chair. Safe to call often and from several places at once:
    a table is claimed first, so it is only ever done once. Returns how many tables were reminded. */
export async function remind(env, origin, force) {
  const t = now();
  if (!force && t - lastRemind < 30000) return 0;   // one running copy looks at most every 30 seconds
  lastRemind = t;
  const d = await db(env); if (!d) return 0;
  const due = (await d.prepare("SELECT * FROM tbls WHERE ended_at IS NULL AND reminded_at IS NULL AND starts_at > ? AND starts_at <= ?").bind(t + 2 * 6e4, t + REMIND_BEFORE).all()).results;
  let done = 0;
  for (const x of due) {
    const claim = await d.prepare("UPDATE tbls SET reminded_at = ? WHERE id = ? AND reminded_at IS NULL").bind(t, x.id).run();
    if (!claim.meta.changes) continue;
    done++;
    const people = (await d.prepare("SELECT DISTINCT u.id, u.email, u.name, u.confirmed_at FROM users u WHERE u.id = ?1 OR u.id IN (SELECT user_id FROM chairs WHERE table_id = ?2)").bind(x.host_id, x.id).all()).results;
    const host = people.find((u) => u.id === x.host_id);
    const mins = Math.max(1, Math.round((x.starts_at - t) / 6e4));
    for (const u of people) {
      await d.prepare("INSERT INTO notes (user_id, kind, table_id, title, starts_at, at) VALUES (?, 'soon', ?, ?, ?, ?)").bind(u.id, x.id, x.title, x.starts_at, t).run();
      if (u.confirmed_at) await sendMail(env, u.email, LETTERS.reminder(origin + "/app/", { title: x.title, mins, host: u.id === x.host_id ? "" : (host && host.name) || "", mine: u.id === x.host_id }));
    }
  }
  return done;
}

/** Sends one email. Returns true when the mail service took it. */
export async function sendMail(env, to, letterOf) {
  if (!mailReady(env)) return false;
  try {
    const res = await fetch(env.MAIL_API || MAIL_API, {
      method: "POST",
      headers: { Authorization: "Bearer " + env.RESEND_API_KEY, "Content-Type": "application/json" },
      body: JSON.stringify({ from: env.MAIL_FROM || DEFAULT_FROM, to: [to], subject: letterOf.subject, html: letterOf.html, text: letterOf.text }),
    });
    if (!res.ok) console.log("mail refused", res.status, (await res.text()).slice(0, 300));
    return res.ok;
  } catch (e) { console.log("mail failed", String(e)); return false; }
}

// ---- what other members may see of a person ---------------------------------
// The picture behind a profile: one of the ready-made ones (app/bd/<name>.jpg), "none", or the member's own ("own:<version>").
export const BACKDROPS = ["deepfield", "nebula", "galaxy", "eclipse", "ringed", "blackhole", "alps", "himalaya", "sunset", "none"];
export function publicPerson(u) {
  const b = String(u.backdrop || "");
  return { id: u.id, name: u.name, city: u.city, country: u.country, topics: safeTopics(u.topics), bio: u.bio || "", photo: u.photo_v ? `/api/app/photo/${u.id}?v=${u.photo_v}` : "",
    backdrop: b.startsWith("own:") ? `/api/app/backdrop/${u.id}?v=${b.slice(4)}` : b === "none" ? "" : `/app/bd/${BACKDROPS.includes(b) ? b : "deepfield"}.jpg`,
    bd: b.startsWith("own:") ? "own" : BACKDROPS.includes(b) ? b : "deepfield" };
}
// Topics renamed or folded on 2026-12-28. Answers and tables saved before that keep the old word in the database:
// they are read under the new name, so nothing saved is lost. Old names are written in small letters here so that
// the topic patches, which look for the old names as written on the pages, leave this list alone.
const RENAMED = { "art": "Art & Design", "science": "Science & Tech", "work & tech": "Work & Money", "energy": "Science & Tech" };
export const topicName = (t) => RENAMED[String(t || "").toLowerCase()] || t;
export function safeTopics(t) {
  try { const a = typeof t === "string" ? JSON.parse(t) : t; return Array.isArray(a) ? [...new Set(a.map(topicName))].filter((x) => TOPICS.includes(x)).slice(0, 8) : []; } catch (e) { return []; }
}
