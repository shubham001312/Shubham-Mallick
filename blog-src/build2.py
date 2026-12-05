"""Builds the blog: one page per post in tracks/*.json, plus blog.html, blog.xml and sitemap entries.
The header, nav, closing card, footer, dialogs and scripts are copied from the site's own imurun.html."""
import html as H, json, re, sys
from pathlib import Path

HERE = Path(__file__).parent
FE = Path(sys.argv[1])
SITE = "https://shubham.imutechz.in"
DATE = "2026-12-05"
PERSON = {"@type": "Person", "name": "Shubham Mallick", "url": SITE + "/",
          "sameAs": ["https://github.com/shubham001312", "https://www.linkedin.com/in/shubham-mallick-061298378"]}

tpl = FE.joinpath("imurun.html").read_text(encoding="utf-8").replace("\r\n", "\n")
fixed_head_top = tpl[:tpl.index("<title>")]
top = tpl[tpl.index("</head>"):tpl.index('<header class="pg">')]
top = top.replace('<a href="imurun.html" class="active" aria-current="page">IMURUN</a>', '<a href="imurun.html">IMURUN</a>')
top = top.replace('<a href="imurun.html" class="active">IMURUN</a>', '<a href="imurun.html">IMURUN</a>')
body_tail = tpl[tpl.index('  <section class="fd-end" id="reach">'):]
body_tail = body_tail.replace('<p class="foot-mega" aria-hidden="true">IMURUN</p>', '<p class="foot-mega" aria-hidden="true">BLOG</p>')

GROUPS = [
    ("imutechz", "ImuTechz <em>products</em>", "What we build in the open at ImuTechz.", ["imurun", "directory", "stacks", "skills", "orange", "website"]),
    ("mine", "My <em>projects</em>", "Things I designed and built — products, client sites and tools.", ["hosteler", "learnify", "chhayataru", "reciprocity", "grbs", "lastcall", "newsbuzz", "ytbuzz", "mathamota", "cuetai", "portfolio"]),
    ("college", "College <em>projects</em>", "Built at college, with classmates.", ["railtkt"]),
]

tracks = {}
for f in sorted(HERE.joinpath("tracks").glob("*.json")):
    t = json.loads(f.read_text(encoding="utf-8"))
    tracks[t["key"]] = t
# RailTkt already exists as hand-built pages; it only needs an index card
tracks["railtkt"] = {"key": "railtkt", "name": "RailTkt", "posts": [
    {"slug": "blog-railtkt", "title": "RailTkt: a railway booking website written entirely in C",
     "excerpt": "Our second-year DSA project: a complete train booking site where even the web server, the PDF tickets and the pictures are written in C.",
     "hero": {"src": "/assets/img/blog/railtkt-home.webp", "alt": "The RailTkt home page"}, "read": "7 min read",
     "desc": "How two second-year students at a tier-3 college built RailTkt, a full railway reservation website in pure C99."},
    {"slug": "blog-railtkt-vs-irctc", "title": "RailTkt vs IRCTC: what a student-built C site taught us about design",
     "excerpt": "IRCTC moves a nation. RailTkt is a college project in C. Putting their designs side by side still taught us a lot.",
     "hero": {"src": "/assets/img/blog/railtkt-search.webp", "alt": "RailTkt search results"}, "read": "8 min read",
     "desc": "A design comparison between RailTkt and IRCTC."}], "existing": True}

missing = [k for g in GROUPS for k in g[3] if k not in tracks]
if missing: print("MISSING TRACKS:", missing)

def esc(s): return H.escape(s, quote=True)

def head(title, desc, path, image, keywords, og_type, ld, image_alt):
    url = SITE + path
    out = f"""<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}"/>
<link rel="preconnect" href="https://fonts.googleapis.com"/>
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>
<link rel="icon" href="/favicon.ico" sizes="48x48"/>
<link rel="icon" href="/assets/img/icon.svg?v=4" type="image/svg+xml"/>
<link rel="icon" href="/assets/img/icon-32.png?v=4" sizes="32x32" type="image/png"/>
<link rel="canonical" href="{url}"/>
<link rel="alternate" type="application/rss+xml" title="Shubham Mallick — Blog" href="{SITE}/blog.xml"/>
<meta name="keywords" content="{esc(keywords)}"/>
<meta name="author" content="Shubham Mallick"/>
<meta name="robots" content="index, follow, max-image-preview:large"/>
<meta property="og:type" content="{og_type}"/>
<meta property="og:title" content="{esc(title)}"/>
<meta property="og:description" content="{esc(desc)}"/>
<meta property="og:url" content="{url}"/>
<meta property="og:site_name" content="Shubham Mallick — Portfolio"/>
<meta property="og:image" content="{SITE}{image}"/>
<meta property="og:image:width" content="1200"/>
<meta property="og:image:height" content="630"/>
<meta property="og:image:alt" content="{esc(image_alt)}"/>
"""
    if og_type == "article":
        out += f'<meta property="article:published_time" content="{DATE}"/>\n<meta property="article:author" content="Shubham Mallick"/>\n'
    out += f"""<meta property="og:locale" content="en_IN"/>
<meta name="twitter:card" content="summary_large_image"/>
<meta name="twitter:site" content="@shubham001312"/>
<meta name="twitter:creator" content="@shubham001312"/>
<meta name="twitter:title" content="{esc(title)}"/>
<meta name="twitter:description" content="{esc(desc)}"/>
<meta name="twitter:image" content="{SITE}{image}"/>
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png?v=4"/>
<meta name="msapplication-TileColor" content="#ea4a1a"/>
<meta name="theme-color" content="#070707"/>
<link rel="manifest" href="/manifest.json"/>
"""
    for block in ld:
        out += '<script type="application/ld+json">' + json.dumps(block, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + "</script>\n"
    return out

def crumbs(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + p} for i, (n, p) in enumerate(items)]}

def og_for(key):
    return f"/assets/img/blog/og-{key}.jpg"

def pg_header(kicker, h1a, h1b, lede, acts):
    return f"""<header class="pg">
  <i class="pg-sun" aria-hidden="true"></i>
  <div class="pg-in">
    <p class="pg-k">{esc(kicker)}</p>
    <h1 class="pg-h1"><span>{esc(h1a)}</span><span>{esc(h1b)}</span></h1>
    <p class="pg-lede">{esc(lede)}</p>
    <div class="pg-act">{acts}</div>
  </div>
</header>
"""

def act_html(acts):
    out = ""
    for i, a in enumerate(acts):
        cls = "pill pill-ink" if a.get("primary") or i == 0 else "pill pill-line"
        dot = "<i></i>" if "pill-ink" in cls else ""
        ext = ' target="_blank" rel="noopener"' if a.get("external") or a["href"].startswith("http") else ""
        out += f'<a class="{cls}" href="{esc(a["href"])}"{ext}>{dot}{esc(a["label"])}</a>'
    return out

def more_rows(track, cur_slug):
    rows = ""
    for p in track["posts"]:
        if p["slug"] == cur_slug: continue
        rows += f'<a class="link-row" href="/{p["slug"]}"><span class="li">NEXT</span><div><h3>{esc(p["title"])}</h3><p>{esc(p["excerpt"])}</p></div><span class="la">→</span></a>'
    # one post from another track, chosen deterministically, keeps readers moving through the blog
    order = [k for g in GROUPS for k in g[3]]
    nxt = tracks[order[(order.index(track["key"]) + 1) % len(order)]]
    p = nxt["posts"][0]
    rows += f'<a class="link-row" href="/{p["slug"]}"><span class="li">ALSO</span><div><h3>{esc(p["title"])}</h3><p>{esc(p["excerpt"])}</p></div><span class="la">→</span></a>'
    rows += '<a class="link-row" href="/blog"><span class="li">←</span><div><h3>All posts</h3><p>Every product and project on the blog.</p></div><span class="la">→</span></a>'
    return f'<section class="fd-sec tight"><h2 class="fd-h reveal">Keep <em>reading</em></h2><div class="link-rows reveal">{rows}</div></section>\n'

def absolutize(html):
    return re.sub(r'(href|src)="(assets/|index\.html|work\.html|experience\.html|imurun\.html|about\.html|contact\.html)', r'\1="/\2', html)

def add_footer_link(html):
    return html.replace('<li><a href="/contact.html">Contact</a></li></ul></div>', '<li><a href="/contact.html">Contact</a></li><li><a href="/blog">Blog</a></li></ul></div>')

def words(body): return len(re.sub(r"<[^>]+>", " ", body).split())

written = []
for key, t in tracks.items():
    if t.get("existing"): continue
    for p in t["posts"]:
        hero = p["hero"]
        page_main = pg_header(p["kicker"], p["h1a"], p["h1b"], p["lede"], act_html(p["acts"]))
        page_main += f"""<div class="flow">
<article class="bp">
  <p class="bp-meta reveal"><span>By Shubham Mallick</span><span><time datetime="{DATE}">5 December 2026</time></span><span>{esc(p["read"])}</span></p>
  <figure class="bp-fig reveal"><img src="{esc(hero["src"])}" alt="{esc(hero["alt"])}" width="{hero.get("w", 1440)}" height="{hero.get("h", 900)}" fetchpriority="high" decoding="async"/><figcaption>{hero.get("caption", "")}</figcaption></figure>
  <div class="bp-body">
{p["body"]}
  </div>
</article>
{more_rows(t, p["slug"])}"""
        ld = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"], "description": p["desc"],
              "image": [SITE + og_for(key), SITE + hero["src"]], "datePublished": DATE, "dateModified": DATE, "author": PERSON,
              "publisher": PERSON, "mainEntityOfPage": SITE + "/" + p["slug"], "inLanguage": "en-IN", "keywords": p["keywords"],
              "wordCount": words(p["body"]), "isPartOf": {"@type": "Blog", "name": "Shubham Mallick — Blog", "url": SITE + "/blog"}}
        hd = head(p["seo_title"], p["desc"], "/" + p["slug"], og_for(key), p["keywords"], "article",
                  [ld, crumbs([("Home", "/"), ("Blog", "/blog"), (p["title"], "/" + p["slug"])])], hero["alt"])
        out = add_footer_link(absolutize(fixed_head_top + hd + top + page_main + body_tail))
        FE.joinpath(p["slug"] + ".html").write_text(out, encoding="utf-8")
        written.append((p["slug"], words(p["body"])))

# ---------------- blog index
sections = ""
all_posts = []
n = 0
for gid, gtitle, gsub, keys in GROUPS:
    cards = ""
    for key in keys:
        t = tracks.get(key)
        if not t: continue
        brief, comp = t["posts"][0], t["posts"][1]
        all_posts += [(key, brief), (key, comp)]
        load = 'fetchpriority="high"' if n == 0 else 'loading="lazy"'
        cards += f"""<article class="bl-card bl-track reveal" style="--d:{(n % 2) * 0.08:.2f}s">
  <a class="bl-img" href="/{brief["slug"]}" tabindex="-1" aria-hidden="true"><img src="{esc(brief["hero"]["src"])}" alt="" width="1440" height="900" {load} decoding="async"{' style="object-position:center"' if ('photo-' in brief["hero"]["src"] or 'reciprocity' in brief["hero"]["src"]) else ''}/></a>
  <div class="bl-txt"><span class="bl-k">{esc(t["name"])}</span>
    <h3 class="bl-t"><a href="/{brief["slug"]}">{esc(brief["title"])}</a></h3>
    <p class="bl-d">{esc(brief["excerpt"])}</p>
    <p class="bl-pair"><a href="/{brief["slug"]}">Overview · {esc(brief["read"])}</a><a href="/{comp["slug"]}">Comparison · {esc(comp["read"])}</a></p>
  </div>
</article>
"""
        n += 1
    sections += f'<section class="fd-sec tight" id="{gid}"><h2 class="fd-h reveal">{gtitle}</h2><p class="bl-sub reveal">{gsub}</p><div class="bl-grid">\n{cards}</div></section>\n'

count_tracks = sum(1 for g in GROUPS for k in g[3] if k in tracks)
index_main = pg_header("Blog", "Notes from", "the build.",
    f"Two posts for every product and project I have shipped — what it is and how it works, then how it compares with the rest of its field. {count_tracks} tracks, {len(all_posts)} posts.",
    '<a class="pill pill-ink" href="#imutechz"><i></i>ImuTechz products</a><a class="pill pill-line" href="#mine">My projects</a><a class="pill pill-line" href="/blog.xml">RSS feed</a>')
index_main += '<div class="flow">\n' + sections

blog_ld = {"@context": "https://schema.org", "@type": "Blog", "name": "Shubham Mallick — Blog", "url": SITE + "/blog",
           "author": PERSON, "inLanguage": "en-IN", "blogPost": [
               {"@type": "BlogPosting", "headline": p["title"], "url": SITE + "/" + p["slug"], "datePublished": DATE, "author": PERSON}
               for _, p in all_posts]}
idx = fixed_head_top + head("Blog — Shubham Mallick | Every product and project, explained and compared",
    "Shubham Mallick's blog: IMURUN, the ImuTechz directory, Orange, Hosteler, Learnify, RailTkt and more — each explained, then compared with its field.",
    "/blog", "/assets/img/blog/og-blog.jpg", "Shubham Mallick blog, ImuTechz, IMURUN, RailTkt, student projects, project comparisons",
    "website", [blog_ld, crumbs([("Home", "/"), ("Blog", "/blog")])], "Shubham Mallick's blog") + top + index_main + body_tail
FE.joinpath("blog.html").write_text(add_footer_link(absolutize(idx)), encoding="utf-8")

# ---------------- RSS
items = "".join(f"<item><title>{esc(p['title'])}</title><link>{SITE}/{p['slug']}</link><guid>{SITE}/{p['slug']}</guid><pubDate>Sat, 05 Dec 2026 06:00:00 +0530</pubDate><description>{esc(p.get('desc', p['excerpt']))}</description></item>" for _, p in all_posts)
FE.joinpath("blog.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>Shubham Mallick — Blog</title><link>{SITE}/blog</link><description>Every product and project Shubham Mallick has shipped, explained and compared.</description><language>en-in</language>{items}</channel></rss>\n', encoding="utf-8")

# ---------------- sitemap: replace any blog entries with the full list
sm = FE.joinpath("sitemap.xml").read_text(encoding="utf-8")
sm = re.sub(r"\s*<url>\s*<loc>https://shubham\.imutechz\.in/blog[^<]*</loc>.*?</url>", "", sm, flags=re.S)
entries = "".join(f"""
  <url>
    <loc>{SITE}{path}</loc>
    <lastmod>{DATE}</lastmod>
    <changefreq>{cf}</changefreq>
    <priority>{pr}</priority>{img}
  </url>""" for path, cf, pr, img in [("/blog", "weekly", "0.8", "")] + [
    ("/" + p["slug"], "monthly", "0.7", f"\n    <image:image><image:loc>{SITE}{p['hero']['src']}</image:loc></image:image>") for _, p in all_posts])
sm = sm.replace("</urlset>", entries + "\n</urlset>")
FE.joinpath("sitemap.xml").write_text(sm, encoding="utf-8")

for s, w in written: print(f"{s:55s} {w} words")
print(len(written), "posts written;", len(all_posts), "posts in index")
