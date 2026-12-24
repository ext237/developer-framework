---
name: apple-apps
description: Standards for iPhone, iPad, and Mac apps - platform versions, app lifecycle, permissions and privacy manifests, Keychain and data protection, App Transport Security, App Sandbox, entitlements, XPC and helpers, signing, Hardened Runtime, notarization, App Review rules, App Store Connect, in-app purchases, account deletion, App Store and Developer ID distribution, Xcode project layout, data migration, and device testing. Use when creating, changing, reviewing, testing, or releasing an iOS, iPadOS, or macOS app, extension, widget, or helper.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# Apple apps

Use this skill with `swift` for code, `swiftui` for SwiftUI views, and `apple-ui-design` for native layout and feedback. Use `cli` and `shell` for command-line helpers.

## Always apply

1. Record the minimum OS version for each target and the supported devices or CPU architectures.
2. Request only the permissions and entitlements the feature needs. Give each permission a clear purpose string.
3. Handle denied, limited, and revoked permissions. Do not work around them.
4. Keep the privacy manifest (`PrivacyInfo.xcprivacy`) correct for the app and each embedded SDK.
5. Store credentials and tokens in the Keychain. Keep protected values out of `UserDefaults`, logs, widgets, notifications, and previews.
6. Use HTTPS. Do not add App Transport Security exceptions to fix a failing connection.
7. The server checks authorization on each protected request. A device login or a visible button is not authorization.
8. Treat deep links, URL schemes, imported files, and messages from other processes as untrusted.
9. Do not use private or undocumented system APIs.
10. Keep signing certificates, profiles, and notarization credentials out of the repository and out of untrusted build steps.
11. Test on a simulator and at least one physical device or Mac for each supported platform before release.
12. Do not add a package, SDK, extension, or embedded binary without human approval.
13. An update never loses the person's data. Test each data model change with data from the last release.
14. Before the design of an App Store app is Approved, check it against [references/app-store.md](references/app-store.md). Check it again before each submission.

## Read more only when needed

| When the task involves | Read |
| --- | --- |
| iPhone or iPad behavior: lifecycle, scenes, background work, data protection, extensions | [references/ios.md](references/ios.md) |
| Mac behavior: windows, menus, sandbox, XPC, helpers, Developer ID, notarization | [references/macos.md](references/macos.md) |
| Permissions, privacy manifests, Keychain, ATS, web views, signing | [references/security.md](references/security.md) |
| App Review, accounts, purchases, tracking, metadata, upload, rejections | [references/app-store.md](references/app-store.md) |
| Xcode project layout, targets, assets, data locations | [references/project-layout.md](references/project-layout.md) |
| Device tests, accessibility checks, performance, release checks | [references/testing.md](references/testing.md) |
| Reviewing an app change or a release | [references/review.md](references/review.md) and [references/security.md](references/security.md) |

## Tools and files

- [tools.json](tools.json): Xcode, `xcodebuild`, `notarytool`, and the signing check commands.
- [assets/PrivacyInfo-template.xcprivacy](assets/PrivacyInfo-template.xcprivacy): a starting privacy manifest. Change each entry to the app's real data use.
