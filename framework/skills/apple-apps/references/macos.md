# Mac apps

## Platform and design

1. Record the minimum macOS version and the CPU architectures: Apple silicon, or a universal build with Intel.
2. Support the menu bar, keyboard shortcuts, multiple windows, and full keyboard access.
3. Keep document state when a window closes or the app restarts.
4. Handle two windows that edit the same document.
5. Use AppKit only where SwiftUI cannot do what the design needs.
6. Test light and dark appearance, larger text, Increase Contrast, and VoiceOver.

## Distribution

Record the distribution path. The rules for each path are different.

| Path | Signing | Sandbox | Hardened Runtime | Notarization |
| --- | --- | --- | --- | --- |
| Mac App Store | Apple Distribution certificate | Required | Not required | Not used. App Review checks the app. |
| Developer ID, outside the store | Developer ID Application certificate | Recommended | Required | Required |

1. Notarize Developer ID builds with `xcrun notarytool submit <file> --keychain-profile <profile> --wait`. Then staple the ticket with `xcrun stapler staple <file>`.
2. Use a Developer ID Installer certificate for `.pkg` installers.
3. Sign each embedded framework, helper, and plug-in. Sign from the inside out. Do not use `codesign --deep` to sign.
4. Use an update framework that checks signatures, such as Sparkle with EdDSA keys, for Developer ID apps.
    A Mac App Store app never updates itself. The App Store installs each update. Follow [app-store.md](app-store.md).
5. Test install, update, uninstall, and a damaged package.

## Sandbox and entitlements

1. Turn on the App Sandbox unless a reviewed need prevents it.
2. Add each entitlement only with a written reason. Review `com.apple.security.cs.*` exceptions to the Hardened Runtime with special care.
3. Use security-scoped bookmarks to keep access to files the user chose. Treat each file as untrusted.
4. Do not request Apple Events, Accessibility, or Full Disk Access without a reviewed need.

## Helpers and other processes

1. Use XPC for communication between the app and its helpers.
2. Check the caller of each XPC connection, with its code signing requirement (`setCodeSigningRequirement`).
3. Check authorization again in the helper for each protected action.
4. Do not trust a local process or a loopback caller only because it is local.
5. Use `SMAppService` to register login items, agents, and daemons. Do not add a privileged helper without a reviewed threat model.
6. Bind a local HTTP listener to `127.0.0.1`, and check the `Host` header.

## Data locations

1. Store persistent data in Application Support and disposable data in Caches.
2. Never write files inside the installed `.app` bundle.
3. Use `Logger` (OS logging) for logs.

## Performance

1. Measure startup time, idle CPU, memory, and disk I/O.
2. Test energy use for menu bar apps, polling, and background helpers.
