# Coding style

**Goal:** all CSS in a project looks the same, and each class name says what it styles.

## Formatting

1. Use Prettier for formatting. The `javascript` skill's `assets/.prettierrc.json` applies to CSS too.
2. Use Stylelint with [../assets/.stylelintrc.json](../assets/.stylelintrc.json).
3. Run `npx stylelint "**/*.css"` and `npx prettier --check .` before a hand-in. Use `--fix` and `--write` to correct.
4. Do not disable a Stylelint rule for a whole file. Disable it for one line, with a comment that says why.
5. The color rules do not apply to the tokens file. The configuration's `overrides` block names that file. Rename the file in the block when the project uses another name.

## Names

| Item | Form | Example |
| --- | --- | --- |
| Class | lowercase with hyphens, named for the component and its part | `.order-summary__total` |
| Variant | Component + `--` + variant | `.button--danger` |
| Custom property | lowercase with hyphens, named for the purpose | `--space-4`, `--color-danger` |
| File | lowercase with hyphens | `order-form.css` |

1. Add one project prefix, such as `app-`, when names can collide with other code.
2. Do not name a class for its position or its look: not `.left-box` or `.red-text`.
3. Do not rename a class that JavaScript, templates, or tests use, without updating them in the same change.

## Files

| Project | Put styles in |
| --- | --- |
| Static site, no build | `public/assets/styles/` |
| Site with a bundler | `src/styles/` |

1. Keep `tokens.css` for tokens and `base.css` for element defaults.
2. Put reusable component styles in `components/<name>.css`, or beside the component when the project keeps files together.
3. Put styles for one page in `pages/<name>.css`.
4. Do not edit generated CSS. Change the source.
5. Do not make copies with numbers, such as `layout-final2.css`.
