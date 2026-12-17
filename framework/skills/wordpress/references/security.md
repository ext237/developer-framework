# WordPress security

This file gives the WordPress APIs for the security rules in the `php` skill's `references/security.md`. Apply both.
Also treat as untrusted: REST parameters, shortcode attributes, block attributes, and stored options and meta at output (other plugins can change them).

## Before development

1. For each operation, list who can run it and which records and fields they can read or change.
2. Define the required inputs, allowed values, limits, and expected error messages.
3. For updates, define whether a missing, blank, or invalid field keeps the value, clears it, or rejects the request.
4. For a failed or repeated request, state which records must stay the same. Include notifications, scheduled jobs, and external calls.
5. Tag requirements for permissions, input, personal data, files, secrets, or external services with `[security]` in the feature spec.

## Authorization and request integrity

1. Check `current_user_can()` before each privileged read, write, and admin screen.
2. Check a capability, not a role name.
3. Use meta capabilities, such as `edit_post` with the post ID, for object-level checks.
4. Do not use `is_admin()` as a permission check. It only identifies an admin screen request.
5. Verify a nonce for each state-changing form, admin-post, and AJAX request with `check_admin_referer()`, `check_ajax_referer()`, or `wp_verify_nonce()`.
6. Do not use a nonce as authorization. Always check the capability too. Enforce repeat submission rules on the server.
7. Give each REST route a `permission_callback`. Use `'__return_true'` only for public read routes, with a comment that says why it is public.
8. Send the `wp_rest` nonce in the `X-WP-Nonce` header for cookie-authenticated REST requests.
9. Prefer REST routes to `admin-ajax.php` for new endpoints.
10. Register a `wp_ajax_nopriv_` action only for an approved public operation.

## Input

1. Apply `wp_unslash()` to superglobal values before sanitization. WordPress adds slashes to them.
2. Sanitize each value for its type: `sanitize_text_field()`, `sanitize_textarea_field()`, `sanitize_email()`, `sanitize_key()`, `absint()`.
3. Use `esc_url_raw()` for stored URLs and `wp_kses_post()` for stored HTML.
4. Give `register_setting()`, `register_meta()`, and REST arguments a sanitize callback.
5. Validate type, allowed values, format, and limits before using the input. Reject values that fail validation before any write or external call.

## Output

1. Use `esc_html()`, `esc_attr()`, `esc_url()`, and `esc_textarea()` for their contexts.
2. Use `wp_kses_post()` or `wp_kses()` when output must keep approved HTML.
3. Use `esc_html__()`, `esc_attr__()`, `esc_html_e()`, and `esc_attr_e()` for translated strings.
4. Use `wp_json_encode()` for JSON. Do not disable its escape options.
5. Do not use HEREDOC or NOWDOC. WordPress scanners cannot check their escaping.

## Database, files, remote requests

1. Prefer WordPress data APIs to direct SQL.
2. Use `$wpdb->prepare()` for each query with a variable. Use `%d`, `%f`, `%s`, `%i` without quotation marks.
3. Use `%i` for identifiers only when the minimum WordPress version is 6.2 or later.
4. Use `wp_handle_upload()` for uploads, not `move_uploaded_file()`.
5. Use the `upload_mimes` filter to permit a file type. Never use `ALLOW_UNFILTERED_UPLOADS`.
6. Use the WordPress HTTP API for remote requests, not cURL.
7. Use `wp_safe_remote_get()` or `wp_safe_remote_post()` when a user supplies the URL.
8. Use `wp_safe_redirect()` followed by `exit` for redirects.

## Uploads

1. Define the file types, maximum size, and who can upload and read each file.
2. Enforce the file type and size on the server. Check the file with WordPress upload validation.
3. Store uploads where the web server cannot execute them as code.
4. Store private files outside public access. Check the user's permission each time a private file is served.
5. If an upload fails, remove incomplete files and records. Keep unrelated records intact.

## Prohibited

The `php` skill's prohibited list applies. WordPress adds:

1. `ALLOW_UNFILTERED_UPLOADS`.
2. HEREDOC and NOWDOC (see Output).
3. `is_admin()` as a permission check.

## Logging

1. Use `error_log()` for diagnostics, only when `WP_DEBUG` is true. This replaces the `php` skill's PSR-3 logger rule.
2. Do not create log files inside the plugin or theme directory. Web servers can expose them.
3. Do not log nonces. The `php` skill's other logging limits apply.

## Security review checks

Run the `php` skill's security review checks, plus:

- Each privileged operation uses `current_user_can()` with a capability.
- Each state-changing request verifies a nonce.
- Each REST route has a `permission_callback`; each public one has a comment saying why.
- Each superglobal input is unslashed before sanitizing.
- Output uses `esc_*()` or `wp_kses*()`, not sanitizing functions.
- Each SQL statement with a variable uses `$wpdb->prepare()`.
- Each protected read or write checks access to the specific record when access depends on the record.
- Each input meets its validation rules before the operation can change data or call an external service.
- Each upload enforces its type, size, storage, and access rules.

## Sources

- [WordPress data validation](https://developer.wordpress.org/apis/security/data-validation/)
- [WordPress nonces](https://developer.wordpress.org/apis/security/nonces/)
- [WordPress REST API permissions](https://developer.wordpress.org/rest-api/extending-the-rest-api/adding-custom-endpoints/#permissions-callback)
