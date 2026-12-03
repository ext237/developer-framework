---
name: css
description: CSS standards for layout, design tokens, spacing, forms, accessibility, performance, formatting, and testing. Use when writing, changing, reviewing, or testing stylesheets, component styles, layouts, or design tokens, including CSS inside a framework such as WordPress.
---

# CSS

These rules apply to all CSS.
A framework skill (such as `wordpress`) can replace a formatting or naming rule for the files that framework owns.
The framework skill names each replacement in its own table.

## Project conventions

Class names, token names, and file names in this skill are examples, not requirements.

1. Use the project's existing naming convention and layout method when it has one.
2. For a new project, choose a convention. You can use the examples here, or another method.
3. Record the convention in the project documentation: the class naming pattern, the token names, and the layout classes.
4. Follow the recorded convention in each change. Do not mix two conventions in one project.

## Always apply

1. Use modern CSS that works in the current Chrome, Edge, Firefox, and Safari. Check support before you use a new feature.
2. Use Grid for two-dimensional layouts and Flexbox for one row or one column. Use `gap` for space between children. Never use tables, iframes, or floats for layout.
3. Write mobile-first styles. Add media queries for wider screens, such as `@media (width >= 48rem)`.
4. Put repeated values (colors, spacing, sizes, radii, shadows) into CSS custom properties. Reuse existing tokens.
5. Use `rem` for font sizes and spacing, `em` for letter spacing, and no unit for line height. Use logical properties, such as `padding-inline`.
6. Use class selectors with low specificity. Do not style IDs. Do not use `!important` without a comment that says why.
7. Never remove the focus outline without a visible replacement. Use `:focus-visible`.
8. Meet contrast: 4.5:1 for normal text, 3:1 for large text and for controls.
9. Make each click target at least 24 by 24 CSS pixels. Use 44 for primary controls and touch screens.
10. Stop or shorten animations when the user sets `prefers-reduced-motion: reduce`.
11. Set the font size of mobile form fields to 16 pixels or more. Smaller text makes iPhones zoom.
12. Do not use CSS to hide data or controls as a permission check.

## Read more only when needed

| When the task involves | Read |
| --- | --- |
| Units, fonts, type scale, headings, letter spacing, fluid sizes | [references/typography.md](references/typography.md) |
| Tokens, spacing scale, corner radius, buttons, form fields | [references/layout.md](references/layout.md) |
| Flexbox and Grid layouts: stacks, rows, sidebars, card grids, columns | [references/flex-grid.md](references/flex-grid.md) |
| Loading stylesheets, fonts, animation cost | [references/performance.md](references/performance.md) |
| Naming, formatting, file layout, running the linter | [references/coding-style.md](references/coding-style.md) |
| Style injection, untrusted style values, content security policy | [references/security.md](references/security.md) |
| Writing or running tests | [references/testing.md](references/testing.md) |
| Reviewing a change | [references/review.md](references/review.md) |

## Tools and files

- [tools.json](tools.json): Stylelint and Prettier, with check and install commands.
- [assets/.stylelintrc.json](assets/.stylelintrc.json): Stylelint rules.
- [assets/tokens-template.css](assets/tokens-template.css): design tokens for type, spacing, radius, controls, light and dark colors, shadows, and layers. Copy to `tokens.css`. The `ui-design` skill explains the color, shadow, and layer choices.
- [assets/layout-template.css](assets/layout-template.css): example layout classes for the layouts in `flex-grid.md`. Copy to `layout.css`.
- [assets/base-template.css](assets/base-template.css): a small reset, body text, article headings, focus, buttons, and fields. Copy to `base.css`.
- The `javascript` skill's `assets/.editorconfig` covers CSS files too.
