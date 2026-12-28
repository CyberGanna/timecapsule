// A small Cloudflare Worker that only keeps time for the friends' test.
// Every five minutes it opens the reminders address of the site, which sends the
// "starts in 30 minutes" email and bell note for any table that is due.
// It holds no keys and no people's data. Set up by hand in the Cloudflare dashboard
// (steps in app/README.md, "Table reminders") with the Cron Trigger  */5 * * * *
const TICK = "https://timecapsule-9hb.pages.dev/api/app/tick";

export default {
  async scheduled(event, env, ctx) {
    ctx.waitUntil(fetch(TICK, { headers: { "User-Agent": "sitdown-reminders-timer" } }));
  },
  // opening the Worker's own address runs one look by hand and shows the answer
  async fetch() {
    const r = await fetch(TICK, { headers: { "User-Agent": "sitdown-reminders-timer" } });
    return new Response(await r.text(), { status: r.status, headers: { "Content-Type": "application/json" } });
  },
};
