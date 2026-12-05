---
name: thunderbird-addons
description: Rules to build, test, and publish Thunderbird add-ons (MailExtensions) - manifest and versions, the smallest permissions, no remote code, safe HTML, consent before mail or contact data leaves the computer, Experiments, packaging, and the addons.thunderbird.net (ATN) review and listing. Use when a task creates, changes, reviews, tests, or submits a Thunderbird add-on.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# Thunderbird add-ons

**Goal:** each add-on works on the supported Thunderbird versions, asks for the smallest permissions, protects the user's mail and contacts, and passes the ATN review.

A Thunderbird add-on (a MailExtension) is a WebExtension with Thunderbird APIs in the `messenger` namespace. ATN is addons.thunderbird.net, the official add-on store.
Use this skill with the `javascript`, `html`, and `css` skills.

## Always apply

1. Record the supported Thunderbird versions in `strict_min_version`. Support the current ESR and the current release, and test in both.
2. Use Manifest V3 for a new add-on. Manifest V3 needs Thunderbird 128 or later. Move an existing Manifest V2 add-on only with the owner's approval.
3. Set `browser_specific_settings.gecko.id` before the first upload. The ID cannot change after the first upload.
4. Use the WebExtension APIs. Add an Experiment only when no WebExtension API does the task, and only with the owner's approval.
5. Request only the permissions that the add-on uses now. Ask the owner before you add a permission. Use optional permissions for a feature that only some users need.
6. Never load or run remote code. Put each script, library, style sheet, and font in the add-on package. Do not use `eval`, `new Function`, or a string in `setTimeout`.
7. Include only release versions of third-party libraries, with no changes. Record each library with its exact version and source URL. Write the dependency report with the `dependencies` skill before you add one.
8. Treat message bodies, headers, attachments, contacts, and server responses as untrusted. Never put them in `innerHTML`.
9. Get the user's opt-in consent before mail, contact, or account data leaves the computer. Send the data only over HTTPS.
10. Do only what the listing describes. Do not add features that are not related to the main purpose, advertisements in mail, or affiliate links in content. This rule is stricter than the ATN policy.
11. Keep your own code readable in the package. If a build minifies or transpiles the code, keep a source archive and the build steps for the review.
12. Test with a separate Thunderbird profile and a test mail account. Never test a change on the real mailbox.
13. Ask the owner before you submit a version to ATN, or change the listing or the privacy policy.

## Run on changed files before you hand back

| Changed file | Command |
| --- | --- |
| `manifest.json` or a script | `npx web-ext lint --source-dir <add-on folder>`, when web-ext is installed. Read [references/testing.md](references/testing.md) for the expected warnings. |
| Any add-on file | Load the add-on as a temporary add-on in a test profile. Do the steps for the changed feature, and look for errors in the add-on console. |
| A release | Do the release checks in [references/atn.md](references/atn.md). |

Report PASS, FAIL, or NOT RUN with a reason.

## Read more only when needed

| When the task involves | Read |
| --- | --- |
| `manifest.json`, versions, permissions, the background script, Experiments | [references/manifest.md](references/manifest.md) |
| Untrusted data, HTML, network requests, stored tokens, user data | [references/security.md](references/security.md) |
| Load, debug, test, or lint the add-on | [references/testing.md](references/testing.md) |
| Package, submit, list, or update the add-on on ATN | [references/atn.md](references/atn.md) |
| Review an add-on change | [references/review.md](references/review.md) and [references/security.md](references/security.md) |

## Tools and files

- [tools.json](tools.json): Thunderbird (release and ESR), and web-ext.
