# Image checks

**Goal:** each image on each page is the right size, format, and weight for the space it fills. Pages then meet the performance budget and search rankings do not suffer.

Lighthouse checks images too, but only on one page, at one screen width, and above a savings limit.
The image checker checks each image, at each screen width, and fails when one image breaks a rule.

## Run the checker

```sh
node <skill-path>/scripts/check_images.mjs --markdown test-results/images.md --json test-results/images.json \
    http://localhost:8888/ http://localhost:8888/about/
```

Put many URLs in a file, one per line, and use `--urls pages.txt`. Lines that start with `#` are comments.
Add `test-results/` to `.gitignore`.

The checker is read-only. It never changes images or files.

| Option | Default | Meaning |
| --- | --- | --- |
| `--viewports` | `375,768,1280` | Screen widths to test, in CSS pixels |
| `--dpr` | `2` | Screen density. Most phones and laptops are 2 or more. |
| `--max-ratio` | `1.5` | Fail when a file is more than this many times wider than the screen needs |
| `--max-kb` | `200` | Fail when one image file is larger than this |
| `--min-kb` | `10` | Do not report size and format problems for files smaller than this |
| `--json` | none | Write all findings as JSON |
| `--markdown` | none | Write a report, one section per page, ready for a GitHub issue |

Exit 0 means no failures. Exit 1 means one or more images fail. Exit 2 means Playwright is missing, no URLs were given, or a page did not load.

## Problems and fixes

| Problem | Severity | Meaning | Fix |
| --- | --- | --- | --- |
| BROKEN | Fail | The image did not load. | Fix the URL. |
| OVERSIZED | Fail | The file is much wider than its box needs, such as 1,200 px in a 120 px box. | Serve a file near the needed width. Add `srcset` and `sizes`. |
| FORMAT | Fail | A PNG, JPEG, or GIF file where WebP or AVIF is smaller | Convert to WebP or AVIF. Keep the original as the source file. |
| HEAVY | Fail | The file is larger than the size limit. | Compress, resize, or convert. |
| NO_DIMENSIONS | Fail | The `img` has no `width` and `height`, and no CSS `aspect-ratio`. | Add them. The page then saves space and does not jump. |
| LAZY_ABOVE_FOLD | Fail | An image on the first screen has `loading="lazy"`. | Remove it. Add `fetchpriority="high"` to the main image. |
| NOT_LAZY | Warn | An image below the first screen loads at once. | Add `loading="lazy"`. |
| NO_SRCSET | Warn | An image 300 px or wider has one file for all screens. | Add `srcset` and `sizes`. |

SVG files are not checked for size or format. They are vector images.

## Fix images

1. Keep the original, full-quality file as the source. Make smaller copies from it. Do not overwrite it.
2. Make two or three widths of each large image, such as 480, 960, and 1600 px.
3. Use `srcset` and `sizes`, so the browser picks the right file:

```html
<img src="photo-960.webp" alt="Office entrance"
     srcset="photo-480.webp 480w, photo-960.webp 960w, photo-1600.webp 1600w"
     sizes="(width >= 48rem) 50vw, 100vw" width="960" height="640" loading="lazy">
```

4. Review each changed image by eye before you commit. Compression can blur text and edges.

### WordPress

WordPress makes several sizes of each upload and adds `srcset` to images it outputs.

1. Output images with `wp_get_attachment_image()` and a registered size, not a hand-written `<img>` with the full file.
2. Register sizes for the theme's boxes with `add_image_size()`.
3. Turn on WebP output for new uploads with the `image_editor_output_format` filter. Check that the server's image library supports WebP.
4. Do not edit files in `wp-content/uploads/` directly. WordPress keeps records of each size.

## Report problems

1. Run the checker in CI on the main pages. A failure blocks the merge.
2. When a problem is not fixed in the same change, draft one GitHub issue per page from the `--markdown` report.
3. Ask the project owner before you create the issue, unless the project's `AGENTS.md` permits issues without asking.
4. Before you create an issue, search for an open issue for the same page. Update it in place of a new one.
