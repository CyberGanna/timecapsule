import { member, isAdmin } from "../server/account.js";

// Simple shared password for the whole site (browser asks once per session).
// Change it here, or set SITE_PASSWORD in Cloudflare Pages > Settings > Variables.
const DEFAULT_PASSWORD = "tavola-9154";

// The pages were designed as claude.ai artifacts, which wrap every page in a
// small base stylesheet. The key rule is [hidden] { display:none !important }:
// without it, pop-ups that are closed with the hidden attribute but also have
// their own display rule (for example the report dialog on Chats) show open on
// load. We add the same base styles first in <head>, so each page's own CSS
// still wins everywhere else and the site matches the artifacts.
// One more rule for phones: tapping a button twice quickly (for example the
// − and + on the tip screen, .ctr) must not zoom the page. touch-action:
// manipulation switches off double-tap zoom on anything tappable and keeps
// scrolling and pinch zoom.
const BASE_STYLE =
  '<style id="tc-artifact-base">:root{color-scheme:light}body{margin:0;padding:0;font:14px -apple-system,BlinkMacSystemFont,sans-serif;background:#fff;color:#000}img{max-width:100%}[hidden]:not([hidden=until-found i]){display:none!important}button,a,label,select,summary,[role=button],.ctr{touch-action:manipulation}</style>';

class PrependBase {
  constructor() { this.done = false; }
  element(el) {
    if (this.done) return;
    this.done = true;
    el.prepend(BASE_STYLE, { html: true });
  }
}

// The two pages that open without the password: copies of the signed-out home
// page, made to send to friends and compare (landing-share/build.py). A is the
// long page with the TimeCapsule logo, B the short page with the sitdown society
// wordmark. Every other page, including the ones they link to, still asks for
// the password.
const OPEN_PAGES = [
  "/landing/timecapsule-home", "/landing/timecapsule-home.html",
  "/landing/sitdown-home", "/landing/sitdown-home.html",
];

// The real SitDownSociety (first slice: sign-up by invitation, the members'
// page, real tables). These open without the site password: who may do what is
// decided by the person's own account (server/account.js). /places/ is the
// world list of cities that the sign-up screen searches.
const REAL = /^\/(app|api\/app|places|pictures|titles)(\/|$)/;
// What a signed-in member may open without the site password: the real video
// table and its two services. Any other page still belongs to the mock-up: a
// member who follows a link there is taken back to the members' page.
const MEMBER = /^\/(live-table\/(timecapsule-live-table-real(\.html)?|live-real\.js)|api\/video-(token|host))$/;

// Older copies of pages that the site no longer links to. An old bookmark, an
// open tab or a link in an old message can still point at them, so they send
// the visitor to the current page instead (the part after # is kept by the
// browser). The files stay in the repository because the page patches still
// read them.
const LATEST = {
  "/help/live-pages/profile": "/profile/timecapsule-profile-v2",
  "/profile/timecapsule-profile": "/profile/timecapsule-profile-v2",
  "/help/live-pages/coins": "/timecoins/timecapsule-timecoins",
  "/help/live-pages/invite": "/invite/timecapsule-invite",
  "/help/live-pages/notifications": "/notifications/notifications",
  "/help/live-pages/search": "/search/timecapsule-search",
  "/help/live-pages/table": "/table-detail/timecapsule-table",
  "/help/live-pages/world": "/world/timecapsule-world",
};

export async function onRequest({ request, env, next }) {
  const here = new URL(request.url);
  const latest = LATEST[here.pathname.replace(/\.html$/, "")];
  if (latest) return Response.redirect(here.origin + latest + here.search, 302);
  if (OPEN_PAGES.includes(here.pathname) || REAL.test(here.pathname)) {
    const page = await next();
    const res = new Response(page.body, page);
    res.headers.set("X-Robots-Tag", "noindex");
    const type = res.headers.get("Content-Type") || "";
    if (!type.includes("text/html")) return res;
    return new HTMLRewriter().on("head", new PrependBase()).transform(res);
  }
  const password = env.SITE_PASSWORD || DEFAULT_PASSWORD;
  const auth = request.headers.get("Authorization") || "";
  // After the password is typed once, a cookie remembers it for 30 days, so the
  // browser doesn't ask again (some browsers re-ask for background requests).
  const pass = await cookieValue(password);
  const cookie = request.headers.get("Cookie") || "";
  let ok = cookie.split(/;\s*/).includes("tc_site=" + pass);
  let fromHeader = false;
  if (!ok && auth.startsWith("Basic ")) {
    try {
      const [, typed] = atob(auth.slice(6)).split(/:(.*)/s);
      ok = fromHeader = typed === password;
    } catch (e) {}
  }
  // No site password, but signed in to the real SitDownSociety.
  let who = null;
  if (!ok) { try { who = await member(request, env); } catch (e) {} }
  // The owner opens every page of the mock-up with their own account: without this, once
  // the 30-day cookie ran out, their bookmarks all led to the members' page and the
  // password was never asked again.
  const owner = !ok && isAdmin(env, who);
  if (ok || owner) {
    let res = await next();
    const type = res.headers.get("Content-Type") || "";
    // The cookie is renewed on every page opened, so it lasts 30 days from the last visit.
    if (fromHeader || owner || type.includes("text/html")) {
      res = new Response(res.body, res);
      res.headers.append("Set-Cookie", "tc_site=" + pass + "; Path=/; Max-Age=2592000; HttpOnly; Secure; SameSite=Lax");
    }
    if (!type.includes("text/html")) return res;
    return new HTMLRewriter().on("head", new PrependBase()).transform(res);
  }
  if (who) {
    if (MEMBER.test(here.pathname)) {
      const res = await next();
      const type = res.headers.get("Content-Type") || "";
      if (!type.includes("text/html")) return res;
      return new HTMLRewriter().on("head", new PrependBase()).transform(new Response(res.body, res));
    }
    // The list of pages (the site's front door) still asks for the password, so someone
    // who has it and is also signed in can always get back to the mock-up.
    const door = here.pathname === "/" || here.pathname === "/index.html" || here.pathname === "/index";
    if (!door && request.headers.get("Sec-Fetch-Mode") === "navigate") return Response.redirect(here.origin + "/app/", 302);
  }
  // Only a page the visitor opens themselves asks for the password. Anything a
  // page loads in the background (the browser's own /favicon.ico request, for
  // example) is refused quietly, so the open pages never show the password box.
  const mode = request.headers.get("Sec-Fetch-Mode");
  if (mode && mode !== "navigate") return new Response("Password required", { status: 401 });
  return new Response("Password required", {
    status: 401,
    headers: { "WWW-Authenticate": 'Basic realm="TimeCapsule", charset="UTF-8"' },
  });
}

async function cookieValue(password) {
  const d = await crypto.subtle.digest("SHA-256", new TextEncoder().encode("tc-site:" + password));
  return Array.from(new Uint8Array(d)).map((b) => b.toString(16).padStart(2, "0")).join("");
}
