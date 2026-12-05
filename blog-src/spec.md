# How to write each track's two posts

For every track key you are given, write ONE file: `tracks/<key>.json` (inside this blog2 folder), valid JSON, UTF-8:

```json
{
  "key": "imurun",
  "name": "IMURUN",
  "posts": [ { ...brief post... }, { ...comparison post... } ]
}
```

Post 1 = the BRIEF (what it is, why it exists, how it works, what's inside, status and limits, what's next only if in the facts).
Post 2 = the COMPARISON with its own field (a fair side-by-side with well-known alternatives, an "at a glance" table, where it is behind, where it is different, who should pick what).

Each post object:
```json
{
  "slug": "blog-imurun",                 // brief: "blog-<key>"; comparison: "blog-<key>-vs-<short-field>" e.g. "blog-imurun-vs-ollama-lm-studio"
  "title": "IMURUN: local-first AI chat on its own C++ engine",           // ≤ 70 chars, human headline
  "seo_title": "IMURUN — local-first AI chat with its own C++ engine, FISH | Shubham Mallick",  // ≤ 75 chars incl. the "| Shubham Mallick" suffix
  "desc": "…",                          // meta description, 140–160 chars, factual, includes the main keyword
  "kicker": "ImuTechz · Local AI · 5 Dec 2026",   // short, " · " separated, ends with the date "5 Dec 2026"
  "keywords": "comma, separated, 6-10 search phrases people actually type",
  "excerpt": "One or two sentences for the blog index card (≤ 200 chars).",
  "read": "6 min read",                 // estimate at ~220 words/min of body text
  "h1a": "First line of the big headline,",    // page H1 is two short lines; keep each ≤ 34 chars
  "h1b": "second line.",
  "lede": "2–3 sentence intro under the headline (no HTML).",
  "acts": [ {"label": "Open IMURUN ↗", "href": "https://www.imutechz.in/imu", "external": true, "primary": true},
            {"label": "Source code ↗", "href": "https://github.com/shubham001312/imurun", "external": true},
            {"label": "IMURUN vs Ollama →", "href": "/blog-imurun-vs-ollama-lm-studio"} ],   // 2–3 buttons; the 2 posts of a track should link to each other
  "hero": {"src": "/assets/img/blog/imurun.webp", "alt": "descriptive alt text", "caption": "Caption. Credit line if it's a Commons photo.", "w": 1440, "h": 900},
  "body": "<p class=\"bp-lead\">…</p><h2>…</h2><p>…</p>…"
}
```

Body HTML — allowed only:
- `<p class="bp-lead">` once, first: the strongest 2–3 sentences. Then `<p>`, `<h2>` (4–7 sections), `<ul><li>`, `<strong>`, `<em>`, `<code>`, `<a href="…">` (external links get ` target="_blank" rel="noopener"`).
- Figures (use each available screenshot once across the two posts; the hero is separate and must not repeat inside the same post):
  `<figure class="bp-fig reveal"><img src="/assets/img/blog/FILE" alt="…" width="W" height="H" loading="lazy" decoding="async"/><figcaption>…</figcaption></figure>`
- Comparison table (required in post 2, optional in post 1):
  `<div class="bp-table reveal"><table><thead><tr><th scope="col"></th><th scope="col">Product</th><th scope="col">Other</th>…</tr></thead><tbody><tr><th scope="row">Row label</th><td>…</td><td>…</td></tr>…</tbody></table></div>` — 5–9 rows, max 4 product columns, short cells.
- A command: `<div class="cmd-strip reveal"><code><span class="p">❯</span>pip install imurun</code><button class="cmd-copy" data-copy="pip install imurun" type="button" data-tip="Copy">Copy</button></div>` — only for commands that appear in the facts.
- End each post with `<p class="bp-note">…</p>`: one honest note (status, limits, credit, "comparison is our own view as of Dec 2026", trademarks belong to their owners). For the comparison post include a link back to the brief, and vice versa.

Length: brief 550–850 words of body text; comparison 600–900 words. No filler, no hype words ("revolutionary", "game-changing", "cutting-edge", "seamless"), no emoji. Escape `&` as `&amp;` inside HTML text and use `&rsquo;` or a plain ' for apostrophes. JSON must parse: escape double quotes inside strings as \".

Accuracy rules (hard):
- Use only facts in facts.md for the subject. If a number isn't there, don't write one.
- Competitor facts: only general, widely known ones (as listed in facts.md for that track). Never invent their prices, user counts, or features you aren't sure of. Be fair: say where they are stronger.
- Status honesty: say when something is early, in progress, offline, a demo, or concluded.
- Commons photos are not the product: the caption must say what the photo really shows and carry the credit exactly as given.
- No personal data beyond what facts.md gives. Don't mention the author's personal email.

When done, validate every file you wrote with: `python3 -c "import json,sys; [json.load(open(f)) for f in sys.argv[1:]]; print('ok')" tracks/*.json` and fix any errors. Your final message: the list of files written and anything you could not do.
