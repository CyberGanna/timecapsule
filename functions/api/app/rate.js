// Rating a real table afterwards. /api/app/rate
//
//   GET   the tables this person can still rate ("torate"), and what guests
//         said about the tables this person hosted ("hosted")
//   POST  {table, word}   word: "mind" (Mind-blowing), "pleasant" (Pleasant),
//         "not" (Not so inspiring). Tapping another word changes the answer.
//
// The rules of the product: the table has ended; the person sat at it (their
// video pass was made as host or on a chair, see video-token.js); the host does
// not rate their own table; there are 7 days to do it. One answer per person.
// Only the counts are shown to the host, never who said what.
import { db, json, now, member } from "../../../server/account.js";

const WORDS = ["mind", "pleasant", "not"];
const WEEK = 7 * 864e5;
const LASTS = 3 * 36e5; // a table nobody ended counts as over 3 hours after its start

export async function onRequest({ request, env }) {
  if (!env.DB) return json({ error: "not_configured", missing: ["DB"] }, 503);
  const method = request.method;
  if (method === "POST") {
    const origin = request.headers.get("Origin");
    if (origin && origin !== new URL(request.url).origin) return json({ error: "forbidden" }, 403);
  } else if (method !== "GET") return json({ error: "bad_method" }, 405);
  try {
    const d = await db(env);
    const me = await member(request, env);
    if (!me) return json({ error: "signed_out" }, 401);
    const t = now();
    // over: ended by the host, or long past its hour; and still inside the 7 days
    const OVER = "(t.ended_at IS NOT NULL OR t.starts_at < ?1) AND COALESCE(t.ended_at, t.starts_at) > ?2";

    if (method === "GET") {
      const torate = (await d.prepare(
        "SELECT t.id, t.title, t.topic, u.name AS host FROM sat s JOIN tbls t ON t.id = s.table_id LEFT JOIN users u ON u.id = t.host_id " +
        "WHERE s.user_id = ?3 AND t.host_id != ?3 AND " + OVER +
        " AND NOT EXISTS (SELECT 1 FROM ratings r WHERE r.table_id = t.id AND r.user_id = ?3) ORDER BY COALESCE(t.ended_at, t.starts_at) DESC LIMIT 10").bind(t - LASTS, t - WEEK, me.id).all()).results;
      const rows = (await d.prepare(
        "SELECT t.id, t.title, r.word, COUNT(*) AS n FROM tbls t JOIN ratings r ON r.table_id = t.id WHERE t.host_id = ?1 AND COALESCE(t.ended_at, t.starts_at) > ?2 " +
        "GROUP BY t.id, r.word ORDER BY COALESCE(t.ended_at, t.starts_at) DESC").bind(me.id, t - 30 * 864e5).all()).results;
      const hosted = [];
      for (const r of rows) {
        let h = hosted.find((x) => x.id === r.id);
        if (!h) hosted.push(h = { id: r.id, title: r.title, words: {} });
        h.words[r.word] = r.n;
      }
      return json({ ok: true, torate, hosted });
    }

    let body = {};
    try { body = await request.json(); } catch (e) {}
    const word = String(body && body.word || ""), id = String(body && body.table || "");
    if (!WORDS.includes(word)) return json({ error: "bad_word" }, 400);
    const ok = await d.prepare(
      "SELECT t.id, t.host_id FROM sat s JOIN tbls t ON t.id = s.table_id WHERE s.user_id = ?3 AND t.id = ?4 AND " + OVER).bind(t - LASTS, t - WEEK, me.id, id).first();
    if (!ok) return json({ error: "not_yet" }, 403);
    if (ok.host_id === me.id) return json({ error: "own_table" }, 403);
    await d.prepare("INSERT INTO ratings (table_id, user_id, word, at) VALUES (?, ?, ?, ?) ON CONFLICT (table_id, user_id) DO UPDATE SET word = excluded.word, at = excluded.at").bind(id, me.id, word, t).run();
    return json({ ok: true, word });
  } catch (e) {
    console.log("rate error", String(e && e.stack || e));
    return json({ error: "server" }, 500);
  }
}
