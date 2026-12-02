# CSS performance

**Goal:** the first screen shows its styles at once, without a flash of unstyled content or a jump in layout.

Measure before you change code for speed. Use the `web-testing` skill's `references/performance.md` for Lighthouse.

## Stylesheets

1. Load the CSS for the first screen in `head` with `<link rel="stylesheet">`.
2. Load large styles for one feature only on the pages that use the feature.
3. Do not put the same large rules inline and in a file.
4. Use version numbers or hashes in file names, so browsers can cache files for a long time.
5. Before you delete a shared rule, check the CSS coverage on each affected page and screen size.

## Fonts

1. Use system fonts when they meet the design.
2. Use WOFF2 files. Load only the weights and character sets that the pages use.
3. Set `font-display: swap` or `optional` on each `@font-face`.
4. Choose a fallback font with similar size, so the text does not jump when the font loads.
5. Preload only the one or two fonts that the first screen uses.
6. Host fonts with the site. Do not load them from another server.

## Animation

1. Animate `transform` and `opacity`. Animating `width`, `height`, `top`, or `left` makes the browser redo the layout.
2. Do not add `will-change` without a measured reason.
3. Limit large shadows, filters, and blur on areas that change often.
4. Give images and embeds a width and height, or `aspect-ratio`, to stop layout shift.
