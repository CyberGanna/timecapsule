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

export const TOPICS = ["Philosophy", "Religion", "Home", "Craft", "Energy", "Travel", "Science", "History", "Society", "Wellbeing", "Books & Films", "Work & Tech", "Languages", "Art", "Music"];

const SCHEMA = [
  `CREATE TABLE IF NOT EXISTS users (
     id TEXT PRIMARY KEY, email TEXT NOT NULL UNIQUE, name TEXT NOT NULL DEFAULT '',
     city TEXT NOT NULL DEFAULT '', country TEXT NOT NULL DEFAULT '', lat REAL, lng REAL,
     topics TEXT NOT NULL DEFAULT '[]', bio TEXT NOT NULL DEFAULT '', photo_v INTEGER NOT NULL DEFAULT 0, coins INTEGER NOT NULL DEFAULT 5,
     invite TEXT, created_at INTEGER NOT NULL, confirmed_at INTEGER, onboarded_at INTEGER)`,
  `CREATE TABLE IF NOT EXISTS photos (user_id TEXT PRIMARY KEY, data TEXT NOT NULL)`,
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
  `CREATE INDEX IF NOT EXISTS mail_log_at ON mail_log (at)`,
  `CREATE INDEX IF NOT EXISTS sessions_user ON sessions (user_id)`,
];

// Columns added after the first people signed up: a database made earlier gets them here.
const LATER = { users: { bio: "TEXT NOT NULL DEFAULT ''" } };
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

function letter({ title, lines, button, url, foot }) {
  const text = [title, "", ...lines, "", button + ": " + url, "", foot, "", "SitDownSociety"].join("\n");
  const html = `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="color-scheme" content="dark light"><title>${esc(title)}</title></head>
<body style="margin:0;padding:0;background:#1B2144;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#1B2144;"><tr><td align="center" style="padding:32px 16px;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:480px;font-family:Helvetica,Arial,sans-serif;color:#EEF1FF;">
<tr><td style="padding:0 0 28px;font-size:20px;letter-spacing:-.4px;color:#EEF1FF;"><b style="font-weight:600;">sitdown</b> <span style="font-weight:300;color:#C9CEEA;">society</span></td></tr>
<tr><td style="padding:28px 28px 30px;background:#20264A;border-radius:16px;">
<h1 style="margin:0 0 14px;font-size:24px;line-height:1.25;font-weight:500;color:#EEF1FF;">${esc(title)}</h1>
${lines.map((l) => `<p style="margin:0 0 12px;font-size:16px;line-height:1.55;color:#C9CEEA;">${esc(l)}</p>`).join("")}
<table role="presentation" cellpadding="0" cellspacing="0" style="margin:22px 0 4px;"><tr><td style="border-radius:12px;background:#17C3C8;">
<a href="${esc(url)}" style="display:inline-block;padding:15px 26px;font-size:16px;font-weight:bold;color:#0E1430;text-decoration:none;">${esc(button)}</a></td></tr></table>
</td></tr>
<tr><td style="padding:20px 4px 0;font-size:13px;line-height:1.55;color:#A9B0D6;">${esc(foot)}</td></tr>
</table></td></tr></table></body></html>`;
  return { text, html };
}

export const LETTERS = {
  confirm: (url) => ({ subject: "Confirm your email", ...letter({
    title: "Confirm your email",
    lines: ["One tap and your chair is ready."],
    button: "Confirm my email", url,
    foot: "The link works once, for 24 hours. If you didn't sign up for SitDownSociety, ignore this email." }) }),
  signin: (url) => ({ subject: "Your link to sign in", ...letter({
    title: "Welcome back",
    lines: ["Open the link to sign in."],
    button: "Sign in", url,
    foot: "The link works once, for 24 hours. If you didn't ask for it, ignore this email." }) }),
  invite: (url, from) => ({ subject: (from || "A friend") + " invited you to SitDownSociety", ...letter({
    title: (from || "A friend") + " invited you to SitDownSociety",
    lines: ["SitDownSociety is a place of small tables: a few people, one question, an hour on video.", "It is opening to a few friends first. Setting up takes about a minute."],
    button: "Pull up a chair", url,
    foot: "This invitation is for you. If you'd rather not join, ignore this email and nothing happens." }) }),
};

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
export function publicPerson(u) {
  return { id: u.id, name: u.name, city: u.city, country: u.country, topics: safeTopics(u.topics), bio: u.bio || "", photo: u.photo_v ? `/api/app/photo/${u.id}?v=${u.photo_v}` : "" };
}
export function safeTopics(t) {
  try { const a = typeof t === "string" ? JSON.parse(t) : t; return Array.isArray(a) ? a.filter((x) => TOPICS.includes(x)).slice(0, 5) : []; } catch (e) { return []; }
}
