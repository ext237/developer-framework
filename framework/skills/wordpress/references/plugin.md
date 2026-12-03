# Plugins

Apply to WordPress plugins. For themes, read [theme.md](theme.md).

## Compatibility

1. Record the minimum WordPress version in the `Requires at least` header and the minimum PHP version in `Requires PHP`.
2. Do not declare a PHP minimum lower than the minimum of the declared WordPress version.
3. Use only PHP syntax and WordPress functions (by `@since`) that the declared minimums support.
4. Set `minimum_wp_version` in `phpcs.xml.dist` to the declared minimum WordPress version.
5. Record multisite support as supported, network-only, or not supported.
6. Record whether the plugin is for WordPress.org distribution. See [release.md](release.md).

**Verified 2026-12-01:** WordPress 7.0 and later require PHP 7.4 or later. WordPress recommends PHP 8.3.
Check the WordPress requirements page again before you change a minimum version.

## Main plugin file

1. Name the main file for the plugin folder, such as `acme-board/acme-board.php`.
2. Put the header comment only in the main file, with `Plugin Name`, `Description`, `Version`, `Requires at least`, `Requires PHP`, `Author`, `License`, `License URI`, and `Text Domain`.
3. Add `Requires Plugins` with WordPress.org slugs when the plugin needs another plugin.
4. Add `Update URI` only when the plugin is not distributed through WordPress.org.
5. Keep `Description` under 140 characters.
6. Define the version, main file, directory path, and URL as prefixed constants.
7. Keep the main file small. It loads the bootstrap class and registers lifecycle hooks.

```php
<?php
/**
 * Plugin Name:       Acme Board
 * Description:       Shows a searchable tenant directory for an office building.
 * Version:           1.0.0
 * Requires at least: 6.5
 * Requires PHP:      7.4
 * Author:            Example Author
 * License:           GPL-2.0-or-later
 * License URI:       https://www.gnu.org/licenses/gpl-2.0.html
 * Text Domain:       acme-board
 *
 * @package Acme_Board
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

define( 'ACME_BOARD_VERSION', '1.0.0' );
define( 'ACME_BOARD_FILE', __FILE__ );
define( 'ACME_BOARD_DIR', plugin_dir_path( __FILE__ ) );
define( 'ACME_BOARD_URL', plugin_dir_url( __FILE__ ) );

require_once ACME_BOARD_DIR . 'includes/class-plugin.php';

register_activation_hook( __FILE__, array( 'Acme_Board\Plugin', 'activate' ) );
register_deactivation_hook( __FILE__, array( 'Acme_Board\Plugin', 'deactivate' ) );

add_action( 'plugins_loaded', array( 'Acme_Board\Plugin', 'init' ) );
```

## Load order

1. At file load, only define symbols and register hooks. Do not query, output, or write data.
2. Register post types, taxonomies, and post meta on `init`.
3. Register REST routes on `rest_api_init`.
4. Register admin menus on `admin_menu`.
5. Enqueue public assets on `wp_enqueue_scripts` and admin assets on `admin_enqueue_scripts`.
6. Do not call translation functions before `init`.

## Activation, upgrade, deactivation, uninstall

1. On activation, add capabilities, add default options, register post types, and flush rewrite rules.
2. Do not flush rewrite rules on ordinary requests.
3. Store the installed data schema version in a prefixed option. Run upgrade routines when it is lower than the code version.
4. Do not use the activation hook for upgrades. WordPress does not run it when a plugin updates.
5. On deactivation, remove scheduled events and flush rewrite rules. Do not delete content, settings, capabilities, or tables.
6. Add a "Delete all plugin data on uninstall" setting on the plugin's settings screen. Default: off.
7. Put data removal in a root `uninstall.php`. Exit when `WP_UNINSTALL_PLUGIN` is not defined, or when the delete setting is off.
8. When the setting is on, delete all plugin data: content, meta, settings, capabilities, custom tables, transients, and scheduled events.
9. On multisite, read the delete setting and remove data separately for each site.
10. Do not activate or deactivate other plugins. Use `Requires Plugins` for dependencies.

## Hooks and extensibility

1. Register callbacks as named functions or class methods. Do not pass closures: other code cannot remove them.
2. Set the accepted argument count when a callback needs more than one argument.
3. Use the default priority of 10. Comment any other priority.
4. Return a value of the received type from each filter. Do not echo from a filter.
5. Validate hook callback parameters inside the callback.
6. Add filters where site owners need to change plugin data or output, and actions at lifecycle points other code needs.
7. Write dynamic hook names with braces inside double quotes, such as `"acme_board_{$event}"`.
8. Do not remove core hooks or other plugins' hooks without approval.

## Admin screens and settings

1. Use `add_menu_page()` and `add_submenu_page()` with the required capability.
2. Use the Settings API. `settings_fields()` adds the nonce field.
3. Load admin assets only on plugin screens. Compare `$hook_suffix` first.
4. Use core admin classes: `wrap`, `button`, `notice`, `form-table`.
5. Show admin notices only on related screens. Make each dismissible or self-clearing, and state the action that resolves it.
6. Do not add advertisements to the dashboard.
7. Make admin controls and forms accessible: labels, keyboard use, visible focus.

## Folder layout

```text
acme-board/
    acme-board.php        Main file: header, guard, constants, bootstrap.
    uninstall.php         Data removal when the plugin is deleted.
    readme.txt            WordPress.org readme.
    LICENSE
    composer.json / composer.lock
    package.json / package-lock.json
    phpcs.xml.dist
    .editorconfig
    .distignore           Files excluded from the release package.
    includes/             PHP classes, one class per file.
        class-plugin.php  Bootstrap class that registers hooks.
        admin/            Admin screens and settings classes.
        rest/             REST controller classes.
    templates/            Public PHP view templates.
    assets/css/ js/ images/ Directly served files.
    languages/            Translation templates.
    tests/php/            PHPUnit tests.
    specs/                Playwright end-to-end tests.
```

1. Put all PHP classes in `includes/`. Do not add `classes/`, `lib/`, or `src/` PHP roots.
2. Add a feature subdirectory under `includes/` when a feature has three or more class files.
3. Serve scripts and styles from `assets/` without a build step.
4. With an approved build step, put sources in `src/` and output in `build/`. Do not keep one file type in both `assets/` and `src/`.
5. Do not commit `build/`, `node_modules/`, or `vendor/`.
6. Keep `uninstall.php` at the root. Keep each `block.json` in its block's directory.
7. Keep WordPress.org banners, icons, and screenshots in the SVN `assets/` directory, not in the plugin.
8. Do not add catch-all `helpers/`, `utils/`, or `common/` directories. Put shared utilities in topic-named files, such as `includes/class-date-format.php`, following the `code-design` skill.
