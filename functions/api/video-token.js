// Video token service for the Live Table test page (video-test/).
//
// The browser asks this endpoint for a short-lived pass to one LiveKit room.
// The pass says who the person is and what they may do:
//   host    - camera and microphone, sees written questions from listeners
//   chair   - camera and microphone (the table has a limited number of chairs)
//   listen  - hears and sees the table, cannot send camera or microphone,
//             can send the host a written question
//
// Secrets are NEVER in this repository. Set them in Cloudflare Pages >
// Settings > Variables and Secrets (as encrypted secrets):
//   LIVEKIT_URL         e.g. wss://your-project.livekit.cloud
//   LIVEKIT_API_KEY     from the LiveKit Cloud project (Settings > Keys)
//   LIVEKIT_API_SECRET  from the same place
//   LIVEKIT_MAX_CHAIRS  optional, default 8 (host + chairs together)
//
// The whole site is behind the shared password in functions/_middleware.js,
// so only people who can open the site can ask for a pass.
//
// Someone signed in to the real SitDownSociety (server/account.js) sits down
// under their account: the name comes from the account, not from what the
// browser sends; the email has to be confirmed; the table has to be one from
// the members' page; and only that table's host may take the Host seat. Their
// pass also carries their id and photo address ("uid", "photo" next to "role").

import { member, db, isAdmin, publicPerson } from "../../server/account.js";

const ROLES = ["host", "chair", "listen"];
const PASS_MINUTES = 6 * 60; // a pass works for 6 hours

export async function onRequestPost({ request, env }) {
  const url = env.LIVEKIT_URL, key = env.LIVEKIT_API_KEY, secret = env.LIVEKIT_API_SECRET;
  const missing = ["LIVEKIT_URL", "LIVEKIT_API_KEY", "LIVEKIT_API_SECRET"].filter((n) => !env[n]);
  if (missing.length) return json({ error: "not_configured", missing }, 503);
  if (!/^wss?:\/\/[^\s/]+/.test(url)) return json({ error: "wrong_url" }, 503);

  let body;
  try { body = await request.json(); } catch (e) { return json({ error: "bad_request" }, 400); }

  const room = String(body.table || "").toLowerCase();
  let name = String(body.name || "").trim().replace(/\s+/g, " ").slice(0, 40);
  const role = String(body.role || "");

  // a signed-in member
  let who = null, extra = {}, seatOf = null;
  try { who = await member(request, env); } catch (e) {}
  if (who) {
    if (!who.confirmed_at) return json({ error: "confirm_email" }, 403);
    if (!who.name) return json({ error: "bad_name" }, 400);
    const d = await db(env);
    const table = await d.prepare("SELECT host_id, ended_at FROM tbls WHERE id = ?").bind(room).first();
    const owner = isAdmin(env, who);
    if (table ? table.ended_at : !owner) return json({ error: "no_table" }, 404);
    if (role === "host" && table && table.host_id !== who.id && !owner) return json({ error: "not_host" }, 403);
    name = who.name;
    // remembered, so that this person can rate the table afterwards (functions/api/app/rate.js)
    if (table && role !== "listen") seatOf = () => d.prepare("INSERT OR IGNORE INTO sat (table_id, user_id, at) VALUES (?, ?, ?)").bind(room, who.id, Date.now()).run();
    extra = { uid: who.id, photo: publicPerson(who).photo };
  }
  if (!/^[a-z0-9][a-z0-9-]{0,47}$/.test(room)) return json({ error: "bad_table" }, 400);
  if (!name) return json({ error: "bad_name" }, 400);
  if (!ROLES.includes(role)) return json({ error: "bad_role" }, 400);

  // Asking LiveKit who is at the table also checks that the keys work.
  let people;
  try { people = await listParticipants(url, key, secret, room); }
  catch (e) { return json({ error: e.message === "wrong_keys" ? "wrong_keys" : "wrong_url" }, 503); }

  const seated = role !== "listen";
  if (seated) {
    const max = parseInt(env.LIVEKIT_MAX_CHAIRS || "8", 10) || 8;
    const roles = people.map((p) => { try { return JSON.parse(p.metadata || "{}").role; } catch (e) { return ""; } });
    if (role === "host" && roles.includes("host")) return json({ error: "host_taken" }, 409);
    if (roles.filter((r) => r === "host" || r === "chair").length >= max) return json({ error: "table_full", max }, 409);
  }

  // a member has one seat: sitting down on a second device takes them off the first
  if (seatOf) { try { await seatOf(); } catch (e) {} }
  const identity = role + "-" + (who ? "m" + who.id : crypto.randomUUID().slice(0, 8));
  const now = Math.floor(Date.now() / 1000);
  const token = await sign({
    iss: key,
    sub: identity,
    name,
    nbf: now - 10,
    exp: now + PASS_MINUTES * 60,
    metadata: JSON.stringify({ role, ...extra }),
    video: {
      room,
      roomJoin: true,
      canSubscribe: true,
      canPublish: seated,
      canPublishSources: seated ? ["camera", "microphone"] : [],
      canPublishData: true, // listeners use it for written questions
      canUpdateOwnMetadata: false,
    },
  }, secret);

  return json({ url, token, identity, role, room });
}

// GET /api/video-token says whether the keys are in place and work,
// without giving out a pass. Open it in the browser to check the setup.
export async function onRequestGet({ env }) {
  const missing = ["LIVEKIT_URL", "LIVEKIT_API_KEY", "LIVEKIT_API_SECRET"].filter((n) => !env[n]);
  if (missing.length) return json({ ok: false, problem: "missing", missing }, 503);
  try { await listParticipants(env.LIVEKIT_URL, env.LIVEKIT_API_KEY, env.LIVEKIT_API_SECRET, "setup-check"); }
  catch (e) { return json({ ok: false, problem: e.message === "wrong_keys" ? "LIVEKIT_API_KEY or LIVEKIT_API_SECRET is wrong" : "LIVEKIT_URL can't be reached" }, 503); }
  return json({ ok: true, url: env.LIVEKIT_URL });
}

// --- LiveKit room service: who is already at the table ---------------------
async function listParticipants(wsUrl, key, secret, room) {
  const now = Math.floor(Date.now() / 1000);
  const admin = await sign({ iss: key, sub: "token-service", nbf: now - 10, exp: now + 60, video: { room, roomAdmin: true } }, secret);
  const http = wsUrl.replace(/^ws/, "http").replace(/\/$/, "");
  const res = await fetch(http + "/twirp/livekit.RoomService/ListParticipants", {
    method: "POST",
    headers: { Authorization: "Bearer " + admin, "Content-Type": "application/json" },
    body: JSON.stringify({ room }),
  });
  if (res.status === 401 || res.status === 403) throw new Error("wrong_keys");
  if (!res.ok) return []; // room not started yet
  const data = await res.json();
  return data.participants || [];
}

// --- HS256 JSON Web Token, signed with the Web Crypto API -------------------
async function sign(payload, secret) {
  const enc = new TextEncoder();
  const part = (obj) => b64url(enc.encode(JSON.stringify(obj)));
  const head = part({ alg: "HS256", typ: "JWT" }) + "." + part(payload);
  const k = await crypto.subtle.importKey("raw", enc.encode(secret), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const sig = new Uint8Array(await crypto.subtle.sign("HMAC", k, enc.encode(head)));
  return head + "." + b64url(sig);
}

function b64url(bytes) {
  let s = "";
  for (const b of bytes) s += String.fromCharCode(b);
  return btoa(s).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
}

function json(obj, status = 200) {
  return new Response(JSON.stringify(obj), {
    status,
    headers: { "Content-Type": "application/json", "Cache-Control": "no-store" },
  });
}
