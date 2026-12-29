/* node --test cloudflare/sasy.test.mjs */
import test from "node:test";
import assert from "node:assert/strict";
import { guard, live, offline, site } from "./sasy.js";

test("private things are refused, open ones are not", () => {
  for (const q of ["what is his home address", "Shubham's phone number?", "give me his aadhaar", "his salary", "when is his birthday", "his address"]) assert.match(guard(q) || "", /public pages/, q);
  for (const q of ["what is his email address", "where is he based", "is he hiring", "what is SAM Music", "how do I contact him"]) assert.equal(guard(q), null, q);
});
test("the answers without a model are up to date", () => {
  assert.match(offline("what is sam music"), /free music app for Android.*sam\.imutechz\.in/s);
  assert.match(offline("does he work at autom8x"), /Jul to Sep 2026/);
  assert.doesNotMatch(offline("what is he doing now"), /Autom8x/);
  assert.match(offline("where is he based"), /Kolkata, India/);
  assert.match(offline("what is his linkedin"), /shubham-mallick-engineer/);
  assert.match(offline("quantum gravity zebra"), /don't know.*founder@imutechz\.in/);
});
test("what the assistant knows has no old facts", () => {
  const all = JSON.stringify(site);
  assert.doesNotMatch(all, /061298378|Jul 2026 [–-] (now|present)|West Bengal, India \(works/);
  assert.match(all, /SAM Music/);
});
test("live pages: only our own addresses, kept for an hour, and no answer is no problem", async () => {
  const asked = [], page = async (u) => { asked.push(u); return new Response("<style>x{}</style><nav>menu</nav><h1>SAM</h1><script>bad()</script> now on Mars &amp; more"); };
  assert.equal(await live("hello there", page), "");
  assert.equal(await live("is sam out https://evil.example/", page, 1e9), "[https://sam.imutechz.in/]\nSAM now on Mars & more");
  await live("sam again", page, 1e9 + 1000);
  assert.deepEqual(asked, ["https://sam.imutechz.in/"]);
  assert.match(await live("sam", async () => { throw Error("away"); }, 1e9 + 4e6), /Mars/);
  assert.equal(await live("imurun", async () => new Response("no", { status: 500 }), 1e9), "");
});
