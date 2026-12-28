// After a real table: how was it, and TimeCoins for the people who made it. /api/app/rate
//
//   GET            the tables this person can still answer for ("todo"), what
//                  guests said about the tables this person hosted ("hosted"),
//                  and the TimeCoins this person has received ("received")
//   GET ?table=ID  the same entry for one table ("one"), or null
//   POST {table, word?, tips?}
//                  word: "mind" (Mind-blowing), "pleasant" (Pleasant), "not"
//                  (Not so inspiring). tips: {memberId: coins}, the whole
//                  split, replacing the one saved before.
//
// The rules of the product:
//   - the table has ended (or is long past its hour) and the person sat at it:
//     their video pass was made as host or on a chair (video-token.js);
//   - there are 7 days; after that nothing can be changed and coins not given
//     away are gone;
//   - the host does not rate their own table, but can give TimeCoins;
//   - each person has one TimeCoin per person who sat at the table, themselves
//     included, at least 2, to give to the others. Nobody can give to themselves;
//   - TimeCoins received are reputation: they are only ever counted, never spent here;
//   - the host sees how many people chose each word, never who.
import { db, json, now, member, publicPerson, topicName } from "../../../server/account.js";

const WORDS = ["mind", "pleasant", "not"];
const WEEK = 7 * 864e5;
const LASTS = 3 * 36e5; // a table nobody ended counts as over 3 hours after its start

export async function onRequest({ request, env }) {
  if (!env.DB) return json({ error: "not_configured", missing: ["DB"] }, 503);
  const method = request.method, url = new URL(request.url);
  if (method === "POST") {
    const origin = request.headers.get("Origin");
    if (origin && origin !== url.origin) return json({ error: "forbidden" }, 403);
  } else if (method !== "GET") return json({ error: "bad_method" }, 405);
  try {
    const d = await db(env);
    const me = await member(request, env);
    if (!me) return json({ error: "signed_out" }, 401);
    const t = now();
    // the tables this person sat at that are over and still inside the 7 days
    const mine = async (only) => (await d.prepare(
      "SELECT t.id, t.title, t.topic, t.host_id FROM sat s JOIN tbls t ON t.id = s.table_id WHERE s.user_id = ?3 " +
      "AND (t.ended_at IS NOT NULL OR t.starts_at < ?1) AND COALESCE(t.ended_at, t.starts_at) > ?2 " + (only ? "AND t.id = ?4 " : "") +
      "ORDER BY COALESCE(t.ended_at, t.starts_at) DESC LIMIT 10").bind(...[t - LASTS, t - WEEK, me.id].concat(only ? [only] : [])).all()).results;
    // one table as this person sees it: who else sat, the coins to give, what is saved so far
    const entry = async (x) => {
      const people = (await d.prepare("SELECT u.* FROM sat s JOIN users u ON u.id = s.user_id WHERE s.table_id = ? ORDER BY s.at").bind(x.id).all()).results;
      const word = await d.prepare("SELECT word FROM ratings WHERE table_id = ? AND user_id = ?").bind(x.id, me.id).first();
      const given = (await d.prepare("SELECT to_id, n FROM tips WHERE table_id = ? AND from_id = ?").bind(x.id, me.id).all()).results;
      return {
        id: x.id, title: x.title, topic: topicName(x.topic), host: x.host_id, mine: x.host_id === me.id,
        people: people.filter((u) => u.id !== me.id).map((u) => { const p = publicPerson(u); return { id: p.id, name: p.name, photo: p.photo }; }),
        coins: Math.max(2, people.length), word: word ? word.word : "", given: Object.fromEntries(given.map((g) => [g.to_id, g.n])),
      };
    };

    if (method === "GET") {
      const only = url.searchParams.get("table");
      if (only) { const x = (await mine(only))[0]; return json({ ok: true, one: x ? await entry(x) : null }); }
      const todo = [];
      for (const x of await mine()) {
        const e = await entry(x);
        // it stays in the list until the word is chosen (guests) and some TimeCoins are given
        if ((!e.mine && !e.word) || (e.people.length && !Object.keys(e.given).length)) todo.push(e);
      }
      const rows = (await d.prepare(
        "SELECT t.id, t.title, r.word, COUNT(*) AS n FROM tbls t JOIN ratings r ON r.table_id = t.id WHERE t.host_id = ?1 AND COALESCE(t.ended_at, t.starts_at) > ?2 " +
        "GROUP BY t.id, r.word ORDER BY COALESCE(t.ended_at, t.starts_at) DESC").bind(me.id, t - 30 * 864e5).all()).results;
      const hosted = [];
      for (const r of rows) {
        let h = hosted.find((x) => x.id === r.id);
        if (!h) hosted.push(h = { id: r.id, title: r.title, words: {} });
        h.words[r.word] = r.n;
      }
      const got = await d.prepare("SELECT COALESCE(SUM(n), 0) AS n FROM tips WHERE to_id = ?").bind(me.id).first();
      return json({ ok: true, todo, hosted, received: got.n });
    }

    let body = {};
    try { body = await request.json(); } catch (e) {}
    if (!body || typeof body !== "object") body = {};
    const x = (await mine(String(body.table || "")))[0];
    if (!x) return json({ error: "not_yet" }, 403);
    const e = await entry(x), todo = [];
    if ("word" in body) {
      if (!WORDS.includes(body.word)) return json({ error: "bad_word" }, 400);
      if (e.mine) return json({ error: "own_table" }, 403);
      todo.push(d.prepare("INSERT INTO ratings (table_id, user_id, word, at) VALUES (?, ?, ?, ?) ON CONFLICT (table_id, user_id) DO UPDATE SET word = excluded.word, at = excluded.at").bind(x.id, me.id, body.word, t));
    }
    if ("tips" in body) {
      const tips = body.tips && typeof body.tips === "object" ? body.tips : {};
      const ids = e.people.map((p) => p.id);
      let sum = 0;
      const rows = [];
      for (const [to, v] of Object.entries(tips)) {
        const n = Number(v);
        if (!ids.includes(to) || !Number.isInteger(n) || n < 0) return json({ error: "bad_tips" }, 400);
        sum += n;
        if (n) rows.push([to, n]);
      }
      if (sum > e.coins) return json({ error: "too_many", coins: e.coins }, 400);
      todo.push(d.prepare("DELETE FROM tips WHERE table_id = ? AND from_id = ?").bind(x.id, me.id));
      for (const [to, n] of rows) todo.push(d.prepare("INSERT INTO tips (table_id, from_id, to_id, n, at) VALUES (?, ?, ?, ?, ?)").bind(x.id, me.id, to, n, t));
    }
    if (todo.length) await d.batch(todo);
    return json({ ok: true });
  } catch (e) {
    console.log("rate error", String(e && e.stack || e));
    return json({ error: "server" }, 500);
  }
}
