# Apple app testing

## Tests

1. Run unit, integration, and UI tests for the changed targets:

```sh
xcodebuild test -scheme OrderApp -destination 'platform=iOS Simulator,name=iPhone 17'
```

2. Test on each supported OS version range and the main screen sizes. Test at least one physical device before release.
3. Test denied, limited, and revoked permissions.
4. Test interrupted work: the app goes to the background, the network drops, or the session expires.
5. Test deep links with valid, invalid, and unauthorized targets.
6. On macOS, test launch from Finder, the command line, and a document open event, where they apply.
7. Test an update: install the last release, add data, then install the new build. Check that each record is still there.
8. Test the release build on the newest public OS release and on the oldest supported OS. Test it on an IPv6-only network.
9. Test a first launch with no account, no network, and each permission denied.
10. Follow `apple-ui-design` accessibility guidance for the target OS. Check VoiceOver, keyboard, Reduce Motion, and dark mode. Check Dynamic Type only where supported.

## Performance

1. Measure launch time, memory, energy, network traffic, and hangs with Instruments and Xcode Organizer.
2. Compare the results with the project baseline.

## Release checks

Run these on the final signed build:

```sh
codesign --verify --strict --verbose=2 OrderApp.app
codesign --display --entitlements - OrderApp.app
spctl --assess --type execute --verbose OrderApp.app   # Developer ID only
xcrun stapler validate OrderApp.app                    # Developer ID only
```

1. Check that the entitlements are the reviewed set.
2. Generate the privacy report and compare it with the App Store privacy answers.
3. Record the devices, simulators, OS versions, Xcode version, commit, commands, and results.
