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
