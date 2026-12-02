# Assets, shortcodes, templates, blocks

## Assets

1. Register and enqueue scripts and styles with WordPress functions only.
2. Do not print `<script>` or `<style>` tags. Use `wp_add_inline_script()` or `wp_add_inline_style()`.
3. Pass data to scripts with `wp_add_inline_script()` and `wp_json_encode()`.
4. Use the plugin or theme version as the asset version.
5. Use the `defer` loading strategy for scripts that run after the document loads.
6. Enqueue assets only on pages that use the feature.
7. Declare WordPress script handles, such as `wp-api-fetch`, as dependencies.
8. Do not bundle a library WordPress already includes, such as jQuery.
9. Do not load scripts, styles, fonts, or images from an external server.

## Shortcodes and templates

Shortcodes and content blocks belong in plugins, not themes, so content survives a theme switch.

1. Return a string from a shortcode callback. Do not echo.
2. Merge attributes with `shortcode_atts()` and sanitize each one.
3. Use `ob_start()` and `ob_get_clean()` when a template file produces shortcode output.
4. Keep PHP templates in `templates/`. Keep queries and permission checks out of templates.
5. Escape every value in a template.
6. Use alternative control syntax (`if:` … `endif;`) in templates.

## Blocks

1. Describe each block with a `block.json` file.
2. Register each block from its built `block.json` directory with `register_block_type()`.
3. Name each block `plugin-slug/block-name`.
4. Use `get_block_wrapper_attributes()` on the outer element of server-rendered blocks.
5. Use the `react` skill, if installed, for block editor components.

## Plugin styles

Themes own global styles. Plugins must not fight them.

1. Prefix each class name with the plugin slug.
2. Do not style unprefixed global elements or core classes on public pages.
3. Keep selector specificity low so themes can override the styles.
4. Expose colors, sizes, and spacing as prefixed CSS custom properties.
