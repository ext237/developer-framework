---
name: ui-notifications
description: Choosing and building notifications - field errors, notice boxes, toast messages, a page banner above the content, a notification bell with a count and a panel, dialogs, and browser push notifications. Use when an interface must tell the user about a result, an error, a change, or something new, such as when people cannot tell if their work saved, or when reviewing how an interface does it.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill and of its asset files."
---

# UI notifications

**Goal:** the user notices each message in time, understands it, and can act on it. No message interrupts more than it must, and no message disappears before the user can read it.

The `html`, `css`, and `javascript` skills apply. Class names are examples. Use the project's recorded convention.
Use the `docs-project` skill for the pattern register.

## Choose the type

Use the weakest type that the user will notice in time.

| The message is about | Use | Where | Read |
| --- | --- | --- | --- |
| One field or one row | Inline error or status text | Next to the field or in the row | The `html` skill's `references/forms.md` |
| The current page or form | Notice box | In the page, near the content it is about | The `ui-components` skill's `references/notice.md` |
| The result of the user's own action, such as "Saved" | Toast | The project's **Position of a toast** | [references/toast.md](references/toast.md) |
| The whole site or account, such as planned maintenance | Page banner | Above the page content, below the header | [references/banner.md](references/banner.md) |
| New items for the user, such as a mention or an assigned task | Notification bell with a count, and a panel | The header | [references/notification-center.md](references/notification-center.md) |
| A count of new items on one control | Badge | On the control | The `ui-components` skill's `references/badge.md` |
| A decision that the user must make before they continue | Dialog | Over the page | The `ui-design` skill's `references/attention.md` |
| Something the user must know when the site is not open | Browser push notification, or email | Outside the page | "Push notifications" below |

## Always

Nothing overrides these rules.

1. Say the result and the next step in words. Do not show the meaning with color or an icon only.
   For an error, name the failure and the next step for the user. Do not write a cheerful message with no cause, such as "Oops! Something went wrong".
2. Announce a message that appears after the page loads. Use a live region that is in the page when it loads.
3. Do not move focus to a message. Exceptions: a dialog, and an error summary that the user must act on.
4. A message that needs an action stays until the user acts on it or closes it.
5. An error that stops the user's work is a notice box or an inline error, never a toast only.
6. Show one message for one event. Do not repeat it as a toast, a banner, and a notice.
7. Let each user choose which notifications they get. Record each choice in the settings register, with the `settings` skill.
8. Keep motion short, and turn it off for users who ask for reduced motion. The `ui-motion` skill has the rules.
9. Read `docs/project/patterns.md` first. Use its design choices. Use the call of the entry for each message. When no entry exists, find the implementation in the code, or add a Provisional entry.

## Method

Use the choices in `docs/project/patterns.md`. A value in this skill is a default. Never change a project to agree with a default.

## Push notifications

1. Ask for permission only after the user selects a control, such as "Notify me about new orders". Never ask when the page loads.
2. Send a push notification only for a type that the user turned on.
3. Each push notification opens the item that it is about.
4. Show the same item in the notification panel, so the user can find it again.

## Tests

1. Run the tests in each component's reference file.
2. Each message in the change uses the call of its entry in `docs/project/patterns.md`.
3. Run the component test template in the `web-testing` skill.
4. With a screen reader, check that each message is announced once, and that focus stays where the user left it.
5. Check each component at 320 CSS pixels, at 200% zoom, and with reduced motion.
