# WordPress review checks

Run these alongside the `php` skill's review checks and the security checks in [security.md](security.md).

## All projects

- Each global name uses the plugin or theme prefix.
- Hook callbacks are named (no closures), have untyped parameters, and validate them inside.
- Filters return the received type and do not echo.
- Files omit `declare(strict_types=1);`.
- Assets load only where the feature needs them; nothing loads from external servers.
- All user-facing strings are translatable with the literal text domain.
- Queries are bounded and cached where repeated. No meta reads inside a loop.
- The change adds no build step or bundled library that the task did not request.
- DocBlocks are present and hooks are documented at their call sites.
- `readme.txt` is updated when behavior, requirements, or external services changed.
- WPCS and the JS and CSS linters pass. Record each command and exit code.

## Plugins

- Deactivation and uninstall keep all data unless the delete setting is on.
- Plugin styles are prefixed and do not override theme styles globally.
- Plugin Check passes.

## Themes

- The theme stores no content and registers no post types or taxonomies; those live in a plugin.
- Templates contain no client content, production URLs, or database IDs.
- `the_content()` is not wrapped in an escape function; other dynamic output is escaped.
- Secondary loops call `wp_reset_postdata()`.
- Theme assets use `get_theme_file_uri()` so child themes can override them.
- Landmarks, skip link, keyboard access, visible focus, and `aria-expanded` on menu toggles work.
- Classic themes call `wp_head()`, `wp_body_open()`, and `wp_footer()`.
- Theme Check passes.
