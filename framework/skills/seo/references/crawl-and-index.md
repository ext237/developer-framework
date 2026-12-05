# Crawl and index controls

**Goal:** each signal for a page agrees: the URL, the canonical link, the sitemap, the redirects, and the robots rules.

Ask the owner before you change one of these controls. Check the result on the public site after the change.

## Canonical URLs

1. Give each indexable page a canonical link to its own URL, when the platform supports it.
2. Use a canonical link to another page only when the two pages have almost the same content.
3. The canonical URL, the sitemap entry, the redirects, the internal links, and the HTTPS host name must agree.

## Robots rules

1. A crawler must read a page to see its `noindex` rule. Do not block that page in `robots.txt`.
2. Use a login, not `robots.txt`, for private content.
3. Check the `X-Robots-Tag` header and the robots meta tag. Both can stop indexing.
4. Make the indexing rule for each page type a decision of the owner. Examples: staging sites, search results, archives, and author pages.

## Sitemaps

1. Put only canonical URLs that return 200 and that are indexable in the XML sitemap.
2. Use full URLs. Give `lastmod` only when the site keeps it correct.
3. Remove redirected, deleted, blocked, and `noindex` URLs from the sitemap.

## Redirects

1. Use a permanent server redirect (301 or 308) for a permanent move. Use a temporary redirect (302 or 307) for a temporary move.
2. Do not use redirect chains, loops, or JavaScript redirects.
3. Redirect a removed URL only to a close replacement. Otherwise return 404 or 410.
4. Do not block a removed URL in `robots.txt`. Search engines must read its redirect, 404, or 410 response.
5. Update internal links to the final URL. Do not keep internal links that go through a redirect.

## Languages and regions

1. Give each language or region version `hreflang` links to each other version. Each version links back.
2. Each version has a canonical link to a URL in the same language.
