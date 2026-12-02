# Coding style

**Goal:** all HTML in a project looks the same, and each name says what it is for.

## Formatting

1. Use Prettier for standalone HTML. The `javascript` skill's `assets/.prettierrc.json` applies.
2. Use the template formatter of the server language for templates.
3. Use lowercase element and attribute names. Quote each attribute value with double quotes.
4. Check with `npx html-validate` and the rules in [../assets/.htmlvalidate.json](../assets/.htmlvalidate.json).

## Names

1. Use lowercase with hyphens for `id` and `class` values: `order-summary`.
2. Name a form field for its data: `billing-email`, not `field3` or `left-input`.
3. Use `data-*` attributes for script hooks, named for the behavior: `data-action="export"`.
4. When you rename an `id`, update each `for`, `aria-labelledby`, `aria-describedby`, and link that uses it.

## Files

| Project | Put HTML in |
| --- | --- |
| Static site | `public/`, with `public/index.html` as the home page |
| Server language | The template folder of that language or framework |
| Bundler | The folder that the bundler config names |

1. Name pages in lowercase with hyphens: `account-settings.html`.
2. Put images in `public/assets/images/` and fonts in `public/assets/fonts/`. Do not add a second folder for the same files.
3. Keep secrets, logs, server code, and private uploads out of `public/`.
4. Do not edit generated HTML. Change the source.
