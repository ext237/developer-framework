---
name: apple-ui-design
description: Design, specify, implement, and review native SwiftUI and AppKit interfaces for macOS, iOS, and iPadOS. Use for Apple app layouts, navigation, settings, feedback, accessibility, and previews. Do not use for web pages or command-line interfaces.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# Apple interface design

**Goal:** build an Apple interface that fits its platform, supports accessibility, and matches the approved screen design.

Use this skill with `swiftui` for SwiftUI code and `apple-apps` for platform integration. For AppKit, use the Apple documentation for the target OS. For CLI output, use `cli` instead. For a web interface, use the web UI skills for that interface only.

## Always apply

1. Identify the target OS, minimum OS version, input methods, and existing design before choosing a control.
2. Follow the project's approved UX and pattern choices. Use system controls, materials, and semantic colors by default.
3. Describe each screen's layout, containers, controls, states, actions, and resizing before implementation. Use the UX document.
4. Keep content and controls grouped by purpose. Use standard navigation, settings, menus, and file pickers for the target OS.
5. Show success, progress, failure, and recovery near the affected work. Use a modal alert only when interruption is warranted.
6. Support keyboard access and assistive technology. Do not use color, motion, hover, or sound as the only signal.
7. Respect system appearance, contrast, and Reduce Motion. Support readable text and layouts at supported text sizes.
8. Use Dynamic Type on platforms that support it. macOS does not support Dynamic Type; test Mac text and display accessibility settings instead.
9. Add previews with synthetic data when the toolchain supports them. Include normal, empty, error, and accessibility-relevant states when applicable.
10. Use APIs available on the project's deployment target. Gate newer APIs or provide a compatible alternative.

## References

| Work | Read |
| --- | --- |
| Layout, navigation, settings, controls, and previews | [references/layout.md](references/layout.md) |
| Feedback, progress, errors, and file operations | [references/feedback.md](references/feedback.md) |
| Accessibility, appearance, motion, and review | [references/accessibility.md](references/accessibility.md) |
| Reviewing Apple interface changes | [references/review.md](references/review.md) |
