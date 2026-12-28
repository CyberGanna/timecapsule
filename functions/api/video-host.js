// Host controls for a real table: end the table, mute someone, turn someone's
// camera off, remove someone.
//
// POST /api/video-host  { action: "end" | "mute" | "camoff" | "remove", identity? }
// Header: X-Video-Pass: <the host's own pass from /api/video-token>
//
// The pass is checked here (signature, not expired, role "host"), so only the
// person who sat down as Host of that table can use these controls. The same
// Cloudflare secrets as video-token.js are used.
//
// When the host ends a table that is in the database of the real
// SitDownSociety, the table is marked as ended there, so that the people who
// sat at it can rate it (functions/api/app/rate.js).

import { db } from "../../server/account.js";

export async function onRequestPost({ request, env }) {
  const url = env.LIVEKIT_URL, key = env.LIVEKIT_API_KEY, secret = env.LIVEKIT_API_SECRET;
  if (!url || !key || !secret) return json({ error: "not_configured" }, 503);

  // The pass comes in its own header: the Authorization header belongs to the
  // site password, and replacing it made browsers ask for the password again.
  const claims = await verify(request.headers.get("X-Video-Pass") || "", secret);
  if (!claims || claims.iss !== key) return json({ error: "not_allowed" }, 403);
  let role = "";
  try { role = JSON.parse(claims.metadata || "{}").role; } catch (e) {}
  const room = claims.video && claims.video.room;
  if (role !== "host" || !room) return json({ error: "not_allowed" }, 403);

  let body;
  try { body = await request.json(); } catch (e) { return json({ error: "bad_request" }, 400); }
  const action = String(body.action || "");
  const identity = String(body.identity || "");
  if (identity === claims.sub) return json({ error: "bad_request" }, 400);

  const call = async (method, payload) => {
    const now = Math.floor(Date.now() / 1000);
    const admin = await sign({ iss: key, sub: "host-controls", nbf: now - 10, exp: now + 60, video: { room, roomAdmin: true, roomCreate: true } }, secret);
    const res = await fetch(url.replace(/^ws/, "http").replace(/\/$/, "") + "/twirp/livekit.RoomService/" + method, {
      method: "POST",
      headers: { Authorization: "Bearer " + admin, "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    if (!res.ok) throw new Error(method + " " + res.status);
    return res.json();
  };

  try {
    if (action === "end") {
      try { const d = await db(env); if (d) await d.prepare("UPDATE tbls SET ended_at = ? WHERE id = ? AND ended_at IS NULL").bind(Date.now(), room).run(); } catch (e) {}
      await call("DeleteRoom", { room });
    } else if (action === "remove" && identity) {
      await call("RemoveParticipant", { room, identity });
    } else if (action === "mute" && identity) {
      const p = await call("GetParticipant", { room, identity });
      for (const t of p.tracks || []) {
        if (t.type === "AUDIO" || t.source === "MICROPHONE") {
          await call("MutePublishedTrack", { room, identity, track_sid: t.sid, muted: true });
        }
      }
    } else if (action === "camoff" && identity) {
      // The host can turn a camera off, never on: only that person can start it again.
      const p = await call("GetParticipant", { room, identity });
      for (const t of p.tracks || []) {
        if (t.source === "CAMERA" || (t.type === "VIDEO" && t.source !== "SCREEN_SHARE")) {
          await call("MutePublishedTrack", { room, identity, track_sid: t.sid, muted: true });
        }
      }
    } else {
      return json({ error: "bad_request" }, 400);
    }
  } catch (e) {
    return json({ error: "livekit_failed", detail: String(e.message || e) }, 502);
  }
  return json({ ok: true });
}

// --- HS256 JSON Web Token -------------------------------------------------
async function hmac(secret, data) {
  const enc = new TextEncoder();
  const k = await crypto.subtle.importKey("raw", enc.encode(secret), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  return new Uint8Array(await crypto.subtle.sign("HMAC", k, enc.encode(data)));
}

async function sign(payload, secret) {
  const part = (obj) => b64url(new TextEncoder().encode(JSON.stringify(obj)));
  const head = part({ alg: "HS256", typ: "JWT" }) + "." + part(payload);
  return head + "." + b64url(await hmac(secret, head));
}

async function verify(token, secret) {
  const parts = String(token).split(".");
  if (parts.length !== 3) return null;
  const expected = b64url(await hmac(secret, parts[0] + "." + parts[1]));
  if (expected.length !== parts[2].length) return null;
  let diff = 0;
  for (let i = 0; i < expected.length; i++) diff |= expected.charCodeAt(i) ^ parts[2].charCodeAt(i);
  if (diff) return null;
  let claims;
  try { claims = JSON.parse(atob(parts[1].replace(/-/g, "+").replace(/_/g, "/"))); } catch (e) { return null; }
  const now = Math.floor(Date.now() / 1000);
  if (!claims.exp || claims.exp < now) return null;
  return claims;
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
