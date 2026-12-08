---
name: brand
description: Brand rules for each piece of content that carries a brand - websites, landing pages, and store pages, header and hero images, image prompts, photos and illustrations, copy and taglines, social posts, email, and print. Starts from a brand brief, and replaces generic defaults with choices that come from the brand. Use when creating or reviewing brand content, and when the owner says that a result looks generic, too AI, stock, or like a template. Not for app screens; use ui-design for those.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

<!-- Built by maintenance/scripts/bundle_skills.py from framework/skills/brand/. Do not edit. -->

> This file holds each file of the `brand` skill. A `File:` heading starts each file after SKILL.md.
> A link to a file goes to its heading in this file.

# Brand

**Goal:** each piece of brand content looks and sounds like this brand, not like the average of all content of its type.

A generic default is a choice that comes from a template, a UI kit, stock content, or the most common output of an AI tool. Generic defaults are not wrong. The problem is a default with no reason from the brand.
When the owner says "too AI", the owner means "generic". Use the lists in the reference files to find the cause.

This skill decides the brand choices: character, voice, fonts, color character, texture, shapes, and imagery.
Other skills decide how to build them: `css` for tokens and code, `ui-design` for hierarchy, spacing, and contrast, `seo` for page metadata.

## First, read the brand brief

1. Read `docs/brand.md`, or the brief that the owner names.
2. When the project has no brief, copy [assets/brand-brief-template.md](#file-assetsbrand-brief-templatemd) to `docs/brand.md`. Ask the owner the questions. Do not invent the answers. Mark each unknown answer "unknown".
3. For a small task with no brief, ask three questions first. Who is the content for? What must people feel? What must never appear?

## Outside a project

In a chat app with no project folder:

1. Ask the owner to attach or paste the brand brief. When the brand has no brief, offer to make one from the template.
2. Give each change to the brief and each new image log row in the reply. The owner adds them to the brief.
3. When this skill names a skill that is not available, use the rules in this skill only.

## Always apply

1. Start from the real content: the real text, products, places, and photos. Do not design around placeholder sections.
2. Make each main choice from the brief: font, color, texture, shape, image style, and voice. Write the reason for each choice in the hand-back.
3. Do not use a generic default from the list for the medium, unless the brief gives a reason. Write the reason.
4. Use specific details: a real place, a real material, a real process, a real number. A specific detail is the strongest signal against generic content.
5. Use texture, natural light, and small imperfections when the brief allows them. Do not add them as an effect to everything.
6. Keep the conventions that people need: navigation, buttons, forms, prices, contact details, and legal text. The brand changes how they look, not how they work.
7. Readability and accessibility win: contrast, alt text, readable text sizes, and no important text only inside an image.
8. Use only images, fonts, and music that the brand has the right to use. Do not copy another brand's look, and do not name a living artist's style in an image prompt.
9. Use one brand in all media. The site, the images, the social posts, and the print use the same colors, fonts, and voice.
10. For a new brand element or a large change, show the owner two or three directions first. Give the reason for each.
11. Record each brand image in the image log in `docs/brand.md`. Record the tool, the image prompt, the date, and the place of use. Then the next image can match it.

## Choose the medium

| Medium | Read |
| --- | --- |
| A website, a landing page, a store page, or a WordPress theme | [references/web.md](#file-referenceswebmd), and the `css` and `ui-design` skills |
| An image: a header or hero image, a product photo, an illustration, or an image prompt for an image tool | [references/images.md](#file-referencesimagesmd) |
| Words: headlines, taglines, about pages, product descriptions, and email | [references/copy.md](#file-referencescopymd) |
| A social post, a social image, or a profile | [references/social.md](#file-referencessocialmd), and the image and copy files |
| Print: a business card, a flyer, a sign, a label, or packaging | [references/print.md](#file-referencesprintmd) |
| A review of brand content | [references/review.md](#file-referencesreviewmd) |
| A new brand brief | [assets/brand-brief-template.md](#file-assetsbrand-brief-templatemd) |

## Run before you hand back

1. Do the generic defaults check: compare the work with the list for the medium. For each default that you find, give the reason from the brief, or change it.
2. Do the swap test: put a competitor's name in place of the brand name. When the piece still works with no other change, it is generic. Add brand details until it does not work.
3. Do the checks in the reference file for the medium.

Report each check: PASS, FAIL with the reason, or NOT RUN with the reason.

---

# File: assets/brand-brief-template.md

# Brand brief: [Brand name]

The brand rules for [Brand name]. Each piece of brand content starts from this file: the site, the images, the copy, the social posts, and the print.

Setup or an agent copies this file to `docs/brand.md`. The owner answers the questions. An agent does not invent answers. Write "unknown" for each answer that is not known yet.

**Last change:** [date] by [name]

## The brand

| Question | Answer |
| --- | --- |
| What does the brand do, in one sentence? | |
| Who is it for? Name the main customer, and what they want. | |
| Why do people choose it, and not a competitor? | |
| If the brand were a person, who would it be? How do they dress, talk, and act? | |
| What does the place feel like? Light, sound, smell, and materials. | |
| What does the product feel like in the hand? Materials and texture. | |
| Which three competitors must the brand not look like? | |

## Voice

| Question | Answer |
| --- | --- |
| Three words that the brand is | |
| Three words that the brand is not | |
| Two example sentences that sound like the brand | |
| Words and phrases that the brand never uses | |

## Look

| Item | Choice | Reason from the brand |
| --- | --- | --- |
| Colors, with values and roles | | |
| Heading font, with its license | | |
| Body font, with its license | | |
| Shapes and radius | | |
| Texture | | |
| Signature element | | |
| Photo style: subjects, light, and color | | |
| Illustration style, or "none" | | |

## Never

List each thing that must never appear in brand content, with the reason. Examples: a color of a competitor, stock handshake photos, emoji in headings.

-

## Examples

| Example that the owner likes or does not like | Like or not | Why |
| --- | --- | --- |
| | | |

## Image log

Add one row for each brand image, so that the next image can match it.

| Date | Image file | Where it is used | Tool | Image prompt or source |
| --- | --- | --- | --- | --- |
| | | | | |

---

# File: references/copy.md

# Brand copy

Read this file for headlines, taglines, about pages, product descriptions, calls to action, and email.

Brand copy uses the brand voice from the brief. The `asd-ste100` skill applies to technical documents, not to brand copy. Readability rules still apply.

## Find the voice

1. Read the voice words in the brief: three words that the brand is, and three words that it is not.
2. Read the example sentences in the brief. Match their length and tone.
3. When the brief has no voice, ask the owner for two pieces of writing that sound like the brand.

## Generic copy defaults

Use one of these only when the brief gives a reason.

| Type | Generic default |
| --- | --- |
| Words | "elevate", "unlock", "supercharge", "seamless", "game-changer", "revolutionize", "empower", "next-level", "curated", "crafted with passion", "world-class" |
| Openings | "In today's fast-paced world", "Whether you're a beginner or a pro", "Look no further", "Welcome to our website" |
| Patterns | "No X. No Y. Just Z." Three adjectives in each sentence. A question as each heading. A punch line at the end of each paragraph. |
| Claims | "Your one-stop shop", "We're passionate about", "Quality you can trust", "Best in class", with no proof. Round numbers with no source, such as "10,000+ happy customers". |
| Format | An emoji as each bullet. Many exclamation marks. Title Case For Each Heading. Many dashes in place of sentences. |
| Calls to action | "Get started", "Learn more", "Discover", when a specific action is possible |

## Write

1. Write the specific fact first: who, where, how it is made, how long, how many.
2. Use the words that the customers use. Take them from reviews, emails, and questions, with the owner's approval.
3. Give each sentence one idea. Mix short and longer sentences, as people speak.
4. Make each claim true and specific. Give the proof, or remove the claim.
5. Write each call to action as the action: "Book a table", "Order beans", "Call the shop".
6. Name real people, places, and partners only with their approval.

## Check the copy

1. Read it aloud. Each sentence sounds like the example sentences in the brief.
2. Find each word from the generic list. Give the reason, or change the word.
3. Do the swap test with a competitor's name.
4. Each claim has a proof or a source.

---

# File: references/images.md

# Brand images

Read this file for a header or hero image, a product photo, an illustration, a social image, or an image prompt for an image tool.

## Write the image prompt

Write each part from the brand brief. A short prompt gets the average image. Each specific part moves the image away from the average.

| Part | Write | Example |
| --- | --- | --- |
| Subject | The real thing that the brand sells or does, with one specific detail | A paper coffee bag with a hand-stamped date, on a scuffed oak counter |
| Place | A real kind of place, from the brief | A small café with whitewashed brick walls |
| Light | The light source and the time of day | Morning window light from the left, soft shadows |
| Camera | A real camera position and lens | Eye level, 35mm lens, medium depth of field |
| Materials | The surfaces and their texture | Kraft paper, worn wood, matte ceramic |
| Color | The brand colors, by name or value | Deep navy and brick red from the shop sign, with natural wood |
| Composition | Where the subject is, and where the text goes | Subject in the right third. Empty wall on the left for the site title |
| Imperfection | One or two natural details | A few coffee grounds on the counter, a slight crease in the bag |
| Leave out | The generic items from the list below | No people, no text, no steam swirls, no lens flare |

1. Do not add quality words, such as "ultra-detailed", "8k", "hyperrealistic", "cinematic", "masterpiece", or "award-winning". They push the image to the most common style.
2. Do not name a living artist, a photographer, or another brand.
3. Do not ask for text, a logo, or a price inside the image. Put text on the page or in the design file.
4. Make three to five images. Show the owner the two best, with the reason for each.

## Generic image defaults

Use one of these only when the brief gives a reason.

| Area | Generic default |
| --- | --- |
| Finish | Plastic, glossy skin and surfaces. Perfect symmetry. Each surface clean and new. |
| Light | Lens flare, light rays, a glow on each edge, dramatic sunset light for each subject |
| Color | Teal and orange grading. Purple and blue neon gradients. Very high saturation or HDR. The same off-white, clay, and olive tones in each image. |
| Focus | A sharp subject and a fully blurred background in each image |
| Subjects | Floating objects, 3D blobs, glowing brains, circuit lines, holograms, and globes for "technology" |
| Stock scenes | A handshake, smiling people at a laptop, a team that points at a screen, a lightbulb for "ideas" |
| Composition | The subject in the exact center each time. An empty, perfect room. |
| Effects | Sparkles, particles, bokeh dots, and smoke that the scene does not explain |

## Check each image

Look at the image at 100% size, before you show it to the owner.

1. Hands, faces, and fingers are correct. Text and labels are not garbled.
2. Shadows and reflections match the light source.
3. Edges, repeated patterns, and backgrounds have no melted or doubled parts.
4. The colors match the brand colors.
5. The image has no generic default from the list, or each one has a reason.
6. The swap test: with a competitor's logo on the page, the image does not fit as well.

## Header and hero images

1. Get the size from the theme or the design. For a WordPress classic theme, read the `custom-header` width and height in the theme. The Customizer also shows the size. For a block theme, read the cover block or the template.
2. Make the image larger than the size. Crop it to the size.
3. Keep the subject and the faces inside the center area. Different screens crop the edges.
4. Leave a calm area for the title or the button text. The text needs 4.5:1 contrast on each part of that area. Add an overlay only when the area cannot meet the contrast.
5. Check the crop at 320, 768, and 1440 CSS pixels wide.
6. Export as WebP or JPEG. Use the smallest file that keeps the detail. The `performance` skill gives the page weight rules.
7. Write alt text that says what the image shows for this brand. When the image is only decoration, use empty alt text.

## Rights

1. Use an image tool whose license allows commercial use. Record the tool in the image log.
2. Do not make an image of a real person, a real logo, or a real product of another company.
3. Label an AI image when the platform or the law requires a label.

---

# File: references/print.md

# Brand print

Read this file for a business card, a flyer, a sign, a label, a menu, or packaging.

## Rules

1. Get the specification from the printer before you design. It gives the size, the bleed, the safe area, the color mode, and the file format.
2. Use the vector logo. Do not use a screenshot or a small web image.
3. Use CMYK or the printer's color profile. Screen colors change in print. Ask the printer for a proof of the brand colors.
4. Use fonts with a license for print. Embed or outline the fonts as the printer asks.
5. Keep text inside the safe area. Extend the background into the bleed.
6. Use images at the resolution that the printer asks for at the print size. Most printers ask for 300 pixels per inch.
7. Make the text large enough for the distance. A sign needs larger text than a card.
8. Use the same brand frame as the site and the social posts: the fonts, the colors, and the signature element.

## Checks

1. The file matches the printer's specification.
2. The text is inside the safe area, and the background reaches the bleed.
3. A printed proof matches the brand colors, or the owner accepted the difference.
4. Do the generic defaults check and the swap test.

---

# File: references/review.md

# Brand review checks

Run the checks for each medium in the change. Report PASS, FAIL with the reason, or NOT RUN with the reason.

## Each medium

- The content follows the brand brief. Each main choice has a reason from the brief.
- No generic default from the list for the medium, or each one has a reason from the brief.
- The swap test fails for a competitor: the piece needs changes to fit another brand.
- The content has specific details: a real place, material, process, or number.
- Navigation, buttons, forms, prices, contact details, and legal text work as people expect.
- Contrast, alt text, and text sizes meet the accessibility rules.
- The brand has the rights to each image, font, and piece of music. No other brand's look, and no living artist's style by name.
- Each new brand image is in the image log.

## Images

- The image passes the image checks in [images.md](#file-referencesimagesmd): hands, text, shadows, edges, and colors.
- A header or hero image works at 320, 768, and 1440 CSS pixels, with the subject inside the center area.

## Copy

- No word or pattern from the generic copy list, or each one has a reason.
- Each claim has a proof or a source.

## Websites

- No shadow is cut off by `overflow: hidden` or `overflow: clip` on a parent.
- A custom select arrow has space from the edge.
- The site has one or two signature elements, from the brief.

## Social and print

- A social image matches the current platform size, and the post has alt text.
- A print file matches the printer's specification for size, bleed, safe area, and color mode.

---

# File: references/social.md

# Brand social posts

Read this file for a social post, a social image, a short video plan, or a social profile.
Also read [images.md](#file-referencesimagesmd) for the image and [copy.md](#file-referencescopymd) for the words.

## Rules

1. Get the image sizes and the text limits from the platform's current help pages at the time of the task. Do not use sizes from memory. Platforms change them.
2. Use one brand frame for each type of post: the same fonts, colors, and layout. A frame is consistent. A template from a tool is generic.
3. Give each post one point. Put the main message in the first line.
4. Keep the text on the image short. Put the full text in the post, so that screen readers and search can read it.
5. Write alt text for each image.
6. Use real photos of the place, the product, and the people, with their approval, before stock or generated images.
7. Use two to five relevant hashtags, or the number that the brief gives. Do not fill the post with hashtags.
8. Do not use engagement bait, such as "Comment YES" or "Tag a friend who needs this". Do not make false urgency.
9. Get the owner's approval before each post goes live. Do not post from an agent.

## Generic social defaults

Use one of these only when the brief gives a reason.

1. A quote on a gradient background.
2. A carousel that starts with "You're doing X wrong" or "Stop doing X".
3. "Thread" or "Here's why" openings with an emoji as each line start.
4. The same stock image style that other brands in the market use.

## Checks

1. The post matches the brand frame and the voice.
2. The image size matches the current platform size.
3. The post has alt text and no engagement bait.
4. Do the swap test.

---

# File: references/web.md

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
