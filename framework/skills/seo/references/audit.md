# SEO audit and checks

**Goal:** each finding has evidence, and each fix has a check that proves it.

An audit does not change the site, unless the owner also asks for fixes.

## What to check

Check each page template and each important URL. Do a full crawl when the site size and access permit it.

1. Status code, redirect target, canonical URL, robots rules, sitemap entry, and crawl access.
2. Unique titles, meta descriptions, main headings, `lang`, and main content.
3. Internal links, broken links, pages with no links to them, link text, and navigation.
4. Images: `alt` text, sizes, and file weight.
5. Structured data: syntax, requirements, truth, and copies.
6. Mobile view, content that JavaScript makes, Core Web Vitals, and layout shifts.
7. One HTTPS host name, no mixed content, and no bad URLs.
8. WordPress: outputs from core, the theme, plugins, and custom code that conflict.
9. Google Search Console and Bing Webmaster Tools reports, when the owner gives access.

Do not report a problem only because one tool or plugin shows it. Confirm it in the HTML, the final page, the HTTP response, or the search engine documentation.

## Findings

Report with the `code-review` skill's `references/findings.md`. Give the URL, the URL pattern, or the template for each finding. Use these levels:

| Level | SEO examples |
| --- | --- |
| **Blocking** | The full site or important pages cannot be indexed. A redirect or canonical error on the full site. Hacked content. A move that loses URLs. |
| **Major** | A content, title, link, structured data, or speed problem on a part of the site. |
| **Minor** | A small improvement. |

Put recommendations in their own list. They are not findings.
Do not give traffic estimates, ranking gains, or an SEO score.

## Checks after an edit

1. Check the public status code and the redirect path.
2. Check the page source and the final HTML after scripts run.
3. Check the title, the description, the canonical link, the robots rules, `lang`, the headings, and the main content.
4. Check that internal links use `<a href>` and go to the final canonical URL.
5. Check structured data with a validator. Compare it with the visible content.
6. Check keyboard use, the mobile view, and the main functions of the page.
7. Run the performance check on the changed templates. Compare it with the result before the change.
8. Check the sitemap and `robots.txt` when a URL or an indexing rule changed.
9. Record the changed files, the URL patterns, the test results, the open risks, and the rollback steps.

## Sources

- [Google Search Essentials](https://developers.google.com/search/docs/essentials)
- [Google SEO Starter Guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide)
- [Google spam policies](https://developers.google.com/search/docs/essentials/spam-policies)
- [Bing Webmaster Guidelines](https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a)
