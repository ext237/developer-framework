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

# Brand

**Goal:** each piece of brand content looks and sounds like this brand, not like the average of all content of its type.

A generic default is a choice that comes from a template, a UI kit, stock content, or the most common output of an AI tool. Generic defaults are not wrong. The problem is a default with no reason from the brand.
When the owner says "too AI", the owner means "generic". Use the lists in the reference files to find the cause.

This skill decides the brand choices: character, voice, fonts, color character, texture, shapes, and imagery.
Other skills decide how to build them: `css` for tokens and code, `ui-design` for hierarchy, spacing, and contrast, `seo` for page metadata.

## First, read the brand brief

1. Read `docs/brand.md`, or the brief that the owner names.
2. When the project has no brief, copy [assets/brand-brief-template.md](assets/brand-brief-template.md) to `docs/brand.md`. Ask the owner the questions. Do not invent the answers. Mark each unknown answer "unknown".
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
| A website, a landing page, a store page, or a WordPress theme | [references/web.md](references/web.md), and the `css` and `ui-design` skills |
| An image: a header or hero image, a product photo, an illustration, or an image prompt for an image tool | [references/images.md](references/images.md) |
| Words: headlines, taglines, about pages, product descriptions, and email | [references/copy.md](references/copy.md) |
| A social post, a social image, or a profile | [references/social.md](references/social.md), and the image and copy files |
| Print: a business card, a flyer, a sign, a label, or packaging | [references/print.md](references/print.md) |
| A review of brand content | [references/review.md](references/review.md) |
| A new brand brief | [assets/brand-brief-template.md](assets/brand-brief-template.md) |

## Run before you hand back

1. Do the generic defaults check: compare the work with the list for the medium. For each default that you find, give the reason from the brief, or change it.
2. Do the swap test: put a competitor's name in place of the brand name. When the piece still works with no other change, it is generic. Add brand details until it does not work.
3. Do the checks in the reference file for the medium.

Report each check: PASS, FAIL with the reason, or NOT RUN with the reason.
