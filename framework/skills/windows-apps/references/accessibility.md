# Windows accessibility

## Names and roles

1. Use native controls. They give UI Automation the correct roles and patterns.
2. Give each control without visible text a name: `AutomationProperties.Name`.
3. Link a label to its field with `AutomationProperties.LabeledBy`.
4. Give a custom control an `AutomationPeer` with the correct control type and patterns.
5. Announce status changes with a live region (`AutomationProperties.LiveSetting`) or `RaiseNotificationEvent`.
6. Give stable `AutomationProperties.AutomationId` values to controls that UI tests use.

## Keyboard

1. Each action works with the keyboard alone.
2. Keep the Tab order the same as the reading order. Set `TabIndex` only to fix a real order problem.
3. Add access keys (`AccessKey`) and keyboard accelerators for the main commands.
4. Show a visible focus indicator. Do not remove it.
5. Return focus to a sensible control after a dialog closes.

## Contrast and scaling

1. Test each Windows contrast theme. Use theme resources so colors change with the theme.
2. Do not use color as the only signal.
3. Test display scaling at 100, 150, 200, and 300 percent, and with the text size setting at its largest.
4. Declare per-monitor DPI awareness (PerMonitorV2) for WPF, Windows Forms, and Win32 apps.

## Checks

1. Run Accessibility Insights for Windows on each new window.
2. Test with Narrator, and with NVDA when the users need it.
3. Test keyboard-only use, focus order, error announcements, and dialogs.
