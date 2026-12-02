# Testing

## All projects

Run the `php` skill's `references/testing.md` cases too. WordPress adds:

1. Use `@wordpress/env` or an approved local WordPress site for the test environment.
2. Install the release package on a clean test site, not only the development folder.
3. Test on the minimum and current WordPress versions. Test on the minimum and newest supported PHP versions. Also test the versions used in production.
4. Run with `WP_DEBUG` true and public error display off. Fail on PHP notices, deprecations, and `_doing_it_wrong` notices.
5. Check the browser console and the WordPress debug log for new errors.
6. Run WPCS and the JS and CSS linters. See [coding-style.md](coding-style.md#run-the-checks).
7. Test an update over an existing installation. Content, settings, menus, and intentional editor customizations must survive.
8. Record the WordPress version with the other test evidence.

**Not verified:** exact `@wordpress/env` commands depend on the installed package version.
Record the verified commands in the project notes before relying on them.

## Plugins

### Required cases

1. Each protected operation: an allowed role, a denied role, and a logged-out visitor.
2. Each state-changing request: a missing nonce and an incorrect nonce.
3. Each REST route: no authentication, a denied capability, and invalid arguments.
4. Deactivation keeps content, settings, and capabilities.
5. Uninstall keeps all data when the delete setting is off, and removes all plugin data when it is on.
6. Upgrade from the previous released schema version.
7. Each multisite behavior, when the plugin supports multisite.
8. Public output with a default WordPress theme and one third-party theme.

### Tools

1. PHPUnit with the WordPress test library for PHP integration tests.
2. Playwright with `@wordpress/e2e-test-utils-playwright`, run with `wp-scripts test-playwright`.
3. JavaScript unit tests with `wp-scripts test-unit-js`.
4. Plugin Check before each release.

### Plugin Check

Plugin Check is the official WordPress tool that runs the same automated checks the WordPress.org plugin review team uses.
Run it on every plugin, not only WordPress.org plugins. It also finds security, performance, and i18n problems.

1. Install the [Plugin Check plugin](https://wordpress.org/plugins/plugin-check/) on the test site only. Never ship it with your plugin.
2. Run it from **Tools → Plugin Check** in the admin, or with WP-CLI: `wp plugin check acme-board`.
3. Fix every error. Fix each warning, or record why it does not apply.
4. Run it on the release build (after `.distignore` and `composer install --no-dev`).
5. Record the Plugin Check version, the result counts, and the tested commit.

### WordPress.org plugin review readiness

Apply only when the plugin is distributed through WordPress.org.
WordPress publishes the full requirements. Do not copy them here; read them when preparing a submission or release.

1. Pass Plugin Check with no errors.
2. Check the plugin against [release.md](release.md#wordpressorg-plugin-distribution).
3. When a rule is unclear, or before the first submission, read the official sources:
   - [Detailed plugin guidelines](https://developer.wordpress.org/plugins/wordpress-org/detailed-plugin-guidelines/): the binding rules.
   - [Common issues](https://developer.wordpress.org/plugins/wordpress-org/common-issues/): the problems reviewers reject most often.
4. Validate `readme.txt` with the [readme validator](https://wordpress.org/plugins/developers/readme-validator/).
5. Record which guideline version or check date the review used.

## Themes

### Required cases

1. Front page, posts index, single post, page, archive, search results, empty search, and 404. Test both `front-page` and `home` when the site uses a static front page.
2. Pagination, and comments and password-protected posts when the theme supports them.
3. Long titles, missing featured images, galleries, tables, nested menus, and wide and full-width blocks. Use the [Theme Unit Test data](https://developer.wordpress.org/themes/advanced-topics/theme-testing/) as sample content.
4. Keyboard navigation, focus order, the skip link, zoom, narrow screens, and the mobile menu in a real browser.
5. Automated accessibility checks on the main templates.
6. Editor and front end match for typography, content width, and spacing.
7. Block themes: a deployed template change appears, with no stale database override.
8. Child themes: the parent theme updates without losing the child's overrides.
9. Record the theme version, supported versions, and the rollback procedure.

### Theme Check

Theme Check is the WordPress tool that runs the automated checks used for Theme Directory review.

1. Install the [Theme Check plugin](https://wordpress.org/plugins/theme-check/) on the test site only. Never ship it with your theme.
2. Run it from **Appearance → Theme Check** against the release package.
3. Fix every required item. Fix each recommendation, or record why it does not apply.

**Not verified:** Theme Check's admin menu location and its coverage of block themes. Confirm against the installed version before relying on it.

### WordPress.org theme review readiness

Apply only when the theme is distributed through WordPress.org.
Read the official [Theme Directory requirements](https://make.wordpress.org/themes/handbook/review/required/) when preparing a submission. Do not copy them here.
