# Toast

**Goal:** a short message confirms the result of the user's own action, without covering their work, and stays long enough to read.

Files: [../assets/toast/toast.html](../assets/toast/toast.html), [../assets/toast/toast.css](../assets/toast/toast.css), [../assets/toast/toast.js](../assets/toast/toast.js).

## When to use it

Use a toast for the result of an action that the user did now: "Order saved", "3 files uploaded", "Message sent".
Do not use a toast for an error that stops the user's work, for information that the user needs later, or for marketing.

## Rules

1. Write the result in 10 words or fewer. Add one action only, such as "Undo" or "View".
2. A toast without an action closes after the project's **Time and number of toasts**. The default is 6 seconds or more. A longer message stays longer. The script adds time for each character.
3. A toast with an action stays until the user selects the action or closes the toast.
4. The timer stops while the pointer is over the toast, or while focus is in it.
5. Each toast has a close button with a name, such as "Dismiss message".
6. An action in a toast must also be available in the page, such as Undo in the item's menu. Some keyboard users do not reach the toast in time.
7. Show no more toasts at a time than that choice. The default is 3. When one more arrives, close the oldest toast without an action.
8. Put the toasts at the project's **Position of a toast**. The default, and the position in the asset, is the bottom of the window, at the inline end. On narrow screens, it is the bottom, across the width.
9. Toasts do not cover the main action of the page, or a sticky footer. Move the stack up when the page has a footer bar.
10. Do not move focus to a toast. The script announces the text in a polite live region.

## Markup

1. Put the empty announcer `<div role="status">` and the empty `<ol>` stack at the end of `<body>`.
   They must be in the page when it loads.
2. Load [../assets/toast/toast.js](../assets/toast/toast.js) as a module, and call `showToast()`.

```js
// Show the result of a save, with an Undo action.
showToast("Order saved", { type: "success", actionLabel: "Undo", onAction: undoSave });
```

## Types

| Type | Use for | Icon and word |
| --- | --- | --- |
| `success` | A completed action | Check mark and the result, such as "Saved" |
| `info` | Neutral news about the action, such as "Export started" | Info icon |
| `warning` | A completed action with a limit, such as "Saved, but 2 rows were skipped" | Warning icon. Link to the details. |

There is no error type. An error that stops the work is a notice box or an inline error.

## Tests

1. Show a toast. A screen reader announces it once, and focus does not move.
2. Hover the toast, and move focus into it. It does not close while the pointer or the focus is in it.
3. Show a toast with an action. It does not close by itself.
4. Show more toasts than the project's number. Only that number shows, and the toast with an action stays.
5. Check at 320 CSS pixels and at 200% zoom. The toast does not cover the main action.
6. Turn on reduced motion. The toast shows with no slide.
