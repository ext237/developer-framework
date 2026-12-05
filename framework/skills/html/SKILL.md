---
name: html
description: HTML standards for semantic markup, accessibility (WCAG 2.2 AA), forms, security, resource loading, formatting, and testing. Use when writing, changing, reviewing, or testing HTML pages, templates, server-rendered views, forms, or interface components, including templates inside a framework such as WordPress.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# HTML

These rules apply to all HTML, including templates that a server language produces.
A framework skill (such as `wordpress`) can replace a formatting or file-layout rule for the files that framework owns.
Accessibility and security rules always apply.

The accessibility target is WCAG 2.2 level AA, unless the project states a stricter level.

## Modern Web Guidance

If the project has Modern Web Guidance, read [references/modern-web-guidance.md](references/modern-web-guidance.md) before you build or change a web feature.
If a guide and a rule in this skill disagree about how to build a feature, follow the guide.
A guide does not change a control: the accessibility target, a security rule, an approval rule, or a required check.

## Always apply

1. Use each element for its meaning: `header`, `nav`, `main`, `section`, `article`, `aside`, `footer`. Use one `main` per page.
2. Use headings in order to show the structure. Do not choose a heading level for its size.
3. Use `<button>` for actions and `<a href>` for navigation. Do not put click handlers on `div` or `span`.
4. Give each form field a visible `<label>`. A placeholder is not a label.
5. Give each meaningful image an `alt` text that says what it shows. Use `alt=""` for decorative images.
6. Use native elements before ARIA. Add ARIA only when no native element does the job.
7. Set `lang` on the `html` element.
8. Do not block zoom. Do not use `maximum-scale` or `user-scalable=no` in the viewport tag.
9. Keep each `id` unique in the page.
10. Do not put private data, tokens, or permission flags in hidden fields, `data-*` attributes, comments, or inline scripts.
11. Do not use inline event handlers, such as `onclick=""`.
12. Encode each server value for its place in the page. Templates show data; they do not query data or check permissions.
13. Use `<table>` only for data with rows and column headers. Use `<iframe>` only for third-party content, such as a video or a map. Never use either for page layout.

## Read more only when needed

| When the task involves | Read |
| --- | --- |
| Keyboard, focus, dialogs, ARIA, contrast, WCAG 2.2 rules | [references/accessibility.md](references/accessibility.md) |
| Forms, labels, errors, autocomplete | [references/forms.md](references/forms.md) |
| Encoding, templates, security-sensitive markup | [references/security.md](references/security.md) |
| Loading CSS, scripts, images, and fonts | [references/performance.md](references/performance.md) |
| Naming, formatting, file layout | [references/coding-style.md](references/coding-style.md) |
| Current browser features, browser support, fallbacks, modernizing old code | [references/modern-web-guidance.md](references/modern-web-guidance.md) |
| Writing or running tests | [references/testing.md](references/testing.md) |
| Reviewing a change | [references/review.md](references/review.md) and [references/security.md](references/security.md) |

Accessibility tests with axe and a screen reader are in the `web-testing` skill.

## Tools and files

- [tools.json](tools.json): html-validate, Prettier, and Modern Web Guidance, with check and install commands.
- [assets/.htmlvalidate.json](assets/.htmlvalidate.json): html-validate rules.
- [assets/page-template.html](assets/page-template.html): a starting page with landmarks, a skip link, and safe script loading.
- The `javascript` skill's `assets/.editorconfig` covers HTML files too.
