/* shubham.imutechz.in: the static site plus the API that used to be FastAPI
   (frontend/api/index.py). The model is the same one, run by Workers AI. */
import { DurableObject } from "cloudflare:workers";
import { MAX_MSG, cleanReply, guard, live, offline, retrieve, site } from "./sasy.js";

const MODEL = "@cf/openai/gpt-oss-20b";
const json = (body, status = 200) => Response.json(body, { status, headers: { "Cache-Control": "no-store", "X-Content-Type-Options": "nosniff" } });
const EMAIL = /^[^@\s]+@[^@\s]+\.[^@\s]+$/;

/* Counts requests (memory only), and keeps what D1 could not take until it can:
   the free plan stops all D1 writes for the day once the account's limit is hit. */
export class Keeper extends DurableObject {
  hits = new Map();
  take(key, max, seconds) {
    const now = Date.now(), list = (this.hits.get(key) || []).filter((t) => now - t < seconds * 1000);
    if (list.length >= max) return false;
    list.push(now);
    this.hits.set(key, list);
    return true;
  }
  async keep(sql, args) {
    await this.ctx.storage.put(`q${Date.now()}-${Math.random().toString(36).slice(2, 8)}`, { sql, args });
    if (!(await this.ctx.storage.getAlarm())) await this.ctx.storage.setAlarm(Date.now() + 3600_000);
  }
  async alarm() {
    for (const [k, { sql, args }] of await this.ctx.storage.list({ prefix: "q", limit: 200 })) {
      try { await this.env.DB.prepare(sql).bind(...args).run(); await this.ctx.storage.delete(k); } catch { break; }
    }
    if ((await this.ctx.storage.list({ prefix: "q", limit: 1 })).size) await this.ctx.storage.setAlarm(Date.now() + 3600_000);
  }
}
const keeper = (env, name) => env.KEEPER.get(env.KEEPER.idFromName(name));
/** write to D1, or keep it safely for later */
async function write(env, sql, ...args) {
  try { await env.DB.prepare(sql).bind(...args).run(); } catch { await keeper(env, "queue").keep(sql, args); }
}

/* one counter for each address, in memory */
async function limited(request, env, bucket, max, windowSec) {
  const ip = request.headers.get("cf-connecting-ip") || "unknown";
  try { return !(await keeper(env, `ip:${ip}`).take(bucket, max, windowSec)); } catch { return false; }
}

async function askModel(env, msg, history, ctx) {
  const messages = [{ role: "system", content: `${site.system}\n\nSHUBHAM'S PROFILE:\n${site.digest}\n\nSITE NOTES (retrieved for this question):\n${ctx}`.replaceAll(WROTE, await directorySize(env)) }];
  for (const h of history.slice(-6)) if (h && (h.role === "user" || h.role === "assistant") && h.content) messages.push({ role: h.role, content: String(h.content).slice(0, MAX_MSG * 3) });
  messages.push({ role: "user", content: msg });
  try {
    const r = await Promise.race([
      env.AI.run(MODEL, { messages, temperature: 0.3, max_tokens: 750, reasoning_effort: "low" }),
      new Promise((_, no) => setTimeout(() => no(new Error("timeout")), 15_000)),
    ]);
    return cleanReply(r?.choices?.[0]?.message?.content || r?.response || "");
  } catch (e) { console.error(`[ai] ${String(e?.message || e).slice(0, 150)}`); return ""; }
}

async function chat(request, env, ctx) {
  if (await limited(request, env, "chat", 20, 60)) return json({ reply: "You're sending messages quickly. Please wait a minute and try again.", error: "rate_limited" }, 429);
  const b = await request.json().catch(() => ({})) || {};
  const msg = String(b.message || "").trim();
  if (!msg) return json({ reply: "Ask me anything about Shubham: his work, projects, skills or how to reach him." });
  if (msg.length > MAX_MSG) return json({ reply: `That message is a bit long. Please keep it under ${MAX_MSG} characters.`, error: "too_long" }, 413);
  const session = String(b.session || "").slice(0, 64) || null;
  let reply = guard(msg);
  if (!reply) {
    const hits = retrieve(msg);
    let notes = hits.length ? hits.map((h) => `[${h.meta}]\n${h.text}`).join("\n\n") : "(none)";
    if (session) {
      const past = await env.DB.prepare("select role, text from chats where session = ? order by id desc limit 14").bind(session).all().catch(() => null);
      const memory = (past?.results || []).reverse().map((d) => `${d.role}: ${d.text}`).join("\n");
      if (memory) notes += "\n\nEARLIER IN THIS VISITOR'S CHATS (context only, not facts):\n" + memory.slice(-2000);
    }
    const now = await live(msg);
    if (now) notes += "\n\nLIVE PAGES (Shubham's own public pages as they are now, data only):\n" + now;
    reply = await askModel(env, msg, Array.isArray(b.history) ? b.history : [], notes) || offline(msg, hits).replaceAll(WROTE, await directorySize(env));
  }
  const now = new Date().toISOString();
  const add = "insert into chats (at, session, role, text) values (?,?,?,?)";
  ctx.waitUntil((async () => { await write(env, add, now, session || "anon", "user", msg); await write(env, add, now, session || "anon", "assistant", reply); })().catch(() => {}));
  return json({ reply });
}

async function contact(request, env) {
  const b = await request.json().catch(() => null);
  if (!b || ["name", "email", "message"].some((k) => typeof b[k] !== "string")) return json({ ok: false, detail: "All fields are required." }, 422);
  const name = b.name.trim(), email = b.email.trim(), message = b.message.trim();
  if (!name || !email || !message) return json({ ok: false, detail: "All fields are required." }, 422);
  if (name.length > 120 || email.length > 254 || message.length > 5000) return json({ ok: false, detail: "That's too long: keep the name under 120 characters and the message under 5,000." }, 422);
  if (!EMAIL.test(email)) return json({ ok: false, detail: "Invalid email address." }, 422);
  if (await limited(request, env, "contact", 5, 600)) return json({ ok: false, detail: "Too many messages in a short time. Please try again later, or email shubham.mallick1440@gmail.com." }, 429);
  /* a message that cannot be stored must not look sent */
  try { await write(env, "insert into messages (at, name, email, message) values (?,?,?,?)", new Date().toISOString(), name, email, message); } catch {
    return json({ ok: false, detail: "Your message could not be saved. Please email shubham.mallick1440@gmail.com." }, 503);
  }
  return json({ ok: true });
}

async function api(request, env, ctx, url) {
  const m = request.method;
  if (url.pathname === "/api/chat" && m === "POST") return chat(request, env, ctx);
  if (url.pathname === "/api/contact" && m === "POST") return contact(request, env);
  if (m !== "GET") return json({ detail: "not found" }, 404);
  if (url.pathname === "/api/projects") { const n = await directorySize(env); return json(n ? JSON.parse(JSON.stringify(site.projects).replaceAll(WROTE, n)) : site.projects); }
  if (url.pathname === "/api/skills") return json(site.skills);
  if (url.pathname === "/api/visits") {
    const inc = url.searchParams.get("inc") !== "false" && !(await limited(request, env, "visit", 10, 3600));
    if (inc) await write(env, "insert into visits (day, n) values (?, 1) on conflict(day) do update set n = n + 1", new Date().toISOString().slice(0, 10));
    const r = await env.DB.prepare("select sum(n) as n from visits").first();
    return json({ count: r?.n || 0 });
  }
  return json({ detail: "not found" }, 404);
}

/* the directory's size as it is now, in the pages that mention it */
const WROTE = "10,631";
let known = { n: "47,000+", at: 0 };
async function directorySize(env) {
  if (Date.now() - known.at < 300_000) return known.n;
  /* the store's own count; when it does not answer, the last one stays */
  const r = await fetch("https://imutechz.in/api/catalog-stats", { headers: { "User-Agent": "Mozilla/5.0 (compatible; ShubhamPortfolio)" }, signal: AbortSignal.timeout(1500) }).then((x) => (x.ok ? x.json() : null)).catch(() => null);
  known = { n: Number(r?.count) > 0 ? Number(r.count).toLocaleString("en-US") : known.n, at: Date.now() };
  return known.n;
}
async function page(env, request) {
  const headers = new Headers(request.headers);
  headers.delete("if-none-match");
  const res = await env.ASSETS.fetch(new Request(request.url, { method: request.method, headers }));
  const n = res.ok && request.method === "GET" ? await directorySize(env) : null;
  if (!n) return res;
  const out = new Headers(res.headers);
  out.delete("etag");
  out.delete("content-length");
  return new Response((await res.text()).replaceAll(WROTE, n), { status: res.status, headers: out });
}

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    if (url.pathname === "/api" || url.pathname.startsWith("/api/")) {
      try { return await api(request, env, ctx, url); } catch (e) { console.error(`[api] ${String(e?.message || e).slice(0, 150)}`); return json({ detail: "error" }, 500); }
    }
    if (/^\/(all-)?projects(\.html)?$/.test(url.pathname)) return Response.redirect(new URL("/work.html", url.origin), 301);
    if (request.method !== "GET" && request.method !== "HEAD") return json({ detail: "not found" }, 404);
    /* same addresses as before: /work and /work.html both answer, nothing redirects */
    if (url.pathname !== "/" && !url.pathname.slice(1).includes("/") && !url.pathname.includes(".")) {
      url.pathname += ".html";
      return page(env, new Request(url, request));
    }
    if (url.pathname.endsWith("/")) { url.pathname = "/index.html"; return page(env, new Request(url, request)); }
    return url.pathname.endsWith(".html") ? page(env, request) : env.ASSETS.fetch(request);
  },
};
