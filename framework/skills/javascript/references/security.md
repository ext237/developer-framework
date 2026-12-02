# JavaScript security

Framework skills add their own functions for these rules, such as `@wordpress/api-fetch` for nonces. The rules do not change.

## Untrusted input

1. Treat as untrusted: responses, URL parameters, `location.hash`, form values, storage, cookies, and message events.
2. Validate the shape and the type of parsed JSON before you read its fields.
3. Accept only an allowlist of values for a value that selects an action, a field, or a URL.
4. Never accept a user ID, an owner, or a role from the client as proof of permission.

## Cross-site scripting

1. Use `textContent`, `setAttribute()` for safe attributes, and `createElement()`.
2. Do not pass untrusted values to `innerHTML`, `outerHTML`, `insertAdjacentHTML()`, or `document.write()`.
3. When the feature must show user HTML, clean it with an approved sanitizer, such as DOMPurify.
4. Allow only `http:` and `https:` URLs in `href` and `src`. Reject `javascript:` and `data:` URLs.
5. Never use `eval()`, `new Function()`, or a string argument to `setTimeout()` or `setInterval()`.
6. Keep the code compatible with a content security policy that blocks inline scripts.

## Messages and windows

1. Check `event.origin` against an exact allowlist in each `message` listener.
2. Give `postMessage()` an exact target origin. Do not use `"*"` with data.
3. Add `rel="noopener noreferrer"` to links that open a new window to another site.

## Storage and secrets

1. Do not store tokens or private data in `localStorage` or `sessionStorage`. Scripts on the page can read them.
2. Do not put a secret into client code, environment values that the bundler includes, or a public source map.
3. Do not log private data or tokens to the console.

## Objects

1. Do not merge untrusted JSON into an object with a recursive merge. It can change `Object.prototype`.
2. Use `Map` or `Object.create(null)` for keys that come from users.

## Node.js tools and servers

1. Do not pass user values to `child_process.exec()`. Use `execFile()` or `spawn()` with an argument array.
2. Resolve user file paths, and check that the result is inside the permitted folder.
3. Bind development servers to `127.0.0.1`.
4. Set a size limit on request bodies and uploads.

## Security review checks

- No untrusted value reaches an HTML, URL, or code sink without encoding or sanitizing.
- Each `message` listener checks the origin.
- No token, secret, or private data is in client code, storage, logs, or source maps.
- Client checks are for usability only. The server repeats each permission and validation check.
- No new third-party script or package is present without approval.
- Tests cover a denied response, an invalid response shape, and script text in user data.
