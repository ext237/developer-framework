# Notification bell and panel

**Goal:** the user sees how many new items they have, opens a list of them, and goes to each item with one selection.

Files: [../assets/notification-center/notification-center.html](../assets/notification-center/notification-center.html), [../assets/notification-center/notification-center.css](../assets/notification-center/notification-center.css), [../assets/notification-center/notification-center.js](../assets/notification-center/notification-center.js).

## When to use it

Use the bell for items that are for this user and that stay until they read them: mentions, assigned tasks, approvals, and replies.
Do not use it for system messages to all users. Use a page banner.

## The button

1. Put the bell button in the header, in the same place on each page.
2. Give the button a name with the count: "Notifications, 3 unread". When there are none: "Notifications".
3. Show the count with the badge in the `ui-components` skill. Show "99+" above 99. The name gives the real count.
4. Set `aria-expanded` and `aria-controls` on the button.
5. Do not announce each new notification. Update the count and the name. When the user turned on alerts for a type, announce that type once with `role="status"`.

## The panel

1. The panel is a disclosure, not a menu. Do not use the ARIA `menu` role.
2. Start with a heading: "Notifications".
3. Show the newest item first. Show 20 items or fewer, then a link: "View all notifications".
4. Each item is a link to the thing it is about. Give the text, the time, and the read state.
5. Show the unread state with a dot and a hidden word: "Unread". Do not use color only.
6. Opening the panel sets the badge count to 0. Items stay unread until the user opens them.
7. Give a "Mark all as read" button, and a link to the notification settings.
8. When there are no items, say so: "No notifications."
9. Escape closes the panel, and focus returns to the bell. A selection outside the panel closes it.
10. On narrow screens, the panel uses the full width.

## The data

1. The server sends the count and the items. The browser does not count them.
2. The script posts "Mark all as read" to `/notifications/read-all`. Change this path to the project's endpoint.
3. Check on the server that each item belongs to the user who reads it.
4. Each notification type is a setting in the settings register. The user chooses which types they get.

## Tests

1. A screen reader reads "Notifications, 3 unread" on the bell.
2. Open the panel with Enter, and with a pointer. Focus stays on the bell, and the next Tab moves into the panel.
3. Press Escape. The panel closes, and focus is on the bell.
4. Select "Mark all as read". The count and the name change, and no item shows the unread dot.
5. Check the empty state, and a list with more than 20 items.
6. Check at 320 CSS pixels and at 200% zoom.
