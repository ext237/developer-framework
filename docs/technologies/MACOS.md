# macOS Application Standard

**Use when:** Work changes a native Mac application, menu bar utility, extension, or helper process.

Read `SWIFT.md` for Swift code. Read `SWIFTUI.md` for SwiftUI presentation.
Read `CLI.md` and `SHELL.md` when the application installs command-line helpers.

## Desktop design and behavior

1. Record the minimum supported macOS version and supported CPU architectures.
2. Use current supported AppKit or SwiftUI APIs for the approved behavior.
3. Keep interface state separate from service and persistence logic.
4. Support keyboard navigation, menus, shortcuts, and accessibility focus.
5. Preserve document state when a window closes or the application restarts.
6. Handle multiwindow behavior and concurrent document edits explicitly.
7. Use appropriate system services for notifications, files, and preferences.
8. Avoid running file or network work on the main actor.
9. Test light and dark appearance, text enlargement, and VoiceOver.

## Files, IPC, and privileges

1. Use the minimum file and system permissions required for the feature.
2. Use the App Sandbox when the approved distribution model requires it.
3. Review each entitlement for its necessity and security impact.
4. Store credentials in the approved Keychain access scope.
5. Treat file URLs, security-scoped bookmarks, and imported documents as untrusted.
6. Check authorization before accessing protected application records.
7. Recheck authorization on each protected action requested by a helper.
8. Authenticate and authorize XPC or other interprocess clients where applicable.
9. Do not assume a local process or loopback caller is trusted.
10. Do not run privileged helpers without a reviewed privilege and threat model.
11. Bind local management listeners to `127.0.0.1` and validate HTTP Host values.
12. Reject unapproved remote interfaces and unreviewed Apple Events access.

## Packaging and trust

1. Record whether distribution uses the Mac App Store or Developer ID.
2. Apply the required signing, sandbox, and runtime controls for that path.
3. Use Hardened Runtime and notarization for applicable Developer ID distribution.
4. Protect signing credentials and notarization access from untrusted build tasks.
5. Check embedded frameworks, helpers, and plug-ins before packaging.
6. Review each external dependency and obtain human project manager approval.
7. Test installation, updates, uninstall behavior, and damaged-package handling.
8. Confirm entitlements and signatures on the final distribution artifact.

## Tests and performance

1. Run unit, integration, UI, and accessibility tests for the changed behavior.
2. Test direct app launch, command-line invocation, and document open events as applicable.
3. Test interrupted writes, permission denial, and recovery paths.
4. Test on approved macOS versions and supported architectures.
5. Measure CPU, memory, disk I/O, startup time, and idle resource use.
6. Test energy impact for menu bar apps, polling, and background helpers.
7. Record test toolchain, hardware, OS version, commit, and observed outcomes.
8. Run the shared performance impact assessment for every source change.
9. Treat missing language or UI analyzers as NOT VERIFIED.

## Official reference

[macOS security documentation](https://developer.apple.com/documentation/security/)

## Identifier naming and code formatting

### Platform and toolchain rules

- Apply the Swift naming guide and preserve AppKit or SwiftUI protocol names and selectors.
- Preserve target identifiers, menu action selectors, accessibility keys, and referenced resource names.

### Project conventions

- Use descriptive `PascalCase` type names and `lowerCamelCase` operations and properties.
- Name window and command handlers for their actual action, not their display location.
- Keep menu titles and accessibility labels separate from programmatic identifiers.
- Use the owning Swift target formatter and indentation settings.

### Verification

Run the native formatter, Xcode build, and applicable AppKit or SwiftUI tests.

**Reference:** https://www.swift.org/documentation/api-design-guidelines/

## File names and file placement

### Platform and toolchain rules

- Preserve Xcode target membership, bundle identifiers, signing references, and resource build settings.
- Keep generated asset catalog names and resource references consistent with the target.
- Keep each helper, extension, and app target separate when the Xcode project defines them.
- Do not rename native project files, entitlements, or localization resources without updating build references.

### Project conventions

- Give each app target a single owner, such as `<AppName>/`.
- Group workflow code under `<AppName>/Features/<FeatureName>/`.
- Keep shared controls in one `Shared/` owner when needed.
- Use PascalCase for Swift type filenames, such as `SettingsWindow.swift`.
- Put named images and colors in the target's `Assets.xcassets`.
- Keep menu and command code in the application layer.
- Keep test source in the corresponding Xcode test target.
- Put persistent data in the approved Application Support directory.
- Put disposable data in the approved cache directory.
- Use OS logging or a private managed log destination.
- Never write runtime files inside an installed `.app` bundle.

## Technology terms

| Term | Type | Meaning |
| --- | --- | --- |
| AppKit | Noun | A framework for native macOS interfaces. |
| XPC | Noun | An Apple system for communication between processes. |
| Notarization | Noun | Apple's review service for eligible signed software distribution. |
