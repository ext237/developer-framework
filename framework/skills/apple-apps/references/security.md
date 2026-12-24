# Apple app security

## Permissions

1. Ask for a permission when the user starts the feature that needs it, not at launch.
2. Write each purpose string (`NS...UsageDescription`) for the user: what the app uses and why.
3. Use the smallest access that works, such as the limited photo picker or "while using" location.
4. Handle denied, limited, and revoked access. Show how to change the setting.
5. A screen before a system prompt explains the reason. Its button says "Continue", not "Allow". Ask for tracking with App Tracking Transparency only. See [app-store.md](app-store.md).
6. Ask for notification permission when the person turns on a feature that sends them. Do not send advertising in a notification without a separate opt-in.

## Privacy manifest

1. Keep a `PrivacyInfo.xcprivacy` file in the app target. Start from [../assets/PrivacyInfo-template.xcprivacy](../assets/PrivacyInfo-template.xcprivacy). Remove the entries that the app does not need.
2. Declare each collected data type, its purpose, and whether it is linked to the user or used for tracking.
3. Declare each required reason API that the app uses, such as `UserDefaults` or file timestamps, with an approved reason code.
4. Check that each embedded third-party SDK has its own privacy manifest and signature.
5. Generate the privacy report in Xcode (Product > Archive > Generate Privacy Report) before each release. Compare it with the App Store privacy answers.

## Keychain and stored data

1. Store passwords, tokens, and keys in the Keychain. Use `kSecAttrAccessibleWhenUnlockedThisDeviceOnly` unless a background task needs the item.
2. Do not sync secrets to iCloud Keychain unless the product rule requires it.
3. Use the data protection classes for files. See [ios.md](ios.md).
4. Remove tokens from the Keychain on sign out.

## Network

1. Use HTTPS with App Transport Security on. Do not set `NSAllowsArbitraryLoads`.
2. Add a domain exception only for a reviewed host that cannot use modern TLS. Write the reason and an end date.
3. Do not turn off certificate validation in a URL session delegate.

## Web views

1. Use `WKWebView`. Load only approved hosts.
2. Treat each message from a web page (`WKScriptMessageHandler`) as untrusted.
3. Get a security review for HTML shown in a web view and for each JavaScript bridge.
4. Open external links in the browser or `SFSafariViewController`, not in the app's web view.

## Links and other apps

1. Prefer universal links to custom URL schemes. Any app can claim a custom scheme.
2. Validate each link. Do not run a privileged action from a link without confirmation.
3. Treat imported files, pasteboard data, and share extension input as untrusted.

## Signing

1. Keep certificates and private keys in the build machine's keychain or a protected CI secret store.
2. Use App Store Connect API keys with the smallest role for CI. Rotate them.
3. Review bundle identifiers, entitlements, and provisioning profiles in each change.
4. Check the final signed build, not only the debug build.

## Security review checks

- Each permission and entitlement has a reason. Purpose strings are clear.
- The privacy manifest matches the app's data use and required reason APIs. Each SDK has its own manifest.
- Secrets are in the Keychain. No protected value is in `UserDefaults`, logs, widgets, or notifications.
- ATS is on, with no arbitrary loads.
- Web views load approved hosts only. Script messages are validated.
- Links, files, and XPC callers are validated.
- Signing material is not in the repository.
- The final build's signature and entitlements are checked.
