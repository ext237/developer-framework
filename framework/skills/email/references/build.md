# Build an email from a page or a design

Read this file when you turn a web page, a design, or a template into an email.

## Inliners and email frameworks

An inliner copies the rules from the `<style>` block into a `style` attribute on each element. It does not change the layout, and it does not check whether the email works.

| Tool | What it is | Use it when |
| --- | --- | --- |
| Juice | An inliner for Node.js, with a command-line tool | The project has Node.js, or you inline as a build step |
| Premailer | An inliner for Ruby. It also makes a plain-text version and warns about CSS that email apps do not support | The project has Ruby |
| MJML | A markup language that builds responsive email HTML with the CSS inlined | A new email design, or a set of emails with the same parts |
| Maizzle | A framework that builds emails with Tailwind CSS, and inlines with Juice | The project already uses Tailwind CSS |
| A web inliner | A page where you paste HTML and copy the inlined result | A single email, with no build step |

Install a tool only with the `dependencies` skill's report and the owner's approval.

## From a web page to an email

A web page layout does not work in email. Do not only inline the page.

1. Take the content and the brand choices from the page: the text, the images, the colors, and the fonts.
2. Build the layout again with tables, from [assets/email-template.html](../assets/email-template.html).
3. Replace each grid, flexbox, and positioned part with table cells.
4. Replace web fonts with fallback stacks, or keep a web font only with a fallback.
5. Inline the CSS.
6. Run `check_email.py`. Fix each FAIL, and check each WARN.
7. Write the plain-text version.

## Keep the source

1. Keep the source, with its `<style>` block, in the project. Keep the inlined file next to it, such as `welcome.html` and `welcome.inlined.html`.
2. Change the source, and inline again. Do not edit the inlined file.
3. Store each sent template, with its version, in the project or in Mailgun.
