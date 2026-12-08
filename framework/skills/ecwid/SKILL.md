---
name: ecwid
description: Ecwid by Lightspeed stores - storefront CSS, the storefront JavaScript API, the REST API with access tokens and scopes, custom apps, webhooks, and the options for WordPress plugins that change or extend an Ecwid store. Use when styling, extending, reporting on, or changing data in an Ecwid store, or when building a WordPress plugin or theme code for a site with an Ecwid store.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# Ecwid

**Goal:** each store change looks correct on each site where the store shows, keeps checkout working, and never exposes a secret token.

Ecwid hosts the store, the cart, and the checkout. A website shows the store with Ecwid's script. Change the store in this order: Ecwid's design settings, then CSS, then JavaScript, then the REST API from a server.
For product text and images, use the `brand` skill. For WordPress code, use the `wordpress` skill.

## Always apply

1. Use Ecwid's design settings when they do the job. Use code only for what the settings cannot do.
2. Keep each customization in one place, and record the place. The places are the Ecwid design page, the WordPress site, and an app file. Two places give conflicts.
3. Keep each CSS and JavaScript file in Git, also when you paste it into the Ecwid admin.
4. Scope each CSS rule to the store with `.ec-size .ec-store`, and use Ecwid's `ec-` classes. [references/storefront-css.md](references/storefront-css.md) has the rules.
5. The storefront is a single-page app. Run storefront code from `Ecwid.OnAPILoaded` and `Ecwid.OnPageLoaded`, not from the browser's page load.
6. Never put a secret token in the storefront, in the browser, or in Git. Only a public token can go in the storefront.
7. Give an app or an agent only the access scopes that its task needs. Start with read-only scopes.
8. Get the owner's approval before a change to products, prices, stock, discounts, or settings. Show the list of changes first. Never change orders, payments, or refunds.
9. Test on a test store, or with a hidden product or category. Do not place a real order.
10. After each change, check the store on a phone and a desktop. Check that the cart and the checkout open.

## Choose the task

| Task | Read |
| --- | --- |
| Change the look of the store with CSS | [references/storefront-css.md](references/storefront-css.md) |
| Add behavior to the storefront with JavaScript | [references/js-api.md](references/js-api.md) |
| Read or change store data, reports, or webhooks | [references/rest-api.md](references/rest-api.md) |
| Choose where the code goes on a WordPress site, or plan a WordPress plugin | [references/wordpress.md](references/wordpress.md) |
| Product descriptions, product images, or alt text | The `brand` skill, then [references/rest-api.md](references/rest-api.md) to save them |

## Run before you hand back

1. The store shows correctly on a phone and a desktop, on each page type that changed.
2. The cart and the checkout open. Do not place an order.
3. The browser console has no new errors.
4. No secret token is in the changed files.

Report PASS, FAIL, or NOT RUN with a reason.
