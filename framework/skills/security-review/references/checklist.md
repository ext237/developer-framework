# Security checklist

**Goal:** check each trust boundary in the change against the common weaknesses.

Each technology skill's `references/security.md` gives the functions and the APIs for these checks.
Apply each section that fits the change. List each section you skip in **Not tested**, with the reason.

## Authorization

- The acting user comes from the server session or token, never from a request field.
- Each protected operation checks permission for the current user.
- Each record is authorized before it is read or changed. A changed ID in the URL fails.
- Each protected field is authorized for read and for write.
- Searches, lists, counts, reports, exports, and caches apply the same limits as single records.
- Background jobs check permission again before they act.
- A hidden or disabled control is not a permission check.

## Input

- Each external value is validated for type, length, format, and range at the trust boundary.
- Each writable operation accepts only an allowlist of fields. Added fields, such as `role` or `owner_id`, fail.
- Each query uses bound parameters. Table and column names come from an allowlist.
- No user value reaches a shell command, `eval`, or a deserializer.

## Output

- Each output is encoded for its context: HTML, attribute, URL, JavaScript, or SQL.
- Responses, errors, and logs contain only the fields that the user can see.
- Errors show no stack trace, SQL, file path, or secret.

## Requests and sessions

- Each state-changing browser request checks a CSRF token or nonce.
- CORS is off unless an approved client needs it. Allowed origins are exact. No wildcard with credentials.
- Session IDs change at login. Logout and a removed permission end access.
- Login and other costly actions have a rate limit.

## Files and remote requests

- File paths from users are resolved and checked against the permitted folder. `../` fails.
- Uploads check type and size. Private uploads are outside public folders.
- Remote URLs from users go only to permitted destinations. Redirects are checked again.
- Logs, caches, and session files are outside public folders and outside version control.

## Existing data in a new location

When the change copies or derives existing protected data into a store or output, compare the source and destination for each applicable rule:

- Field allowlists, redaction, masking, sensitivity, and length limits are preserved.
- Access controls and tenant or account scoping are preserved.
- Retention, deletion, encryption, logging, export, and audit rules are preserved.
- The destination is tested directly; testing only the source transformation is not enough.
- A destination that intentionally differs documents the fields, reason, access, remaining protections, and owner or security approval.
- Unrelated new non-sensitive data is not forced through this cross-storage review.

## Secrets and data

- No secret is in the source code, the browser code, a test fixture, or a log. A secret is always Blocking. Nobody can accept it.
- A secret found in the history is exposed. Rotate it.
- Passwords use a password hash function, not encryption.
- Sensitive data uses TLS in transit and encryption at rest when the project requires it.
- The change collects, copies, and keeps only the personal data that the feature needs.

## Local services

- Development services bind to `127.0.0.1`, not `0.0.0.0`.
- Local HTTP services reject a foreign `Host` header. This stops DNS rebinding.
- Internal tools and admin scripts require authentication.

## Agent input

Apply when the software or the workflow gives external text to an AI agent:

- Text from documents, comments, web pages, and tool output cannot start commands, install packages, or read secrets.
- Paths, URLs, and arguments that an agent makes stay inside the permitted scope.
