# Security

**Goal:** the add-on keeps the user's mail, contacts, and accounts on the computer, unless the user agrees to send them.

## Untrusted data

1. Treat message bodies, headers, attachments, contacts, folder names, and server responses as untrusted.
2. Show text with `textContent`. Build elements with `createElement`, `append`, or a `<template>`.
3. Do not use `innerHTML`, `outerHTML`, `insertAdjacentHTML`, `srcdoc`, or React `dangerouslySetInnerHTML` with data. A fixed HTML string at page load is permitted.
4. To show HTML from a message, use `Element.setHTML()` (Thunderbird 148 and later). For older versions, sanitize with DOMPurify, and record the library as a third-party library.
5. Keep the default content security policy. Do not add `unsafe-eval`, `unsafe-inline`, or a remote source.
6. Check each value from a message, the options page, or a native application. Do this before you use the value in a file path, a URL, or a command.

## Data that leaves the computer

1. Send mail, contact, or account data to a server only after the user opts in. Collect no data before the user sees the choice.
2. Show the opt-in on first use. Show it again when an update sends new data.
3. Name the add-on in the opt-in. Tell the user which data goes to which server, and why.
4. Give the user an equal choice to decline. Do not use only an "Accept" button, or a design that pushes the user to accept.
5. Do not make the user accept or remove the add-on, when the main feature works without the data.
6. Give separate controls for personal data and for technical data, such as usage data.
7. Let the user withdraw consent later, on the options page.
8. Use HTTPS for each request. ATN rejects `http` for sensitive data, passwords, and tokens.
9. The add-on can send sensitive data to a server that the add-on sets, such as the developer's own server. Then request the `sensitiveDataUpload` permission, and put the full privacy policy text in the ATN listing.
10. When the user enters the server URL, show on the options page the data that the add-on sends.
11. Collect only the data that the main feature needs. Do not collect other data, such as usage data, unless the user can turn the collection off.
12. Never send local or sensitive data to a web site or a native application that does not need it.

## Stored data

1. `storage.local` is not encrypted. Store only the tokens that the add-on needs, with the smallest scope.
2. Prefer OAuth tokens to passwords. Never store the user's mail password.
3. Never write a token, a password, or a message body to the console or a log.
4. Delete the stored data for an account when the user removes the account from the add-on.

## Native messaging

1. Use native messaging only with the owner's approval.
2. Check each message from the native application. Send only the data that the native application needs.
3. Disclose the data that the add-on and the native application exchange in the privacy policy.

## Security review checks

- No remote script, style sheet, or font. No `eval`, `new Function`, or string in `setTimeout`.
- No `innerHTML`, `outerHTML`, `insertAdjacentHTML`, `srcdoc`, or `dangerouslySetInnerHTML` with untrusted data. HTML from a message goes through `setHTML()` or DOMPurify.
- The content security policy has no `unsafe-eval`, `unsafe-inline`, or remote source.
- Each permission and host permission has a use in the code.
- Mail, contact, and account data leaves the computer only after an opt-in that names the add-on, and only over HTTPS.
- The user can decline consent, and withdraw it later. Personal data and technical data have separate controls. No data leaves before consent.
- Each server that the add-on sets has the `sensitiveDataUpload` permission and a full privacy policy in the listing.
- No token, password, or message body is in the console or a log.
- Each Experiment has the owner's approval, one purpose, and a `strict_max_version`.
- Each third-party library is a release version, with no changes, and has its exact version and source URL.
