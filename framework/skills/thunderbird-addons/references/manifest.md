# Manifest, permissions, and Experiments

**Goal:** the manifest gives the add-on a stable ID, the correct versions, and the smallest permissions.

## Manifest

```json
{
    "manifest_version": 3,
    "name": "__MSG_extensionName__",
    "version": "1.0.0",
    "browser_specific_settings": {
        "gecko": {
            "id": "example-addon@example.com",
            "strict_min_version": "128.0"
        }
    },
    "background": {
        "scripts": ["background.js"],
        "type": "module"
    },
    "permissions": ["messagesRead"],
    "default_locale": "en"
}
```

The names and the ID in this example are suggestions. Record the project's own values, and follow them.

1. Use an ID in email form, on a domain that the owner controls, such as `name-of-addon@example.com`. Other permitted forms: `<atn-user-name>.<add-on-name>@addons.thunderbird.net`, or a UUID in braces.
2. Set `strict_min_version` to the oldest version that you test. Do not set `strict_max_version` unless the add-on has an Experiment. This is the Thunderbird documentation's advice.
3. Increase `version` for each upload. ATN does not accept a version number again.
4. Put the user-visible text in `_locales/<language>/messages.json`, and use `__MSG_<name>__` in the manifest.
5. With `default_locale`, the file `_locales/<default_locale>/messages.json` is necessary. Thunderbird does not load the add-on without it.

## Manifest V3 changes

| Manifest V2 | Manifest V3 |
| --- | --- |
| `browser_action` | `action` |
| `_execute_browser_action` command | `_execute_action` |
| `tabs.executeScript`, `tabs.insertCSS` | `scripting`. Manifest V3 cannot run a JavaScript string. |
| `composeScripts`, `messageDisplayScripts` | `scripting.compose`, `scripting.messageDisplay` |
| `contacts`, `mailingLists` | `addressBooks.contacts`, `addressBooks.mailingLists` |
| `messageDisplay.onMessageDisplayed` | `messageDisplay.onMessagesDisplayed` |
| `messageDisplay.getDisplayedMessage()` | `messageDisplay.getDisplayedMessages()`, which returns a `MessageList` |
| `spacesToolbar` | `spaces` |

Many folder and message functions take a folder ID in Manifest V3, not a folder object. Read the Manifest V3 guide before you move an add-on: https://webextension-api.thunderbird.net/en/mv3/guides/manifestV3.html

## Background script

1. Thunderbird can stop the background script when the add-on is idle. Add each event listener at the top level of the background script, when the script starts.
2. Keep state in `storage.session` or `storage.local`, not in global variables.
3. Send messages between the pages and the background script with `runtime.sendMessage`. Check the sender and the message type.

## Permissions

1. Add a permission only for an API call that the add-on makes now. Remove a permission when the add-on stops using it.
2. These permissions are sensitive. Give a reason for each one that you request:
   `messagesRead`, `messagesModify`, `messagesModifyPermanent`, `messagesUpdate`, `messagesMove`, `messagesDelete`, `messagesImport`, `messagesTags`, `addressBooks`, `accountsRead`, `accountsIdentities`, `accountsFolders`, `compose`, `compose.send`, `compose.save`, `nativeMessaging`, `sensitiveDataUpload`.
3. ATN reviews by hand each add-on that can read messages or contacts.
4. Do not request `tabs` or `activeTab` only to open a page. Most add-ons do not need them.
5. Use `optional_permissions` and `permissions.request()` for a feature that only some users need. Request the permission from a user action, such as a button.
6. Use `host_permissions` only for the servers that the add-on contacts. Never use `<all_urls>` unless the owner approves the reason.

## Experiments

An Experiment is code with full access to Thunderbird and the computer. It is not limited by the permission system.

1. Use an Experiment only when no WebExtension API does the task. ATN rejects an Experiment that does again what a WebExtension API does.
2. Get the owner's approval first. Tell the owner the effects:
   - At install, Thunderbird asks the user for full, unrestricted access to Thunderbird and the computer.
   - Optional permissions stop working.
   - Each version gets a manual review, which takes longer.
   - A Thunderbird update can break the Experiment.
3. Make the Experiment small, with one purpose. Design its API like a WebExtension API, so that a future built-in API can replace it.
4. Set `strict_max_version` to the newest version that you tested.
5. Do not use global variables in the Experiment. Clear the startup cache when the Experiment unloads.
6. Use the standard places for the user interface. Put options on the add-on's options page, not in the Thunderbird settings. Put menu items in their default positions.
7. Make sure that the Experiment does not stop Thunderbird or make it slow.
8. Look for a shared Experiment from the Thunderbird team before you write a new one.
