---
name: seo
description: Search engine rules for public web pages - titles, meta descriptions, canonical URLs, robots rules, sitemaps, redirects, internal links, and structured data. Use when a task changes the HTML head, page content, templates, URLs, or redirects of a public site, and for an SEO audit. Security, usability, and performance come first.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# SEO

**Goal:** search engines can find, read, and index each public page. The pages stay safe, usable, and in their performance budget. SEO never uses tricks.

No change can guarantee indexing, rankings, traffic, or rich results. Never promise them.

## Always apply

1. Security, usability, and performance come first. When an SEO change conflicts with them, do not make the SEO change. Report the conflict.
2. Find out if the task is an edit or an audit. An audit does not change the site.
3. Before an edit, find the part that makes each SEO output: the framework, the theme, a plugin, or a template. Each output has one owner. Do not add a second copy.
4. Ask the owner before you change a public URL, a redirect, a canonical URL, or a `noindex` rule. Also for `robots.txt` and the sitemap. Give a rollback method. A change to the full site is high risk.
5. Each page for search results returns status 200 on the main HTTPS host name. No login, `robots.txt` rule, or `noindex` blocks it.
6. Link to each important page with `<a href>`. The main content and the links are in the HTML, with no click or scroll before they load.
7. Give each indexable page a unique `<title>` and a unique meta description. The title names the page topic first. The description is one or two true sentences.
8. Do not use a fixed character count as a pass or fail rule. Do not add a `meta keywords` tag.
9. Give each indexable page a canonical link to its own URL. Use a canonical link to another page only for a duplicate of that page.
10. `robots.txt` does not remove a page from search results. Use `noindex`, and let the crawler read the page.
11. For a removed page, redirect only to a close replacement, with a permanent server redirect. Otherwise return 404 or 410. Never redirect to the home page.
12. Add structured data only for content that is visible on the page and true. Use JSON-LD.
13. Publish a business fact only when the owner gave or approved it. Examples: a price, a review, a rating, an address.
14. Do not change an indexing control only to remove a tool warning. Find what the page must do first.

## Never use

- Hidden text or hidden links for search engines.
- Different content for search engines and for users.
- Repeated keywords, bought links, doorway pages, or many pages with little value.
- Location pages that change only the city name.
- False reviews, ratings, authors, locations, or structured data.

## Read more only when needed

| When the task involves | Read |
| --- | --- |
| Canonical URLs, `robots.txt`, `noindex`, sitemaps, redirects, or `hreflang` | [references/crawl-and-index.md](references/crawl-and-index.md) |
| Page content, titles, internal links, or social sharing tags | [references/content.md](references/content.md) |
| Structured data | [references/structured-data.md](references/structured-data.md) |
| A WordPress site | [references/wordpress.md](references/wordpress.md) |
| An SEO audit, or the checks after an edit | [references/audit.md](references/audit.md) |
