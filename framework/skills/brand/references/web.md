# Brand websites

Read this file for a brand or marketing website, a landing page, a store page, or a WordPress theme.
Use the `css` skill for the code and the tokens, and the `ui-design` skill for hierarchy, spacing, and contrast.

## Brand tokens

1. Put the brand choices in brand tokens on top of the `css` skill's tokens template. Brand tokens hold fonts, colors, radius, texture, and shapes.
2. Map each brand color to a color role from the `ui-design` skill: surface, text, accent, and status. Check the contrast of each pair in each theme.
3. In a WordPress block theme, put the brand tokens in `theme.json`. The `wordpress` skill has the rules.
4. Use fonts that the brand has a license for. Host them with the site. Load two families or fewer.

## Signature element

Give the site one signature element from the brief. It makes the site recognizable. Examples:

1. A custom shape for the header or the hero, from the product or the place. Example: the outline of a coffee bag.
2. A texture from the place, such as paper or brick, at low opacity on the background.
3. A small detail that repeats, such as a stamp, a stitch line, or a hand-drawn underline.
4. Real photos of the place, the people, or the process, in place of stock photos.

Keep it to one or two elements. Do not change navigation, buttons, or forms to make them unusual.

## Generic web defaults

Use one of these only when the brief gives a reason.

| Area | Generic default |
| --- | --- |
| Hero | A small pill label or an uppercase monospace label above the title, often with an emoji. Headline text with a gradient. Animated gradient blobs behind the text. |
| Motion | Headlines that blur in or slide in on load or on scroll. Each section that fades in. |
| Layout | Hero, three feature cards with icons, a logo strip, testimonials, and a call-to-action band, in that order |
| Style | Purple-to-blue gradients. Glass panels on each surface. The same large radius on each element. |
| Images | Flat illustrations of people with no faces. Stock icons as decoration. 3D blobs. |
| Type | The default font of the template or the UI kit, with no reason from the brief |
| "Refined" default | An olive or clay accent on an off-white page, `//` marks in headings, and a serif heading font next to tiny code-font labels |

## Common bugs

These bugs make a site look unfinished. Avoid them on each site.

1. Shadows cut off at an edge. A parent with `overflow: hidden` or `overflow: clip` cuts the shadow of its children. Remove the overflow rule, or give the parent padding for the shadow.
2. A select arrow against the right edge. Give a custom select arrow space from the edge, and the same inline padding as the text fields.
3. Text on a photo with low contrast in some crops. Check the hero at each width.

## Checks

1. Do the generic defaults check, and the swap test, from the skill.
2. Look at the site at 320, 768, and 1440 CSS pixels. Look for cut-off shadows and the select arrow.
3. Run the `css` and `ui-design` checks.
