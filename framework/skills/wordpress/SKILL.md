---
name: wordpress
description: WordPress plugin and theme standards for structure, security, naming, WPCS formatting, data storage, accessibility, testing, and WordPress.org release. Use when creating, changing, reviewing, or testing a WordPress plugin, a block or classic theme, a child theme, or custom code in a WordPress site.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# WordPress

Apply the `php` skill and any installed `javascript`, `css`, and `html` skills. Use [What these rules replace](#what-these-rules-replace) for the listed exceptions.

## First, identify the project type

| Project | Also read |
| --- | --- |
| Plugin | [references/plugin.md](references/plugin.md) |
| Theme, child theme, or block theme | [references/theme.md](references/theme.md) |
| Both in one repository | Both, each for its own folder |

Features that must survive a theme switch belong in a plugin, not a theme: post types, taxonomies, stored data, shortcodes, and blocks that hold content.

## Always apply

"Slug" and "prefix" mean the plugin or theme slug. The prefix is the slug with underscores, four characters or more.

1. Prefix every global name: functions, classes, constants, options, hooks, meta keys, script and style handles.
2. Put `if ( ! defined( 'ABSPATH' ) ) { exit; }` at the top of each PHP file that runs code on load.
3. Authorize with `current_user_can()` and a capability, not a role name.
4. Use a WordPress nonce as the CSRF token on every state-changing request, plus the capability check.
5. Give every REST route a `permission_callback`.
6. Remove WordPress-added slashes from superglobal input with `wp_unslash()`. Validate and sanitize input. Escape output with `esc_*()` or `wp_kses*()`.
7. Use `$wpdb->prepare()` for every query that contains a variable.
8. Make every user-facing string translatable with the slug as a literal text domain.
9. Do not add a build step, `src/`, or `build/` unless the task asks for one.
10. Read the minimum versions in the `Requires at least` and `Requires PHP` headers. Use only functions and hooks that are in those versions. The `@since` tag in the WordPress code reference gives the version.

## Review, test, and release

1. Before development, use [security.md](references/security.md#before-development) to define the WordPress security requirements. QA and Security use them to write test cases.
2. Use [review.md](references/review.md#independent-code-review) for independent code review before final test deployment.
3. Deploy the reviewed release package to a test site. Run the full QA and security tests in [testing.md](references/testing.md).
4. Use [release.md](references/release.md#deployment-and-recovery) for the production release and rollback.

## What these rules replace

| `php` skill rule | WordPress rule | Reason |
| --- | --- | --- |
| PSR-12, four spaces | WPCS: tabs, `array()`, Yoda equality, spaces inside parentheses | Platform standard |
| `PascalCase` types, `camelCase` methods | `Capitalized_Words` types, `lowercase_underscores` functions and variables | Platform standard |
| PSR-4 files in `src/` | `class-*.php` files in `includes/` (plugins) or `inc/` (themes) | WPCS file names |
| `declare(strict_types=1);` | Not used | WordPress returns many numbers as strings |
| Typed parameters everywhere | No scalar types on hook callbacks | Other code can pass unexpected types |
| PSR-3 logger | `error_log()` when `WP_DEBUG` is true | Core has no PSR-3 logger |
| JS: four spaces, double quotes | Tabs, single quotes, `@wordpress/scripts` defaults | WordPress JS standard |
| CSS: four spaces | Tabs | WordPress CSS standard |

## Read more only when needed

| When the task involves | Read |
| --- | --- |
| Capabilities, nonces, REST permissions, input, output, SQL, uploads, remote requests, logging | [references/security.md](references/security.md) |
| Post types, meta, options, transients, caching, custom tables, query performance | [references/data.md](references/data.md) |
| Scripts, styles, shortcodes, templates, blocks | [references/frontend.md](references/frontend.md) |
| User-facing strings, translation, dates and numbers | [references/i18n.md](references/i18n.md) |
| Naming, formatting, DocBlocks, running PHPCS and linters | [references/coding-style.md](references/coding-style.md) |
| Writing or running tests, Plugin Check, Theme Check, WordPress.org review readiness | [references/testing.md](references/testing.md) |
| Dependencies, build, test deployment, rollback, WordPress.org | [references/release.md](references/release.md) |
| Reviewing a WordPress change | [references/review.md](references/review.md) and [references/security.md](references/security.md) |

## Tools

[tools.json](tools.json) lists the tools that a WordPress project needs, with check and install commands. The `php` skill's `tools.json` also applies.

## Project files to copy

Copy these into a new plugin or theme, then replace `acme-board`, `acme_board`, `Acme_Board`, and the minimum WordPress version.

- [assets/phpcs.xml.dist](assets/phpcs.xml.dist): WPCS ruleset
- [assets/.editorconfig](assets/.editorconfig): editor indentation. It replaces the `javascript` skill's `.editorconfig`.
- [assets/package-scripts.json](assets/package-scripts.json): lint and format scripts for `package.json`
