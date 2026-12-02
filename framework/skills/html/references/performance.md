# Loading resources

**Goal:** the first screen appears without delay or layout jumps, and the page loads only what it uses.

Measure with the `web-testing` skill's `references/performance.md`.

## CSS and scripts

1. Put the stylesheets for the first screen in `head`.
2. Load modules with `<script type="module">`. Load ordered classic scripts in `head` with `defer`.
3. Use `async` only for scripts that do not depend on other code.
4. Do not put large scripts in `head` without `defer` or `type="module"`.

## Images

1. Give each image `width` and `height`, so the browser saves space for it.
2. Use `srcset` and `sizes` for large images. Use AVIF or WebP when the site supports them.
3. Add `loading="lazy"` to images below the first screen.
4. Do not lazy-load the main image of the first screen. Give it `fetchpriority="high"`.

## Hints

1. Use `<link rel="preload">` only for a measured critical file, with the right `as` value. Fonts also need `crossorigin`.
2. Use `<link rel="preconnect">` only for a required external server.
3. Do not prefetch each link. Never prefetch a URL that changes data.

## Page updates

1. Keep links working without scripts when the page can.
2. Keep the URL, the history, and the typed values during a partial update.
3. Keep the page short: do not repeat large hidden blocks of markup.
