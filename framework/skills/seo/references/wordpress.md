# WordPress

**Goal:** one part of the site makes each SEO output, and theme changes do not break it.

1. Find which part makes each output: WordPress core, the theme, or an SEO plugin. Outputs: titles, canonical links, robots rules, sitemaps, breadcrumbs, and each structured data item.
2. Keep one owner for each output. Do not put SEO tags in a theme template when core or a plugin makes them.
3. Keep the `wp_head()`, `wp_body_open()`, and `wp_footer()` calls. Plugins need them for tags and scripts.
4. Use the WordPress permalink and URL functions. Do not write a domain or a path in the code.
5. Make the indexing rule for each page type a decision of the owner. Examples: staging, attachments, authors, categories, tags, search, and archives.
6. Before you replace an SEO plugin or a theme, record the titles, canonical links, sitemaps, redirects, and structured data. Compare them after the change.
7. After an approved change, clear the caches. Then check the public response and the final HTML.
