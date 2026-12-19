---
name: swiftui
description: SwiftUI standards for views, state and data flow with Observation, navigation, accessibility, Dynamic Type, dark mode, rendering performance, previews, and UI tests on iOS, iPadOS, macOS, watchOS, and visionOS. Use when writing, changing, reviewing, or testing SwiftUI views or the models that drive them.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# SwiftUI

Use this skill with the `swift` skill. Swift rules apply to all view code. For app signing, privacy, and distribution, use the `apple-apps` skill. For layout, color, and type choices, use the `ui-design` skill.

## What these rules replace

| Swift or general rule | SwiftUI rule |
| --- | --- |
| Shared mutable state in an actor | UI state on `@MainActor`, in `@State` or an `@Observable` model |
| One type for each file | A small private subview can share the file of the view that uses it |
| `ui-design` theme switch with a body class | `preferredColorScheme` and asset catalog colors with light and dark values |
| Web accessibility tests | VoiceOver, Dynamic Type, and Accessibility Inspector tests |

## Always apply

1. Keep views for display and user actions. Keep authorization, validation, and saves in services.
2. Check permission in the service. Show or disable each control as the UX specifies. Keep a required access explanation available without hover and with VoiceOver.
3. Do not put protected values in previews, debug descriptions, screenshots, or logs.
4. Use `@Observable` models for shared state. Use `@State` for state that the view owns. Give each value one source of truth.
5. Give list items and navigation values stable identities.
6. Do not do slow work in `body`. Load data in `.task`, which cancels when the view goes away.
7. Show the loading, empty, error, denied, and success states.
8. Use native controls. Give each control an accessibility label. Support Dynamic Type without clipping.
9. Do not use color, animation, or sound as the only signal. Respect Reduce Motion and Increase Contrast.
10. Keep the user's input after a failed save.
11. Confirm destructive actions with `confirmationDialog` when the product rule needs it.

## Read more only when needed

| When the task involves | Read |
| --- | --- |
| `@State`, `@Observable`, `@Bindable`, `@Environment`, view models | [references/state.md](references/state.md) |
| `NavigationStack`, `NavigationSplitView`, sheets, deep links | [references/navigation.md](references/navigation.md) |
| VoiceOver, Dynamic Type, keyboard focus, motion, contrast, dark mode | [references/accessibility.md](references/accessibility.md) |
| Slow views, lists, images, animation | [references/performance.md](references/performance.md) |
| View names, file layout, previews, assets | [references/coding-style.md](references/coding-style.md) |
| Writing or running tests | [references/testing.md](references/testing.md) |
| Reviewing a SwiftUI change | [references/review.md](references/review.md) and the `swift` skill's security checks |
