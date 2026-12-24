# SwiftUI accessibility

## Controls and labels

1. Use native controls: `Button`, `Toggle`, `Picker`, `TextField`. They have the correct traits.
2. Do not use `.onTapGesture` for an action. Use `Button`.
3. Give each icon-only control a label: `Label("Delete", systemImage: "trash")` or `.accessibilityLabel`.
4. Add `.accessibilityValue` when the visual state needs a spoken value, such as a progress percentage.
5. Combine related elements with `.accessibilityElement(children: .combine)` so VoiceOver reads them as one.
6. Hide decorative images with `.accessibilityHidden(true)` or `Image(decorative:)`.
7. Add `.accessibilityAction` for actions that a gesture or a swipe starts.
8. Post an announcement with `AccessibilityNotification.Announcement` after an important change that does not move focus.
9. Make each touch target at least 44 by 44 points on iOS and iPadOS. Use `.contentShape` to grow a small control's target.
10. Keep the accessibility label the same as the visible text, or start with it. Voice Control users say the visible text.

## Text and layout

1. Use system text styles when they fit the design. On platforms with Dynamic Type, use `@ScaledMetric` for custom sizes and spacing.
2. On iOS and iPadOS, test the largest supported accessibility text sizes. Let text wrap. Rearrange controls when text does not fit.
    macOS does not support Dynamic Type. Check the supported Mac text and display accessibility settings and window resizing.
3. Do not clip or truncate a control's label at large sizes.

## Color, motion, and contrast

1. Use asset catalog colors with light, dark, and high-contrast values, or the system semantic colors.
2. Do not use color as the only signal. Add an icon, text, or a shape.
3. Check `accessibilityReduceMotion`. Replace movement with a fade, or no animation.
4. Check `colorSchemeContrast` and `accessibilityDifferentiateWithoutColor` where the design depends on color.
    Check `accessibilityReduceTransparency`. Put an opaque background behind text on a custom material.
    Give text a contrast ratio of at least 4.5 to 1, and large text at least 3 to 1.
5. Respect the system appearance by default. When the product has an appearance setting, follow `apple-ui-design`. Use `nil` for System with `preferredColorScheme`.

## Keyboard and focus

1. Support full keyboard use on iPad and Mac. Use `@FocusState` to move focus after validation errors.
2. Keep the focus order the same as the reading order.

## Checks

1. Run Accessibility Inspector on each new screen.
2. Test VoiceOver on a real device: reading order, labels, and actions.
3. Test the largest text size, Reduce Motion, Increase Contrast, Reduce Transparency, and dark mode.
4. Test the main tasks with Voice Control. Say the name of each control.
