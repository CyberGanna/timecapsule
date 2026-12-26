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

// One more open page, on one preview address only: the signed-out home page of
// the claude-swipe-tip-right-17981 preview. The address is checked as well as
// the path, so the same page on the main site still asks for the password.
const OPEN_PREVIEW_HOST = "claude-swipe-tip-right-17981.timecapsule-9hb.pages.dev";
const OPEN_PREVIEW_PAGES = ["/landing/timecapsule-landing", "/landing/timecapsule-landing.html"];

export async function onRequest({ request, env, next }) {
  const url = new URL(request.url);
  if (OPEN_PAGES.includes(url.pathname) ||
      (url.hostname === OPEN_PREVIEW_HOST && OPEN_PREVIEW_PAGES.includes(url.pathname))) {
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
  if (ok) {
    let res = await next();
    if (fromHeader) {
      res = new Response(res.body, res);
      res.headers.append("Set-Cookie", "tc_site=" + pass + "; Path=/; Max-Age=2592000; HttpOnly; Secure; SameSite=Lax");
    }
    const type = res.headers.get("Content-Type") || "";
    if (!type.includes("text/html")) return res;
    return new HTMLRewriter().on("head", new PrependBase()).transform(res);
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
