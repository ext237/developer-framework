# HTML security

The server language skill gives the encoding functions, such as `esc_html()` in WordPress. These rules say where to use them.

## Templates

1. Templates show data. Keep queries, permission checks, and business rules out of templates.
2. Pass a template only the values the current user can see.
3. Encode each value for its place: HTML text, attribute, URL, or JavaScript data.
4. Quote each attribute value.
5. Put data for scripts in a JSON block: `<script type="application/json">`, with JSON encoding. Do not build script code from strings.
6. When the page must show user HTML, clean it on the server with an approved sanitizer.

## Hidden is not protected

1. A hidden field, a disabled control, or a missing button does not stop a request. The server checks each permission.
2. Do not put private data, tokens, user roles, or permission flags in hidden fields, `data-*` attributes, or comments.
3. Do not use a user ID or a role from a hidden field as proof of identity.

## Links and embeds

1. Add `rel="noopener noreferrer"` to links with `target="_blank"` to other sites.
2. Allow only `http:`, `https:`, and `mailto:` URLs from users. Reject `javascript:` URLs.
3. Give each `<iframe>` a `sandbox` attribute with only the permissions it needs, and a `title`.
4. Load scripts only from the site. A third-party script needs a security review and approval.

## Forms

1. Add a CSRF token or nonce to each form that changes data.
2. Use `method="post"` for each form that changes data.
3. Use `autocomplete="off"` only where a browser must not save the value, such as a one-time code.

## Security-sensitive markup

Recommend a `security-review` when the markup has any of these:

- Sign-in, password, recovery, or session controls.
- Fields for user IDs, roles, owners, or record IDs.
- Forms that create, change, delete, approve, or export protected records.
- File uploads, user URLs, iframes, or user HTML.
- Script elements, or content security policy settings.

## Security review checks

- Each dynamic value is encoded for its context. Each attribute is quoted.
- No private data, token, or permission flag is in hidden fields, `data-*`, or comments.
- Each data-changing form uses POST and has a CSRF token or nonce.
- External links that open a new window use `rel="noopener noreferrer"`. Each iframe has `sandbox`.
- No inline event handlers. No third-party scripts without approval.
- Tests change a record ID and add a privileged field to a submitted form. The server refuses both.
