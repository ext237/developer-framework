# Contextual toolbar

**Goal:** the toolbar shows the actions for the current page only. Actions that stay on each page do not move.

## Rules

1. Keep a map of each page to its actions, labels, and permissions. Show an action only when the user has the permission.
2. Build the actions from the current page, not from the hovered link.
3. Use `<button>` for an action on the page and `<a href>` for a link to another page.
4. Keep actions that are on each page in the same place and order.
5. Remove an action from the page when it does not apply. Do not show it disabled with no reason.
6. When the focused action is removed, move focus to the next action, or to the toolbar's first action.
7. Show new actions at once. Do not use a timer to make them available.
8. Use `role="toolbar"` only when you also add arrow-key movement between the controls. Otherwise, use a `div` with a label, or a list of buttons.

## Entrance

Animate only the actions that were not there before. Use the collection entrance in the `ui-motion` skill, with a short travel.

## Tests

1. Go to each page. The actions match the map and the user's permissions.
2. Change pages five times in two seconds. The final actions match the last page.
3. Remove the focused action. Focus moves to a nearby action, not to the page body.
4. Use only a keyboard. Each action is in the tab order, in visual order.
