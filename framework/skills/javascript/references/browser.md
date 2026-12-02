# Browser code

**Goal:** browser code that loads only what the page needs, keeps the user's work, and never trusts itself for security.

## Script loading

1. Load modules with `<script type="module">`. Modules wait for the page to parse.
2. Load an ordered classic script in `head` with `defer`.
3. Use `async` only for a script that does not depend on other scripts, such as analytics.
4. Load the code for an optional feature only when the user opens it. Use `import()`.
5. Do not add inline event handlers, such as `onclick=""`. They break a strict content security policy.
6. Do not add a third-party script without a security review and human approval.

## DOM and events

1. Insert text with `textContent`. Build elements with `document.createElement()`.
2. Use one delegated listener on a parent for many similar controls.
3. Remove listeners, timers, and observers when their part of the page is removed. Use `AbortController` signals for listeners.
4. Do not read a layout value, such as `offsetHeight`, between style changes in a loop. Read first, then write.
5. After an update, keep the focus on a sensible element. Do not let focus go back to the top of the page.
6. Do not put private data into `data-*` attributes, hidden inputs, or inline JSON.

## Requests and page state

1. Use `fetch()` for a small update. Use a normal link or form for a new page.
2. Keep the typed values, the scroll position, the focus, and the browser history during a partial update.
3. Cancel a request that the user no longer needs with `AbortController`.
4. Ignore a late response when a newer request replaced it.
5. Set a time limit on each request. Show an error when it expires.
6. Retry only safe reads. Do not retry a write unless the server accepts a repeat with the same request ID.
7. Show "saved" only after the server confirms the save.
8. Send the CSRF token or nonce with each state-changing request.

## Client caches

1. Cache data only when it saves measured work.
2. Include the user and the record scope in each cache key.
3. Set a maximum size and age for each cache.
4. Keep protected data in memory only. Do not put it in `localStorage` or a service worker cache.
5. Clear protected caches at logout and when access changes.
6. Prefetch only the next likely page. Never prefetch a URL that changes data.
