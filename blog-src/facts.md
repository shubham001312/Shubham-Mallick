# Fact sheet for the blog on shubham.imutechz.in (Shubham Mallick's portfolio)

Use ONLY these facts. If a fact is not here, do not state it. Never invent numbers, dates, users, clients, reviews, revenue, awards or quotes. Comparison facts about other products must be general and fair; where unsure, describe them at a high level. Today is 5 December 2026.

About the author: Shubham Mallick — B.Tech CSE (AI) student at MAKAUT (2025–2029), West Bengal; founder of ImuTechz (an open-source research & development organisation, Oct 2026 – now; never call it a studio, agency, startup or company); AI Developer intern at Potion Labs AI Technologies, Kolkata (on-site, Oct 2026 – now); AI intern at Autom8x / SWOT Management (US, remote, Jul–Sep 2026, finished). He was Founder & MD of Hosteler India, Aug–Oct 2026 (concluded). Don't call him an expert.

Voice: ImuTechz products → "we" (ImuTechz). Personal projects → "I" (Shubham). Plain, warm, specific English. Short paragraphs. Honest about limits and status.

Images: all under /assets/img/blog/. Screenshots are 1440x900 unless stated.

---------------------------------------------------------------------
## 1. IMURUN  (key: imurun) — ImuTechz flagship
Facts:
- Local-first AI chat with its own inference engine. "One process, no cloud": a C++ engine (FISH) runs GGUF models on the CPU, a Python server hosts sessions, tools and connectors, and a vanilla-JS "Liquid Paper" UI opens in a native window (pywebview) or the browser. Windows, macOS, Linux. MIT licence. Version v0.3.4. Docs: 23 guides at imutechz.in/imu/docs. Repo: github.com/shubham001312/imurun (185 commits at last check).
- Install: `pip install imurun` then `imurun`; or `npx imurun` (thin launcher). Needs Python 3.11–3.14 (3.12 recommended). Flags: --window, --browser, --port N, --model path.gguf, --get-engine. Data in ~/.imurun.
- FISH: memory-maps a GGUF, keeps weights quantised, quantises activations to int8 once per matmul, AVX2 integer dot products with a scalar fallback, KV prefix cache, prefetches the next layer's pages when a model is larger than free RAM. "No llama.cpp underneath: every kernel, the tokenizer and the planner are ours." Architectures: llama (incl. Mistral, DeepSeek distills, Mixtral MoE), qwen2/qwen3 (+MoE), Qwen3.5 hybrid, phi3, gemma2 — "6 architecture families". Site benchmark: int8 kernel 2.1× vs the f32 path per Q4_K row (Ryzen 7 7435HS, Llama-3.2-1B Q4_K_M) — it's the site's own measurement.
- GPU: Vulkan backend runs whole layers in VRAM where they fit, tested on NVIDIA only; GPU offload for NVIDIA/AMD/Intel is "in progress". Mac build is CPU-only.
- Tools the model calls in a turn loop; every write action shows an approval card first. Skills and sub-agents. Web search with no API key (model writes the queries; only cleaned, ranked passages with numbered sources reach it). Eight connectors: Gmail, GitHub, Slack, Vercel, Render, Cloudflare, Supabase, Canva; OAuth tokens in the OS keychain; plus any MCP server. Local voice: Whisper (speech-to-text) and Piper (text-to-speech). Opt-in on-device tuning (experimental, off by default): thumbs-up and corrections become a dataset, a LoRA is trained on the machine, checked against the original, new GGUF offered.
- Security: loopback-only bind, per-run bearer token, 1 MB body cap, Host-header check, strict CSP.
- R&D tracks on imutechz.in: FISH engine (shipped), GPU offload (in progress), agent loop (shipped), web research (shipped), on-device tuning (experimental).
- A 2-minute film exists: youtu.be/bDLHWa3ybqI.
Images: imurun.webp (IMURUN page, dark), imurun-docs.webp (docs page, light).
Comparison field — running LLMs locally:
- Ollama: very popular way to run open models locally (and now in the cloud); CLI + API first; built on llama.cpp-family tech historically (say "builds on the GGML/llama.cpp ecosystem" only loosely, or avoid engine claims). Open source (MIT).
- LM Studio: desktop app to download and chat with local models; its runtime uses llama.cpp and MLX under the hood (from its site). Free for use; app itself is not open source.
- Jan: open-source desktop ChatGPT alternative; can also plug in cloud models.
- GPT4All (Nomic): desktop app for private local models with LocalDocs (chat with your documents).
- llama.cpp: the C/C++ engine many local tools are built on.
Fair framing: those are mature, far more popular tools; IMURUN's difference is its own engine, approval-first agent loop, connectors and opt-in on-device tuning. It is young (v0.3.x), CPU-first, GPU still in progress.

## 2. Agents & Skills Directory  (key: directory) — ImuTechz
Facts:
- imutechz.in/agents: a free index of open-source AI agents and skills harvested from GitHub. Live page shows 13,403 entries (Agents 7,728 · Skills 5,675) across 23 fields; "stars, licence and activity come from GitHub · last check 24/11/2026". No account needed to browse or download. Fair use: up to 120 downloads an hour.
- Search in plain words, then press Enter: search understands the need (type = filter, subject must match, style words only re-order); meaning search with a small embedding model (bge-small) running on the ImuTechz server, plus keywords. On a 42-search test set judged blind, nDCG@10 went from 0.681 to 0.742 and top-3 success from 88% to 95% after the meaning search shipped (Dec 2026).
- Browse by task (Excel, Word/PDF/slides, Students, Small business, Video and voice, Research and writing, Run AI offline, Automation, Web design, Security). Filters: kind, field, sort. Each card: logo, name, kind badge, repo, description, stars, licence, language, last update, field; buttons to compare, save, download.
- Entry pages: download .zip, save, share, add to a stack, GitHub link, clone/install command, stars, rank in field, language, licence, last push, tags; a notice that entries are third-party and not audited by ImuTechz, with a "report a problem" link. Skill pages offer a one-line install for 7 agents via the open `skills` CLI (`npx skills add <owner/repo> --skill <name> -a <agent>`) and an automated pattern check of the SKILL.md in the browser, labelled as not an audit.
- Catalogue pipeline re-harvests GitHub: dead entries drop, taglines repaired, provenance kept; QA tests gate builds.
- ~97% of imutechz.in pageviews go to the directory (internal measure; don't quote a number, just "most of our visitors come for the directory").
Images: directory.webp (directory page, light), directory-entry.webp (entry page for firecrawl, light).
Comparison field — agent/skill directories:
- skills.sh: the directory behind Vercel's open `skills` CLI (launched Jan 2026), ranks skills by installs; the CLI installs skills into many agents.
- Other directories: SkillsMP, Glama, cursor.directory (cursor.directory claims ~120k monthly uniques itself — optional), and GitHub "awesome" lists.
- Research ImuTechz cites: one study found 157 confirmed malicious skills in 98k (arXiv 2602.06547); another found 13.4% of skills on ClawHub/skills.sh with a critical issue (arXiv 2605.28588). No large directory leads on safety → ImuTechz adds an automated check + clear "not an audit" label.
Fair framing: others are bigger; ImuTechz's angle is plain-language search, task hubs, install for 7 agents, safety notice, and being free with no account.

## 3. AI Stacks  (key: stacks) — ImuTechz
Facts:
- imutechz.in/stacks: "Your tools. Your workflow. Discover, combine and install the skills that power your AI agents." Sets of open-source skills with ONE install command each and an automated check of every skill file. Installs into 7 agents: Claude Code, Codex, Cursor, GitHub Copilot, Gemini CLI, OpenCode, Windsurf.
- Curated by ImuTechz (each checked for one-step install): Claude Code essentials (Anthropic's own general-purpose skills: write new skills and MCP servers, design frontends, test web apps, Word/Excel/PowerPoint/PDF — 8 skills), Frontend and UI (7 skills), Excel/Word/PowerPoint and PDF (8 skills), Research and search (6), Browser automation and scraping (5), Code review and testing (7).
- Community stacks shared by members, clearly marked "Not reviewed by ImuTechz".
- Filters: purpose, installs-into agent; sort by recommended, most copied, newest, most skills. Composer: pick from more than 5,000 skills in the directory, check them, share one link with one install command.
Images: stacks.webp (stacks page, dark), stack-detail.webp (Claude Code essentials stack page, dark).
Comparison field: installing skills one by one (copy folders or `npx skills add` per skill), Claude Code plugin marketplaces (bundles installed with /plugin), awesome lists (links, no install), dotfile/starter repos. Stacks = curated bundle + one command + check + shareable page.

## 4. ImuTechz Skills — "Skills we ship"  (key: skills) — ImuTechz
Facts:
- Repo github.com/shubham001312/imutechz-skills and page imutechz.in/skills: "Agent skills that do the whole job, and check their own work." Each skill is "a tested method with its own tools, not just a prompt". MIT (bundled third-party material keeps its own licence). Works with Claude Code, Cursor, OpenCode and any agent that reads SKILL.md.
- Three skills: Scroll Motion Graphics v1.0.0 (turn scroll position into a motion-graphics timeline: a pinned canvas film that scrubs both ways; vanilla JS or React, no build step, reduced-motion support, verified at 8 widths 360–1920). Fish Video Skill v2.1.0 (an upload-ready Short/Reel/YouTube/LinkedIn video on any topic: 8-round interview first, researches trends, licensed real assets credited, screen recordings with glow cursor and focus zooms, 3D-camera motion graphics, three-stem mix mastered to −14 LUFS, word-pop captions, QA; the page shows a 41-second sample). Project Report v1.0.0 (college project report as Word + PDF: finds the college logo on Wikimedia Commons and checks it, front page, index with page numbers and a teacher's signature column, introduction, topics, conclusion, learning outcomes, references, a border on every page; page numbers read back from Word).
- Install: `/plugin marketplace add shubham001312/imutechz-skills` then e.g. `/plugin install fish-video-skill@imutechz-skills`; or copy the folder to ~/.claude/skills/ (Claude Code) or .cursor/skills/ (Cursor). Keep each folder whole.
- Repo layout: skills/<name>/ (SKILL.md, README.md, LICENSE, references/, scripts/, assets/), template/, .claude-plugin/ marketplace manifest, scripts/validate_skills.py run on every push (frontmatter, licences, catalogue listing, secrets, file sizes).
Images: skills.webp (the "Skills we ship" page, light).
Comparison field: anthropics/skills (Anthropic's public repo of example and document skills — docx, pdf, pptx, xlsx; many Apache 2.0; installs via `/plugin marketplace add anthropics/skills`; README says demonstration/educational), and the thousands of community skills in directories. ImuTechz's angle: few skills, each a complete job with its own checks.

## 5. The Orange & Orange Voice  (key: orange) — ImuTechz
Facts (from theorange.imutechz.in):
- "Orange is a warm, playful AI companion from Kolkata. She talks with you out loud in English, Hindi, Bengali and Hinglish, and she lives on your phone, so she is there even when the internet is not." Android only; not on Google Play or any store; download after signing in. "After it is installed the app needs no internet. Nothing you say or type leaves the phone." The site also says the app "is being built to run on the phone itself" — be honest that it's early and still in progress.
- Orange Voice: ImuTechz's text-to-speech. Write the words and mark the feeling with tags like <laugh> <sigh> <whisper> <yawn> <hmm>; speech in 22 scheduled Indian languages and Indian English. In the browser it is a studio: text to speech, voice library, clone a voice (30 seconds in the browser, with a reading prompt in your language), design a voice, speech to text (speakers, timestamps, SRT/VTT subtitles), voice changer, dubbing (timing kept), stories (audiobooks and dramas), and an API with cURL/Python/JS examples (also MCP and OpenAI-compatible endpoints).
- Pricing: Free ₹0 (2,000 characters and 60 s audio a month); Zest ₹29 once for 7 days; Tangerine ₹199/month; Blood Orange ₹599/month. Razorpay (UPI, cards, netbanking). One ImuTechz account works across imutechz.in and the Orange site.
- Built by "one small team at ImuTechz"; "Made in Kolkata for every Indian language."
Images: orange.webp (Orange home: orb, "Someone to talk to, right in your pocket."), orange-voice.webp (Orange Voice page), orange-pricing.webp (pricing page).
Comparison field: AI companions (Replika — companion chatbot; Character.AI — user-made characters) are cloud apps, mostly English-first; voice platforms (ElevenLabs — TTS, cloning, dubbing, API). Orange's angle: Indian languages + Hinglish, offline-on-phone goal, rupee pricing from ₹29, emotion tags. Be fair: those are mature global products.

## 6. The imutechz.in website  (key: website) — ImuTechz
Facts:
- The ImuTechz website: Next.js (App Router) front end over Supabase (Postgres, auth). Served by a Cloudflare Worker (OpenNext) with heavier pages rendered on ImuTechz's own server behind a Cloudflare tunnel, deployed blue/green with no downtime. Light and dark themes, a sound toggle, ⌘K site search.
- Hosts: the directory, Stacks, Skills we ship, IMURUN pages and docs (23 guides compiled from markdown — docs-as-code), R&D tracks, community, careers, founder page, browse-by-task hubs ("Find tools for": Excel, Word/PDF/PowerPoint, students, small businesses, video and voice, research and writing, run AI offline).
- Footer: "Registered MSME, Govt. of India · UDYAM-WB-14-0326315". Built in the open from Kolkata.
Images: imutechz-home.webp (home, light), imutechz-home-dark.webp (home, dark), imurun-docs.webp (docs).
Comparison field: how organisations usually ship docs and sites — hosted docs platforms (GitBook, Mintlify), static doc generators (Docusaurus), website builders (Webflow, Framer). ImuTechz's choice: one Next.js codebase, docs compiled from the same markdown as the product, own server + edge Worker on free tiers. Trade-off: more engineering work, full control.

## 7. Hosteler  (key: hosteler) — personal (concluded venture)
Facts (from the portfolio; the live site hosteler.shop is currently not loading, HTTP 526 — say "the site is offline at the moment" only if useful):
- Hosteler: an e-commerce platform built around hostel-student needs — hostel essentials, snacks, dorm gear; cart and wishlist; student-discount pricing; free pan-India delivery; plus a "Web Solutions" arm that built sites for small businesses. Shubham was Creator / Full-stack Developer and Founder & MD of Hosteler India from Aug to Oct 2026 (concluded). He designed the data model, checkout/REST flows and deployment. Stack: Next.js, React, Node.js, REST APIs, PostgreSQL, Vercel.
- Learnify's live site was hosted under the Hosteler domain (learnify.hosteler.shop).
Images: photo-hostel-room.jpg (1280x960) — a hostel room at IIT Bombay; credit: "Photo: Prateek Karandikar, CC BY-SA 4.0, via Wikimedia Commons". It is NOT a Hosteler customer photo; caption it as a typical hostel room. Also /assets/img/art/hosteler.svg exists on the portfolio (project art) — optional.
Comparison field: Amazon India and Flipkart (general marketplaces, delivery usually in days), Blinkit / Zepto / Swiggy Instamart (quick commerce from dark stores, ~10-minute delivery in big cities). Hosteler's angle: curated for hostel life, student pricing, free delivery across India; the hard part for a small shop is logistics and margins against giants. Lessons honest; it concluded.

## 8. Learnify → Check & Mate  (key: learnify) — personal (team project)
Facts:
- Team project built for the Innova 5.0 competition; Shubham was lead developer (never "founder"). Today it is Check & Mate, "a digital capacity building and learning management portal. Trainers build and publish courses, trainees work through them and sit formal assessments, and every attempt rolls up into competency and performance reporting. Single codebase, three roles, no build step."
- Roles: ALPHA = trainee; MASTER = trainer (starts PENDING until an administrator approves); SUPREME = administrator (invite-only, single-use invites that expire after 7 days). Only SUPREME can publish a course.
- Course wizard in 5 resumable steps: Basics → Structure → Content → Tests → Review. Lessons: video (upload ≤100 MB or YouTube link), reading, link, test; a video lesson completes at ≥90% watched. Cover art: subject-derived art, 16 hand-made SVG covers, or an upload.
- Questionnaires (practice) and assessments (exams); live exam controls: extend, end, force-submit, reopen. AI drafting with Groq (model openai/gpt-oss-120b): draft → edit → publish; nothing reaches a trainee until a human publishes. Veda-branded performance reports: deterministic scoring + an AI narrative; competency ranking per subject; runtime SVG charts (bars, donuts, sparklines) with no chart library. Home feed, notifications, library, feedback, admin console with audit log and approval queue.
- Stack: vanilla HTML/CSS/JS (ES modules, no bundler, no framework), FastAPI, Supabase (Postgres + auth + storage), Groq. API of ~170 operations with one response envelope. Test scripts (route checks, e2e, rate-limit).
- First version: an AI learning companion for Indian students (college discovery, career guidance, scholarships) built around Veda, a multilingual assistant answering in Hindi, English, Bengali and Tamil using LLMs with RAG and vector memory.
Images: photo-computer-lab.jpg (1280x960) — a college computer lab; credit "Photo: Arjuna Rao Chavala, CC BY-SA 4.0, via Wikimedia Commons"; NOT Check & Mate users. Optional /assets/img/art/learnify.svg.
Comparison field: Moodle (free, open-source GPL, PHP, self-hosted, huge plugin ecosystem), Google Classroom (free with Google Workspace, simple assignments/grading), Canvas (Instructure; widely used by universities; core open source AGPL, hosted service commercial). Check & Mate's angle: built for training programmes with approval-gated trainers, AI-drafted but human-published questions, competency reports; no framework, light. Honest: those are mature platforms used by millions.

## 9. ChhayaTaru Cafe website  (key: chhayataru) — personal (client site)
Facts (portfolio only; the Vercel deployment currently returns an error, so don't describe page details beyond these):
- A website for ChhayaTaru, a coffee house in Shibpur, Howrah: menu, gallery of interiors, the cafe's story, online table booking and directions; bilingual copy (Bengali/English); built as a fast Next.js site with server-rendered images; Tailwind CSS; deployed on Vercel. Shubham was the developer. Portfolio notes the cafe's "4.7★ Google · 500+ reviews" (that's the cafe's Google rating, not the site's doing — attribute it to the cafe).
Images: photo-coffee-house.jpg (1280x960) — the Indian Coffee House, College Street, Kolkata; credit "Photo: Chopr, CC BY 2.0, via Wikimedia Commons"; caption must say it is a Kolkata coffee house, not ChhayaTaru.
Comparison field: how cafes get found — Google Business Profile (maps, hours, reviews, directions), Zomato/Swiggy listings (menus, ordering, commissions), Instagram (visual discovery). What a cafe's own website adds: own domain, full menu and story, direct booking without commission, bilingual content, search visibility, a hub linking the rest. Honest: the website complements Google and Instagram rather than replacing them.

## 10. Reciprocity  (key: reciprocity) — personal
Facts (live site reciprocity-live.onrender.com, screenshot taken today):
- "RECIPROCITY — Academic Accountability Register". Hero: "Every Class. Every Student. Every Outcome Matters." "Track classes, attendance, taught topics, question papers, and marks — then generate analytics to reveal the connection between attendance, teaching quality, and student performance." Nav: Home, Colleges, Rankings, Syllabus; Log in / Sign up. Buttons: View Rankings, Browse Colleges, Login. Stats strip on the live demo: 5 colleges, 6 professors, 12 students, 86% average attendance (demo data — say "the demo data shows").
- Portfolio: Flask, Python, SQLite, HTML/CSS/JS, deployed on Render; Shubham was the developer. (Render's free plan sleeps when idle, so the first load can be slow.)
Images: reciprocity.webp (home page, dark hero).
Comparison field: college ERPs and attendance systems (generic), learning platforms like Google Classroom; attendance apps. Reciprocity's angle: connects attendance, what was actually taught (topics), question papers and marks to show cause and effect, and ranks colleges/teaching quality publicly — accountability, not just record-keeping. Keep competitor claims general.

## 11. GRBS — GPT Roadmap By Shubham  (key: grbs) — personal
Facts (README + live site shubham001312.github.io/GRBS):
- Live title "GRBS - GPT Roadmap By Shubham"; README expands it as "Global Roadmap to Become a World-Class AI Engineer" — mention both names honestly ("the name started as…" is NOT known; just say the README calls it X and the site Y). A 20-phase roadmap from beginner to AI engineer, built for Indian students and self-learners. ~600+ resources with Hindi alternatives (README claim). Phases seen live: Phase 0 Engineer Foundations (120+h, 10 topics), Phase 1 Programming Mastery (200+h, 12 topics), Phase 2 Mathematics for AI, Phase 3 Software Engineering, Phase 4 Frontend & AI Interface, Phase 5 Data Science Foundations, Phase 6 Machine Learning…; phases unlock as dependencies complete (ACTIVE/LOCKED).
- Sections: Dashboard, Roadmap, Projects, Progress, Goals, DSA Track, Companies, About. Ctrl+K command palette, 14 achievement badges, study timer, progress charts (Chart.js), confetti, optional cloud sync via GitHub Gist, offline (saved locally, PWA with service worker), dual Neumorphism/Glassmorphism theme. Vanilla JS, no framework, no build step. MIT. README describes v7.0.0.
Images: grbs.webp (dashboard after entering a name), grbs-roadmap.webp (the 20-phase roadmap view).
Comparison field: roadmap.sh (community roadmaps as interactive diagrams, progress tracking with an account), Notion templates (flexible but you build the structure), course platforms (Coursera etc.). GRBS's angle: one opinionated path for AI engineering, offline, no account, built-in DSA and company prep, Hindi resources.

## 12. AI Engineer Roadmap Tracker — "lastcall"  (key: lastcall) — personal
Facts (README of github.com/shubham001312/lastcall):
- "AI Engineer Roadmap Tracker": a 24-week, 168-day roadmap tracker. FastAPI backend + Streamlit frontend, glassmorphism UI. Progress stats and streaks, a Pomodoro timer, a focus heatmap, notes, a job-application checklist, a resource vault, JSON export/import. 10 API endpoints (e.g. /api/roadmap, /api/progress/stats). Structure: backend/ (main.py, models.py, database.py, roadmap_data.py) and frontend/ (app.py, styles.py); persistence in a JSON file. Run with `python run.py` (backend :8000, frontend :8501). Runs locally; no live site. MIT.
Images: photo-study-desk.jpg (1280x853) — someone studying at a desk with a laptop; credit "Photo: Shixart1985, CC BY 2.0, via Wikimedia Commons".
Comparison field: habit/focus apps (Forest — focus timer; Habitica — gamified habits; generic Pomodoro apps) and roadmap sites. Its angle: one fixed 24-week plan + time tracking + job-hunt checklist in one local app; you own the data (a JSON file). Can mention that GRBS is a separate, browser-only roadmap tracker by the same author (both exist; don't claim one replaced the other).

## 13. NewsBuzz  (key: newsbuzz) — personal
Facts (live site shubham001312.github.io/newsbuzz, screenshot today):
- "NewsBuzz — বাংলা ও ভারতের সংবাদ"; "Est. 2026 · West Bengal, India"; tagline "Truth · Speed · Integrity"; "West Bengal & India's trusted news source" (that's the site's own tagline — present it as its tagline, not a fact). Newspaper-style masthead.
- English/Bengali language toggle; categories: West Bengal, National, Govt Schemes, Politics, Crime & Law, Education, Sports, Weather, Saved; search; breaking-news ticker; trending hashtag chips; weather widget for Kolkata with a 3-day forecast; share buttons (X, Facebook, WhatsApp, LinkedIn); an AI news-desk chat widget; ad slots.
- The page includes an admin panel with AI article generation, hot topics, auto-publish (scans 8 categories every 2 hours), RSS import, a government-source monitor (PIB, MyGov), analytics, SEO tools and backups; it references OpenRouter. Hosted on GitHub Pages.
- Caution: AI-generated news must be fact-checked; write a responsible note that automated news needs human review and source links (frame as a lesson/design principle, not an accusation).
Images: newsbuzz.webp (home page).
Comparison field: Google News (aggregator), Inshorts (60-word summaries app), local Bengali news portals (e.g. Anandabazar's site — mention generally as "established Bengali newspapers' websites"). NewsBuzz's angle: West Bengal focus, bilingual toggle, government-schemes category, weather, all on free static hosting.

## 14. YT Buzz  (key: ytbuzz) — personal
Facts (README + live site yt-buzz.onrender.com):
- "A minimal, clean web app to download any YouTube video in any quality." Paste a link → Get Formats → pick quality (144p up to 4K, or audio-only MP3); playlist support. "Downloads are temporary — files are deleted from the server after being sent." "No accounts. No tracking." Private and age-restricted videos not supported. Page says "Built with yt-dlp + FastAPI · For personal use only" and "Developed by Shubham".
- Stack: Python 3.10+, FastAPI, yt-dlp, ffmpeg (merging video+audio), HTML/CSS/JS; deploy notes for Railway, Render, Docker; `python main.py` serves on :8000.
- Responsible note: download only videos you own or have permission to save; respect YouTube's terms and creators' rights. Keep this prominent.
Images: ytbuzz.webp (home page).
Comparison field: yt-dlp itself (open-source command-line downloader, the engine), 4K Video Downloader (desktop app), ad-heavy online converter sites. YT Buzz's angle: a clean web UI on top of yt-dlp with no ads, no tracking and files deleted after sending; the trade-offs: a free server sleeps and has limited bandwidth.

## 15. MATHAMOTA  (key: mathamota) — personal
Facts (README of github.com/shubham001312/MATHAMOTA; a near-identical MATHAMOTAA variant adds a lightweight multiplayer game panel):
- A private two-person chat app, installable as a PWA. Real-time messaging, emoji/sticker tray, media and file sharing, wallpaper themes, gallery visibility controls, an admin-only analytics panel.
- Stack: React + Vite PWA; Node.js + Express + Socket.IO + SQLite API; a Java WebView Android wrapper; a Swift WKWebView iOS wrapper; a C++ native codec stub. Deploys to Render via render.yaml.
- Security honesty from the README: the admin can see the data, so it is explicitly NOT end-to-end encrypted (MATHAMOTAA notes "No OTP flow").
Images: photo-smartphone.jpg (1280x853) — a person using a smartphone; credit "Photo: Océanos y dados, CC0, via Wikimedia Commons".
Comparison field: WhatsApp and Signal (end-to-end encrypted by default; Signal open source), Telegram (cloud chats not E2E by default; secret chats are). MATHAMOTA's angle: a tiny private space for two people you control yourself; trade-off: not E2E, so trust sits with whoever runs the server. Teach the E2E point clearly.

## 16. CUET AI  (key: cuetai) — personal
Facts (README of github.com/shubham001312/cuet-ai):
- A browser assistant for CUET UG (the Common University Entrance Test for undergraduate admissions in India) aspirants, with "official-link-first answers": it points students to official sources first. Uses Google Gemini (default gemini-2.5-flash-lite, with fallback models) through a server-side key; rate limiting and bounded context (env vars for max requests, window, context messages, max output tokens). Runs on Hugging Face Spaces (Docker SDK, port 7860); needs no third-party Python packages. No public URL listed.
Images: photo-exam-hall.jpg (1280x960) — students at the West Bengal Joint Entrance Examination centre in Howrah, 2011; credit "Photo: Biswarup Ganguly, CC BY 3.0, via Wikimedia Commons".
Comparison field: asking general chatbots (ChatGPT, Gemini app) — can be confidently wrong about dates and rules; coaching institutes and YouTube channels; the official NTA CUET website (authoritative but dense). CUET AI's angle: answers that start from official links, tight limits so it stays free and cheap. Remind students to verify on the official NTA site.

## 17. This portfolio and SASY  (key: portfolio) — personal
Facts:
- shubham.imutechz.in: a hand-built static site (HTML, CSS, vanilla JS — no framework) served by a Cloudflare Worker with static assets. Host Grotesk + JetBrains Mono, red-orange brand, cream light theme and near-black dark theme, a canvas intro animation on first visit, optional UI sounds, scroll-driven sections, a work page with filters, résumé PDF download, an offline-capable service worker, live visit counter.
- SASY: the site's assistant (the orange orb bottom-right). Replies on Shubham's behalf, short (2–4 sentences), using only his profile and site notes; says plainly when the site doesn't cover something and points to email; answers only questions about Shubham and his work. Runs on Workers AI (model @cf/openai/gpt-oss-20b) with retrieval over the profile and notes. It used to be a FastAPI backend; it was moved into the Worker as JavaScript. D1 (SQLite at the edge) stores visits and contact messages; a Durable Object rate-limits per address and queues writes when the free D1 write limit is reached so nothing is lost. Live directory count pulled from the ImuTechz catalogue database.
- Security headers; a blog section (this one) added in Dec 2026.
Images: portfolio.webp (home page, dark), portfolio-work.webp (work page, light).
Comparison field: website builders (Wix, Framer — fast, templates, monthly fees, less control), Notion/Linktree pages (simple, generic), GitHub Pages static portfolios (free, no backend). The "AI assistant on a portfolio" idea vs a contact form. Angle: full control, near-zero cost on free tiers, an assistant that refuses to invent.

---------------------------------------------------------------------
Already published (do not redo): RailTkt (C railway booking site) — /blog-railtkt and /blog-railtkt-vs-irctc.
Skipped on purpose (empty, templates, copies or client work): Wifto repos, SMALL-PROJECTS-PYTHON, Course-Based-Project-Jupyter, todo-site-01, C-Language-Learning-Progress (learning notes), chatbot (Streamlit template), Goru and Learn-GPT-Gateway (AI Studio templates), TalkBuzz (empty README), clinic-website (boilerplate, site down), guzu (generic README), MINIMAL-CLOCK (no details), ROSHNI (no README), Agents and ai-engineering-from-scratch (appear to be copies of others' repos), imutechz-media (media files), heirloom-scents (proprietary client proof of concept).
