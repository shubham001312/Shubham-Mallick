# Blog source

`python3 blog-src/build2.py frontend` rebuilds every blog page, `frontend/blog.html`,
`frontend/blog.xml` and the blog entries in `frontend/sitemap.xml` from `tracks/*.json`
(one file per product/project: a brief post and a comparison post).

- `facts.md`: the verified facts each post was written from. Add facts here first.
- `spec.md`: the post format (fields, allowed HTML, length and accuracy rules).
- Images live in `frontend/assets/img/blog/`; `og-<key>.jpg` is each track's 1200x630 share image.
- The RailTkt posts (`blog-railtkt*.html`) are hand-built pages; the builder only lists them.
- After building, deploy from `cloudflare/` with `npx wrangler deploy`.
