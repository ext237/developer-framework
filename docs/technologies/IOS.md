# iOS and iPadOS Application Standard

**Use when:** Work changes an iPhone or iPad application, extension, widget, or related target.

Read `SWIFT.md` for Swift code. Read `SWIFTUI.md` when the UI uses SwiftUI.

## Platform behavior

1. Record the minimum supported iOS or iPadOS version for each target.
2. Use the current supported platform APIs within that deployment range.
3. State which device, orientation, multitasking, and scene modes are supported.
4. Handle background entry, suspension, cancellation, and app restoration safely.
5. Preserve unsaved user input across expected interruptions when required.
6. Keep UI rendering separate from service and persistence logic.
7. Use UIKit when the approved design requires behavior unavailable in SwiftUI.
8. Do not add unsupported private or undocumented system APIs.

## Privacy, network, and storage

1. Request only the system capabilities the approved feature needs.
2. Use clear permission-purpose descriptions for protected system resources.
3. Handle denied, revoked, and limited system permissions without bypasses.
4. Check each entitlement and privacy declaration before distribution.
5. Use Keychain for approved stored credentials and tokens.
6. Use platform data protection for sensitive local files as required.
7. Keep protected values out of user defaults, logs, widgets, and previews.
8. Use approved TLS and App Transport Security rules for connections.
9. Do not disable transport checks to repair a failing test connection.
10. Check server authorization on each protected read and write.
11. Never rely on a device login or a visible button as server authorization.
12. Filter protected responses before displaying or caching them.

## UX and accessibility

1. Test VoiceOver labels, values, actions, and navigation order.
2. Support Dynamic Type and text expansion across supported layouts.
3. Test touch controls, keyboard input, and switch access where applicable.
4. Respect Reduce Motion, dark appearance, and increased contrast.
5. Preserve useful behavior when connectivity is lost or interrupted.
6. Test loading, empty, denied, offline, and expired-session states.
7. Require security review for HTML content shown in an embedded web view.
8. Do not expose privileged actions through unreviewed URL schemes or deep links.

## Build, distribution, and review

1. Keep bundle identifiers, entitlements, and signing targets under review.
2. Restrict provisioning profiles and signing secrets to approved access.
3. Review added packages, extensions, and embedded binaries before installation.
4. Obtain human project manager approval for each new dependency.
5. Test on simulators and at least one applicable physical device before release.
6. Verify supported OS versions and the relevant screen sizes.
7. Run approved unit, integration, and UI tests with recorded outcomes.
8. Measure launch time, memory, energy, network traffic, and frame stalls when relevant.
9. Record real device, simulator, OS, toolchain, and tested commit.
10. Run the shared performance impact assessment for every source change.
11. Record unsupported Swift analysis as NOT VERIFIED, not PASS.

## Official reference

[Apple app security documentation](https://developer.apple.com/documentation/security/)

## Identifier naming and code formatting

### Platform and toolchain rules

- Apply the Swift guide to Swift source and the selected Apple UI framework to interface names.
- Preserve storyboard identifiers, asset catalog names, target names, and resource lookup strings.

### Project conventions

- Name features, view models, and controllers for their function, not their screen position.
- Use `PascalCase` for Swift and Objective-C-visible type names where the native tool requires them.
- Use clear action names for user events, such as `confirmPurchase` or `dismissSheet`.
- Keep names for accessibility identifiers stable after tests depend on them.
- Use the target Swift formatter settings; never apply a different session indentation style.

### Verification

Run the native Swift and Xcode format, build, and test checks for touched targets.

**Reference:** https://www.swift.org/documentation/api-design-guidelines/

## File names and file placement

### Platform and toolchain rules

- Preserve the Xcode target membership, build paths, app identifiers, and signing references.
- Keep asset catalog set names stable when source code refers to them.
- Keep localization resources and entitlements in the owning Xcode target.
- Use the generated app entry and project file names required by the active target template.
- Do not move files without checking Xcode project references and build results.

### Project conventions

- Place one app target under `<AppName>/` when starting a new project.
- For SwiftUI apps, use `<AppName>/<AppName>App.swift` as the app entry convention.
- Put feature sources in `<AppName>/Features/<FeatureName>/`.
- Place reused components in `<AppName>/Shared/` only when reuse exists.
- Use PascalCase for Swift type filenames, such as `OrderView.swift`.
- Store named images and colors in the target's `Assets.xcassets`.
- Put unit tests in `<AppName>Tests/` and UI tests in `<AppName>UITests/`.
- Store user data and caches in separate app sandbox locations.
- Use OS logging. Do not write logs into the app bundle or repository.
- Do not create a second image directory beside the asset catalog.

## Technology terms

| Term | Type | Meaning |
| --- | --- | --- |
| UIKit | Noun | A framework for iOS and iPadOS interfaces. |
| Keychain | Noun | An Apple service for protected storage of small secret values. |
| Entitlement | Noun | A signed declaration of an app capability or protected resource access. |
