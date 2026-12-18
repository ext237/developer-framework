# Testing

**Goal:** the styles work on each supported browser, screen size, and user setting.

Run the browser checks with the `web-testing` skill. Record the results in the QA document.

1. Test at 320, 768, and 1280 CSS pixels wide.
2. Test at 200% zoom and with larger text in the browser settings.
3. Test with long and translated text, such as German.
4. Test keyboard focus on each control. The focus must be visible.
5. Test with "Reduce motion" on. For overshoot effects, test both directions and rapid state changes. Check for clipping and sideways scroll. Test the standard curve without `linear()`.
6. Test with forced colors: turn on "Increase contrast" in macOS, or a high-contrast theme in Windows.
7. Check contrast with axe or the browser developer tools.
8. Check that similar forms have the same spacing and control sizes.
9. After a change to shared tokens or grid classes, check each page that uses them.
10. For visual checks, use Playwright screenshots with `toHaveScreenshot()`. Review each changed image before you accept it.
11. Run Stylelint and the Prettier check. Record the commands and exit codes.
