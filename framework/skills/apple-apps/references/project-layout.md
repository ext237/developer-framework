# Xcode project layout

The names here are examples. Use the project's recorded convention when it has one.

```text
OrderApp.xcodeproj
OrderApp/
    OrderAppApp.swift
    Features/
        Orders/
            OrderListView.swift
            OrderListModel.swift
    Shared/
    Assets.xcassets
    PrivacyInfo.xcprivacy
    OrderApp.entitlements
    Localizable.xcstrings
OrderAppTests/
OrderAppUITests/
Packages/
    OrderKit/
```

1. Put each app target in `<AppName>/`. The SwiftUI entry point is `<AppName>/<AppName>App.swift`.
2. Put feature code in `<AppName>/Features/<FeatureName>/`.
3. Add `Shared/` only when two features use the same code.
4. Move domain logic and services into a local Swift package when the project is large. The package follows the `swift` skill's layout.
5. Put named images and colors in `Assets.xcassets`. Do not add a second image folder.
6. Put unit tests in `<AppName>Tests/` and UI tests in `<AppName>UITests/`.
7. Keep entitlements, the privacy manifest, and localization files in the target that owns them.
8. Use a string catalog (`.xcstrings`) for text.

## Moving files

1. Check the Xcode target membership after you move a file.
2. Keep bundle identifiers, asset names, storyboard identifiers, and accessibility identifiers stable. Code and tests use them.
3. Build each target after the move.

## Data locations at run time

| Data | Location |
| --- | --- |
| User documents | Documents (iOS) or a location the user chose (macOS) |
| App data | Application Support |
| Data the system can delete | Caches |
| Temporary files | `FileManager.default.temporaryDirectory` |
| Logs | `Logger` (OS logging) |
| Secrets | Keychain |
