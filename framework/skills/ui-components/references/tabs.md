# Tabs

**Goal:** the user switches between panels on one page. The selected tab is clear, and the keyboard model matches what screen reader users expect.

Files: [../assets/tabs/tabs.css](../assets/tabs/tabs.css), [../assets/tabs/tabs.html](../assets/tabs/tabs.html), [../assets/tabs/tabs.js](../assets/tabs/tabs.js).

## Tabs or links

| The control | Use |
| --- | --- |
| Shows a panel on the same page | Tabs: `tablist`, `tab`, `tabpanel`, and `aria-selected` |
| Goes to another URL | Links in a `nav`, with `aria-current="page"`. This is not a tab list. |

Do not mix the two models.

## Rules

1. Each tab is a `button` with `role="tab"`, `aria-selected`, and `aria-controls`.
2. Each panel has `role="tabpanel"`, `aria-labelledby`, and `tabindex="0"` when it has no focusable content.
3. Only the selected tab is in the tab order. The arrow keys move between tabs.
4. The asset shows a panel when its tab gets focus. When a panel loads slowly, change it to show the panel on Enter or Space.
5. Show the selected tab with an underline and bold text, not with color only.
6. On narrow screens, let the tab list scroll sideways in one row. Do not wrap tabs into rows.

## Keyboard

| Key | Action |
| --- | --- |
| Right, Left | Next or previous tab. The last tab goes to the first. In a right-to-left page, the keys swap. |
| Home, End | First or last tab |
| Tab | Moves from the tab list into the panel |

## Moving underline

The asset shows a fixed underline on the selected tab. To slide one underline between tabs, use the moving indicator in the `ui-motion` skill.
Keep the fixed underline until the first measurement is ready.

## Tests

1. Use each key in the table. Focus and selection move together.
2. Tab from the tab list. Focus goes into the selected panel.
3. With a screen reader, each tab reads its name, "tab", its position, and "selected".
4. At 320 CSS pixels, the tab list scrolls, and the selected tab is visible.
