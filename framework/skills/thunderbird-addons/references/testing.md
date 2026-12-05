# Testing

**Goal:** each change works in the supported Thunderbird versions, and no test touches the user's real mail.

## Test profile

1. Make a separate Thunderbird profile for tests: start Thunderbird with `-P` and select "Create Profile".
2. Add a test mail account and test contacts. Never use the owner's real mailbox for a test.
3. Keep a test message for each case that the add-on handles. Examples: plain text, HTML, attachments, long subjects, and other languages.

## Load the add-on

1. In the test profile, open the Add-ons Manager. Select the gear menu, then "Debug Add-ons".
2. Select "Load Temporary Add-on", and select the add-on's `manifest.json`.
3. Select "Inspect" to open the add-on console. Look for errors after each step.
4. Select "Reload" after each change. A temporary add-on stays only until Thunderbird closes.

## Test each change

1. Do the steps for the changed feature in the current release and in the current ESR.
2. Test the permission prompts: a new install, and an update that adds a permission.
3. Test the opt-in: the add-on sends no data before the user agrees, and stops when the user cancels.
4. Test the light theme, the dark theme, and keyboard-only use for each popup and options page. Use the `html` and `css` skills for the page rules.
5. Close and open Thunderbird. Check that the add-on starts again and keeps its settings.

## Lint

Run `npx web-ext lint --source-dir <add-on folder>`.

1. web-ext uses the Firefox rules. It shows warnings for Thunderbird keys, permissions, and APIs, such as `message_display_action`, `messagesRead`, or `browser.messages`.
2. web-ext also shows `MISSING_DATA_COLLECTION_PERMISSIONS`. Thunderbird and ATN do not use this Firefox key, so the warning is expected. The add-on gets consent itself, as in [security.md](security.md).
3. Check each other warning in the Thunderbird API documentation: https://webextension-api.thunderbird.net/
4. Fix each error, and each warning that is not in items 1 and 2.

## Automated tests

1. Put the logic that does not use Thunderbird APIs in separate modules. Test those modules with the project's JavaScript test tool.
2. Replace the `messenger` object with a test double in those tests.
3. Do the manual steps above for the parts that use Thunderbird APIs.
