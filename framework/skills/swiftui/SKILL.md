---
name: swiftui
description: SwiftUI standards for views, state and data flow with Observation, navigation, forms and text input, localization, accessibility, Dynamic Type, dark mode, rendering performance, previews, and UI tests on iOS, iPadOS, macOS, watchOS, and visionOS. Use when writing, changing, reviewing, or testing SwiftUI views or the models that drive them.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# SwiftUI

Use this skill with the `swift` skill. For Apple app integration, use `apple-apps`. For native layout, feedback, and visual design, use `apple-ui-design`. Web UI skills apply only to web interfaces.

## What these rules replace

| Swift or general rule | SwiftUI rule |
| --- | --- |
| Shared mutable state in an actor | UI state on `@MainActor`, in `@State` or an `@Observable` model |
| One type for each file | A small private subview can share the file of the view that uses it |
| Web theme switch | System appearance, semantic colors, and `preferredColorScheme` only when the product needs an override |
| Web accessibility tests | VoiceOver, keyboard access, and Accessibility Inspector. Use Dynamic Type where the platform supports it. |

## Always apply

1. Keep views for display and user actions. Keep authorization, validation, and saves in services.
2. Check permission in the service. Show or disable each control as the UX specifies. Keep a required access explanation available without hover and with VoiceOver.
3. Do not put protected values in previews, debug descriptions, screenshots, or logs.
4. Use `@Observable` models for shared state. Use `@State` for state that the view owns. Give each value one source of truth.
5. Give list items and navigation values stable identities.
6. Do not do slow work in `body`. Load data in `.task`, which cancels when the view goes away.
7. Show the loading, empty, error, denied, and success states.
8. Use native controls with meaningful accessibility labels. On platforms with Dynamic Type, support larger text without clipping. On macOS, support the applicable text and display settings.
9. Do not use color, animation, or sound as the only signal. Respect Reduce Motion and Increase Contrast.
10. Keep the user's input after a failed save.
11. Confirm destructive actions with `confirmationDialog` when the product rule needs it.
12. Do not let a swipe close a sheet with unsaved changes. Ask before the changes are lost.
13. Put each string that a person sees in the string catalog. Format numbers, money, and dates with `FormatStyle`.
14. Give each field a visible label, a `textContentType`, and the keyboard for its value.

## Read more only when needed

| When the task involves | Read |
| --- | --- |
| `@State`, `@Observable`, `@Bindable`, `@Environment`, view models | [references/state.md](references/state.md) |
| `NavigationStack`, `NavigationSplitView`, sheets, deep links | [references/navigation.md](references/navigation.md) |
| Forms, text fields, sign-in, validation, the keyboard, unsaved changes | [references/forms.md](references/forms.md) |
| Strings, plurals, number and date formats, right-to-left layout | [references/localization.md](references/localization.md) |
| VoiceOver, Dynamic Type, keyboard focus, motion, contrast, dark mode | [references/accessibility.md](references/accessibility.md) |
| Slow views, lists, images, animation | [references/performance.md](references/performance.md) |
| View names, file layout, previews, assets | [references/coding-style.md](references/coding-style.md) |
| Writing or running tests | [references/testing.md](references/testing.md) |
| Reviewing a SwiftUI change | [references/review.md](references/review.md) and the `swift` skill's security checks |
