# Testing

## All projects

Run the `php` skill's `references/testing.md` cases too. WordPress adds:

1. Use `@wordpress/env` or an approved local WordPress site for development tests.
2. Test on the minimum and current WordPress versions. Test on the minimum and newest supported PHP versions. Also test the versions used in production.
3. Run with `WP_DEBUG` true and public error display off. Fail on PHP notices, deprecations, and `_doing_it_wrong` notices.
4. Check the browser console and the WordPress debug log for new errors.
5. Run WPCS and the JS and CSS linters. See [coding-style.md](coding-style.md#run-the-checks).

Verify the `@wordpress/env` commands for the installed version. Record them in the project notes before use.

## Deploy to a test site

1. After [independent code review](review.md#independent-code-review), build the release package from the reviewed commit.
2. Install the package on a clean test site. If a prior release exists, also install it over the prior release. Verify that content, settings, menus, and intentional editor changes survive the update.
3. For final compatibility checks, use staging with the target WordPress and PHP versions, active plugins, theme, and relevant hosting settings.
4. Restrict access to staging. Use synthetic records and test accounts. Remove customer data and production secrets from any staging copy before testing.
5. Use sandbox accounts for external services. Route email to a test inbox or a mail catcher. Disable any live integration that cannot use a sandbox.
6. Record the commit, package name and SHA-256 checksum, WordPress and PHP versions, and staging settings that affect the checks.

## Run the full test set

1. Run all applicable QA, security, and regression cases on the deployed release package. Include the plugin or theme cases below.
2. Test valid input, omitted fields, invalid input, and values below, at, and above each limit.
3. Test repeated requests and external service errors or timeouts when the feature can encounter them.
4. Compare the response and saved records with the expected result. Include notifications, scheduled jobs, and external calls when the operation uses them. Confirm that rejected or repeated requests cause only the changes that the feature spec permits.
5. Check related site workflows with the package active. For changes to public screens, check the browsers and screen sizes in the project spec.
6. Record each result in the QA and SEC records. Record the reason when a required case did not run.
7. Send failures to the developer. If the package changes, review the change, deploy the new package, and run again the checks that the change affects. The `definition-of-done` skill's `references/test-scope.md` gives the scope.

## Plugins

### Required cases

1. Each protected operation: an allowed role, a denied role, and a logged-out visitor.
2. Each state-changing request: a missing nonce and an incorrect nonce.
3. Each REST route: expected access while logged out, with an allowed user, and with a denied user. Check invalid arguments.
4. Deactivation keeps content, settings, and capabilities.
5. Uninstall keeps all data when the delete setting is off, and removes all plugin data when it is on.
6. Upgrade from the previous released schema version.
7. Each multisite behavior, when the plugin supports multisite.
8. Public output with a default WordPress theme and one third-party theme.
9. For record-level permissions, test two accounts with the same role and different access to the same record.
10. For uploads, test accepted files, rejected types, and the size limit. Check access to stored files and confirm the server cannot execute them.
11. After activation and upgrade, test the normal site workflows. For data changes, check the saved values and the effect of running the upgrade again.

### Tools

1. PHPUnit with the WordPress test library for PHP integration tests.
2. Playwright with `@wordpress/e2e-test-utils-playwright`, run with `wp-scripts test-playwright`.
3. JavaScript unit tests with `wp-scripts test-unit-js`.
4. Plugin Check before each release.

### Plugin Check

Plugin Check is the official WordPress tool that runs the same automated checks the WordPress.org plugin review team uses.
Run it on every plugin, including private plugins. It flags possible security, performance, and i18n problems.

1. Install the [Plugin Check plugin](https://wordpress.org/plugins/plugin-check/) on the test site only. Never ship it with your plugin.
2. Run it from **Tools → Plugin Check** in the admin, or with WP-CLI: `wp plugin check acme-board`.
3. Fix every error. Fix each warning, or record why it does not apply.
4. Run it on the release build (after `.distignore` and `composer install --no-dev`).
5. Record the Plugin Check version, the result counts, and the tested commit.
6. Use the independent code review and the QA and SEC results to make the release decision.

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
10. Check template output with dynamic content. For custom theme settings, test allowed and denied saves and verify the saved values.

### Theme Check

Theme Check is the WordPress tool that runs the automated checks used for Theme Directory review.

1. Install the [Theme Check plugin](https://wordpress.org/plugins/theme-check/) on the test site only. Never ship it with your theme.
2. Run it from **Appearance → Theme Check** against the release package.
3. Fix every required item. Fix each recommendation, or record why it does not apply.

**Not verified:** Theme Check's admin menu location and its coverage of block themes. Confirm against the installed version before relying on it.

### WordPress.org theme review readiness

Apply only when the theme is distributed through WordPress.org.
Read the official [Theme Directory requirements](https://make.wordpress.org/themes/handbook/review/required/) when preparing a submission. Do not copy them here.

## Sources

- [Wordfence guidance for testing custom WordPress plugins and themes](https://www.wordfence.com/blog/2026/12/building-custom-wordpress-plugins-and-themes-what-to-test-and-why/)
