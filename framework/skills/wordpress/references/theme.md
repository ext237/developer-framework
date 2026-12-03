# Themes

Apply the rules for the theme architecture in use: block theme or classic theme.
For WordPress.org distribution, also see [release.md](release.md#wordpressorg-theme-distribution).

## Responsibility and portability

1. The theme owns layout, typography, colors, navigation presentation, and templates.
2. Put features that must survive a theme switch in a plugin. Example: a plugin registers and stores a company directory; the theme controls how it looks.
3. Do not register post types or taxonomies, or store content, in a theme.
4. Let editors control business hours, contact details, menus, and page copy through WordPress. Do not embed client content, production URLs, or database IDs in template files.
5. To customize a third-party theme, use a child theme for file overrides so parent updates keep the changes. Keep overrides small and review them after each parent update.

## Required files and template hierarchy

| Decision | Block theme | Classic theme |
| --- | --- | --- |
| Required files | Root `style.css` with a theme header, and `templates/index.html` | Root `style.css` with a theme header, and `index.php` |
| Shared layouts | Block templates in `templates/`, template parts in `parts/` | PHP templates; shared markup through `get_template_part()` |
| Design settings | Editor controls, presets, and default styles in `theme.json` | Register supported features on `after_setup_theme`. Use editor styles or `theme.json` to match the editor to the site. |
| Post and page content | Post Content block in singular templates that show editor content | `the_content()` inside the Loop |

1. Add a specialized template only when its layout differs from the fallback.
2. Use `front-page` for the site front page and `home` for the posts index. Test both when the site uses a static front page.
3. Classic themes: include `language_attributes()` and `body_class()`. Call `wp_head()` before `</head>`, `wp_body_open()` right after `<body>`, and `wp_footer()` before `</body>`.
4. Block themes: save approved Site Editor design changes into the theme files when every installation must get them.
5. Block themes: when a deployed file change does not appear, check for a saved template override in the database. It takes precedence over the file.

## Theme folder layout

```text
acme-theme/
    style.css        Theme header and base styles.
    functions.php    Guard, constants, require inc/ files, hook registration.
    theme.json       Design settings and styles.
    templates/       Block templates (block themes).
    parts/           Template parts (block themes).
    patterns/        Block patterns.
    template-parts/  PHP partials for get_template_part() (classic themes).
    inc/             PHP classes and topic-named utilities, one class per file.
    assets/css/ js/ images/ fonts/
    languages/
    screenshot.png
    readme.txt
```

Keep `functions.php` small. Put feature code in `inc/` with `class-*.php` file names.

## WordPress APIs in templates

1. Use the main query for the primary listing.
2. After a secondary loop that calls `the_post()`, call `wp_reset_postdata()` so later template tags use the correct post.
3. Use WordPress functions for site URLs, asset paths, menus, and media.
4. Use `get_theme_file_uri()` and `get_theme_file_path()` for theme assets so a child theme can override them.
5. Use `get_stylesheet_directory()` for child-theme files and `get_template_directory()` for parent-theme files.

## Output

1. Escape each dynamic value for its destination. See [security.md](security.md#output).
2. Do not wrap `the_content()` in a plain-text escape function. It breaks formatted content and blocks.
3. For a custom settings form, check the capability and verify a nonce before saving. Validate closed sets against allowed values; sanitize free-form input by type.

## Accessibility

1. Use semantic landmarks, one main content region, and headings that describe their sections.
2. Provide a working skip link to the main content.
3. Use links for navigation and buttons for actions. Give icon-only controls accessible names.
4. Keep `aria-expanded` on a menu toggle in step with the visible menu.
5. Make every navigation level and control operable by keyboard. Keep focus visible, including beneath sticky headers.
6. When a modal closes, return focus to the control that opened it.
7. Keep meaningful Media Library alt text. Use empty alt text for purely decorative images.
8. Give form fields visible labels and associate error messages with their fields.
9. Check text and control contrast, narrow-screen reflow, and zoom. Respect reduced-motion preferences.
10. Do not rely on color alone to show a state.

## Design presets in theme.json

The `css` skill's `references/typography.md` and `references/layout.md` give the values. In a theme, `theme.json` holds them.

1. Define font families, font sizes, and spacing sizes as presets in `theme.json`. The editor and the site then use the same values.
2. Give presets role names, such as `body`, `caption`, and `heading-large`. Do not name them for a size, such as `24px`.
3. For a fluid heading size, set `fluid.min` and `fluid.max` in `rem`.
4. Use the generated custom properties in CSS, such as `var(--wp--preset--font-size--heading-large)`. Do not repeat the values.
5. Point the `css` skill's tokens to the presets: `--text-4xl: var(--wp--preset--font-size--heading-large);`.
6. Put values for one component in that component's stylesheet or block style, not in `theme.json`.
7. The base heading margins have the lowest priority. Override them with block or component classes where a block needs other spacing.

```json
{
    "settings": {
        "typography": {
            "fluid": true,
            "fontSizes": [
                { "slug": "caption", "name": "Caption", "size": "0.875rem", "fluid": false },
                { "slug": "body", "name": "Body", "size": "1rem", "fluid": false },
                { "slug": "heading-large", "name": "Heading large", "size": "2.5rem", "fluid": { "min": "2rem", "max": "2.5rem" } }
            ]
        }
    }
}
```

## Assets and images

1. Enqueue styles and scripts through WordPress with dependencies and a version that changes when the file changes. See [frontend.md](frontend.md#assets).
2. Load feature-specific assets only on pages or blocks that use them.
3. Use `wp_get_attachment_image()` for Media Library images in PHP templates. Request a suitable size and keep the generated dimensions, `srcset`, and loading attributes.
4. Keep shared design values in one place (`theme.json` or CSS custom properties).
5. Make editor and front-end typography, content width, and spacing match, so editors can predict the published result.

## Sources

- [Theme Handbook](https://developer.wordpress.org/themes/)
- [Template hierarchy](https://developer.wordpress.org/themes/templates/template-hierarchy/) and [classic template files](https://developer.wordpress.org/themes/classic-themes/basics/template-files/)
- [Global settings and styles](https://developer.wordpress.org/themes/global-settings-and-styles/) and [including assets](https://developer.wordpress.org/themes/core-concepts/including-assets/)
- [Accessibility coding standards](https://developer.wordpress.org/coding-standards/wordpress-coding-standards/accessibility/)
