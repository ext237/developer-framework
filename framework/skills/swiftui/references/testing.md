# SwiftUI testing

1. Test models and view models with Swift Testing and fake services.
2. Test each state change: loading, empty, error, denied, and success.
3. Run XCUITest UI tests for the main flows: navigation, input, errors, and denied access.
4. Find elements in UI tests by accessibility identifier or label, not by position.
5. Test the allowed and denied interface states. Check the control and any access explanation that the UX specifies.
   When permission changes while a protected view is open, check the specified denied state.
6. Test by hand: VoiceOver, keyboard use, Reduce Motion, and dark mode. Test large Dynamic Type sizes on platforms that support them. On macOS, test applicable text and display settings.
7. Check that screenshots and UI test logs contain no protected values.
    Test the forms: AutoFill, the keyboard on the smallest iPhone, a failed save, and a swipe on a sheet with changes.
    Run the main flows in a pseudo-language: double length and right to left. See [localization.md](localization.md).
8. Record the platform, the device or simulator, the OS version, the commit, and the results.
