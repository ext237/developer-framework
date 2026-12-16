---
name: email
description: HTML email design, building, testing, and delivery - layout with tables, inlined CSS, dark mode, images, plain-text versions, an email checker that finds what breaks in Gmail and Outlook, test sends, SPF, DKIM, DMARC, one-click unsubscribe, and Mailgun sending, templates, and logs. Use when designing, coding, reviewing, or sending an HTML email or an email template, when setting up email sending for a site, or when email does not arrive.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# Email

**Goal:** each email looks correct in its readers' email apps and reaches the inbox. Each reader gets its point: a person, or an AI agent that reads the inbox for the person. It never goes to a person who did not ask for it.

For the look and the words, use the `brand` skill. For the code rules of the site that sends the email, use the skill for its language.

## Always apply

1. Build the layout with tables, 600 pixels wide or less. Use `role="presentation"` on each layout table.
2. Inline the CSS before each send. Keep only the narrow-screen and dark-theme rules in the `<style>` block.
3. Give each image an HTTPS address, a `width` attribute, and alt text. Use `alt=""` for decoration. Never put important text only in an image. Put each offer fact in the text: the product, the price, the discount, the code, and the end date.
4. Send a plain-text version with each HTML email, with the same offer facts and links.
5. Keep each email under 80 KB of HTML. Gmail cuts off a message over about 102 KB.
6. Run [scripts/check_email.py](scripts/check_email.py) on each email before each test send. Fix each FAIL. Check each WARN.
7. Send a test to the email apps in [references/testing.md](references/testing.md) before the first real send of a new design.
8. Send real email only with the owner's approval. A test goes only to the owner's test addresses, or uses test mode.
9. A marketing email has an unsubscribe link and one-click unsubscribe headers. Never send it to a person who did not opt in.
10. Keep API keys out of the code, the prompts, and Git. Use the key with the smallest access that does the job.
11. Send from a domain with SPF, DKIM, and DMARC set up. [references/deliverability.md](references/deliverability.md) has the steps.

## Choose the task

| Task | Read |
| --- | --- |
| Design or code an HTML email, or start from the template | [references/html-email.md](references/html-email.md), [assets/email-template.html](assets/email-template.html) |
| Turn a web page or a design into an email, or choose an inliner | [references/build.md](references/build.md) |
| Test an email before a send | [references/testing.md](references/testing.md) |
| Email goes to spam or does not arrive. Set up a new sending domain. | [references/deliverability.md](references/deliverability.md) |
| Send, store templates, or read logs with Mailgun, or connect the Mailgun MCP server | [references/mailgun.md](references/mailgun.md) |

## Run before you hand back

```sh
python3 -I .agents/skills/email/scripts/check_email.py [--marketing] <file.html>
```

Use `--marketing` for an email to a list. Report PASS, FAIL, or NOT RUN with a reason. Also report which test sends ran, and in which email apps.
