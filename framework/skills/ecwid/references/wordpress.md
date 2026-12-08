# Ecwid on WordPress: where the code goes

Read this file before you add CSS, JavaScript, or a plugin to a WordPress site with an Ecwid store.

The official plugin is "Ecwid by Lightspeed Ecommerce Shopping Cart". It adds the store to pages with blocks and shortcodes. By default, the store takes its fonts and colors from the WordPress theme. To set them by hand, turn off theme adaptation in the Ecwid admin > Design page.

## The options

| Option | Where it runs | Good for | Limits |
| --- | --- | --- | --- |
| 1. A CSS theme in the Ecwid admin | Each site where the store shows | A look that is the same on each site | No version history in Ecwid. Keep a copy in Git. |
| 2. Additional CSS or the theme's CSS in WordPress | One WordPress site | Small changes to the look on one site | CSS only. Mixed with the other CSS of the site. |
| 3. A small site plugin for the store | One WordPress site | CSS and JavaScript for the store, kept in Git, loaded only on store pages | Only that WordPress site |
| 4. An Ecwid custom app with a CSS file and a JavaScript file | Each site where the store shows, also outside WordPress | The same change for many stores, or for a store on many sites | The app needs the `customize_storefront` scope and a paid Ecwid plan. Ecwid API support sets the file addresses. One script file for each app. |
| 5. A WordPress plugin that calls the REST API from the server | The WordPress server | Reports, data sync, reviews, and product content on WordPress pages | Needs a secret token on the server, the rate limit, and webhook handling |

## Choose

1. A change to the look on one client site: option 2 for a few rules. Use option 3 when the change has JavaScript or many rules.
2. The same change on more than one site or store: option 4.
3. Data from the store on WordPress, or data from WordPress in the store: option 5.
4. Options 3 and 5 can be one plugin. Keep the storefront part and the server part in separate files.

## Rules for options 3 and 5

1. Follow the `wordpress` skill: a prefix on each name, capability checks, nonces, and escaped output.
2. Load the store CSS and JavaScript only on pages that show the store. Use `wp_enqueue_style` and `wp_enqueue_script`.
3. Require the official Ecwid plugin. When it is not active, show an admin notice, and do nothing else.
4. Keep the secret token out of the code and the database export. Put it in `wp-config.php` as a constant, or in an option that only administrators can read. Never send it to the browser.
5. Cache REST results with a transient. Refresh with a webhook or a cron event, not on each page view.
6. Do not copy store pages into WordPress for search engines without a plan. Duplicate product pages harm search results. The `seo` skill has the rules.
