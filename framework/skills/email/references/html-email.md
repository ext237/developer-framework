# HTML email design and code

Read this file before you design or code an HTML email.
To start from [../assets/email-template.html](../assets/email-template.html), replace each part in [square brackets]. Take the colors and fonts from the brand brief.

## Layout

1. Use one column for most emails. A second column stacks on a narrow screen, with the `<style>` block.
2. Use nested tables with `role="presentation"`, `cellpadding="0"`, `cellspacing="0"`, and `border="0"`.
3. Set the width of the content table to 600 pixels, with `width="600"` and `style="width: 600px;"`. A rule in the `<style>` block makes it 100% on a narrow screen.
4. Use padding on table cells for space. Do not use margin for layout. Classic Outlook for Windows ignores some margins.
5. Do not use grid, flexbox, `position`, or `float` for layout.
6. Put a hidden preheader at the top of the body: one sentence that the inbox shows after the subject.

## Text and fonts

1. Use 16 pixels or more for body text, and a line height of 1.4 or more.
2. Give each `font-family` a fallback stack, such as `Georgia, 'Times New Roman', serif`. Many apps do not load web fonts.
3. Set `lang` on `<html>`, and `charset` in a `<meta>` tag. Give the email a `<title>`.
4. Use real headings (`<h1>`, `<h2>`) and real lists. Screen readers use them.

## Buttons and links

1. Make a button from a table cell with a background color, and a link inside it. Then the button works without images.
2. The button text says the action, such as "Book a table". The `brand` skill has the rules for words.
3. Make each target 44 pixels high or more.
4. Use full HTTPS addresses. Do not use a link with no address.
5. The link text says where the link goes. Do not use "click here", "read more", or "learn more" alone. AI readers and screen readers choose links by their text.

## Images

1. Host each image on HTTPS. Do not embed images as data. Gmail does not show them.
2. Give each image a `width` attribute. Classic Outlook shows an image with no width at its full size.
3. Use PNG, JPEG, or GIF. Gmail and Outlook do not show SVG.
4. Many apps block images until the reader allows them. The email must make sense with the images off. Use alt text, and put text on a background color, not in an image.
5. For a background image, also set a background color. Then the text stays readable when the image does not show.

## AI readers

Many readers let an AI agent read the inbox for them. The agent reads the text, the alt text, and the plain-text part. It can show only a one-line summary, or hide the email. It cannot read text in an image.

1. Put the main point and the offer in the first lines of text. The preheader and the first heading say what the email is for.
2. The alt text of an offer image says the offer, such as `alt="20% off all socks until 15 January"`. Never only "banner" or the file name.
3. Optional, for a marketing email to Gmail readers: add Gmail Promotions annotations, such as a `DiscountOffer`. Put them in JSON-LD in the `<head>`. The values match the body text. When you set `price`, also set `priceCurrency`. Gmail shows them only in the Promotions tab, and only for senders that pass its quality filters.

## Dark theme

1. Add the `color-scheme` and `supported-color-schemes` meta tags.
2. Put the dark colors in a `prefers-color-scheme: dark` rule in the `<style>` block.
3. Some apps change the colors on their own. Use a logo with a transparent background and an outline, or test it on a dark background.
4. Check the contrast in both themes: 4.5:1 for text.

## Legal and trust

1. Put the business name and the postal address in the footer of a marketing email.
2. Say why the reader gets the email.
3. Put an unsubscribe link in each marketing email. Mailgun fills `%unsubscribe_url%`.
