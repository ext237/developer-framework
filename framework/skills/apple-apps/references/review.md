# Apple app review checks

Run these with the checks in [security.md](security.md) and the `swift` and `swiftui` review checks.

- Minimum OS versions and supported devices are recorded.
- New permissions and entitlements have a reason and a clear purpose string.
- The privacy manifest changed with the data use.
- Unsaved input survives backgrounding and closed windows.
- Offline, expired-session, and denied states are handled.
- No private APIs.
- Files are in the target that owns them. Target membership is correct.
- New packages, SDKs, extensions, and binaries are approved.
- Tests ran on the recorded simulators and devices. Release checks ran on the signed build.
- A data model change has a migration, and a test with data from the last release.

## App Review checks

Run these before each App Store submission. [app-store.md](app-store.md) has the rules.

- No placeholder content, test screens, or broken links. Each feature in the description works.
- An app that makes accounts also deletes them in the app. A social sign-in has a sign-in with less data next to it.
- Digital goods use In-App Purchase. Restore Purchases is there. Subscription terms show before the purchase.
- The privacy policy link, the App Privacy answers, and the privacy manifest agree. Tracking waits for App Tracking Transparency.
- Content from people has a filter, a report action, a block action, and contact information.
- The review notes have a working demo account.
- `CFBundleVersion` increased. `ITSAppUsesNonExemptEncryption` is set. The build uses the required Xcode and SDK.
