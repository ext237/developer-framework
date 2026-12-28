# iPhone and iPad apps

## Platform

1. Record the supported devices, orientations, multitasking modes, and scene modes.
2. Use the newest APIs in the supported OS range. Check availability with `if #available`.
3. Use UIKit only where SwiftUI cannot do what the design needs. Wrap it with `UIViewRepresentable` or `UIViewControllerRepresentable`.

## Lifecycle

1. Save the user's unsaved input when the app goes to the background.
2. Restore the user's place with scene storage or state restoration.
3. Finish or cancel work before the system suspends the app. Use `BGTaskScheduler` for deferred work.
    Turn on a background mode only when the feature needs it. App Review checks each mode.
4. Handle a lost or slow network. Show the offline state and keep the user's data.
5. Handle an expired session. Ask the user to sign in again without losing their input.

## Data protection

1. Use the `NSFileProtectionComplete` class, or the strictest class that works, for files with personal data.
2. Keep caches in the Caches folder. The system can delete them.
3. Do not show protected data on the lock screen in widgets, Live Activities, or notifications. The product rule can allow an exception.
4. Hide sensitive screens in the app switcher snapshot when the product rule requires it.

## Extensions and widgets

1. Share data between the app and an extension through an App Group only. Share the smallest set of data.
2. Share Keychain items through a Keychain access group only when the extension needs them.
3. Each extension has its own memory limit. Test it.

## Input and accessibility

1. Test touch, a hardware keyboard on iPad, pointer input, and Switch Control where it applies.
2. Follow the `swiftui` skill's accessibility rules for VoiceOver, Dynamic Type, motion, and contrast.

## Stored data and updates

1. Version the data model. With SwiftData, use `VersionedSchema` and a `SchemaMigrationPlan`. With Core Data, use a new model version and a migration.
2. Test each migration with a copy of the data from the last release. Install the last release, add data, then install the new build.
3. When a migration fails, keep the old store. Do not delete it to start again. Show an error, and report the failure.
4. Do not delete or remake a store on an error that does not prove damage. See the `sql` skill.
5. Back up only the data that the person cannot get again. Mark a large file that the app can download again with `isExcludedFromBackup`.

## App Store

1. Follow [app-store.md](app-store.md) for App Review, accounts, purchases, tracking, metadata, and the upload.
2. Test each build in TestFlight before release.
