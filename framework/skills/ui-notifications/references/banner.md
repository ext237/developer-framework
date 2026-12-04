# Page banner

**Goal:** each user sees a message about the whole site or account, on each page, without losing the content or the navigation.

Files: [../assets/banner/banner.html](../assets/banner/banner.html), [../assets/banner/banner.css](../assets/banner/banner.css), [../assets/banner/banner.js](../assets/banner/banner.js).

## When to use it

Use a banner for a state of the whole site or account:

- Planned maintenance: "The site is read-only on 12 December from 20:00 to 22:00 UTC."
- A problem now: "Payments are delayed. We are working on it."
- An account state: "Your trial ends in 3 days."

Do not use a banner for a message about one page or one form. Use a notice box.

## Rules

1. Show one banner at a time. When there are two, show the more severe one, and link to the other.
2. Put the banner below the site header and above the page title. Do not cover the navigation.
3. Say what happens, when, and what the user must do, in one or two sentences.
4. Use the notice box colors for the types: info, warning, and error. Add the icon and a word, such as "Warning:".
5. An info banner can have a close button. Remember the choice for that message and that user.
   After the user closes it, focus moves to `<main tabindex="-1">`.
6. A warning or error banner stays until the problem ends. The user cannot close it.
7. Use the same text on each page. Change it only when the state changes.
8. When a banner appears after the page loads, announce it with `role="status"`. For a banner in the page when it loads, use a labeled `<section>` and no live role.
9. Do not make the banner sticky. It moves with the page, so it does not cover content on small screens.

## Tests

1. Load a page with each type. The banner is below the header and above the title.
2. With a screen reader, find the banner by its label in the landmarks list.
3. Close an info banner, and load another page. It stays closed.
4. Check that a warning banner has no close button.
5. Check at 320 CSS pixels and at 200% zoom. The navigation still works.
