# SwiftUI testing

1. Test models and view models with Swift Testing and fake services.
2. Test each state change: loading, empty, error, denied, and success.
3. Run XCUITest UI tests for the main flows: navigation, input, errors, and denied access.
4. Find elements in UI tests by accessibility identifier or label, not by position.
5. Test that permission removed while a protected view is open closes it or shows the denied state.
6. Test by hand: VoiceOver, the largest text size, keyboard use, Reduce Motion, and dark mode.
7. Check that screenshots and UI test logs contain no protected values.
8. Record the platform, the device or simulator, the OS version, the commit, and the results.
