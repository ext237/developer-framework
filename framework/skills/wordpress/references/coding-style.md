# Naming, formatting, and documentation

Formatting is enforced by tools. Run them; do not format by hand. See [Run the checks](#run-the-checks).

## Formatting (WPCS)

- Tabs for indentation; spaces only for alignment inside a line. Set the editor tab width to 4.
- Spaces inside parentheses of control structures and calls: `foo( $bar )`.
- Braces on all control structures. `elseif`, not `else if`.
- Yoda order for `==`, `!=`, `===`, `!==`. Not for `<`, `>`, `<=`, `>=`.
- Long array syntax `array()`, not `[]`.
- Single quotes for strings without interpolation.
- No short open tags and no short ternary `?:`.
- Declare visibility on every property, method, and class constant.
- One class, interface, trait, or enum per file.
- Do not use `wp_`, `WordPress`, `_`, or `__` prefixes for plugin names.
- Preserve hook names, function signatures, and array keys that WordPress defines.

## Names

Replace `acme-board` / `acme_board` with the plugin or theme slug and prefix. The table uses plugin examples; themes follow the same forms with the theme slug. Theme classes live in `inc/`.

| Element | Form | Example |
| --- | --- | --- |
| Plugin folder, main file, text domain | Slug with hyphens | `acme-board/acme-board.php` |
| Root namespace | Capitalized words with underscores | `Acme_Board` |
| Class, interface, trait, enum | Capitalized words with underscores; acronyms in capitals | `REST_Companies_Controller` |
| Class file | `class-` + lowercase name with hyphens | `class-rest-companies-controller.php` |
| Global function | Prefix + verb + noun | `acme_board_get_sections()` |
| Method, variable, parameter | Lowercase with underscores | `$company_id` |
| Boolean | Name the true condition | `$has_contacts` |
| Global constant | Uppercase prefix + name | `ACME_BOARD_VERSION` |
| Class constant | Uppercase with underscores | `META_SUITE` |
| Action hook | Prefix + noun + past-tense event | `acme_board_company_saved` |
| Filter hook | Prefix + filtered value | `acme_board_sort_key` |
| Option | Prefix + name | `acme_board_settings` |
| Private meta key | `_` + prefix + name | `_acme_board_suite` |
| Post type, taxonomy | Prefix + singular noun | `acme_board_company` |
| Capability | Prefix + verb | `acme_board_manage` |
| Nonce action / field | Prefix + action; `_` + prefix + `nonce` | `acme_board_save_settings`, `_acme_board_nonce` |
| REST namespace / route | Slug + version; plural nouns | `acme-board/v1`, `/companies/(?P<id>\d+)` |
| Shortcode | Prefix | `[acme_board]` |
| Block name | Slug + block name | `acme-board/directory` |
| Script or style handle | Slug + purpose | `acme-board-admin-grid` |
| Admin page slug | Slug + page | `acme-board-settings` |
| Transient, cache group, cron hook | Prefix + name | `acme_board_daily_cleanup` |
| Custom table | DB prefix + project prefix + plural noun | `{$wpdb->prefix}acme_board_logs` |
| JS function or variable | `camelCase` | `renderCompanyRow()` |
| JS data object | `camelCase` prefix + purpose | `acmeBoardSettings` |
| CSS class | Slug + component + part | `acme-board-company-row` |
| CSS custom property | Slug + role | `--acme-board-stripe` |
| JS, CSS, template file | Lowercase with hyphens | `admin-grid.js` |

## Types

1. Put all plugin classes in the root namespace. Load classes with `require_once` or one plugin-owned autoloader.
2. No scalar types on hook callback parameters. Validate each value in the callback.
3. No return type on a filter callback that can return the received value.
4. No `declare(strict_types=1);`.
5. Otherwise follow the types rules in the `php` skill's `references/design.md`, limited to the minimum PHP version.

## DocBlocks and comments

1. Each PHP file: header DocBlock with summary, `@package`, `@since`.
2. Each class: summary and `@since`.
3. Each function and method: summary, `@since`, `@param`, `@return`.
4. Start each summary with a third-person verb ("Returns", "Registers") and end it with a period.
5. Use the plugin or theme version in `@since`, `x.y.z` format.
6. Align `@param` type, variable, and description columns with spaces. Document array keys with indented `@type` lines.
7. Put a DocBlock immediately before each `do_action()` and `apply_filters()` call, without `@return`. For a repeated hook, write a one-line comment naming the file with the full DocBlock.
8. Use `//` for single-line comments. Do not start an inline comment with `/**`.
9. Document JavaScript functions with JSDoc.
10. Otherwise follow the PHPDoc content rules in the `php` skill's `references/coding-style.md`. Write the comment text with the `asd-ste100` skill's `references/comments.md` rules.

```php
/**
 * Returns the published companies in a section, sorted by name.
 *
 * @since 1.0.0
 *
 * @param int   $section_id Section term ID.
 * @param array $args {
 *     Optional. Query arguments.
 *
 *     @type int $limit Maximum number of companies. Default 500.
 * }
 * @return WP_Post[] Published companies. An empty array when the section has none.
 */
function acme_board_get_section_companies( $section_id, $args = array() ) {
	$args = wp_parse_args( $args, array( 'limit' => 500 ) );

	/**
	 * Filters the maximum number of companies in one section query.
	 *
	 * @since 1.0.0
	 *
	 * @param int $limit      Maximum number of companies.
	 * @param int $section_id Section term ID.
	 */
	$limit = (int) apply_filters( 'acme_board_section_limit', $args['limit'], $section_id );

	return get_posts(
		array(
			'post_type'      => 'acme_board_company',
			'posts_per_page' => $limit,
			'orderby'        => 'title',
			'order'          => 'ASC',
			'no_found_rows'  => true,
			'tax_query'      => array(
				array(
					'taxonomy' => 'acme_board_section',
					'terms'    => absint( $section_id ),
				),
			),
		)
	);
}
```

## Run the checks

Set up once, after human approval of the development dependency:

```sh
composer config allow-plugins.dealerdirect/phpcodesniffer-composer-installer true
composer require --dev wp-coding-standards/wpcs:"^3.0"
```

Copy [../assets/phpcs.xml.dist](../assets/phpcs.xml.dist) and [../assets/.editorconfig](../assets/.editorconfig) to the plugin root.
Merge [../assets/package-scripts.json](../assets/package-scripts.json) into `package.json` when `@wordpress/scripts` is approved.
The `prefixes` property in `phpcs.xml.dist` is mandatory: the prefix sniff does not run without it.

Run from the plugin root. Any nonzero exit code is a failure.

```sh
vendor/bin/phpcs
npm run lint:js
npm run lint:css
```

Use `vendor/bin/phpcbf` to fix formatting, then review the diff.
Do not add `phpcs:ignore` without a reason in the same comment and reviewer approval.
